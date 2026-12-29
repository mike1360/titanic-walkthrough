// Each test begins at a fresh deep link, the same way a directory reader arrives.
import puppeteer from 'puppeteer-core'
import {mkdirSync} from 'node:fs'
import assert from 'node:assert/strict'
import notes from '../../web/src/plan-review.json' with {type:'json'}
const [port='5402',output,...only]=process.argv.slice(2)
if(output)mkdirSync(output,{recursive:true})
const browser=await puppeteer.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal','--disable-background-timer-throttling']})
const p=await browser.newPage(),errors=[]
p.on('pageerror',e=>errors.push(e.message.slice(0,300)))
p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,330))})
try{
 await p.setViewport({width:1080,height:648})
 await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
 for(const [ref,review] of Object.entries(notes)){
  if(only.length&&!only.includes(ref))continue
  const [id,n]=review.sections[0].split('/')
  const hash=id+'/p'+ref.split(':')[1]
  await p.goto('http://localhost:'+port+'/?visit=1&ref='+ref+'#'+hash)
  await p.waitForFunction(id=>window.__gs?.ready&&__gs.sp.id===id&&!document.querySelector('#intro').getClientRects().length,{timeout:60000},id)
  await p.addStyleTag({content:'body>*:not(#c){display:none!important}'})
  await new Promise(r=>setTimeout(r,ref==='F:321'?3500:1200))
  const view=await p.evaluate(()=>{
    const {me,sp,floor,fits}=__gs
    return {here:sp.rooms?.here?.r,stand:[me.x,me.y,me.z],floor:floor(me.x,me.y,me.z),fits:fits(me.x,me.y,me.z,4.82)}
  })
  console.log(ref,hash,JSON.stringify(view))
  if(output)await p.screenshot({path:output+'/'+ref.replace(':','')+'.jpg',quality:91})
  if(!view.fits||view.floor==null||Math.abs(view.floor-view.stand[2])>.35||Math.hypot(...view.stand.map((x,i)=>x-review.pose[i]))>.35||
     (n!=null && view.here!==+n)) errors.push('Check arrival '+ref)
 }
 assert.deepEqual(errors,[])
}catch(error){console.error(error);process.exitCode=1}
finally{browser.process().kill()}
process.exit(process.exitCode ?? 0)
