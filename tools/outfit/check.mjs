// node tools/outfit/check.mjs 5402. Optional OUTFIT_SHOTS=/path captures selected sightlines.
import P from '../t/node_modules/puppeteer-core/lib/puppeteer/puppeteer-core.js'
import assert from 'node:assert/strict'
import {readFileSync,mkdirSync} from 'node:fs'
import {web} from './kit.mjs'
const plan=JSON.parse(readFileSync(new URL('src/outfit-plan.json',web)))
const port=Number(process.argv[2])||5402
const shots=process.env.OUTFIT_SHOTS
if(shots)mkdirSync(shots,{recursive:true})
const views={
  deckD3:[[7,-2.92,-294.04,3.046,-.333],[9,30.81,-244.03,-.947,-.428],[27],[28]],
  deckB2:[[8,36.5,-33.3,-3.04,-.155],[17,-35.5,-61.47,.37,-.248]],
  deckG3:[[8,-24.51,-342.6,-2.743,-.29],[28,-43.27,-260.77,-2.603,-.22],[29,-39.65,-225.99,-2.879,-.23],[3]],
  deckO2:[[4,-37.16,-239.41,-2.59,-.326],[14,-36.81,-249.73,-2.90,-.187]],
  deckC3:[[37,36.06,-10.63,-.107,-.404]],deckA1:[[40],[41]],deckA2:[[13]],deckE6:[[39],[76]],
  deckE5:[[41]],deckF3:[[5],[8]],deckB1:[[55]],deckE1:[[27]],deckF4:[[34]]
}
const b=await P.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal'],protocolTimeout:150000})
try{
  const errors=[]
  const p=await b.newPage()
  p.on('console',m=>{if(m.type()==='error'||/no material/.test(m.text())){console.log('console',m.text().slice(0,260));errors.push(m.text().slice(0,260))}})
  p.on('pageerror',e=>{console.log(e.message);errors.push(e.message)})
  p.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url())})
  await p.setViewport({width:1120,height:686})
  await p.emulateMediaFeatures([{name:'prefers-reduced-motion', value:'reduce'}])
  const sections=process.argv[3]?process.argv.slice(3):[...new Set([...Object.keys(views),...Object.keys(plan)])]
  let n=0,count=0,placements=0
  for(const id of sections) {
    // Release the renderer's caches every five sections on integrated GPUs.
    if((n++%5)===0) {
      await p.goto('about:blank')
      await p.goto('http://localhost:'+port+'/?check#'+id)
      await p.waitForFunction(()=>window.__gs?.ready&&!document.querySelector('#enter').disabled,{timeout:85000})
      await p.click('#enter')
      await p.waitForSelector('#intro',{hidden:true})
      await p.addStyleTag({content:'body>*:not(#c){display:none!important}'})
    } else await p.evaluate(id=>__gs.enter(id),id)
    await p.waitForFunction(id=>__gs.sp.id===id&&__gs.ready,{timeout:50000},id)
    const checks=await p.evaluate(()=>{
      const s=__gs.sp,missing=[],unreachable=[],threshold=[],stale=[]
      let n=0
      for(const {room_id:r,placements,replacements} of s.J.outfit) {
        const stand=__gs.room(r)
        if(!stand)unreachable.push(r)
        else if(stand.threshold)threshold.push(r)
        for(const f of placements) {
          n++
          const h=s.herd.find(h=>h.name==='of_'+f.model&&h.by.has(r))
          if(!h?.near.length)missing.push([r,f.model])
        }
        for(const f of replacements) {
          const h=s.herd.find(h=>h.name===f.model)
          if(!h?.near?.length)missing.push([r,f.model])
          else if([...h.near,...h.far].some(o=>/^dk_(box|white)$/.test(o.userData.mat)))stale.push([r,f.model])
        }
      }
      if(!s.col.some(o=>o.userData.mat==='outfit'))missing.push('solids')
      return {missing,unreachable,threshold,stale,n}
    })
    console.log(id,JSON.stringify(checks))
    assert.deepEqual(checks.missing,[])
    assert.deepEqual(checks.unreachable,[])
    assert.deepEqual(checks.stale,[])
    count+=plan[id].length
    placements+=checks.n
    if(shots)for(const [room,...pose] of views[id]||[]){
      const info=await p.evaluate(async ({room,pose})=>{
        const g=__gs
        const def=g.room(room)
        if(!def)return null
        const [x,y,z,yaw,pitch]=pose.length?[...pose.slice(0,2),0,...pose.slice(2)]:def
        Object.assign(g.me,{x,y,z,yaw,pitch,air:false})
        for(let n=0;n<16;n++)await new Promise(requestAnimationFrame)
        return [g.sp.id,...['x','y','z'].map(k=>+g.me[k].toFixed(2)),g.sp.herd.filter(h=>h.name.startsWith('of_')&&h.near[0].visible).map(h=>h.name)]
      },{room,pose})
      if(info) {
        console.log('  view',room,JSON.stringify(info))
        await p.screenshot({path:shots+'/'+id+'-'+room+'.jpg',type:'jpeg',quality:93})
      }
    }
    assert.deepEqual(errors,[])
  }
  await p.goto('about:blank')
  await p.close()
  console.log('Checked',count,'groups,',placements,'placements.')
}finally{await b.close()}
