// How the ship moves. Metres, seconds, radians; heading runs clockwise. No drawing here, so it can be tested on its own (see handling.test.mjs).
export const KN = .514444, L = 269.06, RAD = Math.PI / 180
// ---- what is known (sources in research/SOURCES.md)
export const REVS = { 'Full ahead': 75, 'Half ahead': 50, 'Slow ahead': 30, 'Dead slow ahead': 20, 'Stop': 0, 'Dead slow astern': -20, 'Slow astern': -30, 'Half astern': -50, 'Full astern': -75 }
const KNOTS = [[0, 0], [20, 6.2], [30, 8.83], [50, 15.71], [60, 18.33], [70, 20.89], [75, 22.15], [80, 23.39]]   // revolutions, knots
export const FT = .3048, MID = 128.5 * FT, BOW = 441.5 * FT   // the model's origin, and the stem, ahead of midships
// half her breadth at the waterline, y metres ahead of midships
export const half = y => { const f = (y + MID * -1) / FT; if (f > 313 || f < -570) return 0; return f > 110 ? 14.1 * Math.max(0, 1 - ((f - 110) / 203) ** 2.5) : f < -330 ? 14.1 * Math.max(0, 1 - ((-330 - f) / 240) ** 3) ** .8 : 14.1 }
export const HARD = 40, START = 289   // rudder limit in degrees; N 71 W
// ---- fitted so that the trials come out right
const P = {
  over: 6.5,        // seconds from amidships to hard over
  curve: .450,      // ship lengths / turning radius at hard over
  lag: .50,         // how long she takes to start swinging, in ship lengths travelled
  drag: 2.6e-4,     // water resistance per metre
  scrub: 1.0,       // extra resistance in a full turn
  back: .0465,      // slowing by the engines at full astern, m/s2
  sternDrag: 1.9e-3,// resistance going astern
  engine: 4.2,      // revolutions gained or lost each second
  drift: .34,       // how far she slides outwards in a turn
  wash: .6 }        // rudder left with the engines running astern: the middle propeller, ahead of the rudder, has stopped
export const speedFor = n => { for (let i = 1; i < KNOTS.length; i++) if (n <= KNOTS[i][0]) { const [a, b] = KNOTS[i - 1], [c, d] = KNOTS[i]; return (b + (d - b) * (n - a) / (c - a)) * KN } return KNOTS.at(-1)[1] * KN }
export const ship = (o = {}) => ({ e: 0, n: 0, psi: 0, u: speedFor(75), r: 0, helm: 0, rudder: 0, order: 'Full ahead', revs: 75, run: 0, ...o })   // e, n: where her middle is, in metres to the right of and along the first heading; psi: turn since then
function tick(s, dt) {
  const aim = REVS[s.order], h = s.helm - s.rudder, v = HARD / P.over * dt; s.rudder += Math.max(-v, Math.min(v, h))
  s.revs += Math.max(-P.engine * dt, Math.min(P.engine * dt, aim - s.revs))
  const U = Math.abs(s.u), back = s.revs < 0, push = back ? -P.back * (s.revs / 75) ** 2 : P.drag * speedFor(s.revs) ** 2
  const want = P.curve * (s.rudder / HARD) * (back && s.u > 0 ? P.wash : 1) * s.u / L; s.r += (want - s.r) * (1 - Math.exp(-dt * Math.max(U, .3) / (P.lag * L)))
  const k = U > .2 ? Math.min(1.2, Math.abs(s.r) * L / U / P.curve) : 0
  s.u += (push - (s.u >= 0 ? P.drag : P.sternDrag) * s.u * U * (1 + P.scrub * k * k)) * dt; if (!aim && !s.revs && Math.abs(s.u) < .02) s.u = 0
  s.psi += s.r * dt; const c = s.psi - P.drift * s.r * L / Math.max(U, 1) * Math.sign(s.u || 1); s.e += Math.sin(c) * s.u * dt; s.n += Math.cos(c) * s.u * dt; s.run += s.u * dt
}
export function step(s, dt) { for (let t = dt; t > 1e-6; t -= .05) tick(s, Math.min(.05, t)); return s }
// ---- in words
export const heading = s => ((START + s.psi / RAD) % 360 + 360) % 360
export const quarter = d => { const q = Math.round(d) % 360; return q === 0 ? 'North' : q === 90 ? 'East' : q === 180 ? 'South' : q === 270 ? 'West' : q < 90 ? `N ${q}° E` : q < 180 ? `S ${180 - q}° E` : q < 270 ? `S ${q - 180}° W` : `N ${360 - q}° W` }
export const order1912 = h => Math.abs(h) < .5 ? 'Midships' : `${Math.abs(h) > HARD - 1 ? 'Hard-a-' : ''}${h < 0 ? 'starboard' : 'port'}`.replace(/^./, c => c.toUpperCase())   // named for the tiller, so the other way round
