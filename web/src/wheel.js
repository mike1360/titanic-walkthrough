// The panel shown while someone has the wheel: controls, readings, and a chart of her track.
import { me, T, knots } from './helm.js'
import { heading, quarter, order1912, HARD, RAD, START, L } from './ship.js'
const $ = s => document.querySelector(s), LV = ['Full astern', 'Half astern', 'Slow astern', 'Dead slow astern', 'Stop', 'Dead slow ahead', 'Slow ahead', 'Half ahead', 'Full ahead'], cv = $('#chart'), x = cv.getContext('2d'), FT = .3048
export const press = { d: 0 }   // which way the wheel is being pushed: -1 port, 1 starboard
const act = {}; export function panel(o) { Object.assign(act, o) }
export const engine = k => { if (locked) return me.order; const i = LV.indexOf(me.order), j = Math.max(0, Math.min(LV.length - 1, i + k)); me.order = LV[j]; me.standby = false; return LV[j] }
for (const [id, d] of [['#port', -1], ['#stbd', 1]]) { const b = $(id); b.addEventListener('pointerdown', e => { b.setPointerCapture(e.pointerId); press.d = d }); for (const n of ['pointerup', 'pointercancel', 'lostpointercapture']) b.addEventListener(n, () => press.d = 0); b.addEventListener('click', e => { if (!e.detail) act.nudge(d * 5) }) }   // keyboard: 5 degrees a press
$('#mid').onclick = () => act.nudge(0); $('#more').onclick = () => engine(1); $('#less').onclick = () => engine(-1); $('#leave').onclick = () => act.leave(); $('#above').onclick = () => $('#above').setAttribute('aria-pressed', act.above())
$('#quick').onclick = () => { T.quick = T.quick === 1 ? 4 : 1; $('#quick').setAttribute('aria-pressed', T.quick > 1) }
const track = [[0, 0]]; let last = 0, was = {}, locked = false, ice = null
export const clearTrack = () => { track.length = 0; track.push([0, 0]) }, lockHelm = v => { locked = v; press.d = 0; last = 0; for (const b of ['#port', '#mid', '#stbd', '#less', '#more']) $(b).disabled = v }, isLocked = () => locked, chartIce = b => ice = b
const put = (s, v) => { if (was[s] !== v) { was[s] = v; $(s).textContent = v } }
export function readout(on, now) {
  const q = track.at(-1); if (Math.hypot(me.e - q[0], me.n - q[1]) > 30) { track.push([me.e, me.n]); if (track.length > 700) track.shift() }
  if (!on || now - last < .12) return; last = now; const r = Math.round(Math.abs(me.rudder)), k = knots()
  put('#r-head', quarter(heading(me))); put('#r-speed', `${Math.abs(k).toFixed(Math.abs(k) < 9.95 ? 1 : 0)} knots${k < -.05 ? ' astern' : ''}`); put('#r-rud', r ? `${r}° ${me.rudder < 0 ? 'to port' : 'to starboard'}` : 'Amidships'); put('#r-eng', me.standby ? 'Stand by' : me.order); put('#r-old', `“${order1912(me.helm)}”`); $('#port').disabled = locked || me.helm <= -HARD; $('#stbd').disabled = locked || me.helm >= HARD; $('#more').disabled = locked || me.order === LV.at(-1); $('#less').disabled = locked || me.order === LV[0]; $('#mid').disabled = locked; draw()
}
function draw() {   // north at the top, her track, and a scale
  const w = cv.width, h = cv.height, c = Math.cos(START * RAD), s = Math.sin(START * RAD), to = ([e, n]) => [e * c + n * s, -e * s + n * c], p = [...track, [me.e, me.n]].map(to), at = p.at(-1); let m = 500; for (const a of p.slice(-420)) m = Math.max(m, Math.abs(a[0] - at[0]) / w * h * 1.12, Math.abs(a[1] - at[1]) * 1.12); m = Math.min(m, 2600); const z = h / 2 / m, X = a => w / 2 + (a[0] - at[0]) * z, Y = a => h / 2 - (a[1] - at[1]) * z
  x.fillStyle = '#e9dfc8'; x.fillRect(0, 0, w, h); x.strokeStyle = 'rgba(31,74,86,.16)'; x.lineWidth = 1; const g = m > 1500 ? 1852 : 463; x.beginPath(); for (let i = Math.floor((at[0] - w / 2 / z) / g); i * g < at[0] + w / 2 / z; i++) { x.moveTo(X([i * g, 0]), 0); x.lineTo(X([i * g, 0]), h) } for (let i = Math.floor((at[1] - m) / g); i * g < at[1] + m; i++) { x.moveTo(0, Y([0, i * g])); x.lineTo(w, Y([0, i * g])) } x.stroke()
  x.strokeStyle = '#1f4a56'; x.lineWidth = 3; x.lineJoin = 'round'; x.beginPath(); p.forEach((a, i) => i ? x.lineTo(X(a), Y(a)) : x.moveTo(X(a), Y(a))); x.stroke()
  if (ice) { const [a, b] = to([ice.e, ice.n]); x.save(); x.translate(X([a, b]), Y([a, b])); x.rotate(START * RAD); x.fillStyle = '#fff'; x.strokeStyle = '#1f4a56'; x.lineWidth = 2; x.beginPath(); x.ellipse(0, 0, Math.max(5, ice.a * z), Math.max(3, ice.b * z), 0, 0, 7); x.fill(); x.stroke(); x.restore() }
  x.save(); x.translate(w / 2, h / 2); x.rotate(heading(me) * RAD); const l = Math.max(15, L / 2 * z), b = Math.max(4, l * .11); x.fillStyle = '#8c2a1c'; x.beginPath(); x.moveTo(0, -l); x.quadraticCurveTo(b, -l * .5, b, 0); x.lineTo(b * .8, l); x.lineTo(-b * .8, l); x.lineTo(-b, 0); x.quadraticCurveTo(-b, -l * .5, 0, -l); x.fill(); x.restore()
  const mile = m > 900, len = (mile ? 1852 : 1000 * FT) * z; x.fillStyle = x.strokeStyle = '#1d1712'; x.lineWidth = 3; x.beginPath(); x.moveTo(12, h - 14); x.lineTo(12 + len, h - 14); x.stroke(); x.font = '600 21px "Libre Franklin Variable",sans-serif'; x.textAlign = 'left'; x.fillText(mile ? '1 nautical mile' : '1,000 feet', 12, h - 24); x.textAlign = 'right'; x.fillText('N', w - 13, 26); x.beginPath(); x.moveTo(w - 20, 54); x.lineTo(w - 20, 34); x.stroke()
}
