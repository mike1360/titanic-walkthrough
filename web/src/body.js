// The visitor's body. A rounded column pushed out of whatever it touches, with feet that follow the real floor, treads, tops and roofs.
import * as THREE from 'three'; import { FT } from './world.js'
export const EYE = 5.35, STAND = 5.75, LOW = 2.1, LO = 1.15, RAD = .74, DOWN = .98, DROP = 4.7, SWIM = 4.5, WADE = 4.25, FLOAT = .5, SW = 1.3
let M = [], own = [], W = null, inside = () => true, sill = () => null
const a = new THREE.Vector3(), b = new THREE.Vector3(), tp = new THREE.Vector3(), cp = new THREE.Vector3(), d = new THREE.Vector3(), box = new THREE.Box3(), seg = new THREE.Line3(), ray = new THREE.Ray(), hit = new THREE.Vector3(), inv = new WeakMap()
const limb = o => { if (!inv.has(o)) { const e = o.matrixWorld.elements; inv.set(o, { o, bvh: o.geometry.boundsTree, inv: o.matrixWorld.clone().invert(), k: Math.hypot(e[0], e[1], e[2]), c: 1, s: 0, lid: !!o.userData.hatch }) } return inv.get(o) }
// shut: the covers over openings between decks that lead to nothing yet (join.js)
const bodies = s => s.shut?.length || s.bars ? s.col.concat(s.shut || [], s.bars || []) : s.col   // bars: the lifts' gates and cages (lifts.js)
export function setBody(sp, bounds, step) {
  M = own = bodies(sp).map(limb); gaps = []; sill = step || (() => null)
  const w = sp.J?.water; W = w ? { z: w.z, x0: w.rect[0], x1: w.rect[1], y0: w.rect[2], y1: w.rect[3] } : null; inside = bounds || (() => true)
}
// for a moment, as if the visitor stood in another space
export function asIn(sp, f) { const k = [M, own, W, inside, sill, gaps]; setBody(sp); try { return f() } finally { [M, own, W, inside, sill, gaps] = k } }
// near a doorway, the walls and floors of the space beyond count as well, but not the black casing that some rooms have behind their walls. list: [space, the way from this frame to its own]
export const lean = (sp, list) => { own = bodies(sp).map(limb); M = list.length ? own.concat(...list.map(([sp, T]) => bodies(sp).filter(o => o.userData.mat !== 'dark').map(o => { const m = limb(o); return { ...m, inv: m.inv.clone().multiply(T.M), out: null, c: T.c, s: T.s } }))) : own }
// doorways into spaces that are there: nothing standing in the opening itself is in the way
let gaps = []; export const clear = l => { gaps = l }
const free = (x, y, z) => gaps.some(w => { const a = x - w.c[0], b = y - w.c[1]; return Math.abs(a * w.u[0] + b * w.u[1]) < w.w / 2 - .06 && a * w.n[0] + b * w.n[1] < .7 + (w.face || 0) && a * w.n[0] + b * w.n[1] > -w.off * 2 - .7 && z > w.c[2] + .15 && z < w.c[2] + w.h })
export const water = () => W
export const inPool = (x, y) => !!W && x > W.x0 && x < W.x1 && y > W.y0 && y < W.y1
// push a column (feet) out of the walls; q is [x, y], changed in place. Returns how deep it is still stuck
function push(q, z, lo, hi, rad, passes = 5) {
  let left = 0; const r0 = rad * FT, y0 = (z + lo + rad) * FT, y1 = Math.max(y0, (z + hi - rad) * FT)
  for (let n = 0; n < passes; n++) { left = 0
    for (const m of M) {
      const r = r0 / m.k; seg.start.set(q[0] * FT, y0, -q[1] * FT).applyMatrix4(m.inv); seg.end.set(q[0] * FT, y1, -q[1] * FT).applyMatrix4(m.inv); box.makeEmpty().expandByPoint(seg.start).expandByPoint(seg.end).expandByScalar(r)
      let X = 0, Y = 0
      m.bvh.shapecast({ intersectsBounds: B => B.intersectsBox(box), intersectsTriangle: t => {
        const l = t.closestPointToSegment(seg, tp, cp); if (l >= r) return false; if (gaps.length && (hit.copy(tp).applyMatrix4(m.out ??= m.inv.clone().invert()), free(hit.x / FT, -hit.z / FT, hit.y / FT))) return false; d.subVectors(cp, tp); const n_ = Math.hypot(d.x, d.y, d.z); if (n_ < 1e-7) { left = Math.max(left, rad); return false }
        const h = Math.hypot(d.x, d.z) / n_; if (h < .35) return false; const p = r - l, ux = d.x / n_ / h, uz = d.z / n_ / h, g = Math.min(p / h, r); seg.start.x += ux * g; seg.end.x += ux * g; seg.start.z += uz * g; seg.end.z += uz * g; X += ux * g; Y += uz * g; left = Math.max(left, p * m.k / FT); return false } })
      q[0] += (X * m.c - Y * m.s) * m.k / FT; q[1] -= (X * m.s + Y * m.c) * m.k / FT
    }
    if (left < .012) break }
  return left
}
let under = false   // whether what the last look upward or downward met is such a cover
const cast = (x, y, z, up, far) => { let best = far * FT; under = false; ray.direction.set(0, up ? 1 : -1, 0); for (const m of M) { ray.origin.set(x * FT, z * FT, -y * FT).applyMatrix4(m.inv); const h = m.bvh.raycastFirst(ray, THREE.DoubleSide, 0, best / m.k); if (h && h.distance * m.k < best) { best = h.distance * m.k; under = m.lid } } return best / FT }
export const drop = (x, y, top, low) => { const l = cast(x, y, top, false, top - low); return l >= top - low - 1e-4 ? null : top - l }   // first surface under a point
const ring = [[0, 0], [.42, 0], [-.42, 0], [0, .42], [0, -.42]]
export function floor(x, y, z, dn = DOWN, up = LO) { let g = null; for (const [i, j] of ring) { const h = drop(x + i, y + j, z + up, z - dn); if (h !== null && (g === null || h > g)) g = h } return g ?? sill(x, y, z) }
export const head = (x, y, z) => cast(x, y, z + LO, true, 7) + LO
export function fits(x, y, z, min = LOW) { if (!inside(x, y, z)) return false; const h = Math.min(STAND, head(x, y, z) - .1); if (h < min) return false; let q = [x, y]; if (push(q, z, LO, h, RAD, 1) < .03) return true; if (h < 4.7) return false; q = [x, y]; return push(q, z, LO, 4.6, RAD, 1) < .03 }
// the nearest place beside a point just inside a wall, at most .34 ft off: a narrow lobby may have no free point on a grid. null if there is none
export function beside(x, y, z) { const q = [x, y], h = Math.min(STAND, head(x, y, z) - .1); if (h < LOW || push(q, z, LO, h, RAD + .01) > .03 || Math.hypot(q[0] - x, q[1] - y) > .34) return null; const f = floor(q[0], q[1], z); return f !== null && Math.abs(f - z) < .3 && fits(q[0], q[1], f) ? { x: q[0], y: q[1], z: f } : null }
export function swims(x, y, eye) { if (!inPool(x, y)) return false; const q = [x, y]; return push(q, eye - SW, 0, 1.75, .7, 1) < .03 }
let was = 0   // how stuck we were, so that nobody is ever trapped
// walk by (dx,dy); returns the distance covered. me.z follows the floor
export function walk(me, dx, dy, air) {
  const len = Math.hypot(dx, dy), n = Math.ceil(len / .2); let done = 0
  for (let i = 0; i < n; i++) {
    const q = [me.x + dx / n, me.y + dy / n], top = head(me.x, me.y, me.z), h = Math.max(LOW, Math.min(STAND, top - .1)); let left = push(q, me.z, LO, h, RAD), low = 0
    // a beam or a panel over the way, as at the foot of the stairs: if stooping a little gets one past it, stoop. Tables are too low for that
    const gain = r => ((r[0] - me.x) * dx + (r[1] - me.y) * dy) / len; if (h > 4.4 && gain(q) < len / n * .6) for (const k of [5.1, 4.6, 4.2, 3.8]) { if (k > h) continue; const r = [me.x + dx / n, me.y + dy / n], l = push(r, me.z, LO, k, RAD); if (l < .05 && gain(r) > gain(q) + len / n * .3) { q[0] = r[0]; q[1] = r[1]; left = l; low = k; break } }
    me.low = low; if (left > .05 && left > was - .004) { was = Math.max(left, .05); break }
    let g = floor(q[0], q[1], me.z); if (!inside(q[0], q[1], g ?? me.z)) break
    // up a stair that is closed above: a little stooped, and no farther
    if (g !== null && !air) { const hh = head(q[0], q[1], g); if (hh < (under ? Math.min(4.6, top - .01) : LOW)) break; me.z = g } else if (g === null && !air) { const f = floor(q[0], q[1], me.z, DROP, 0); if (f === null && !(inPool(q[0], q[1]))) break; me.x = q[0]; me.y = q[1]; me.air = true; me.vz = 0; return done + len / n }
    was = left; done += Math.hypot(q[0] - me.x, q[1] - me.y); me.x = q[0]; me.y = q[1] }
  return done
}
export function swim(me, dx, dy, eye) { const len = Math.hypot(dx, dy), n = Math.ceil(len / .2); let done = 0; for (let i = 0; i < n; i++) { const q = [me.x + dx / n, me.y + dy / n]; if (push(q, eye - SW, 0, 1.75, .7) > .05 || !inPool(q[0], q[1])) break; done += Math.hypot(q[0] - me.x, q[1] - me.y); me.x = q[0]; me.y = q[1] } return done }
export const deep = (x, y) => { if (!inPool(x, y)) return 0; const g = drop(x, y, W.z + .02, W.z - 20); return g === null ? 9 : W.z - g }
// somewhere to scramble to: onto a ledge, over a rail, out of the water
export function ledge(x, y, z, ux, uy, wet, far = 3.4) {
  const up = wet ? W.z + 2.6 : z + 4.35, base = wet ? W.z - .3 : z
  for (let l = .8; l <= far; l += .3) { const X = x + ux * l, Y = y + uy * l; const g = drop(X, Y, up, base - (l > 1.8 ? DROP : LO)); if (g === null || (wet && g < base)) continue; if (!wet && Math.abs(g - z) < LO && l < 1.7) continue; const gg = floor(X, Y, g, .3, .5); if (gg === null || !fits(X, Y, gg)) continue
    const t = Math.max(base, gg) + 1.9; let clear = true; for (const m of M) { ahead(m, ux, uy); ray.origin.set(x * FT, t * FT, -y * FT).applyMatrix4(m.inv); if (m.bvh.raycastFirst(ray, THREE.DoubleSide, 0, l * FT / m.k)) { clear = false; break } } if (clear || (!wet && gg - z < LO && l > 1.7 && over(x, y, z, ux, uy, l))) return { x: X, y: Y, z: gg, l } }
  return null
}
// a level ray, in the frame of a space that may lie turned
const ahead = (m, ux, uy) => ray.direction.set(ux * m.c - uy * m.s, 0, -(ux * m.s + uy * m.c))
const over = (x, y, z, ux, uy, l) => { const t = z + 4.2; for (const m of M) { ahead(m, ux, uy); ray.origin.set(x * FT, t * FT, -y * FT).applyMatrix4(m.inv); if (m.bvh.raycastFirst(ray, THREE.DoubleSide, 0, l * FT / m.k)) return false } return true }
