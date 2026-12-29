// Check the two aft deck stores from their actual map arrivals.
// Optional SHOTS writes the two views into a scratch directory.
import {createRequire} from 'node:module'
import assert from 'node:assert/strict'
const P=createRequire(new URL('t/',import.meta.url))('puppeteer-core')
const b=await P.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal'],protocolTimeout:150000})
const results=[]
try {
  const p=await b.newPage()
  p.on('pageerror',e=>console.log('JS error',e.message))
  p.on('console',m=>m.type()==='error'&&console.log(m.text()))
  await p.setViewport({width:1120,height:630})
  await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
  await p.goto('http://localhost:'+(process.env.PORT||5402)+'/?check#deckC5/4')
  await p.waitForFunction(()=>!document.querySelector('#enter').disabled,{timeout:50000})
  await p.evaluate(()=>document.querySelector('#enter').click())
  if(process.env.SHOTS)await p.addStyleTag({content:'body>*:not(#c){display:none!important}'})
  for (const room of [4,5]){
    await p.evaluate(room=>__gs.enter('deckC5',{room}),room)
    await p.waitForFunction(room=>__gs.ready&&__gs.sp.rooms.here?.r===room,{timeout:15000},room)
    await new Promise(r=>setTimeout(r,600))
    const result=await p.evaluate(room=>{
      const g=__gs,deck=g.sp.rooms,{x,y,z,yaw,pitch}=g.me
      const mesh=deck.groups.get(room).children.find(m=>m.name==='Deck gear')
      return {room,x,y,z,yaw,pitch,fits:g.fits(x,y,z),gl:g.R.getContext().getError(),fittings:mesh?.userData.inventory,
        visible:mesh?.parent.visible,triangles:(mesh?.geometry.index?.count||0)/3}
    },room)
    results.push(result)
    console.log(result)
    if(process.env.SHOTS){
      await p.screenshot({path:process.env.SHOTS+'/store'+room+'.jpg',quality:94,type:'jpeg'})
      await p.evaluate(()=>__gs.me.pitch=.09)
      await new Promise(r=>setTimeout(r,300))
      await p.screenshot({path:process.env.SHOTS+'/store'+room+'-up.jpg',quality:94,type:'jpeg'})
    }
  }
} finally {await b.close()}
for(const r of results){
  assert.ok(r.fits && !r.gl,'Check the approach to '+r.room)
  assert.ok(r.visible && r.triangles>500 && r.fittings?.length>2,'Missing deck fittings in '+r.room)
}
