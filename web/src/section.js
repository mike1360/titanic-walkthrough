// A stretch of ordinary deck: up to 150 cabins, passages and stores in one file. Each mesh is cut into one piece for each room, and only the rooms that can be seen through open doors are drawn.
import * as THREE from 'three'; import { FT } from './world.js'
const P = [0, 1, 2, 3, 4, 5].map(() => new THREE.Vector4()), NEAR = .06
// the part of the picture an upright opening leaves free, as [left, bottom, right, top] from -1 to 1. pv: projection × view; eye in feet; x, y: its middle; u: along it; z0 to z1. Gives rect itself when the eye stands in the opening, null when none of it is in view
export function opening(pv, eye, x, y, u, w, z0, z1, rect, near = 1) {
  const dx = eye[0] - x, dy = eye[1] - y; if (Math.abs(dx * u[1] - dy * u[0]) < near && Math.abs(dx * u[0] + dy * u[1]) < w / 2 + near && eye[2] > z0 - 1 && eye[2] < z1 + 1) return rect
  let i = 0; for (const [s, z] of [[-1, z0], [1, z0], [1, z1], [-1, z1]]) P[i++].set((x + u[0] * s * w / 2) * FT, z * FT, -(y + u[1] * s * w / 2) * FT, 1).applyMatrix4(pv); return bounds(P, 4, rect)
}
// what a flat outline covers of the picture, cut off where it passes behind the eye
export function bounds(p, n, rect) {
  let a = 9e9, b = 9e9, c = -9e9, d = -9e9; const put = (x, y, w) => { x /= w; y /= w; if (x < a) a = x; if (x > c) c = x; if (y < b) b = y; if (y > d) d = y }
  for (let i = 0; i < n; i++) { const q = p[i], r = p[(i + 1) % n]; if (q.w > NEAR) put(q.x, q.y, q.w); if (q.w > NEAR !== r.w > NEAR) { const t = (NEAR - q.w) / (r.w - q.w); put(q.x + (r.x - q.x) * t, q.y + (r.y - q.y) * t, NEAR) } }
  a = Math.max(a, rect[0]); b = Math.max(b, rect[1]); c = Math.min(c, rect[2]); d = Math.min(d, rect[3]); return c > a && d > b ? [a, b, c, d] : null
}
const holds = (o, r) => o[0] <= r[0] + 1e-4 && o[1] <= r[1] + 1e-4 && o[2] >= r[2] - 1e-4 && o[3] >= r[3] - 1e-4
export const both = (o, r) => o ? [Math.min(o[0], r[0]), Math.min(o[1], r[1]), Math.max(o[2], r[2]), Math.max(o[3], r[3])] : r
// what a room is called on the screen: "C-62, first class", "Third class cabin, four berths", "Scotland Road"
const CLASS = { F: 'first class', S: 'second class', T: 'third class' }, MANY = ['', 'one berth', 'two berths', 'three berths', 'four berths', 'five berths', 'six berths', 'seven berths', 'eight berths', 'nine berths', 'ten berths'], WHO = { ladies: 'ladies', women: 'women', gents: 'gentlemen', men: 'men' }
export function title(r, deck) {
  if (!r) return ''; const t = String(r.name || '').replace(/'/g, '’'), n = String(r.n || ''), c = /^([FST])(\d+)$/.exec(r.k || ''), who = WHO[/^[a-z]+/.exec(n)?.[0]]
  if (/^\d+[A-Z]?$/.test(n)) { const id = `${deck}-${n}`; return `${id}, ${t.split(id + ', ')[1] || (c && CLASS[c[1]]) || t.charAt(0).toLowerCase() + t.slice(1)}` }
  if (c) { const b = MANY[c[2]] || c[2] + ' berths'; return t.endsWith(b) ? t : `${t}, ${b}` }
  const s = t.replace(/, (?!\d).*$/, ''); return who && !s.toLowerCase().includes(who) ? `${s}, ${who}` : s   // no more than the first part of a long description
}
const area = p => { let a = 0; for (let i = 0; i < p.length; i++) { const [x, y] = p[i], [u, v] = p[(i + 1) % p.length]; a += x * v - u * y } return Math.abs(a / 2) }
export function rooms(J) {
  const list = J.rooms.map(r => { const xs = r.p.map(q => q[0]), ys = r.p.map(q => q[1]), z = r.z || 0; return { ...r, z, h: r.h || 8, rings: [r.p, ...(r.holes || [])], x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys), doors: [] } }), by = new Map(list.map(r => [r.r, r]))
  const doors = J.doors || [], many = 1 + Math.max(0, ...list.map(r => r.r), ...doors.map(d => d.r), ...Object.values(J.inst || {}).flat().map(p => p[7] || 0)), room = new Map(); for (const d of doors) for (const g of [d.a, d.b]) { by.get(g)?.doors.push(d); if (!room.has(d.r) && by.has(g)) room.set(d.r, by.get(g)) }
  const of = g => by.get(g) || room.get(g), env = g => Math.min(of(g)?.env ?? 0, J.probes.length - 1)
  // the walls of every room, for its reflections. Rooms that share a recording stand in the same place within their own walls. Passages that turn corners go without
  const data = new Float32Array(many * 12), boxes = { value: new THREE.DataTexture(data, 3, many, THREE.RGBAFormat, THREE.FloatType) }; boxes.value.needsUpdate = true
  const inside = (r, x, y) => { if (x < r.x0 || x > r.x1 || y < r.y0 || y > r.y1) return false; let k = false; for (const p of r.rings) for (let i = 0, j = p.length - 1; i < p.length; j = i++) if (p[i][1] > y !== p[j][1] > y && x < (p[j][0] - p[i][0]) * (y - p[i][1]) / (p[j][1] - p[i][1]) + p[i][0]) k = !k; return k }
  const edge = (r, x, y) => { let d = 1e9; for (const p of r.rings) for (let i = 0; i < p.length; i++) { const [a, b] = p[i], [c, e] = p[(i + 1) % p.length], l = (c - a) ** 2 + (e - b) ** 2 || 1, t = Math.max(0, Math.min(1, ((x - a) * (c - a) + (y - b) * (e - b)) / l)); d = Math.min(d, Math.hypot(a + (c - a) * t - x, b + (e - b) * t - y)) } return d }
  const level = (r, z) => z > r.z - 3 && z < r.z + r.h + 1
  // the room a place is in. last: where the visitor was, looked at first; between two rooms, in a doorway, it stays
  const at = (x, y, z, last) => { const ok = r => level(r, z) && inside(r, x, y); if (last && ok(last)) return last; if (last) for (const d of last.doors) { const r = by.get(d.a === last.r ? d.b : d.a); if (r && ok(r)) return r } const r = list.find(ok); if (r) return r; if (last && edge(last, x, y) < 2) return last; let b = null, bd = 1e9; for (const r of list) { if (!level(r, z)) continue; const d = edge(r, x, y); if (d < bd) { bd = d; b = r } } return b || last || list[0] }
  J.probes.forEach((p, e) => { const c = at(p[0], p[1], p[2] - 4); for (const [g, r] of [...by, ...room]) { if (env(g) !== e) continue; const k = g * 12, t = [(p[0] - c.x0) / (c.x1 - c.x0), (p[1] - c.y0) / (c.y1 - c.y0), (p[2] - c.z) / c.h], full = area(r.p) > .8 * (r.x1 - r.x0) * (r.y1 - r.y0) && !(r.holes?.length); data.set([r.x0 * FT, r.z * FT, -r.y1 * FT, J.lum ? .4 / Math.max(J.lum[e], .012) : 1, r.x1 * FT, (r.z + r.h) * FT, -r.y0 * FT, 0, (r.x0 + t[0] * (r.x1 - r.x0)) * FT, (r.z + t[2] * r.h) * FT, -(r.y0 + t[1] * (r.y1 - r.y0)) * FT, full ? 1 : 0], k) } })
  const groups = new Map(), box = g => groups.get(g) || (() => { const o = new THREE.Group(); o.userData.g = g; o.visible = false; o.matrixAutoUpdate = false; groups.set(g, o); return o })()
  const me = { list, by, env, boxes, groups, at, inside, shown: new Set(), here: null,
    label: r => title(r, J.deck),
    // a place in this room: the given one, or, where a wall stands by now, the nearest with some space round it
    into: (r, p) => { if (inside(r, p[0], p[1]) && edge(r, p[0], p[1]) > .2) return p; let b = p, bd = 1e9; for (let i = -16; i <= 16; i++) for (let j = -16; j <= 16; j++) { const x = p[0] + i / 2, y = p[1] + j / 2, d = Math.hypot(i, j); if (d < bd && inside(r, x, y) && edge(r, x, y) > .9) { bd = d; b = [x, y, p[2]] } } return b },
    // one room's share of a mesh: the same corners, its own run of triangles
    piece(q, o, m) { const g = new THREE.BufferGeometry(), a = o.geometry; for (const k in a.attributes) g.setAttribute(k, a.attributes[k]); g.setIndex(a.index); g.setDrawRange(q.start, q.count); g.boundingBox = new THREE.Box3(new THREE.Vector3(...q.min), new THREE.Vector3(...q.max)); g.boundingSphere = g.boundingBox.getBoundingSphere(new THREE.Sphere()); const e = new THREE.Mesh(g, m); e.matrixAutoUpdate = false; e.matrix.copy(o.matrixWorld); e.userData.mat = o.userData.mat; box(q.r).add(e); return e },
    settle(s) { me.s = s },
    near: (g, open) => { if (!open) return me.shown.has(g); if (open.has(g)) return true; const r = room.get(g); return !!r && open.has(r.r) },   // whether a thing of this draw group is in the picture
    // which rooms show. starts: [room, part of the picture]. From each, on through every door that stands open, with a narrower view each time
    see(pv, eye, starts) {
      const seen = new Map(); let steps = 0
      const go = (r, rect, from, deep) => { const o = seen.get(r.r); if (o && holds(o, rect)) return; seen.set(r.r, both(o, rect)); if (deep > 9 || ++steps > 300) return; for (const d of r.doors) { if (d === from) continue; const to = by.get(d.a === r.r ? d.b : d.a); if (!to || to === r || (d.leaf && !d.leaf.shows(eye))) continue; const q = opening(pv, eye, d.x, d.y, d.u, d.w + .3, (d.z ?? r.z) - .1, (d.z ?? r.z) + d.h + .2, rect); if (q) go(to, q, d, deep + 1) } }
      for (const [r, rect] of starts) if (r) go(r, rect, null, 0); return seen
    },
    // show just these rooms, with their doors and what stands in them
    set(seen) { const now = new Set(seen.keys()); for (const g of seen.keys()) for (const d of by.get(g).doors) now.add(d.r); if (now.size === me.shown.size && [...now].every(g => me.shown.has(g))) return; for (const g of me.shown) if (!now.has(g) && groups.has(g)) groups.get(g).visible = false; for (const g of now) if (groups.has(g)) groups.get(g).visible = true; me.shown = now; me.lit = null; me.s.stir = true },
    lamps: s => me.lit ??= s.lamps.filter(p => me.shown.has(p.room)) }
  return me
}
