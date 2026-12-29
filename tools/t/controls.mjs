// Run against the Vite dev server with "node tools/t/controls.mjs 5391".
// Chromium sends trackpad scrolling as WheelEvents. Physical gesture defaults
// (including macOS Natural Scrolling) still depend on the visitor's hardware.
import assert from 'node:assert/strict'
import P from 'puppeteer-core'

const port = process.argv[2] || 5391
const browser = await P.launch({
  executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  args: ['--use-angle=metal'], headless: true, protocolTimeout: 150000
})
const p = await browser.newPage(), errors = []
p.on('pageerror', e => errors.push(e.message))
p.on('console', m => { if (m.type() === 'error') errors.push(m.text().slice(0, 300)) })
const state = () => p.evaluate(() => ({
  ...__gs.me, f: __gs.vel.f, path: !!__gs.path, atWheel: __gs.atWheel, helm: __gs.hull.helm
}))
const wait = (fn, timeout = 8000) => p.waitForFunction(fn, { timeout })
const frames = n => p.evaluate(async n => { while (n--) await new Promise(requestAnimationFrame) }, n)
const still = () => wait(() => !__gs.path && !__gs.act && Math.hypot(__gs.vel.f, __gs.vel.s) < .05)
const show = (sel, expected = true) => p.waitForSelector(sel, { visible: expected, hidden: !expected, timeout: 6000 })
const ok = (v, msg) => { assert.ok(v, msg); console.log('ok  ', msg) }
const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y)
const aboard = async () => {
  await p.goto('about:blank')
  await p.goto('http://localhost:' + port + '/#stairs2')
  await wait(() => window.__gs?.ready && !document.querySelector('#enter').disabled, 90000)
  await p.click('#enter')
  await show('#intro', false)
  await frames(3)
  return state()
}
// Use clear space in the view. A marker may be drawn over the centre.
const point = () => p.evaluate(() => {
  for (const u of [.5, .4, .6, .3, .7]) {
    const x = Math.round(innerWidth * u), y = Math.round(innerHeight * .43)
    if (document.elementFromPoint(x, y).id === 'c') return [x, y]
  }
  throw Error('no unobstructed canvas')
})
const drag = async (dx, dy, button = 'left') => {
  const [x, y] = await point()
  await p.mouse.move(x, y)
  await p.mouse.down({ button })
  await p.mouse.move(x + dx, y + dy, { steps: 4 })
  await frames(4)
  await p.mouse.up({ button })
}
const wheel = async (deltaX, deltaY) => {
  await p.mouse.move(...await point())
  await p.mouse.wheel({ deltaX, deltaY })
  await frames(5)
  await still()
  return state()
}

try {
  await p.setViewport({ width: 1120, height: 700 })
  const start = await aboard()
  await p.click('#pins')
  await show('#dots .dot.on:not(.door)')
  const marker = await p.evaluate(() => {
    for (const b of document.querySelectorAll('#dots .dot.on:not(.door)')) {
      const r = b.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2
      if (document.elementFromPoint(x, y) === b) return [x, y]
    }
    throw Error('no visible brass marker')
  })
  await p.mouse.click(...marker)
  await show('#card')
  ok(await p.$eval('#card h2', el => !!el.textContent), 'clicking a marker opens its card')
  await p.click('#card .x')
  await p.click('#map')
  await wait(() => window.__plan?.me, 20000)
  const scale = await p.evaluate(() => __plan.V.s)
  await p.hover('#ship canvas')
  await p.mouse.wheel({ deltaY: -100 })
  await frames(6)
  ok(await p.evaluate(scale => __plan.V.s > scale, scale) && distance(start, await state()) < .01,
    'wheel over the ship map zooms the plan without walking')
  await p.click('#ship .x')
  const step = await wheel(0, -100)
  ok(step.y > start.y + .35 && !step.path, 'mouse wheel up walks forward')
  const back = await wheel(0, 100)
  ok(back.y < step.y - .35, 'mouse wheel down walks back')
  await drag(80, 32)
  const looked = await state()
  ok(looked.yaw > back.yaw + .2 && looked.pitch > back.pitch + .08 && !looked.path, 'drag looks without choosing a route')
  await drag(-80, -32, 'right')
  await still()
  const walked = await state()
  ok(walked.yaw < looked.yaw - .2 && walked.y > looked.y + .1 && !walked.path, 'right drag walks and turns')
  await p.mouse.move(...await point())
  await p.mouse.down({ button: 'right' })
  await p.keyboard.down('w')
  await wait(() => __gs.vel.f > .5)
  await p.evaluate(() => window.dispatchEvent(new Event('blur')))
  await still()
  ok(await p.evaluate(() => !__gs.keys.f && !__gs.path), 'losing focus stops held buttons and keys')
  await p.mouse.up({ button: 'right' })
  await p.keyboard.up('w')

  const before = await state()
  await p.keyboard.down('ArrowDown')
  await wait(() => __gs.vel.f < -1)
  await p.keyboard.up('ArrowDown')
  await still()
  ok((await state()).y < before.y - .08, 'keyboard still walks')
  await p.click('#settings')
  await show('#controls[open]')
  await p.click('#controls label:has(input[value=trackpad])')
  await show('#pad-tip')
  await p.focus('#look-speed')
  await p.keyboard.press('ArrowRight')
  await p.keyboard.down('w')
  await frames(4)
  ok(await p.evaluate(() => document.querySelector('#look-speed').value === '110' && !__gs.keys.f && !__gs.keys.tr),
    'controls take keyboard focus while open')
  await p.keyboard.up('w')
  await p.keyboard.press('Escape')
  await show('#controls', false)
  const prior = await state()
  const ahead = await wheel(3, 120)
  ok(ahead.y > prior.y + .35 && Math.abs(ahead.yaw - prior.yaw) < .01, 'vertical trackpad gesture walks without turning')
  const turn = await wheel(100, 4)
  ok(turn.yaw < ahead.yaw - .35 && distance(ahead, turn) < .03, 'horizontal trackpad gesture turns without walking')
  await wheel(-100, 0)
  await p.keyboard.press('?')
  await show('#controls[open]')
  await p.click('#reverse')
  await p.click('#controls .x')
  await show('#controls', false)
  const reversed = await wheel(0, 120)
  ok(reversed.y < ahead.y - .35, 'reverse scrolling changes travel direction')
  const reset = await aboard()
  await p.click('#settings')
  ok(await p.evaluate(() => document.querySelector('input[value=trackpad]').checked &&
    document.querySelector('#reverse').checked && document.querySelector('#look-speed').value === '110'),
  'device, reverse and look speed survive reload')
  await p.click('#controls .x')

  // Tilt down to put a nearby patch of floor near the centre of the screen.
  await drag(0, -240)
  const floor = await p.evaluate(() => {
    const { x, y, z, yaw } = __gs.me
    const target = __gs.v3(x - 3.7 * Math.sin(yaw), y + 3.7 * Math.cos(yaw), z).project(__gs.cam)
    return [Math.round((1 + target.x) * innerWidth / 2), Math.round((1 - target.y) * innerHeight / 2)]
  })
  await p.mouse.click(...floor)
  await frames(3)
  await still()
  ok(distance(reset, await state()) > 2.4, 'clicking a visible floor walks there')
  await p.click('#cmp')
  await show('#compare')
  const old = await state()
  ok(distance(old, await wheel(0, 120)) < .02, 'photograph comparison blocks walking')
  await p.click('#out')
  await p.click('#steer')
  await wait(() => !!__gs.atWheel, 60000)
  const bridge = await state()
  await wheel(0, 120)
  await drag(65, 0, 'right')
  const helm = await state()
  ok(helm.atWheel && distance(bridge, helm) < .02 && helm.yaw > bridge.yaw + .1, 'can look around at the wheel without walking')
  await p.keyboard.down('ArrowLeft')
  await wait(() => __gs.hull.helm < -.5)
  await p.keyboard.up('ArrowLeft')
  ok((await state()).helm < 0, 'arrow keys steer at the wheel')
  await p.keyboard.press('Escape')
  await show('#helm', false)

  await p.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true })
  const mobile = await aboard()
  await show('#stick')
  await p.tap('#settings')
  await show('#touch-tip')
  await p.tap('#controls .x')
  const [x, y] = await point()
  await p.touchscreen.touchStart(x, y)
  await p.touchscreen.touchMove(x + 75, y)
  await p.touchscreen.touchEnd()
  await frames(3)
  const swipe = await state()
  ok(swipe.yaw > mobile.yaw + .2 && !swipe.path, 'touch drag looks around')
  const stick = await (await p.$('#stick')).boundingBox()
  await p.touchscreen.touchStart(stick.x + 58, stick.y + 15)
  await wait(() => __gs.vel.f > 1)
  await p.touchscreen.touchEnd()
  await still()
  ok(distance(swipe, await state()) > .08, 'touch pad walks and stops')
  assert.deepEqual([...new Set(errors)], [])
  console.log('ALL OK')
} finally {
  await p.goto('about:blank', { timeout: 5000 }).catch(() => {})
  await browser.close()
}
