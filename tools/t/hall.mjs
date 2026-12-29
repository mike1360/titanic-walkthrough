// Render the actual hall. Compare a crystal bowl in the starting view with and
// without electricity, then check the history controls and walk both flights.
import assert from 'node:assert/strict'
import P from 'puppeteer-core'
const b = await P.launch({headless:true, executablePath:process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--use-angle=metal'], protocolTimeout:150000})
try {
  const p=await b.newPage(), errors=[]
  p.on('pageerror', e=>errors.push(e.message))
  p.on('console', m=>{ if (m.type()==='error') errors.push(m.text().slice(0,700)) })
  await p.setViewport({width:1440,height:810})
  await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
  await p.goto('http://localhost:' + (process.argv[2] || 5402) + '/?check#stairs2')
  await p.waitForFunction(()=>!document.querySelector('#enter').disabled,{timeout:60000})
  await p.click('#enter')
  await p.waitForSelector('#intro',{hidden:true})
  const sample = async name => {
    const brightness = await p.evaluate(async()=>{
      for (let n=0; n<22; n++) await new Promise(requestAnimationFrame)
      const c=document.createElement('canvas');c.width=1440;c.height=810
      const ctx=c.getContext('2d')
      ctx.drawImage(document.querySelector('#c'),0,0,c.width,c.height)
      // Visible glass of the bowl to starboard below the Boat Deck gallery.
      const patch=ctx.getImageData(1230,350,37,18).data
      let sum=0
      for(let i=0;i<patch.length;i+=4) sum+=patch[i+1]
      return Math.round(sum*4/patch.length)
    })
    console.log(name,brightness)
    if(process.env.SHOTS) await p.screenshot({path:process.env.SHOTS+'-'+name+'.jpg',quality:96})
    return brightness
  }
  assert.deepEqual(errors,[])
  const daylight=await sample('day')
  await p.keyboard.press('l')
  const lit=await sample('lit')
  assert.ok(lit>daylight+50,'A bead bowl should lose its bright core when dimmed')
  await p.click('#lamps')
  const pins=()=>p.evaluate(()=>[...document.querySelectorAll('#dots .dot:not(.door)')].filter(n=>n.offsetWidth).length)
  assert.equal(await pins(),0)
  await p.keyboard.press('h')
  assert.ok(await pins()>0)
  await p.click('#pins')
  assert.equal(await pins(),0)
  assert.equal(await p.$eval('#lamps',e=>e.getAttribute('aria-pressed')),'false')
  console.log('Daylight, lamps, history pins and keyboard shortcuts passed')
  for (const [key,axis,end,sign] of [['w','y',.05,1],['d','x',11.5,1],['a','x',2.3,-1],['s','y',-18.1,-1]]) {
    await p.keyboard.down(key)
    try { await p.waitForFunction((axis,end,sign)=>(__gs.me[axis]-end)*sign>=0,{timeout:13000},axis,end,sign) }
    finally { await p.keyboard.up(key) }
    await new Promise(r=>setTimeout(r,320))
    const pos=await p.evaluate(()=>['x','y','z'].map(k=>+__gs.me[k].toFixed(2)))
    console.log(key,pos)
    assert.ok(Math.abs(pos[2]-({w:6.333,d:9.5,a:6.333,s:0}[key]))<.18)
  }
  assert.deepEqual(errors,[])
  console.log('Walked from A Deck to Boat Deck and back')
}finally{await b.close()}
