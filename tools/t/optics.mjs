// Exercise the real WebGL pipeline with the room files installed. See README.
import assert from 'node:assert/strict'
import P from 'puppeteer-core'
const browser = await P.launch({
  executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless: true, args: ['--use-angle=metal'], protocolTimeout: 160000
})
const p = await browser.newPage()
const errors = []
p.on('pageerror', e => errors.push(e.message))
p.on('console', m => { if (m.type() === 'error') errors.push(m.text().slice(0,800)) })
p.on('response', r => { if (r.status() >= 400) errors.push(r.url()) })
const shot = async id => {
  await p.evaluate(async () => { for (let i=0;i<12;i++) await new Promise(requestAnimationFrame) })
  assert.equal(await p.evaluate(() => __gs.R.getContext().getError()), 0)
  if (process.env.SHOTS) await p.screenshot({path:process.env.SHOTS + '-' + id + '.jpg',quality:95})
  assert.deepEqual(errors, [])
  console.log('ok  ',id)
}
const open = sel => p.waitForSelector(sel,{visible:true,timeout:85000})
const state = () => p.evaluate(() => ({
  fov:__gs.cam.fov, id:__gs.sp.id, ...__gs.quality, path:!!__gs.path, angle:__gs.me.yaw,
  buffer: [__gs.R.domElement.width,__gs.R.domElement.height]
}))
try {
  await p.setViewport({width:1440,height:810})
  await p.goto('http://localhost:'+(process.argv[2] || 5391)+'/?check#stairs2')
  await open('#enter:enabled')
  await p.click('#intro-controls')
  await open('#controls[open]')
  await shot('controls')
  await p.select('#quality','ultra')
  await p.keyboard.press('Escape')
  await p.click('#enter')
  await p.waitForSelector('#intro',{hidden:true})
  const base = await state()
  assert.equal(base.id,'stairs2')
  assert.equal(base.buffer[0],2160)
  await shot('ultra')
  await p.click('#camera')
  await open('#viewfinder')
  await shot('photo')
  assert.ok((await state()).fov < base.fov)
  await p.select('#aperture','2')
  await p.evaluate(() => {
    const s = document.querySelector('#zoom')
    s.value=230
    s.dispatchEvent(new Event('input'))
  })
  await p.mouse.click(621,401)
  await open('#focus-mark')
  assert.equal((await state()).path,false)
  // Intercept just this test's download and ensure it is an actual, nonempty frame.
  await p.evaluate(() => {
    const old = HTMLAnchorElement.prototype.click
    HTMLAnchorElement.prototype.click = async function () {
      if (!this.download) return old.call(this)
      const blob = await (await fetch(this.href)).blob()
      const image = await createImageBitmap(blob)
      window.capture = [this.download,blob.type,blob.size,image.width,image.height]
      image.close()
    }
  })
  await p.click('#save-view')
  await p.waitForFunction(() => !!window.capture)
  const [name,type,size,w,h] = await p.evaluate(() => window.capture)
  assert.equal(type,'image/png')
  assert.ok(size > 50000 && name.includes('stairs2'))
  assert.deepEqual([w,h],base.buffer)
  await shot('portrait')
  await p.keyboard.press('Escape')
  assert.deepEqual(await state(),base)
  await p.click('#cmp')
  await open('#compare')
  await p.click('#out')
  assert.equal((await state()).near,base.near)
  await p.click('#settings')
  await p.select('#quality','smooth')
  await p.keyboard.press('Escape')
  assert.ok((await state()).buffer[0] < base.buffer[0])
  await shot('smooth')
  await p.keyboard.press('p')
  await open('#viewfinder')
  await p.click('#end-view')
  await p.click('#steer')
  await open('#above')
  await p.click('#above')
  await shot('outside')
  await p.click('#camera')
  await open('#viewfinder')
  await shot('outside-photo')
  await p.click('#end-view')
  await p.click('#leave')
  await p.setViewport({width:390,height:844,isMobile:true,hasTouch:true,deviceScaleFactor:1})
  await p.goto('about:blank')
  await p.goto('http://localhost:'+(process.argv[2] || 5391)+'/?check#stairs2')
  await open('#enter:enabled')
  await shot('mobile')
  await p.click('#intro-controls')
  assert.equal(await p.$eval('#quality',e=>e.value),'smooth')
  await shot('mobile-controls')
  await p.click('#controls .x')
  await p.tap('#enter')
  await p.waitForSelector('#intro',{hidden:true})
  await shot('mobile-hud')
  assert.ok(await p.$$eval('#bar button',buttons=>new Set(buttons.filter(el=>el.offsetHeight)
    .map(b=>Math.floor(b.getBoundingClientRect().y))).size<=2),'Keep the camera in the first two rows')
  await p.tap('#camera')
  await open('#viewfinder')
  await shot('mobile-photo')
  assert.ok(await p.evaluate(()=>document.querySelector('#viewfinder').scrollWidth < innerWidth))
} finally {
  if (errors.length) console.error(errors.slice(0,4))
  await browser.close()
}
