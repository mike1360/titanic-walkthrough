// Ask the actual loader and body collision code where a visitor can stand.
// In render mode take a frame at each point and check its exposure and
// which compartment's wall and furniture groups made it into the draw.
import puppeteer from 'puppeteer-core'
import {readdirSync,mkdirSync,writeFileSync} from 'node:fs'
import {resolve} from 'node:path'
const [port='5402',dir='survey',...only]=process.argv.slice(2)
const render=process.env.RENDER==='1'
const all=only.length?only:readdirSync(new URL('../../web/public/',import.meta.url)).filter(id=>/^deck[A-GOT]\d+$/.test(id)).sort()
mkdirSync(dir,{recursive:true})
const browser=await puppeteer.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal','--disable-background-timer-throttling'],protocolTimeout:240000})
const p=await browser.newPage(),errors=[]
p.on('pageerror',e=>{errors.push(e.message);console.error(e.message.slice(0,145))})
p.on('console',m=>{if(m.type()==='error'||m.text().includes('Unmatched old')){errors.push(m.text());console.warn(m.text().slice(0,200))}})
try{
 await p.setViewport({width:640,height:360})
 await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
 await p.goto('http://localhost:'+port+'/?check#'+all[0])
 await p.waitForFunction(()=>!document.querySelector('#enter').disabled,{timeout:90000})
 await p.click('#enter')
 await p.addStyleTag({content:'body>*:not(#c){display:none!important}'})
 const report={}
 for(const id of all){
  await p.evaluate(async id=>{if(__gs.sp.id!==id)await __gs.enter(id)},id)
  await p.waitForFunction(id=>__gs.sp.id===id&&__gs.ready,{timeout:50000},id)
  const rows=await p.evaluate(async(render)=>{
    const G=__gs,s=G.sp,rooms=s.rooms,rows=[],C=document.createElement('canvas')
    C.width=22;C.height=12
    const ctx=C.getContext('2d',{willReadFrequently:true}),frame=()=>new Promise(requestAnimationFrame)
    for(const r of rooms.list){
      const a=G.room(r.r),entry={r:r.r,k:r.k,n:r.n,pose:a?.map(x=>+x.toFixed(3))??null}
      rows.push(entry)
      if(!a)continue
      if(a.threshold)entry.threshold=true
      if(!render)continue
      const [x,y,z,yaw,pitch]=a
      Object.assign(G.me,{x,y,z,yaw,pitch})
      G.join.landed(s,G.me);rooms.here=null
      await frame();await frame()
      if(G.sp!==s) throw new Error('left '+s.id+' at '+r.r)
      entry.here=rooms.here?.r
      entry.visible=rooms.shown.has(r.r)
      entry.models=s.herd.filter(h=>h.by?.has(r.r)&&!/^lamp/.test(h.name)&&h.near.some(m=>m.count&&m.visible)).map(h=>h.name)
      ctx.drawImage(G.R.domElement,0,0,C.width,C.height)
      const data=ctx.getImageData(0,0,C.width,C.height).data
      let min=255,max=0,sum=0
      for(let i=0;i<data.length;i+=4){const l=.21*data[i]+.72*data[i+1]+.07*data[i+2];max=Math.max(max,l);min=Math.min(min,l);sum+=l}
      entry.range=[min,sum/264,max].map(Math.round)
    }
    return rows
  },render)
  report[id]=rows
  writeFileSync(resolve(dir,'survey.json'),JSON.stringify(report))
  console.log(id,rows.length,'no floor',rows.filter(q=>!q.pose).map(q=>q.r).join(','),'threshold',rows.filter(q=>q.threshold).length,'unseen',rows.filter(q=>q.visible===false).length,'flat',rows.filter(q=>q.range&&q.range[2]-q.range[0]<8).length)
 }
 // There is no floor halfway up an escape trunk. Check its real
 // upper landing rather than grading an invented platform.
 for(const [id,entries] of Object.entries(report))for(const q of entries.filter(v=>!v.pose)){
   const [scene,approach]=await p.evaluate(hash=>__gs.destination(hash),'#'+id+'/'+q.r)
   if(scene===id||!Array.isArray(approach))continue
   const result=await p.evaluate(async({scene,approach})=>{
     const g=__gs
     await g.enter(scene,approach)
     for(let i=0;i<6;i++)await new Promise(requestAnimationFrame)
     const {x,y,z,yaw,pitch}=g.me
     return {scene:g.sp.id,pose:[x,y,z,yaw,pitch],ok:g.sp.id===scene&&Math.hypot(x-approach[0],y-approach[1],z-approach[2])<1.7&&g.fits(x,y,z)}
   },{scene,approach})
   console.log('approach',id,q.r,JSON.stringify(result))
   if(result.ok){q.approach=scene;q.pose=result.pose;q.visible=true}
 }
 writeFileSync(resolve(dir,'survey.json'),JSON.stringify(report))
 const rows=Object.values(report).flat()
 console.log(rows.length,'rooms',rows.filter(q=>q.pose).length,'placed',rows.filter(q=>q.visible).length,'visible',errors.length,'page/GL errors')
 if(errors.length||rows.some(q=>!q.pose||q.visible===false||q.range&&q.range[2]-q.range[0]<8))process.exitCode=1
}finally{browser.process().kill()}
// The last map is already on disk. Chromium can leave a debugging pipe
// alive on macOS after the GPU process exits.
process.exit(process.exitCode ?? 0)
