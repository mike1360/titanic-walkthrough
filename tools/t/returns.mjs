// Click both faces of the two former dead ends. No shortcut via enter()
// between the outward and return paths.
import P from 'puppeteer-core'
import assert from 'node:assert/strict'
const b=await P.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal']})
const p=await b.newPage(),wait=t=>new Promise(r=>setTimeout(r,t))
p.on('pageerror',e=>console.log(e.message))
p.on('console',m=>m.type()==='error'&&console.log(m.text().slice(0,130)))
try{
 await p.setViewport({width:800,height:450})
 await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
 await p.goto('http://localhost:'+process.argv[2]+'/?visit#deckC5/4')
 const ready=async id=>{await p.waitForFunction(id=>__gs.ready&&__gs.mode==='walk'&&__gs.sp?.id===id,{timeout:45000},id);await wait(1100)}
 await ready('deckC5')
 const results=[]
 for(const r of [4,5]){
  if(r===5){await p.evaluate(()=>__gs.enter('deckC5',{room:5}));await ready('deckC5')}
  for(const back of [true,false]){
   const id=back?'boatdeck':'deckC5'
   await p.evaluate((r,id)=>{const g=__gs,d=g.def.doors.find(d=>d.to===id&&(id==='boatdeck'?d.room===r:d.arrive[0]*(r===4?1:-1)>0));Object.assign(g.me,g.aim(d.at))},r,id)
   await wait(1550)
   const q=await p.evaluate((r,id)=>{const g=__gs,d=g.dots.find(d=>d.t.to===id&&(id==='boatdeck'?d.t.room===r:d.t.arrive[0]*(r===4?1:-1)>0));const rc=d?.b.getBoundingClientRect();return [g.sp.id,g.sp.faces?.length,g.sp.faces?.[0]?.matrixWorld.elements.slice(12,15),d?.t?.name,d?.vis,rc?.width,rc?.x+rc?.width/2,rc?.y+rc?.height/2]},r,id)
   console.log(r,q)
   if(back)assert.ok(Math.abs(q[2]?.[2])>120,"The inner door must sit on the actual store wall")
   if(back)assert.ok(await p.evaluate(()=>__gs.sp.faces.every(f=>f.userData.steelLeaf)), "Both stores need a lit steel leaf with iron straps")
   if(process.env.SHOTS)await p.screenshot({path:process.env.SHOTS+'/route'+r+id+'.jpg',quality:92})
   results.push(!!q[5])
   if(q[5])await p.mouse.click(q[6],q[7])
   else await p.evaluate((r,id)=>{const g=__gs,d=g.def.doors.find(d=>d.to===id&&d.room===r);return g.enter(d.to,d.arrive)},r,id)
   await ready(id)
  }
 }
 assert.deepEqual(results,[true,true,true,true])
}finally{b.process().kill()}
