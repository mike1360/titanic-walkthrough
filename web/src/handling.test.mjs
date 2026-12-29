// The ship against her trials. Run: node web/src/handling.test.mjs
import { ship, step, speedFor, quarter, heading, order1912, KN, RAD } from './ship.js'
const FT = .3048; let bad = 0; const near = (name, v, want, tol, unit) => { const ok = Math.abs(v - want) <= tol; if (!ok) bad++; console.log(ok ? 'ok  ' : 'FAIL', name.padEnd(52), v.toFixed(1), unit, ` want ${want} ±${tol}`) }
const until = (s, f, max = 2000) => { let t = 0; while (!f(s) && t < max) { step(s, .05); t += .05 } return t }
let s = ship({ u: 21.5 * KN, revs: 74, helm: 40 }), t = until(s, q => q.psi > 22.5 * RAD); near('two points, hard over at 21.5 knots', t, 37, 2, 's'); near('  distance run', s.run / FT, 1250, 110, 'ft')
s = ship({ u: 18 * KN, revs: 60, order: 'Full astern' }); t = until(s, q => q.u <= 0); near('crash stop from 18 knots', t, 195, 10, 's'); near('  distance run', s.run / FT, 3050, 200, 'ft')
s = ship({ u: 21.5 * KN, revs: 74, helm: 40 }); until(s, q => q.psi > 90 * RAD); const adv = s.n / FT; t = until(s, q => q.psi > 180 * RAD); near('turning circle, width at half turn', s.e / FT, 3850, 150, 'ft'); console.log('     forward travel at quarter turn', adv.toFixed(0), 'ft, speed left', (s.u / KN).toFixed(1), 'knots'); t = until(s, q => q.psi > 360 * RAD)
s = ship({ helm: -40 }); until(s, q => Math.abs(q.psi) > 22.5 * RAD); near('to port she mirrors: heading', heading(s), 266.5, .6, 'deg')
s = ship(); step(s, 600); near('full ahead holds', s.u / KN, 22.15, .1, 'knots'); near('  and straight', s.psi / RAD, 0, .001, 'deg')
s = ship({ u: 0, revs: 0 }); t = until(s, q => q.u > 20 * KN); console.log('     rest to 20 knots', (t / 60).toFixed(1), 'min (no source)')
s = ship({ order: 'Full astern' }); step(s, 1500); console.log('     steady full astern', (s.u / KN).toFixed(1), 'knots (no source)')
s = ship({ u: 0, revs: 0, order: 'Stop', helm: 40 }); step(s, 100); near('stopped, the rudder does nothing', s.psi, 0, 1e-6, 'rad')
const a = ship({ helm: 25 }), b = ship({ helm: 25 }); for (let i = 0; i < 6000; i++) step(a, 1 / 60); for (let i = 0; i < 1000; i++) step(b, .1); near('same course at any frame rate, gap', Math.hypot(a.e - b.e, a.n - b.n), 0, 3, 'm')
for (const [v, w] of [[quarter(289), 'N 71° W'], [quarter(359.8), 'North'], [quarter(100), 'S 80° E'], [order1912(-40), 'Hard-a-starboard'], [order1912(10), 'Port'], [order1912(0), 'Midships']]) { if (v !== w) bad++; console.log(v === w ? 'ok  ' : 'FAIL', v) }
console.log(bad ? bad + ' FAILED' : 'ALL OK'); process.exit(bad ? 1 : 0)
