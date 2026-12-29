// The night of 14 April 1912: the ice ahead, and what happens if she touches it. No drawing here (see berg.test.mjs).
import { ship, step, half, BOW, FT, KN, L } from './ship.js'
// ---- what is known (sources in research/SOURCES.md)
export const COMP = [['Forepeak', 46], ['No. 1 hold', 45], ['No. 2 hold', 51], ['No. 3 hold', 51], ['Boiler room 6', 54], ['Boiler room 5', 57], ['Boiler room 4', 57], ['Boiler room 3', 57], ['Boiler room 2', 60], ['Boiler room 1', 36], ['Reciprocating engines', 69], ['Turbine', 57], ['Electric engines', 63], ['Shaft tunnel', 54], ['After hold', 57], ['After peak', 36]]   // length in feet, from the bow
const TOTAL = COMP.reduce((a, c) => a + c[1], 0), CRUSH = 90 * FT   // Wilding: 80 or perhaps 100 feet, head on
export const SEEN = { near: 500 * 3 * FT, half: 926, mile: 1852 }   // how far off when the bell rings: the report's 500 yards; half a sea mile, as Lee thought possible; a whole one
// ---- fitted, so that what was done that night ends as it did
export const ICE = { a: 91.9, b: 26, order: 3, push: .12, yaw: .0005, hold: 22 }   // half width across her course, half depth, seconds from the bell to the orders, how hard the ice shoves her aside, turns her, and how long that lasts
export const compartment = ft => { let q = ft / (882.75 / TOTAL); for (let i = 0; i < COMP.length; i++) { q -= COMP[i][1]; if (q < 0) return i } return COMP.length - 1 }
const ST = []; for (let y = BOW; y > BOW - L; y -= 1.5) ST.push([y, half(y)])
export function encounter(from = 'near', s = ship(), o = {}) { const I = { ...ICE, ...o }; return { s, I, berg: { e: 0, n: BOW + SEEN[from] + I.b, a: I.a, b: I.b }, t: 0, kick: 0, gap: 1e9, open: new Set(), marks: [], hit: null, crush: 0, over: false } }
// how far a point is inside the ice (negative: outside), and which way is out
const inside = (B, e, n) => { const x = (e - B.e) / B.a, y = (n - B.n) / B.b, f = Math.hypot(x, y) || 1e-6, r = Math.hypot(e - B.e, n - B.n); let gx = x / B.a, gy = y / B.b; const g = Math.hypot(gx, gy) || 1; return [r / f - r, gx / g, gy / g] }
export function advance(E, dt) { for (let t = dt; t > 1e-6; t -= .05) tick(E, Math.min(.05, t)); return E }
function tick(E, dt) {
  const { s, berg: B, I } = E; if (E.over) return; E.t += dt
  if (E.crush && !E.hit.glance) { s.u -= E.hit.brake * dt; s.r *= .97; s.psi += s.r * dt; s.e += Math.sin(s.psi) * s.u * dt; s.n += Math.cos(s.psi) * s.u * dt; if (s.u <= .05) { s.u = 0; s.r = 0; E.over = true } return }
  step(s, dt); const c = Math.cos(s.psi), q = Math.sin(s.psi); s.e += c * E.kick * dt; s.n -= q * E.kick * dt; E.kick *= 1 - dt / I.hold
  let deep = 0, at = null; for (const [y, b] of ST) for (const k of b < .3 ? [1] : [1, -1]) { const [d, gx, gy] = inside(B, s.e + q * y + c * b * k, s.n + c * y - q * b * k); if (-d < E.gap) E.gap = -d; if (d <= 0) continue; const ft = (BOW - y) / FT; E.marks.push([k, ft]); E.open.add(compartment(ft)); if (d > deep) { deep = d; at = { k, y, ft, gx, gy } } }
  if (!at) { if (E.hit && !E.hit.clear) E.hit.clear = E.t; return } if (E.hit) delete E.hit.clear
  if (!E.hit) { E.hit = { t: E.t, side: at.k, ft: at.ft, kn: s.u / KN, turn: s.psi, glance: true }; const bow = -(q * at.gx + c * at.gy); if (at.ft < 12 && bow > .62) { E.hit.glance = false; E.hit.brake = s.u * s.u / 2 / CRUSH / Math.min(1, (s.u / (22 * KN)) ** 2 || 1); E.crush = CRUSH / FT * Math.min(1, (s.u / (22 * KN)) ** 2); for (let f = 0; f <= E.crush; f += 5) E.open.add(compartment(f)); return } }
  const out = at.gx * c - at.gy * q, p = Math.min(deep, 3); E.kick += out * p * I.push * dt; s.r += out * p * at.y / BOW * I.yaw * dt; s.u *= 1 - .004 * dt
}
// she is past it, or lying still
export const past = E => { const { s, berg: B } = E, along = (B.e - s.e) * Math.sin(s.psi) + (B.n - s.n) * Math.cos(s.psi); return E.over || along < -L / 2 - B.b - 30 || (E.t > 60 && Math.abs(s.u) < .3) || (E.t > 60 && s.u < 0) || (Math.hypot(B.e - s.e, B.n - s.n) > 700 && along < 0) }
// what the inquiry said of a ship with these compartments open
export function fate(open) { const f = [...open].sort((a, b) => a - b), n = f.length; if (!n) return 'clear'; if (n === 1 || (n === 2 && f[1] === f[0] + 1) || f.every(i => i < 4)) return 'floats'; if ([0, 1, 2, 3, 4].every(i => open.has(i))) return 'sinks'; return n > 4 ? 'sinks' : 'unsure' }
// ---- what was done that night: hard-a-starboard and full astern, then, as Olliver remembered, hard-a-port once she had struck
export function replay(E, dt) { const was = E.t; if (was < E.I.order && was + dt >= E.I.order) { E.s.helm = -40; E.s.order = 'Full astern' } if (E.hit?.clear && E.t - E.hit.clear > 1 && !E.ported) { E.ported = E.t; E.s.helm = 40 } advance(E, dt) }
