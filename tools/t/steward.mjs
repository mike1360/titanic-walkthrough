import P from 'puppeteer-core'
import assert from 'node:assert/strict'
const b=await P.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal']})
try{
 const p=await b.newPage()
 p.on('pageerror',e=>console.error(e.message))
 await p.setViewport({width:960,height:540})
 await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
 await p.goto('http://'+(process.env.STEWARD_HOST||'localhost')+':'+process.argv[2]+'/?visit#deckA2/26')
 await p.waitForFunction(()=>window.__gs?.ready&&__gs.sp?.id==='deckA2'&&__gs.mode==='walk',{timeout:65000})
 const links=await p.evaluate(async()=>{
   const g=__gs
   if(Math.hypot(g.me.x+6.05,g.me.y+195.07,g.me.z)>.2)throw Error('Wrong starting landing')
   // Use the normal streaming loader, including on a cold start.
   const deadline=performance.now()+45000
   while(!g.spaces().has('boatdeck')&&performance.now()<deadline)await new Promise(requestAnimationFrame)
   const top=g.spaces().get('boatdeck')
   if(!top)throw Error('Boat Deck did not stream in')
   return [g.sp,top].map(s=>{
     const W=g.join.ways(s),i=W.findIndex(w=>w.fl==='fl_stew_boat')
     return [s.id,W[i]?.id,s.plugs[i]?.visible]
   })
 })
 const pose=()=>p.evaluate(()=>{const g=__gs,m=g.me;return [g.sp.id,...[m.x,m.y,m.z,m.eye].map(x=>+x.toFixed(2)),!!g.act]})
 const shot=async name=>{if(process.env.SHOTS)await p.screenshot({path:process.env.SHOTS+'/'+name+'.jpg'})}
 console.log('links',links,'start',await pose())
 await shot('start')
 const leg=async(up)=>{
   const name=up?'up':'down'
   await p.evaluate(up=>{const g=__gs;g.me.yaw=(up?-1:1)*Math.PI/2;g.me.pitch=up?.47:-.56},up)
   await p.keyboard.down('w')
   try{await p.waitForFunction(up=>{const m=__gs.me;return up?m.x>13:m.x< -5.84},{timeout:12000},up)}
   catch{console.log('stuck',await pose());await shot(name+'-blocked')}
   finally{await p.keyboard.up('w')}
   await new Promise(r=>setTimeout(r,500))
   const q=await pose();console.log(name,q);await shot(name)
   assert.equal(q[0],up?'boatdeck':'deckA2')
   assert.ok(up?q[1]>12.9:q[1]<-5.7)
   assert.ok(Math.abs(q[3])<.25&&q[4]>5&&!q[5])
 }
 await leg(true)
 await p.evaluate(()=>{__gs.me.yaw=Math.PI/2;__gs.me.pitch=-.42})
 await new Promise(r=>setTimeout(r,300))
 await shot('landing')
 await leg(false)
 const stale=await p.evaluate(()=>{
   const nav=__gs.spaces().get('boatdeck').nav
   let stale=0
   for(let k=0;k<nav.n;k++){
     const {x,y,z}=nav.pos(k)
     if(Math.abs(z)<.2&&x>-4.77&&x<3.85&&y>-196.43&&y< -193.71)stale++
   }
   return stale
 })
 console.log('Stale walking cells',stale)
 assert.equal(stale,0,'click-to-walk nodes on the removed Boat Deck floor')
 assert.deepEqual(links,[['deckA2','boatdeck',false],['boatdeck','deckA2',false]])
}finally{await b.close()}
