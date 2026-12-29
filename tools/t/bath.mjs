// node tools/t/bath.mjs 5402 [screenshot directory]
// Start on F Deck's north-south passage. After that, only keyboard input
// moves the visitor, including the turn at the end of the row of cabins.
import puppeteer from 'puppeteer-core'
import assert from 'node:assert/strict'
const [port='5402',dir]=process.argv.slice(2)
const browser=await puppeteer.launch({
  executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless:true,args:['--use-angle=metal','--disable-background-timer-throttling']
})
const p=await browser.newPage(),errors=[]
p.on('pageerror',e=>errors.push(e.message))
p.on('console',m=>{if(m.type()==='error'||m.text().includes('Unmatched old walking solids'))errors.push(m.text().slice(0,180))})
const sample=()=>p.evaluate(()=>{
  const g=window.__gs
  if(!g?.sp)return null
  const b=g.spaces().get('baths')
  const d=b?.doors.find(d=>d.leaves.some(l=>l.p.h.name==='wtdoor'))
  const leaf=d?.leaves[0]
  const f=x=>x==null?null:+x.toFixed(3)
  return {id:g.sp.id,r:g.sp.rooms?.here?.r,x:f(g.me.x),y:f(g.me.y),z:f(g.me.z),
    door:d&&{open:f(d.a),hidden:!!d.off,x:f(leaf.p.m.elements[12]/.3048),yaw:f(leaf.p.m.elements[0])},
    loaded:[...g.spaces().keys()]}
})
async function record(name){
  const q=await sample()
  console.log(name,JSON.stringify(q))
  if(dir)await p.screenshot({path:dir+'/'+name+'.jpg',quality:90})
  return q
}
const walk=async(key,axis,sign,goal)=>{
  await p.keyboard.down(key)
  try{
    await p.waitForFunction((axis,sign,goal)=>sign*(__gs.me[axis]-goal)>=0,{timeout:12000},axis,sign,goal)
  }finally{await p.keyboard.up(key)}
  await p.waitForFunction(()=>Math.hypot(__gs.vel.f,__gs.vel.s)<.05,{timeout:10000})
}
try{
  await p.setViewport({width:880,height:500})
  await p.goto('http://localhost:'+port+'/?check#deckF2/59')
  await p.waitForFunction(()=>!document.querySelector('#enter').disabled,{timeout:90000})
  await p.click('#enter')
  await p.waitForFunction(()=>__gs.ready&&__gs.mode==='walk'&&__gs.sp.id==='deckF2',{timeout:60000})
  await p.addStyleTag({content:'body>*:not(#c){display:none!important}'})
  await p.evaluate(()=>{
    const g=__gs
    Object.assign(g.me,{x:20,y:73,z:0,yaw:Math.PI,pitch:-.19,air:false,vz:0})
    g.join.landed(g.sp,g.me)
    g.sp.rooms.here=null
  })
  await p.waitForFunction(()=>__gs.sp.rooms?.here?.r===59&&__gs.spaces().has('baths'),{timeout:75000})
  const start=await record('approach')
  assert.equal(start.r,59)
  assert.equal(start.door.open,0)
  await walk('w','y',-1,64.34)
  await record('corner')
  await walk('a','x',1,23.3)
  await p.waitForFunction(()=>__gs.spaces().get('baths').doors.some(d=>d.a>.995&&d.leaves.some(l=>l.p.h.name==='wtdoor')),{timeout:8000})
  const door=await record('door')
  assert.equal(door.id,'deckF2')
  assert.equal(door.door.hidden,false)
  assert.equal(door.door.yaw,start.door.yaw)
  assert.ok(start.door.x-door.door.x>2.3)
  await walk('w','y',-1,55.6)
  const inside=await record('inside')
  assert.equal(inside.id,'baths')
  // Turn the camera in place. At this distance the door shuts again.
  await p.evaluate(()=>{__gs.me.yaw=0})
  await p.waitForFunction(()=>__gs.sp.doors.some(d=>d.a===0&&d.leaves.some(l=>l.p.h.name==='wtdoor')),{timeout:12000})
  const shut=await record('shut')
  assert.deepEqual(shut.door,start.door)
  await walk('w','y',1,63.1)
  const back=await record('return')
  assert.equal(back.id,'deckF2')
  assert.equal(back.r,59)
  assert.deepEqual(errors,[])
} catch(error){
  await record('stopped').catch(()=>{})
  console.error(errors)
  throw error
} finally {await browser.close()}
