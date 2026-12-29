// Render the entry for every original named scene, plus the additions.
// CPU/GPU memory pressure on long runs is also part of the test.
import P from 'puppeteer-core'
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {deepSpaces} from '../../web/src/deep.js'
const port=process.argv[2]||5402
const ids=process.argv.length>3?process.argv.slice(3):[...fs.readFileSync(new URL('../inventory/named-audit/named-audit.csv',import.meta.url),'utf8').trim().split('\n').slice(1).map(x=>x.split(',')[0]),...deepSpaces.map(s=>s.id)]
const b=await P.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal'],protocolTimeout:200000})
const p=await b.newPage(),errors=[]
p.on('pageerror',e=>{errors.push(e.message);console.log('page',e.message.slice(0,160))})
p.on('console',m=>{if(m.type()==='error'){errors.push(m.text());console.log('render',m.text().slice(0,180))}})
p.on('response',q=>{if(q.status()>=400){console.log('asset',q.url().slice(-70));errors.push(q.status())}})
try{
 await p.setViewport({width:576,height:324})
 await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
 await p.goto('http://localhost:'+port+'/?visit#'+ids[0])
 await p.waitForFunction(()=>__gs?.ready&&__gs.mode==='walk',{timeout:90000})
 for(const id of ids){
   const record=await p.evaluate(async id=>{
     const g=window.__gs
     if(g.sp.id!==id)await g.enter(id)
     for(let i=0;i<7;i++)await new Promise(requestAnimationFrame)
     const c=document.createElement('canvas');c.width=30;c.height=16
     const ctx=c.getContext('2d')
     ctx.drawImage(g.R.domElement,0,0,30,16)
     const colors=ctx.getImageData(0,0,30,16).data.filter((_,i)=>i%4!==3)
     return [g.sp.id,g.sp.ports?.length||0,Math.min(...colors),Math.max(...colors),g.me.z.toFixed(2)]
   },id)
   console.log(...record)
   if(id!==record[0]||record[3]-record[2]<15)errors.push(id)
 }
 console.log(ids.length,'entries rendered.',errors.length,'issues')
 assert.equal(errors.length,0)
}finally{b.process().kill()}
