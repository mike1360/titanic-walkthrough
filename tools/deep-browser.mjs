// Run against Vite. PORT=5402 node tools/deep-browser.mjs [--nav] [deepFan ...]
// With --nav, use the actual browser collision model to rebuild walkable surfaces.
// Set SHOTS to a scratch directory to also capture every plan entry.
import {createRequire} from 'node:module'
import {existsSync,writeFileSync,mkdirSync} from 'node:fs'
import assert from 'node:assert/strict'
const web = new URL('../'+(process.env.WEB || ('web'))+'/',import.meta.url)
const {deepSpaces}=await import(new URL('src/deep.js',web))
const P=createRequire(new URL('t/', import.meta.url))('puppeteer-core')
const nav=process.argv.includes('--nav'), selected=process.argv.slice(2).filter(s=>s.startsWith('deep'))
const shots=process.env.SHOTS, wait=ms=>new Promise(r=>setTimeout(r,ms))
const b=await P.launch({executablePath:process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal'],protocolTimeout:150000})
let failures=[]
try {
  const p=await b.newPage()
  p.on('pageerror',e=>{console.warn('JS',e.stack?.slice(0,400));failures.push(e.message)})
  p.on('console',m=>{if(['warn','error'].includes(m.type())&&!m.text().includes('404'))console.log(m.type(),m.text().slice(0,480))})
  if(nav) {
    await p.setRequestInterception(true)
    p.on('request',q=>/\/deep\w+\/nav\.bin/.test(q.url())?q.respond({status:404,body:''}):q.continue())
  }
  if(shots) mkdirSync(shots,{recursive:true})
  await p.setViewport({width:shots?1248:480,height:shots?702:270})
  await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
  let first=true, hideUi
  for(const {id,spawn,planSpawns,things} of deepSpaces) {
    if(selected.length&&!selected.includes(id))continue
    if(first) {
      first=false
      await p.goto('http://localhost:'+(process.env.PORT||5402)+'/?check#'+id)
      await p.waitForFunction(()=>!document.querySelector('#enter').disabled,{timeout:50000})
      await p.evaluate(()=>document.querySelector('#enter').click())
      await p.waitForFunction(()=>__gs.mode==='walk')
      if(shots)hideUi=await p.addStyleTag({content:'body>*:not(#c){display:none!important}'})
    }else await p.evaluate(id=>__gs.enter(id),id)
    await p.waitForFunction(id=>__gs.sp?.id===id && __gs.ready, {timeout:35000},id)
    await wait(270)
    const report=await p.evaluate(({nav,spawn,things,planSpawns})=>{
      const g=__gs,r=g.R
      const valid=([x,y,z])=>g.fits(x,y,z)&&Math.abs((g.floor(x,y,z)??100)-z)<.05
      const bad=[spawn,...Object.values(planSpawns||{}),...things.map(t=>t.from)].filter(a=>!valid(a))
      const unreachable=nav?[]:things.filter((t,i)=>{
        const [x,y,z]=planSpawns ? Object.values(planSpawns)[i] : spawn
        return !g.nav?.route({x,y,z},...t.from)
      }).map(t=>t.id)
      const covers=[]
      for(const t of things) {
        const [x,y,z]=t.from
        const a=g.v3(x,y,z+(g.sp.id==='deepEngine'?4.3:5.35)),d=g.v3(...t.at).sub(a)
        const len=d.length(),ray=new g.Ray(a,d.normalize(),0,len-.16)
        ray.firstHitOnly=true
        const h=ray.intersectObjects(g.sp.solid,false)[0]
        if(h)covers.push([t.id,h.object.userData.mat,+(len-h.distance).toFixed(2)])
      }
      return {bad,unreachable,covers,gl:r.getContext().getError(),lamps:g.sp.lamps.length,nav:g.nav?.n}
    },{nav,spawn,things,planSpawns})
    if(report.bad.length||report.unreachable.length||report.covers.length||report.gl||!report.lamps) failures.push({id,report})
    if(nav){
      const result=await p.evaluate(()=>__gs.make(.5))
      writeFileSync(new URL('public/'+id+'/nav.bin',web),Buffer.from(result.b64,'base64'))
      report.nav=result.n; report.ext=result.ext; report.largest=result.top
    }
    console.log(id,JSON.stringify(report))
    if(shots) {
      const entries=Object.entries(planSpawns||{[id]:spawn})
      for(const [key,at] of entries){
        if(planSpawns) await p.evaluate(([x,y,z,yaw,pitch])=>Object.assign(__gs.me,{x,y,z,yaw,pitch}),at)
        await wait(540)
        await p.screenshot({path:shots+'/'+key.replace(':','-')+'.jpg',type:'jpeg',quality:96})
      }
    }
  }
  if(!nav && (!selected.length || selected.includes('deepEngine'))){
    if(hideUi) await hideUi.evaluate(q=>q.remove())
    // Test both actual door buttons from a clear patch of floor. Centring the
    // viewpoint makes this independent of the viewport aspect ratio.
    for(const [room,to,x,y] of [['engine','deepEngine',.4,-211.6],['deepEngine','engine',3.6,-216.2]]){
      if(await p.evaluate(()=>__gs.sp.id)!==room)await p.evaluate(room=>__gs.enter(room),room)
      await p.waitForFunction(room=>__gs.sp.id===room&&__gs.ready,{},room)
      await wait(500)

      await p.waitForFunction(to=>__gs.mode==="walk"&&__gs.dots.some(d=>d.t.to===to),{timeout:9000},to)
      const label=await p.evaluate(({x,y,to})=>{
        const g=__gs,t=g.dots.find(v=>v.t.to===to)?.t
        if(!t)throw Error('Missing marker to '+to)
        Object.assign(g.me,{x,y})
        Object.assign(g.me,g.aim(t.at))
        return t.name
      },{x,y,to})
      await p.waitForFunction(to=>__gs.dots.some(d=>d.t.to===to&&d.b.classList.contains('on')),{timeout:7500},to)
      const marker=await p.evaluate(to=>{
        const g=__gs, d=g.dots.find(v=>v.t.to===to)
        return {visible:d.b.classList.contains('on'),fits:g.fits(...d.t.from),route:!!g.nav.route(g.me,...d.t.from)}
      },to)
      console.log(room,'to',to,JSON.stringify(marker))
      if(!Object.values(marker).every(Boolean))failures.push({room,to,marker})
      await p.click('button[aria-label="'+label+'"]')
      await p.waitForFunction(id=>__gs.sp.id===id&&__gs.ready,{timeout:50000},to)
      console.log('arrived',await p.evaluate(()=>[__gs.sp.id,__gs.me.x,__gs.me.y,__gs.me.z,__gs.R.getContext().getError()]))
    }
  }
} finally {await b.close()}
assert.deepEqual(failures,[])
