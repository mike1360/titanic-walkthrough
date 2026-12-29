// Finding the way: the places a visitor can stand or swim, found by walking the model itself, with the ladders and scrambles that join them.
import { water, FLOAT, SW, inPool, floor, fits, beside, asIn } from './body.js'
export const KEY = (i, j) => (i + 3000) * 6000 + j + 3000
export class Nav {
  // a whole deck has many places, so filling the grid takes turns with the picture (rest)
  static async grow(buf, rest) { const N = new Nav(buf), { a, n, cell } = N; for (let k = 0; k < n; k++) { if (!(k & 1023)) await rest(); const q = KEY(a[k * 4], a[k * 4 + 1]), e = cell.get(q); e ? e.push(k) : cell.set(q, [k]) } return N }
  constructor(buf) { const h = new Int32Array(buf, 0, 4), n = this.n = h[0]; this.c = h[2] / 100; this.a = new Int16Array(buf, 16, n * 4); this.l = new Int32Array(buf, 16 + n * 8, h[1] * 2); this.cell = new Map() }
  // the ladders and scrambles. Once the visitor is in the room, for the water in it counts
  join(climbs) { if (this.link) return; const l = this.l; this.link = new Map(); const add = (p, q, x) => { this.link.has(p) ? this.link.get(p).push([q, x]) : this.link.set(p, [[q, x]]) }; for (let k = 0; k < l.length; k += 2) { add(l[k], l[k + 1], 'hop'); add(l[k + 1], l[k], 'hop') }
    for (const L of climbs) { const p = this.near(...L.p[0]), q = L.to ? null : this.near(...L.p.at(-1)); if (p != null && q != null) { add(p, q, L); add(q, p, L) } else if (!L.to) console.warn('ladder not joined up', L.id) } }
  pos(k) { const a = this.a; return { x: a[k * 4] * this.c, y: a[k * 4 + 1] * this.c, z: a[k * 4 + 2] / 50, wet: a[k * 4 + 3] & 1 } }
  within() { return this.edge ??= this.edges() }
  edges() { const a = this.a, c = this.c, e = [1e9, -1e9, 1e9, -1e9, -1e9]; for (let k = 0; k < this.n; k++) { const x = a[k * 4] * c, y = a[k * 4 + 1] * c; e[0] = Math.min(e[0], x); e[1] = Math.max(e[1], x); e[2] = Math.min(e[2], y); e[3] = Math.max(e[3], y); e[4] = Math.max(e[4], a[k * 4 + 2] / 50) } return (x, y, z) => x > e[0] - .55 && x < e[1] + .55 && y > e[2] - .55 && y < e[3] + .55 && z < e[4] + .6 }   // the edges of a closed room
  near(x, y, z) { const W = water(); if (W && inPool(x, y) && z < W.z - 3) z = W.z + FLOAT - SW; const i = Math.round(x / this.c), j = Math.round(y / this.c), R = Math.ceil(3.6 / this.c); let b = null, bd = 100; for (let u = -R; u <= R; u++) for (let v = -R; v <= R; v++) for (const k of this.cell.get(KEY(i + u, j + v)) || []) { const q = this.pos(k), e = (q.x - x) ** 2 + (q.y - y) ** 2 + 10 * (q.z - z) ** 2; if (e < bd) { bd = e; b = k } } return b }
  // the top of a rail, a post or a board on edge: nowhere on it is there room for a step and a half each way
  slim(k) { const a = this.a, i = a[k * 4], j = a[k * 4 + 1], z = a[k * 4 + 2], G = []; for (let u = -3; u < 4; u++) for (let v = -3; v < 4; v++) G.push((this.cell.get(KEY(i + u, j + v)) || []).some(q => Math.abs(a[q * 4 + 2] - z) <= 75)); for (let u = 0; u < 4; u++) for (let v = 0; v < 4; v++) { let all = true; for (let s = 0; s < 16 && all; s++) all = G[(u + (s >> 2)) * 7 + v + (s & 3)]; if (all) return false } return true }
  beside(x, y, z) { const i = Math.round(x / this.c), j = Math.round(y / this.c), R = Math.ceil(3.6 / this.c), L = []; for (let u = -R; u <= R; u++) for (let v = -R; v <= R; v++) for (const k of this.cell.get(KEY(i + u, j + v)) || []) { const q = this.pos(k), d = q.z - z; if (d < 1.2 && d > -5) L.push([(q.x - x) ** 2 + (q.y - y) ** 2 + .3 * d * d, k]) } L.sort((a, b) => a[0] - b[0]); return L.find(l => !this.slim(l[1]))?.[1] ?? null }
  // a click on a stair's handrail means the steps beside it: one does not climb onto it
  route(p, x, y, z) {
    const s = this.near(p.x, p.y, p.z), e = this.near(x, y, z); if (s == null || e == null) return null; const r = this.find(s, e), hop = r => !r || r.some(q => q.via === 'hop')
    if (hop(r) && this.slim(e)) { const o = this.beside(x, y, z), q = o == null ? null : this.find(s, o); if (!hop(q)) return q } return r
  }
  find(s, e) {
    if (s === e) return []
    const { a, n, c } = this, g = new Float32Array(n).fill(1e9), done = new Uint8Array(n), from = new Int32Array(n).fill(-1), via = new Map(), H = []; g[s] = 0; const ex = a[e * 4], ey = a[e * 4 + 1], hop = this.link.size ? .35 : 1, est = k => Math.hypot(a[k * 4] - ex, a[k * 4 + 1] - ey) * hop
    const put = q => { let i = H.push(q) - 1; while (i) { const p = (i - 1) >> 1; if (H[p][0] <= q[0]) break; H[i] = H[p]; i = p } H[i] = q }, pop = () => { const r = H[0], q = H.pop(); if (H.length) { let i = 0; for (;;) { let k = 2 * i + 1; if (k >= H.length) break; if (k + 1 < H.length && H[k + 1][0] < H[k][0]) k++; if (H[k][0] >= q[0]) break; H[i] = H[k]; i = k } H[i] = q } return r }; put([0, s])
    const go = (k, q, w, x) => { const t = g[k] + w; if (t < g[q] - 1e-4) { g[q] = t; from[q] = k; x ? via.set(q, x) : via.delete(q); put([t + est(q), q]) } }
    while (H.length) { const k = pop()[1]; if (k === e) break; if (done[k]) continue; done[k] = 1; const i = a[k * 4], j = a[k * 4 + 1], z0 = a[k * 4 + 2], f = a[k * 4 + 3]
      for (let u = -1; u < 2; u++) for (let v = -1; v < 2; v++) if (u || v) for (const q of this.cell.get(KEY(i + u, j + v)) || []) { if (done[q]) continue; const f2 = a[q * 4 + 3]; if ((f ^ f2) & 1 ? !((f | f2) & 4) : Math.abs(a[q * 4 + 2] - z0) > 55) continue; go(k, q, Math.hypot(u, v) * (f2 & 2 ? 2.5 : 1)) }
      for (const [q, x] of this.link.get(k) || []) if (!done[q]) go(k, q, x === 'hop' ? 40 / c : 6 / c + Math.abs(a[q * 4 + 2] - z0) / 50 / c, x) }
    if (from[e] < 0) return null; const out = []; for (let k = e; k !== s && k >= 0; k = from[k]) { const q = this.pos(k); if (via.has(k)) q.via = via.get(k); out.push(q) } return out.reverse()
  }
}
// ---- where no such map has been made, the way is felt out on the spot, a step at a time, over floors and round furniture. Gives the way to the nearest place that can be reached
const STEP = .7
export function feel(p, x, y, z, most = 5000) {
  const N = [], cell = new Map(), H = []; let best = 0; const put = q => { let i = H.push(q) - 1; while (i) { const p = (i - 1) >> 1; if (H[p][0] <= q[0]) break; H[i] = H[p]; i = p } H[i] = q }, pop = () => { const r = H[0], q = H.pop(); if (H.length) { let i = 0; for (;;) { let k = 2 * i + 1; if (k >= H.length) break; if (k + 1 < H.length && H[k + 1][0] < H[k][0]) k++; if (H[k][0] >= q[0]) break; H[i] = H[k]; i = k } H[i] = q } return r }
  const est = n => Math.hypot(n.x - x, n.y - y) + Math.abs(n.z - z) * .6, add = (n, i, j) => { n.k = N.push(n) - 1; n.h = est(n); if (n.h < N[best].h) best = n.k; const q = KEY(i, j), e = cell.get(q); e ? e.push(n) : cell.set(q, [n]); n.i = i; n.j = j; put([n.g + n.h * 1.05, n.k]) }
  add({ x: p.x, y: p.y, z: p.z, g: 0, from: -1 }, 0, 0)
  const t0 = performance.now()   // a place that cannot be reached would hold up the picture for a second: after .4 s the nearest one found so far has to do
  while (H.length && N.length < most) { if (!(N.length & 31) && performance.now() - t0 > 400) break; const n = N[pop()[1]]; if (n.done) continue; n.done = true; if (n.h < STEP) { best = n.k; break }
    for (let u = -1; u < 2; u++) for (let v = -1; v < 2; v++) if (u || v) { const i = n.i + u, j = n.j + v, X = p.x + i * STEP, Y = p.y + j * STEP, g = n.g + Math.hypot(u, v) * STEP, L = cell.get(KEY(i, j)), o = L?.find(o => Math.abs(o.z - n.z) < 1.2); if (o) { if (!o.no && g < o.g - 1e-4 && !o.done) { o.g = g; o.from = n.k; put([g + o.h * 1.05, o.k]) } continue }
      const f = floor(X, Y, n.z), at = f === null ? null : fits(X, Y, f) ? { x: X, y: Y, z: f } : beside(X, Y, f); if (!at) { const e = { no: 1, z: n.z }; L ? L.push(e) : cell.set(KEY(i, j), [e]); continue }
      if (Math.hypot(at.x - n.x, at.y - n.y) > 1.4) continue   // two places this near each other have no wall between them, for each keeps .74 ft away from it
      add({ x: at.x, y: at.y, z: at.z, g, from: n.k }, i, j) } }
  if (!best) return null; const out = []; for (let n = N[best]; n.from >= 0; n = N[n.from]) out.push({ x: n.x, y: n.y, z: n.z }); return out.reverse()
}
// the same, inside a space the visitor is not in yet
export const feelIn = (s, p, x, y, z) => asIn(s, () => feel(p, x, y, z))
