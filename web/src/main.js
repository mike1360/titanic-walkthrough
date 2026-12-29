import {landingView,passageView} from './plan-review.js'
import {destination} from './visits.js'
import {findRoom} from './wayfinding.js'
import { installHallControls } from './hall.js'
import { shots } from './photos.js'
import * as THREE from 'three'
import '@fontsource/goudy-bookletter-1911'; import '@fontsource-variable/libre-franklin'; import './style.css'
import { bindHands, controlPanel } from './controls.js'; import './controls.css'; import './voyage.css'
import { graphics, resolution, fieldAngle, orbitDistance } from './optics.js'
import { lens, photoControls } from './lens.js'
import { load, FT, B, R, S, cam, v3, time, touch, touring, show, space, spaces, use, moveParts } from './world.js'; import * as join from './join.js'; import { pump, rush } from './kit.js'; import { GRADE } from './things.js'; import { SPACES, HOME } from './spaces.js'; import { picture, quality, U, eye } from './look.js'; import { openPlan } from './plan.js'; import { me as hull, T, sail, outside, steer } from './helm.js'; import { panel, readout, press, engine, isLocked, chartIce } from './wheel.js'; import { step as sailOn } from './ship.js'; import { watch, choose, finish as daylight, tend, running, on as iceOn, state as iceState, begin as meetIce, nightUp, shut as shutNight } from './watch.js'; import { CLIMBS, BOUNDS } from './climbs.js'; import { feel } from './nav.js'; import * as lifts from './lifts.js'
import { EYE, STAND, LO, SWIM, WADE, FLOAT, SW, setBody, water, inPool, floor, head, fits, walk, swim, deep, ledge } from './body.js'
const $ = s => document.querySelector(s), calm = matchMedia('(prefers-reduced-motion:reduce)').matches
let dpr = 0, stepDown = 0, slow = 0, sampleFrames = 0
const hall = installHallControls(document)
const selector = $('#quality')
try { selector.value = localStorage.getItem('gs-quality') || 'auto' } catch { }
if (!selector.value) selector.value = 'auto'
function selectGraphics() {
  Object.assign(quality, graphics(selector.value, touch, stepDown))
  $('#quality-note').textContent = {
    auto: 'Adjusts detail and resolution as you explore.',
    ultra: 'Keeps fine carvings and upholstery in view from farther away. Best on a fast graphics card.',
    smooth: 'Lowers resolution and turns off contact shading for smoother walking.'
  }[selector.value]
  slow = sampleFrames = 0
}
selectGraphics()
selector.onchange = () => {
  try { localStorage.setItem('gs-quality', selector.value) } catch { }
  stepDown = 0
  selectGraphics()
  resize()
}
function fine() {
  const ratio = resolution(quality, innerWidth, innerHeight, devicePixelRatio)
  if (ratio !== dpr) R.setPixelRatio(dpr = ratio)
}
function adapt(dt) {
  if (selector.value !== 'auto' || stepDown >= 2 || touring() || photography.open || mode !== 'walk') return
  // Ignore the first two seconds of shader warm-up. Don't penalize a
  // single stalled frame (opening a door, waking from a background tab).
  if (++sampleFrames < 90) return
  slow = slow * .964 + (dt > .034 ? .036 : 0)
  if (slow > .75) {
    stepDown += touch ? 2 : 1
    selectGraphics()
    resize()
  }
}
let sp, def, things = [], ready = false
const me = { x: 0, y: 0, z: 0, yaw: 0, pitch: 0, eye: 5.35, vz: 0, air: false, swim: false }, vel = { f: 0, s: 0 }, keys = {}, joy = { x: 0, y: 0 }
let path = null, mode = 'intro', eyeZ = 0
// ---- moving about: on foot, up ladders, over things, in the water
let nav = null, lads = [], act = null, safe = null, airT = 0, stuckT = 0, landed = 0
const ground = (x, y, z) => floor(x, y, z)
const tall = () => Math.max(1.7, Math.min(EYE, head(me.x, me.y, me.z) - .45))   // how high the eyes are where one stands
const setFeet = z => { const e = eyeZ + me.eye; me.z = eyeZ = z; me.eye = e - z }
const route = (x, y, z) => lifts.way(sp, me, [x, y, z], (a, ...q) => nav ? nav.route(a, ...q) : feel(a, ...q))
function settle() { const wet = deep(me.x, me.y) > SWIM - .05 && me.z < water().z - 1; if (wet) { if (!me.swim) { const e = Math.min(water().z + FLOAT, me.z + (me.swim ? SW : EYE)); setFeet(e - SW) } me.swim = true; me.air = false } else { me.swim = false; const g = floor(me.x, me.y, me.z); me.air = g === null; if (g !== null) me.z = g } }
const along = A => { let s = A.s; for (let i = 1; i < A.p.length; i++) { const l = A.l[i - 1]; if (s <= l || i === A.p.length - 1) { const t = Math.min(1, s / l), a = A.p[i - 1], b = A.p[i]; return [0, 1, 2].map(k => a[k] + (b[k] - a[k]) * t) } s -= l } }
function begin(p, o) { p = p.filter((q, i) => !i || Math.hypot(q[0] - p[i - 1][0], q[1] - p[i - 1][1], q[2] - p[i - 1][2]) > .01); const l = p.slice(1).map((q, i) => Math.hypot(q[0] - p[i][0], q[1] - p[i][1], q[2] - p[i][2])); act = { p, l, len: l.reduce((a, b) => a + b, 0), s: 0, v: 7, auto: 1, ...o }; const e = p.at(-1), b = p[0]; act.e1 = act.wet ? SW : Math.min(EYE, head(...e) - .45); act.e0 = Math.min(EYE, head(...b) - .45); if (o?.end) act.s = act.len; vel.f = vel.s = 0; me.air = false }
const hopTo = q => { const t = Math.max(me.z, q.z) + (Math.abs(q.z - me.z) < LO && !q.wet && !me.swim ? 1.9 : .35), X = k => me.x + (q.x - me.x) * k, Y = k => me.y + (q.y - me.y) * k; begin([[me.x, me.y, me.z], [X(.2), Y(.2), t], [X(.8), Y(.8), t], [q.x, q.y, q.z]], { wet: q.wet, v: 8 }) }
const takeLadder = (L, top, auto) => { const p = L.p.slice(); begin([[me.x, me.y, me.z], ...(top ? p.reverse().slice(1) : p.slice(1))], { L, top, auto, held: true, v: 6 + act_len(L) * .06 }); if (!auto) hint(touch ? 'Push the pad forward to climb, pull back to go down.' : 'Forward climbs, back goes down.') }
const act_len = L => Math.abs(L.p.at(-1)[2] - L.p[0][2])
function doAct(dt, f) {
  const A = act; if (A.ride) { const z = A.ride(dt, sp, me); me.z += z; eyeZ = me.z; act && (act.eye = EYE); return } let v = A.v * A.auto; if (A.L && !A.auto) { const a = A.L.p[0], b = A.L.p[1], h = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, face = (-Math.sin(me.yaw) * (b[0] - a[0]) + Math.cos(me.yaw) * (b[1] - a[1])) / h, up = (face < -.35 || (me.pitch < -.75) ? -1 : 1) * (A.top ? -1 : 1); if (f <= 0) A.held = false; v = f * (A.held ? 1 : up) * (keys.run ? 7 : 4) }
  A.s += v * dt; bob += Math.abs(v) * dt * .9; const e = A.s >= A.len ? 1 : A.s <= 0 ? -1 : 0; A.s = Math.max(0, Math.min(A.len, A.s)); [me.x, me.y, me.z] = along(A); const t = A.s / A.len; act.eye = t > .75 ? THREE.MathUtils.lerp(EYE, A.e1, (t - .75) * 4) : t < .25 ? THREE.MathUtils.lerp(A.e0, EYE, t * 4) : EYE
  if (e) { act = null; me.swim = !!A.wet && e > 0; if (A.L?.to && (e > 0) !== !!A.top) { path = null; enter(A.L.to, A.L.arrive); return } if (!me.swim) settle(); landed = .35 }
}
function jump() {
  if (mode !== 'walk' || act || busy) return; const x = vel.f || vel.s ? Math.atan2(vel.s, vel.f) : 0, u = [-Math.sin(me.yaw - x), Math.cos(me.yaw - x)]; path = null
  const l = ledge(me.x, me.y, me.z, ...u, me.swim); if (me.swim) { if (l) hopTo(l); else me.vz = 3; return } if (me.air) return
  if (l) { const c = { ...me }; const free = walk(c, u[0] * 1.6, u[1] * 1.6) > 1.3 && !c.air; if (l.z - me.z > LO * .85 || !free) { hopTo(l); return } } me.air = true; me.vz = 12
}
function onFoot(dt, wx, wy, moving) {
  if (moving && !me.air && landed <= 0) { let take = null; for (const L of lads) for (const top of L.ends || (L.to ? [0] : [0, 1])) { const p = top ? L.p.at(-1) : L.p[0], q = top ? L.p.at(-2) : L.p[1], h = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, near = Math.min(Math.hypot(me.x - p[0], me.y - p[1]), Math.hypot(me.x - q[0], me.y - q[1])); if (near < 1.15 && Math.abs(me.z - p[2]) < 1.3 && (wx * (q[0] - p[0]) + wy * (q[1] - p[1])) / h / Math.hypot(wx, wy) > .6) if (!take || (me.pitch < -.3) === !!top) take = { L, top } }
    if (take) { takeLadder(take.L, take.top, 0); return } }
  if (moving) bob += walk(me, wx * dt, wy * dt, me.air) * 1.3
  if (me.air) { airT += dt; me.vz = Math.max(-45, me.vz - 30 * dt); const z = me.z + me.vz * dt, g = me.vz <= 0 ? floor(me.x, me.y, z, .02, me.z - z + .6) : null; if (me.vz > 0 && head(me.x, me.y, me.z) < STAND + .1) me.vz = 0; me.z = z; if (g !== null) { me.z = g; me.air = false; me.vz = 0 } if (airT > 2.6 && safe) { [me.x, me.y, me.z] = safe; me.air = false; me.vz = 0; hint('That was a long drop. Back to where you were.') } } else { airT = 0; if (!inPool(me.x, me.y)) safe = [me.x, me.y, me.z] }
  if (inPool(me.x, me.y) && deep(me.x, me.y) > SWIM && me.z < water().z - 3.2) { const v = me.air ? me.vz * .3 : 0; setFeet(eyeZ + me.eye - SW); me.swim = true; me.air = false; me.vz = Math.max(-7, v); hint(touch ? 'Look down and push forward to dive.' : 'Look down and swim forward to dive. Swim to the edge or the steps to get out.') }
}
function inWater(dt, f, wx, wy, moving) {
  const W = water(), eye = me.z + SW, k = .55, cp = Math.max(.35, Math.cos(me.pitch)), under = eye < W.z - .1; let want = f && (me.pitch < -.3 || under) ? vel.f * Math.sin(me.pitch) * k * 1.2 : THREE.MathUtils.clamp((W.z + FLOAT + Math.sin(t0 * 1.6) * .06 - eye) * 1.6, -1, 1.5); me.vz += (want - me.vz) * (1 - Math.exp(-dt * 3.2)); const lo = W.z - deep(me.x, me.y) + 1.35, e2 = THREE.MathUtils.clamp(eye + me.vz * dt, Math.min(lo, W.z + FLOAT), W.z + FLOAT + .1); me.z = e2 - SW; if (!moving) { stuckT = 0; return }
  const m = Math.hypot(wx, wy), d = swim(me, wx * dt * k * cp, wy * dt * k * cp, e2), u = [wx / m, wy / m]; if (e2 < W.z - 1.3) return
  for (const l of [0, .5, 1]) { const X = me.x + u[0] * l, Y = me.y + u[1] * l, q = deep(X, Y); if (q > 0 && q < WADE) { const g = floor(X, Y, W.z - q, .3, .75); if (g !== null && fits(X, Y, g)) { begin([[me.x, me.y, me.z], [X, Y, g]], { v: 5 }); act.e0 = SW; act.eye = SW; act.e1 = EYE; return } } }
  stuckT = d < m * dt * k * cp * .4 ? stuckT + dt : 0; if (stuckT > .3 && f > 0) { stuckT = 0; const l = ledge(me.x, me.y, me.z, ...u, true); if (l) hopTo(l) }
}
const aim = p => { const d = [p[0] - me.x, p[1] - me.y, p[2] - me.z - me.eye]; const wide = innerWidth > 640, open = !$('#card').hidden, half = Math.tan(cam.fov * Math.PI / 360); return { yaw: Math.atan2(-d[0], d[1]) - (open && wide ? Math.atan(half * cam.aspect * Math.min(.45, 212 / innerWidth)) : 0), pitch: Math.atan2(d[2], Math.hypot(d[0], d[1])) - (open && !wide ? Math.atan(half * .5) : 0) } }
const turn = (a, b) => { let d = (b - a) % (2 * Math.PI); if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI; return d }
function go(t, done) { if (act) return; let p = route(...t.from); const look = t.look === null ? null : t.look || t.at; if (p && sp.rooms) { const e = p.at(-1) || me; if (Math.hypot(e.x - t.from[0], e.y - t.from[1]) > 3) p = null }   // no way on foot, or too far to find one at once
  if (!p || calm) { me.x = t.from[0]; me.y = t.from[1]; me.z = ground(me.x, me.y, t.from[2]) ?? t.from[2]; settle(); me.eye = tall(); if (look) { const a = aim(look); me.yaw = a.yaw; me.pitch = a.pitch } path = null; done?.(); return } path = { p, i: 0, look, then: done } }
// ---- moving between rooms
let busy = false
// the visitor's surroundings: what to walk on, the ladders, the ways about, and the things to find
const bodily = s => setBody(s, join.limits(s, BOUNDS[s.id] || s.nav?.within()), join.sill(s))
lifts.hooks({ hint: t => hint(t), body: () => sp && bodily(sp), ride: f => { path = null; vel.f = vel.s = 0; act = { ride: f, p: [], l: [], len: 0, s: 0, eye: EYE } }, pass: (id, dz) => pass(id, { turn: 0, c: 1, s: 0, at: p => [p[0], p[1], p[2] + dz] }),
  done: () => { act = null }, out: g => { if (!act && !path && mode === 'walk' && !vel.f && !vel.s) path = { p: [{ x: g.x, y: g.y + 2.5, z: g.z }], i: 0, look: null } } }, [['A', 0], ['B', -9], ['C', -18], ['D', -28.5], ['E', -37.5]])
function aboard(s, d) { sp = s; def = d; hall.setRoom(d.id); safe = null; lads = join.climbs(s); bodily(s); nav = s.nav; nav?.join(CLIMBS[s.id] || []); build() }
// a place to stand as near as can be to where the deck plan sends her, in the same room. Where there is no floor near by, the place where one enters
function landing(a, s, d) {
  if (a.room !== undefined) {
    const v=findRoom(s,a.room,floor,fits)
    if(v)return v
    a=d.spawn || join.foyer(s)
  }
  const R = s.rooms, r = R?.at(a[0], a[1], a[2]), good = (x, y) => { const g = floor(x, y, a[2]); return g !== null && Math.abs(g - a[2]) < 1.3 && fits(x, y, g) && (!R || R.at(x, y, g) === r) }
  if (good(a[0], a[1])) return a
  for (let q = .5; q <= 16; q += .5) for (let i = 0, n = Math.ceil(q * 5); i < n; i++) { const t = i / n * Math.PI * 2, x = a[0] + Math.cos(t) * q, y = a[1] + Math.sin(t) * q; if (good(x, y)) return [x, y, a[2], a[3], a[4]] }
  return d.spawn || join.foyer(s)
}
async function enter(id, arrive, first) {
  const d = join.entry(id); if (busy || !d) return; busy = true; const veil = $('#veil'); path = null; releaseInputs(); closeCard(); toggle('#list', false); toggle('#ship', false); if (iceOn() && id !== 'boatdeck') daylight(); shutNight(); if (atWheel) leave(); hint(null)
  if (!first) { $('#veil b').textContent = d.name; $('#veil i').textContent = d.where; $('#veil em').textContent = ''; veil.classList.add('on'); await new Promise(r => setTimeout(r, calm ? 0 : 420)) }
  try {
    ready = false; if (!space(id)) join.tidy(true); const s = await show(id, p => { const q = Math.round(p * 100); if (first) $('#pct').textContent = q < 100 ? `Lighting the lamps… ${q}%` : 'Opening the doors…'; else $('#veil em').textContent = q < 100 ? `${q}%`  : '' }); join.tidy()
    join.alive(id); act = null; aboard(s, d); const L = arrive?.lad && lads.find(l => l.id === arrive.lad), a = L ? [...L.p.at(-1), Math.atan2(-(L.p[1][0] - L.p[0][0]), L.p[1][1] - L.p[0][1]) , -.2] : landing(arrive || d.spawn || join.foyer(s), s, d); me.x = a[0]; me.y = a[1]; me.z = L ? a[2] : ground(a[0], a[1], a[2]) ?? a[2]; me.yaw = a[3]; me.pitch = a[4] || 0; me.eye = EYE; me.swim = me.air = false; me.vz = 0; eyeZ = me.z; vel.f = vel.s = 0; if (L) begin(L.p.slice().reverse(), { L, top: 1, auto: 1, v: 7 }); join.landed(s, me)
    const room = s.rooms?.at(me.x,me.y,me.z)
    const adjacent = room?.k==='STAIRWELL' && me.pitch<0
      ? landingView(room.r,join.ways(s))
      : /^(SCOTLANDROAD|[FST]-CORR)$/.test(room?.k)
        ? passageView(room.r,join.ways(s),a) : undefined
    if(adjacent && !space(adjacent)){
      // No frame pump runs behind the loading screen.
      rush(1)
      try { await load(adjacent) }
      catch { hint('The next section could not load. Check the connection.') }
      finally { rush(-1) }
    }
    jumped = !first; sees(0); ready = true; if (mode === 'walk') address()
    if (!first) hint([d.name, d.where].filter(Boolean).join('. ') + '.')
  } catch (e) { console.error(e); if (first) { busy = false; throw e } ready = !!sp; hint('That room could not load. Check the connection and try again.') }
  veil.classList.remove('on'); busy = false
}
let at; const address = () => { clearTimeout(at); at = setTimeout(() => history.replaceState(null, '', '#' + def.id), 400) }
// ---- input
const controls = controlPanel({ touch, stop() {
  releaseInputs()
  vel.f = vel.s = 0
  path = null
  hint(null)
} })
$('#intro-controls').onclick = controls.show
const photography = photoControls({
  available: () => ready && !busy && mode === 'walk' && !controls.open && !iceOn() && !nightUp() && $('#ship').hidden,
  reset() {
    releaseInputs()
    path = null
    vel.f = vel.s = 0
    closeCard()
    toggle('#list', false)
    hint(null)
  },
  change() {
    quality.near = photography.open ? Math.max(quality.near, touch ? 1.5 : 3) : graphics(selector.value, touch, stepDown).near
    project()
  },
  room: () => sp.id
})
const hands = bindHands($('#c'), $('#dots'), {
  prefs: controls.prefs,
  active: () => ready && !busy && mode === 'walk' && !controls.open && !nightUp() && $('#ship').hidden && $('#result').hidden,
  helm: () => !!atWheel,
  manual() { path = null; hint(null) },
  look(yaw, pitch) {
    me.yaw += yaw
    me.pitch = THREE.MathUtils.clamp(me.pitch + pitch, -1.25, 1.35)
    if (path) path.look = null
  },
  pick: e => photography.open ? photography.focus(e) : click(e)
})
const ray = new THREE.Raycaster(); ray.firstHitOnly = true
const ORDERS = [[154, 'Full ahead'], [126, 'Half ahead'], [98, 'Slow ahead'], [68, 'Dead slow ahead'], [36, 'Stand by'], [0, 'Stop'], [-68, 'Dead slow astern'], [-98, 'Slow astern'], [-126, 'Half astern'], [-154, 'Full astern']], DOCK = [[24, 'Slack away, starboard'], [68, 'Let go tug, starboard'], [112, 'All clear, starboard'], [156, 'Not clear, starboard'], [-24, 'Slack away, port'], [-68, 'Let go tug, port'], [-112, 'All clear, port'], [-156, 'Not clear, port']].sort((a, b) => a[0] - b[0])
// put a hand on the wheel or on a telegraph lever
function handle(q, p) {
  if (isLocked()) { hint('Not yet. She is holding her course.'); return } T.held = false; if (q.id[0] === 'w') { if (atWheel !== q.id) take(q.id); steer(hull.helm + (p.x < 0 ? -10 : 10)); return }
  const main = ['th0', 'th4'].includes(q.id), list = q.id === 'th1' ? DOCK : ORDERS
  let i = list.reduce((b, o, n) => Math.abs(o[0] * Math.PI / 180 - q.to) < Math.abs(list[b][0] * Math.PI / 180 - q.to) ? n : b, 0); q.dir ??= 1; if (!list[i + q.dir]) q.dir *= -1; i += q.dir
  for (const k of main ? ['th0', 'th4'] : [q.id]) { const m = sp.moves[k]; m.to = list[i][0] * Math.PI / 180; m.dir = q.dir } if (main || q.id === 'th2') { hull.standby = list[i][1] === 'Stand by'; if (!hull.standby) hull.order = list[i][1] } hint(list[i][1])
}
// ---- at the wheel: a hand on it, eyes ahead, until you step away
let atWheel = null, above = false; const STANDS = { w1: [0, 101.2], w2: [0, 117.4] }
function take(id) { releaseInputs(); const [x, y] = STANDS[id]; path = null; act = null; Object.assign(me, { x, y, z: 0, yaw: 0, pitch: id === 'w1' ? -.02 : -.07, air: false, swim: false, vz: 0 }); vel.f = vel.s = 0; closeCard(); toggle('#list', false); toggle('#ship', false); atWheel = id; T.held = false; $('#helm').hidden = false; $('#steer').hidden = true; $('#stick').hidden = $('#hop').hidden = true; document.body.classList.add('steering'); hint(touch ? 'Hold Port or Starboard to turn the wheel. She takes a while to answer.' : 'Left and right arrows turn the wheel, up and down set the engines. She takes a while to answer.') }
function leave() { if (!atWheel) return; hands.reset(); atWheel = null; above = false; press.d = 0; $('#above').setAttribute('aria-pressed', false); $('#dots').hidden = false; $('#helm').hidden = true; $('#steer').hidden = false; $('#stick').hidden = $('#hop').hidden = !touch; document.body.classList.remove('steering'); if (!running()) hint('She holds this rudder and speed until you change them.') }
panel({ leave, nudge: d => { if (isLocked()) return; T.held = false; steer(d ? hull.helm + d : 0) }, above: () => { above = !above; $('#dots').hidden = above; hint(null); return above } })
$('#steer').onclick = async () => { $('#steer').blur(); if (sp?.id !== 'boatdeck') await enter('boatdeck', [0, 117.4, 0, 0, .02]); if (sp?.id === 'boatdeck') take('w2') }
watch({ step: sailOn, hint: (t, s) => hint(t, s), clear: () => { closeCard(); toggle('#list', false); toggle('#ship', false) }, room: () => sp, bridge: async () => { if (sp?.id !== 'boatdeck') await enter('boatdeck', [0, 117.4, 0, 0, .02]); if (sp?.id !== 'boatdeck') return false; above = false; $('#above').setAttribute('aria-pressed', false); take('w2'); return true } })
$('#iceb').onclick = () => { $('#iceb').blur(); if (iceOn()) { daylight(); hint('Daylight again.') } else if (nightUp()) shutNight(); else choose() }
const sees = dt => { let k = 1; const z = sp.J?.eye; if (z && !above && !iceOn()) for (const e of z) if (me.x > e[0] && me.x < e[1] && me.y > e[2] && me.y < e[3] && me.z > e[4] - 1 && me.z < e[5] - 2) k = e[6]; eye.k += (k - eye.k) * (dt ? 1 - Math.exp(-dt * 2.2) : 1) }
// stairs and doorways that carry on into the next space: same step, same view, new room
function cross() {
  if (!ready || busy || mode !== 'walk' || atWheel) return; const now = join.climbs(sp); if (now !== lads) { lads = now; build() }
  if (act) { const w = act.L?.fl && join.through(sp, me, act.L.fl); if (w?.id && space(w.id)) pass(w.id, join.between(sp.id, w.id), w); return }
  const t = def.through?.find(({ box: b }) => me.x > b[0] && me.x < b[1] && me.y > b[2] && me.y < b[3] && me.z > b[4] && me.z < b[5]); if (t) { const k = t.shift; pass(t.to, { turn: 0, c: 1, s: 0, at: p => [p[0] + k[0], p[1] + k[1], p[2] + k[2]] }); return }
  const w = join.through(sp, me); if (w?.id) pass(w.id, join.between(sp.id, w.id), w)
}
// T: from this space's frame to the next one's. Everything about the visitor goes along, so the picture does not change
function pass(id, T, w) {
  const s = space(id), at = q => T.at([q.x, q.y, q.z]); if (!s || iceOn()) { const p = w && !w.n[2] ? T.at([me.x - w.n[0], me.y - w.n[1], w.c[2]]) : at(me); enter(id, [...p, me.yaw + T.turn, me.pitch]); return }
  const z = me.z; [me.x, me.y, me.z] = at(me); eyeZ += me.z - z; me.yaw += T.turn; if (path) { path.p = path.p.map(q => { const [x, y, z] = at(q); return { ...q, x, y, z } }); if (path.look) path.look = T.at(path.look) }
  if (act) { act.p = act.p.map(q => T.at(q)); if (act.L) act.L = { ...act.L, p: act.L.p.map(q => T.at(q)) } }
  const keep = safe && T.at(safe); use(s); if (!$('#card').hidden) closeCard(); toggle('#list', false); aboard(s, join.entry(id)); safe = keep; join.landed(s, me); address()
}
function click(e) {
  if (!ready || above) return; const hit = join.pick(ray, e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2); if (!hit) return; if (hit.door) { const { c, n } = hit.door, q = dots.find(d => d.t.way?.c === c), t = q?.t, old = !q && dots.find(d => d.door && d.t.to && Math.hypot(d.t.at[0] - c[0], d.t.at[1] - c[1]) < 2); if (atWheel) leave(); const by = !act && !t && !old && join.beyond(hit.door, me); if (by?.length) { path = { p: by, i: 0, look: null }; hint(null) } else if (!act) t ? knock(t) : old ? old.b.click() : go({ from: [c[0] + n[0] * 2, c[1] + n[1] * 2, c[2]], look: null }); return } if (hit.v !== join.seen[0]) { if (act) return; if (atWheel) leave(); const p = join.trek(hit, me); if (p?.length) { path = { p, i: 0, look: null }; hint(null) } else hint('There is no way to walk there from here.'); return }
  const h = hit.h, grip = h.distance < 3.4 && (h.object.userData.move || Object.values(sp.moves || {}).find(q => q.hub.distanceTo(h.point) < (q.id[0] === 'w' ? .2 : .42))); if (grip) { handle(grip, h.point); return } const p = h.point, r = act ? null : (atWheel && leave(), route)(p.x / FT, -p.z / FT, p.y / FT); if (r && r.length) { path = { p: r, i: 0, look: null }; hint(null) } else if (!act && !r) hint('There is no way to walk there from here.')
}
const K = { KeyW: 'f', ArrowUp: 'f', KeyS: 'b', ArrowDown: 'b', KeyA: 'l', KeyD: 'r', ArrowLeft: 'tl', ArrowRight: 'tr', KeyQ: 'tl', KeyE: 'tr', ShiftLeft: 'run', ShiftRight: 'run' }
addEventListener('keydown', e => {
  if (controls.open) return
  if (mode === 'walk' && !busy && !nightUp() && hall.key(e)) return
  if (!e.ctrlKey && !e.metaKey && !e.altKey && (e.code === 'KeyP' || (photography.open && e.code === 'Escape')) && !e.target.matches?.('input[type=text],input[type=search],textarea')) {
    if (!e.repeat) photography.toggle()
    return
  }
  if (photography.open && (e.target.closest?.('#viewfinder') || e.key === '?')) return
  if (e.key === '?' && mode === 'walk' && !busy && !nightUp() && !e.target.matches?.('input')) {
    e.preventDefault()
    controls.show()
    return
  }
  if (e.code === 'Escape') { hands.reset(); if (nightUp()) { shutNight(); return } if (atWheel && $('#card').hidden && $('#list').hidden && $('#ship').hidden) leave(); closeCard(); toggle('#list', false); toggle('#ship', false); if (mode === 'compare') compare(null) } if (mode !== 'walk' || e.metaKey || e.ctrlKey || e.altKey || e.target.matches?.('input')) return; if (atWheel) { const k = e.code; if (/^(KeyA|ArrowLeft|KeyD|ArrowRight)$/.test(k)) { press.d = /A$|Left/.test(k) ? -1 : 1; e.preventDefault() } else if (/^(KeyW|ArrowUp|KeyS|ArrowDown)$/.test(k)) { if (!e.repeat) engine(/W$|Up/.test(k) ? 1 : -1); e.preventDefault() } else if ((k === 'KeyX' || k === 'KeyM') && !isLocked()) steer(0); return } if (e.code === 'Space') { if (e.target.closest?.('#card,#list,#ship,#bar')) return; e.preventDefault(); if (!e.repeat) jump(); return } const k = K[e.code]; if (k) { keys[k] = 1; if (k !== 'run') { path = null; hint(null) } if (e.code.startsWith('Arrow')) e.preventDefault() } }); addEventListener('keyup', e => { if (/^(KeyA|ArrowLeft|KeyD|ArrowRight)$/.test(e.code)) press.d = 0; const k = K[e.code]; if (k) keys[k] = 0 }); addEventListener('blur', releaseInputs)
function releaseInputs() {
  hands.reset()
  press.d = 0
  for (const k in keys) keys[k] = 0
  sid = null
  joy.x = joy.y = 0
  st.firstChild.style.transform = ''
}
const st = $('#stick'); let sid = null; const sm = e => { const b = st.getBoundingClientRect(); let x = (e.clientX - b.left - 58) / 46, y = (e.clientY - b.top - 58) / 46; const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l } joy.x = x; joy.y = y; st.firstChild.style.transform = `translate(${x * 34}px,${y * 34}px)`; path = null; hint(null) }
st.addEventListener('pointerdown', e => { sid = e.pointerId; st.setPointerCapture(sid); sm(e) }); st.addEventListener('pointermove', e => e.pointerId === sid && sm(e)); for (const n of ['pointerup', 'pointercancel']) st.addEventListener(n, () => { sid = null; joy.x = joy.y = 0; st.firstChild.style.transform = '' })
let ht; function hint(t, s = 12) { const h = $('#hint'); clearTimeout(ht); if (!t) { h.hidden = true; return } h.textContent = t; h.hidden = false; ht = setTimeout(() => h.hidden = true, s * 1000) }
// ---- markers, doors and cards
let seen = new Set(); try { seen = new Set(JSON.parse(localStorage.getItem('gs-seen') || '[]')) } catch { }
let cur = null, dots = [], li = []
function dot(t, door) { const b = document.createElement('button'); b.className = 'dot' + (door ? ' door' : ''); b.innerHTML = '<span></span>'; b.firstChild.textContent = t.name; b.setAttribute('aria-label', t.name); b.onclick = () => { b.blur(); if (t.L) climb(t); else if (t.way) knock(t); else if (door) go(t, () => t.lad ? takeLadder(lads.find(l => l.id === t.lad), 0, 1) : enter(t.to, t.arrive)); else open(t, false) }; $('#dots').append(b); return { t, b, door, p: v3(...t.at), vis: false } }
// a door that leads nowhere yet says what is behind it
const soon = t => `${t.way?.n[2] ? (t.way.n[2] > 0 ? 'Down here' : 'Up here') : 'Behind this door'}: ${t.name.replace(/^The /, 'the ')}. ${['Not built yet.', 'There is no way through here yet, but the ship map takes you there.', 'There is no way through here.'][t.way?.lost || 0]}`, knock = t => go(t, () => hint(soon(t), 7))
let posted = 0, told = null
function posts() { posted = sp.tide; for (const d of dots) if (d.t.way) d.b.remove(); dots = [...dots.filter(d => !d.t.way), ...join.signs(sp).map(t => dot({ ...t, name: t.name }, true))] }
function near() { let k = null; for (const { t } of dots) if (t.way) { const d = Math.hypot(me.x - t.way.c[0], me.y - t.way.c[1]); if (Math.abs(me.z - t.way.c[2]) < 4 && (d < 3.3 || (t.way.c === told && d < 8))) k = t } if (k && k.way.c !== told && !path) hint(soon(k), 7); if (!k || !path) told = k?.way.c }
const climb = t => { if (act) return; if (t.L.fl) { go({ from: t.L.p.at(t.top ? -1 : 0), look: null }, () => takeLadder(t.L, t.top, 1)); return } go({ from: t.top ? t.L.p[0] : t.L.p.at(-1), look: null }) }
// the cards of the ordinary decks (deckcards.json, written by blender/cards.py). Each belongs to a room, and its marker shows only while that room is in view
const deckCards = new Map(), esc = t => t.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]); import('./deckcards.json').then(m => {
  for (const c of m.default) { const l = deckCards.get(c.section) || []; deckCards.set(c.section, l); l.push({ id: [c.section, c.room, c.name].join('-').toLowerCase().replace(/[^a-z0-9]+/g, '-'), name: c.name, at: c.at, look: c.at, room: c.room, grade: c.grade || 'G', why: c.why, src: c.source, link: c.link, pic: c.pic && [].concat(c.pic).length < 2 ? [String(c.pic), c.name] : c.pic, text: /<p/.test(c.text) ? c.text : c.text.split(/\n\s*\n/).map(p => `<p>${esc(p)}</p>`).join(''), get from() { return this.spot ??= stand(this.at) } }) } if (sp && deckCards.has(sp.id)) build() }).catch(e => console.warn('no cards for the decks', e.message))
// a place to read a card from: clear floor near it, in the same room, where one can stand upright (not under an upper berth) and nothing hides it. Failing that, any clear floor
function stand(at) {
  const R = sp.rooms, r = R?.at(...at.slice(0, 2), at[2] - 3.4), z = r?.z ?? at[2] - 4.4, sees = (x, y, g) => { const o = v3(x, y, g + EYE), l = v3(...at).sub(o), n = l.length(); ray.set(o, l.normalize()); ray.far = n - .16; return clear(n) }; let next = null
  for (const d of [2.6, 3.4, 2, 4.4, 1.2, 5.6, 7]) for (let i = 0; i < 16; i++) { const a = i * 2.4, x = at[0] + Math.cos(a) * d, y = at[1] + Math.sin(a) * d, g = floor(x, y, z); if (g === null || Math.abs(g - z) > 1.2 || !fits(x, y, g) || (R && R.at(x, y, g) !== r)) continue; if (head(x, y, g) > EYE + .45 && sees(x, y, g)) return [x, y, g]; next ??= [x, y, g] } return next || [at[0], at[1], z]
}
const mine = d => [...d.things, ...(deckCards.get(d.id) || [])]
function build() { join.faces(sp, def.doors); for (const c of sp.rooms ? deckCards.get(sp.id) || [] : []) { const r = sp.rooms.by.get(c.room); if (r) c.at = c.look = sp.rooms.into(r, c.at) } $('#dots').replaceChildren(); $('#list ol').replaceChildren(); things = mine(def); dots = [...things.map(t => dot(t)), ...def.doors.filter(t => join.built(t.to) && !join.leads(sp, t)).map(t => dot(t, true)), ...lads.filter(L => !L.to).flatMap(L => (L.ends || [0, 1]).map(top => { const p = top ? L.p.at(-2) : L.p[1]; const d = dot({ name: L.name[top], L, top, at: [p[0], p[1], p[2] + (top ? 2.6 : 4.4)], r: 20 }, true); d.b.classList.add('climb'); return d }))]; li = things.map(t => { const l = document.createElement('li'), b = document.createElement('button'), n = document.createElement('span'); n.textContent = t.name; if (t.room !== undefined) { const s = document.createElement('small'); s.textContent = sp.rooms?.label(sp.rooms.by.get(t.room)) || ''; n.append(s) } b.append(n); b.onclick = () => { toggle('#list', false); open(t, true) }; l.append(b); $('#list ol').append(l); return l }); $('#list .place').textContent = def.name; views = shots(sp.id); $('#cmp').hidden = !views.length; $('#cmp').textContent = views.length > 1 ? 'Old photographs' : 'Old photograph'; $('#find').hidden = !things.length; mark() }
// on an ordinary deck, the nearest first
function nearest() { const d = new Map(things.map((t, i) => [li[i], Math.hypot(t.at[0] - me.x, t.at[1] - me.y)])); $('#list ol').append(...li.slice().sort((a, b) => d.get(a) - d.get(b))) }
const count = d => mine(d).filter(t => seen.has(t.id)).length
function mark() { things.forEach((t, i) => { li[i].classList.toggle('seen', seen.has(t.id)); dots[i].b.classList.toggle('seen', seen.has(t.id)); dots[i].b.classList.toggle('cur', cur === t) }); $('#count').textContent = `${count(def)} of ${things.length}` }
const cardPhotos = new Set(["boats.jpg", "chairs.jpg", "deck.jpg", "dining.jpg", "gym.jpg", "recep.jpg", "third.jpg"])
function open(t, walk) { if (t.pic && !cardPhotos.has(t.pic[0])) t = { ...t, pic: null }; cur = t; seen.add(t.id); try { localStorage.setItem('gs-seen', JSON.stringify([...seen])) } catch { } const c = $('#card'), g = c.querySelector('.grade'), f = c.querySelector('figure'); g.textContent = GRADE[t.grade]; g.className = 'grade g-' + t.grade; c.querySelector('h2').textContent = t.name; c.querySelector('.body').innerHTML = t.text + (t.why ? `<p class="why"><strong>How sure are we?</strong> ${t.why}</p>` : ''); f.hidden = !t.pic; if (t.pic) { f.querySelector('img').src = B + 'pics/' + t.pic[0]; f.querySelector('img').alt = t.pic[1]; f.querySelector('figcaption').textContent = t.pic[1] } $('#there').hidden = !t.pic || !views.some(v => v.pic === t.pic[0]); { const s = c.querySelector('.src'); s.textContent = t.src ? 'Source: ' + t.src : ''; if (/^https?:/.test(t.link)) { const a = document.createElement('a'); a.href = t.link; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'See the source'; s.append(t.src ? ' ' : '', a) } } c.hidden = false; c.scrollTop = 0; toggle('#list', false); toggle('#ship', false); hint(null); if (walk) go(t); mark() }
function closeCard() { $('#card').hidden = true; cur = null; if (def) mark() }
function toggle(s, v) { $(s).hidden = !v; $(s === '#list' ? '#find' : '#map').setAttribute('aria-expanded', v); if (v) { closeCard(); toggle(s === '#list' ? '#ship' : '#list', false) } if (v && s === '#list' && sp?.rooms) nearest(); if (v && s === '#ship') chartRoom() }
// where to go: the deck plans, with a search for rooms, cabin numbers and people
const travel = (id, at) => { toggle('#ship', false); if (id !== def.id || at) enter(id, at) }, chartRoom = () => openPlan({ el: $('#ship'), spaces: SPACES.filter(s => join.built(s.id)), here: () => ({ id: sp.id, x: me.x, y: me.y, z: me.z, yaw: me.yaw }), count, go: travel, sections: true })
$('#card .x').onclick = closeCard; $('#list .x').onclick = () => toggle('#list', false); $('#ship .x').onclick = () => toggle('#ship', false); $('#find').onclick = () => toggle('#list', $('#list').hidden); $('#map').onclick = () => toggle('#ship', $('#ship').hidden)
$('#next').onclick = () => { const i = things.indexOf(cur); let n = things.findIndex((t, k) => k > i && !seen.has(t.id)); if (n < 0) n = things.findIndex(t => !seen.has(t.id)); if (n < 0) n = (i + 1) % things.length; open(things[n], true) }
$('#enter').onclick = () => { if (!ready) return; $('#intro').classList.add('gone'); setTimeout(() => $('#intro').hidden = true, 900); $('#bar').hidden = false; T.held = calm; $('#stick').hidden = $('#hop').hidden = !touch; mode = 'walk'; $('#enter').blur(); hint(controls.hint, 8) }
$('#hop').onclick = jump
// ---- stand where the photographers stood
let shot = null, views = [], spot = null   // spot: where the photographer stood, for what shows through the doorways
function compare(p) { releaseInputs(); shot = p || null; const on = !!p; mode = on ? 'compare' : 'walk'; quality.near = on ? 6 : graphics(selector.value, touch, stepDown).near;   // the pieces keep their fine shapes right through the room: the picture stands still
  $('#compare').hidden = !on; $('#photo').hidden = !on; $('#bar').hidden = on; $('#dots').hidden = on; $('#stick').hidden = $('#hop').hidden = on || !touch; closeCard(); toggle('#list', false); toggle('#ship', false); hint(null); path = null; if (on) { $('#photo').src = B + p.f; $('#photo').alt = p.c; $('#cap').textContent = p.c; $('#swap').hidden = views.length < 2; $('#mix').value = 100; $('#photo').style.opacity = 1; const [x, y, z] = p.cam.slice(6), g = floor(x, y, z - EYE); spot = { ...me, x, y, z: z - EYE, eye: EYE, air: false }; if (g !== null && Math.abs(z - g - EYE) < 1.6 && fits(x, y, g)) { act = null; Object.assign(me, { x, y, z: g, air: false }); const [a, b, c] = p.cam.slice(3), m = new THREE.Matrix4().makeRotationAxis(new THREE.Vector3(a, b, c).normalize(), Math.hypot(a, b, c)).elements; me.yaw = Math.atan2(-m[2], m[6]); me.pitch = Math.asin(Math.max(-1, Math.min(1, m[10]))) } } resize() }
$('#cmp').onclick = () => compare(views[0]); $('#swap').onclick = () => compare(views[(views.indexOf(shot) + 1) % views.length]); $('#out').onclick = () => compare(null); $('#mix').oninput = e => $('#photo').style.opacity = e.target.value / 100; $('#there').onclick = () => compare(views.find(v => v.pic === cur?.pic?.[0]))
function photoCam() { const P = shot, [f, cx, cy, a, b, c, px, py, pz] = P.cam, vw = innerWidth, vh = innerHeight, s = Math.min(vw / P.w, vh / P.h), ox = (vw - P.w * s) / 2, oy = (vh - P.h * s) / 2, im = $('#photo').style; im.left = ox + 'px'; im.top = oy + 'px'; im.width = P.w * s + 'px'; im.height = P.h * s + 'px'
  const n = P.near ? P.near * FT : .1, F = Math.max(60, cam.far); cam.projectionMatrix.set(2 * f * s / vw, 0, 1 - 2 * (ox + cx * s) / vw, 0, 0, 2 * f * s / vh, 2 * (oy + cy * s) / vh - 1, 0, 0, 0, -(F + n) / (F - n), -2 * F * n / (F - n), 0, 0, -1, 0); cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert()
  const ax = new THREE.Vector3(a, b, c), th = ax.length(), m = new THREE.Matrix4().makeRotationAxis(ax.normalize(), th).transpose(), e = m.elements, col = i => new THREE.Vector3(e[i], e[i + 2], -e[i + 1]); const X = col(0), Y = col(4).negate(), Z = col(8).negate(); cam.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z)); cam.position.copy(v3(px, py, pz)) }
function project() {
  cam.aspect = innerWidth / innerHeight
  cam.fov = fieldAngle(innerWidth < innerHeight ? 74 : 60, lens.zoom)
  cam.updateProjectionMatrix()
}
function resize() { fine(); R.setSize(innerWidth, innerHeight, false); project() } addEventListener('resize', resize); resize()
// ---- loop
const tmp = new THREE.Vector3(), clk = new THREE.Timer(); let fr = 0, bob = 0, t0 = 0
function frame() {
  requestAnimationFrame(frame); clk.update(); const dt = Math.min(clk.getDelta(), .12); if (!ready || document.hidden) return; fr++; t0 += dt; if (!calm) time.value = t0; if (atWheel && press.d && !isLocked()) steer(hull.helm + press.d * dt * 16); sail(dt, time.value); outside(sp); if (iceOn()) tend(); chartIce(iceOn() ? iceState().berg : null); readout(!!atWheel, t0)
  U.uSheer.value = above || (mode === 'compare' && shot.out) ? 1 : 0   // the curve of the decks shows only from outside
  if (mode === 'compare') { photoCam(); join.tend(sp, spot, 0, dt, calm, iceOn()); join.look(sp, spot, !!shot.out); for (const v of join.seen) if (v.s !== sp) v.s.wake?.(); picture(R, join.paint, cam, 0); if (!iceOn()) join.ahead(sp, spot, t0, def.through, 80); pump(); return }   // the rooms next door show through their doorways here too
  if (mode === 'walk') {
    const tr = (keys.tl ? 1 : 0) - (keys.tr ? 1 : 0); me.yaw += tr * dt * 1.7; let f = (keys.f ? 1 : 0) - (keys.b ? 1 : 0) - joy.y + hands.forward(dt), s = (keys.r ? 1 : 0) - (keys.l ? 1 : 0) + joy.x; const l = Math.hypot(f, s); if (l > 1) { f /= l; s /= l } if (atWheel) f = s = 0; const sp_ = keys.run ? 9.5 : 5.6, k = 1 - Math.exp(-dt * 9); vel.f += (f * sp_ - vel.f) * k; vel.s += (s * sp_ - vel.s) * k
    landed -= dt; const mv = Math.hypot(vel.f, vel.s) > .05, c = Math.cos(me.yaw), n = Math.sin(me.yaw), wx = -n * vel.f + c * vel.s, wy = c * vel.f + n * vel.s
    if (act) { if (!path && act.L && f && act.auto && !act.L.to) act.auto = 0; doAct(dt, f) }
    else if (path) { let rem = (path.p.length > 400 ? 26 : path.p.length > 60 ? 9 : 6.2) * dt * (me.swim ? .7 : 1); while (path && rem > 0) { const q = path.p[path.i]; if (!q) { path.done = 1; break } if (q.via) { path.i++; if (q.via === 'hop') hopTo(q); else takeLadder(q.via, Math.abs(me.z - q.via.p[0][2]) > Math.abs(me.z - q.via.p.at(-1)[2]) ? 1 : 0, 1); break } if (q.wet !== undefined && !!q.wet !== me.swim) { setFeet(q.z); me.swim = !!q.wet } const dx = q.x - me.x, dy = q.y - me.y, d = Math.hypot(dx, dy); if (d <= rem) { me.x = q.x; me.y = q.y; me.z = q.z; rem -= d; path.i++ } else { me.x += dx / d * rem; me.y += dy / d * rem; me.z += (q.z - me.z) * Math.min(1, rem / d); rem = 0; bob += dt * 8 } }
      if (!act) { const left = path.p.length - path.i; if (path.done && path.then) { const f = path.then; path = null; settle(); f() } else if (path.look && left < 14) { const a = aim(path.look), e = 1 - Math.exp(-dt * 3.2); me.yaw += turn(me.yaw, a.yaw) * e; me.pitch += (a.pitch - me.pitch) * e; if (path.done && Math.abs(turn(me.yaw, a.yaw)) < .01) { path = null; settle() } } else if (left > 3 && !hands.dragging) { const q = path.p[Math.min(path.i + 5, path.p.length - 1)], a = Math.atan2(-(q.x - me.x), q.y - me.y), e = 1 - Math.exp(-dt * 2.4); me.yaw += turn(me.yaw, a) * e; me.pitch += (.03 - me.pitch) * e * .6 } else if (path.done) { path = null; settle() } } }
    else if (me.swim) inWater(dt, f, wx, wy, mv)
    else onFoot(dt, wx, wy, mv)
    const et = Math.min(me.low ? me.low - .35 : 99, act ? act.eye ?? me.eye : me.swim ? SW : tall()); me.eye += (et - me.eye) * (1 - Math.exp(-dt * (me.swim ? 5 : 9))) }
  else me.yaw = (def.spawn?.[3] ?? me.yaw) + (calm ? 0 : Math.sin(t0 * .12) * .05)
  cross(); eyeZ += (me.z - eyeZ) * (Math.abs(me.z - eyeZ) > 4 ? 1 : 1 - Math.exp(-dt * 14)); cam.position.copy(v3(me.x, me.y, eyeZ + me.eye + (calm ? 0 : Math.sin(bob * 2) * .035))); cam.rotation.set(me.pitch, me.yaw, me.swim && !calm ? Math.sin(t0 * .9) * .012 : 0); { const u = water() && inPool(me.x, me.y) && eyeZ + me.eye < water().z; if (u !== wasUnder) { wasUnder = u; $('#under').classList.toggle('on', !!u) } } if (above) { const n = iceOn(), a = me.yaw * .9 + (n ? -2.62 : 2.21), r = -orbitDistance(cam.aspect, n); cam.position.set(Math.sin(a) * r, Math.max(14, (n ? 62 : 38) - me.pitch * 150), Math.cos(a) * r + (n ? -10 : 40)); cam.lookAt(0, -14, n ? -20 : 40) } sees(calm ? 0 : dt); moveParts(sp, calm ? 1 : dt)
  const pace = Math.min(30, Math.hypot(me.x - px, me.y - py) / Math.max(dt, .004)); px = me.x; py = me.y; join.tend(sp, me, pace, dt, calm, iceOn()); join.reach(sp, me); join.look(sp, me, above); for (const v of join.seen) if (v.s !== sp) v.s.wake?.(); picture(R, join.paint, cam, calm ? 0 : t0)
  photography.finish(R.domElement)
  $('#camera').hidden = iceOn()
  whereabouts(); if (!iceOn() || !atWheel) join.ahead(sp, me, t0, def.through)
  if (sp.tide !== posted) posts(); if (mode === 'walk') near(); $('#dots').classList.toggle('off', running()); if (mode === 'walk' && !above && !running()) markers(); adapt(dt)
  pump()
}
let di = 0, wasUnder = false, px = 0, py = 0
// the name of the room the visitor has just walked into, for a few seconds
let named = null, said = '', door = '', nt = 0, since = 0, last = [null, 0, 0, 0], jumped = false, quiet = 0
// and who stayed there, where the passenger list or somebody's own words tell (people.json)
const cap = t => t[0].toUpperCase() + t.slice(1), folk = new Map(); import('./people.json').then(m => { for (const e of m.default) for (const q of e.r) if (q[1] === '-') (folk.get(q) || folk.set(q, []).get(q)).push(e) }).catch(() => {})
const stayed = t => { const q = !/passage|bath|lobby|trunk|locker/i.test(t) && t.match(/\b[A-G]-\d{1,3}\b/)?.[0]; return (q && folk.get(q) || []).map(e => (e.g === 'G' || e.or ? 'perhaps ' : '') + e.n + (/not sail/.test(e.f) ? ', who did not sail' : '')).join('; ') }
const tag = (t, s) => { const e = $('#room'); if (t) { e.textContent = t; const w = s && stayed(t); if (w) { const m = document.createElement('small'); m.textContent = cap(w); e.append(m); s += 2.4 } e.classList.toggle('on', mode === 'walk') } clearTimeout(nt); if (s) nt = setTimeout(() => e.classList.remove('on'), s * 1000); else if (s === 0) e.classList.remove('on') }
function whereabouts() {
  if (last[0] === sp && Math.hypot(me.x - last[1], me.y - last[2], me.z - last[3]) > 4) jumped = true; last = [sp, me.x, me.y, me.z]
  const r = sp.rooms?.here, k = r ? sp.id + r.r : sp.id, name = () => (r && sp.rooms.label(r)) || def.name
  if (jumped) { jumped = false; named = k; since = t0; said = name(); door = ''; if (r) { quiet = t0 + 4.2; tag(said, 4.2) } else tag('', 0); return }   // after a jump, first of all the name of the room itself
  // before a shut or an opening door, what is behind it, for as long as one looks at it
  if (fr % 5 === 0) { const d = mode !== 'walk' || act || above || atWheel || t0 < quiet ? '' : join.behind(sp, me); if (d !== door) { door = d; d ? tag('Through this door: ' + d) : tag('', .7) } }
  if (k === named) { since = t0; return } if (named === null) { named = k; return } if (t0 - since < .35) return
  named = k; const t = name(); if (t === said && r) return; said = t; if (!door) tag(t, 4.2)   // a passage that runs on under the same name says it once
}
// nothing between the eye and a marker. The plain box that keeps one from walking through a chair does not hide the marker on that chair
function clear(d) { const h = ray.intersectObjects(sp.solid, false)[0]; return !h || (h.object.name === 'SOLID' && h.distance > d - .46) }
function markers() { if (!dots.length) return; cam.updateMatrixWorld(); for (let q = 0; q < 2; q++) { const chk = dots[di++ % dots.length], dv = tmp.copy(chk.p).sub(cam.position), dist = dv.length(); if (chk.t.room !== undefined && !sp.rooms?.shown.has(chk.t.room)) chk.vis = false; else if (dist < (chk.t.r || (chk.door ? 16 : 11))) { ray.set(cam.position, dv.normalize()); ray.far = dist - .16; chk.vis = clear(dist) } else chk.vis = false }
  for (const d of dots) { tmp.copy(d.p).project(cam); const w = d.t.way, on = d.vis && (!w || (w.n[2] ? (eyeZ + me.eye - w.c[2]) * w.n[2] : (me.x - w.c[0]) * w.n[0] + (me.y - w.c[1]) * w.n[1]) > 0) && tmp.z < 1 && Math.abs(tmp.x) < .98 && Math.abs(tmp.y) < .97; d.b.classList.toggle('on', on); if (on) { d.b.style.transform = `translate(${((tmp.x + 1) / 2 * innerWidth).toFixed(1)}px,${((1 - tmp.y) / 2 * innerHeight).toFixed(1)}px)`; d.b.classList.toggle('flip', tmp.x > .45) } } }
const start = join.entry, begun = id => enter(id, null, true); join.chart.then(() => { const [name,arrival] = destination(location.hash), id=start(name)?.id; return id ? enter(id,arrival,true).catch(() => begun(HOME)) : begun(HOME) }).then(() => { if (location.hash && def.id!==HOME) {
  const r=sp.rooms?.at(me.x,me.y,me.z)
  const name=r?sp.rooms.label(r):def.name
  $('.manifest .lead').textContent=name+'. Drag to look around. Click the floor to walk, or open Ship map to choose another destination.'
}
$('#pct').textContent = 'Step aboard'; $('#enter').disabled = false; requestAnimationFrame(frame)
if(new URLSearchParams(location.search).has('visit'))$('#enter').click() }).catch(e => { console.error(e); $('#pct').textContent = 'The ship could not load. Refresh to try again.' })
if (import.meta.env.DEV) window.__gs = { destination, room:n=>findRoom(sp,n,floor,fits), Ray: THREE.Raycaster, load, fits, floor, meetIce, iceState, daylight, v3, hull, T, take, leave, get atWheel() { return atWheel }, quality, U,  jump, get act() { return act }, get nav() { return nav }, lads: () => lads, make: async (c, note) => (await import('./navmake.js')).make([def.spawn, ...things.map(t => t.from), ...def.doors.map(d => d.from), ...lads.flatMap(L => L.to ? [L.p[0]] : [L.p[0], L.p.at(-1)]), ...join.ways(sp).filter(w => !w.n[2]).map(w => [w.c[0] + w.n[0] * 2.5, w.c[1] + w.n[1] * 2.5, w.c[2]])], c, note), keys, aim, me, go, open, compare, cam, R, get S() { return S }, join, spaces, time, eye, vel, ground, route, enter, get SPACES() { return SPACES.filter(s => join.built(s.id)) }, get dots() { return dots }, deckCards, get things() { return things }, get def() { return def }, get sp() { return sp }, get path() { return path }, get mode() { return mode }, get ready() { return ready } }
