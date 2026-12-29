// Doors that open by themselves as the visitor comes near, and close again behind. A leaf is one placing of a repeated shape: only its matrix turns.
import * as THREE from 'three'; import { FT } from './world.js'; import { MeshBVH } from 'three-mesh-bvh'; import { gain } from './look.js'
const OPEN = 4.5, SHUT = 7, WIDE = 95 * Math.PI / 180
const far = (a, b, c, d) => Math.hypot(a - c, b - d)
// gather the leaves that stand in one doorway: both halves of a double door, or the wood and the glass of one leaf
export function hinge(s) {
  s.doors = []; const J = s.J; if (!J || !s.place) return
  const leaf = (q, i) => { const p = s.place[q.s]?.[q.i]; if (!p) { console.warn('no such leaf', s.id, q); return null } const a = p.deg * Math.PI / 180, x = p.p.x / FT, y = -p.p.z / FT, w = q.w ?? p.h.box.max.x / FT; return { p, t: q.t || 1, sl: q.sl || 0, stay: q.stay, w, i, x, y, z: p.p.y / FT, dx: Math.cos(a), dy: Math.sin(a), ex: x + Math.cos(a) * w, ey: y + Math.sin(a) * w } }
  const make = (l, more) => { const P = l.flatMap(q => [[q.x, q.y], [q.ex, q.ey]]); let b = [P[0], P[1]], d = 0; for (const p of P) for (const q of P) { const e = far(...p, ...q); if (e > d) { d = e; b = [p, q] } } const o = { leaves: l, ax: b[0][0], ay: b[0][1], bx: b[1][0], by: b[1][1], x: (b[0][0] + b[1][0]) / 2, y: (b[0][1] + b[1][1]) / 2, w: d, z: l[0].z, glass: l.some(q => q.p.h.glass), stay: l.some(q => q.stay), a: 0, v: 0, open: false, way: null, ...more }; o.shows = eye => !o.off && (o.a > .004 || (o.glass && far(eye[0], eye[1], o.x, o.y) < 40)) || !!o.off; s.doors.push(o); return o }
  const L = (J.swing || []).map(leaf), free = new Set(L.filter(Boolean)); for (const d of J.doors || []) { const l = (d.sw || []).map(i => L[i]).filter(Boolean); if (l.length) { l.forEach(q => free.delete(q)); d.leaf = make(l) } }
  const pair = (p, q) => Math.abs(p.z - q.z) < .5 && (far(p.ex, p.ey, q.ex, q.ey) < .35 || (far(p.x, p.y, q.x, q.y) < .3 && p.dx * q.dx + p.dy * q.dy > .9))
  for (const p of free) { free.delete(p); const l = [p]; for (let i = 0; i < l.length; i++) for (const q of free) if (pair(l[i], q)) { free.delete(q); l.push(q) } make(l) }
  // plain leaves that stand in for the next room's door until it is there. If it has none of its own, they become the door (join.js)
  const pairs = new Map(); for (const q of J.standins || []) { const l = leaf(q), k = q.x === undefined ? q : q.x + ',' + q.y + ',' + (l?.z || 0); if (l) pairs.has(k) ? pairs.get(k)[1].push(l) : pairs.set(k, [q, [l]]) } for (const [q, l] of pairs.values()) make(l, { standin: true, x: q.x ?? l[0].x, y: q.y ?? l[0].y })
}
// sl: a leaf that slides back into the wall by so many feet instead
// an open leaf stands in the room it swings into, so its outer side, lit by the passage while it is shut, takes that room's light
const relight = (l, a) => { const p = l.p; if (!p.b || l.sl) return; l.f ??= [p.c.r, p.c.g, p.c.b]; l.b ??= l.f.map((v, i) => v * p.b[i]); const k = a * a * (3 - 2 * a) * .92, mix = (u, w) => u.map((v, i) => v + (w[i] - v) * k), f = l.t > 0 ? mix(l.f, l.b) : l.f, b = l.t > 0 ? l.b : mix(l.b, l.f); p.c.setRGB(...f); p.b = b.map((v, i) => v / Math.max(f[i], .01)) }
const turn = (s, l, a) => { relight(l, Math.max(0, Math.min(1, a))); const p = l.p, r = p.deg * Math.PI / 180, d = l.sl * a * FT; if (l.sl) p.m.makeRotationY(r).setPosition(p.p.x - Math.cos(r) * d, p.p.y, p.p.z + Math.sin(r) * d); else p.m.makeRotationY(r + l.t * WIDE * a).setPosition(p.p); p.s.center.copy(p.h.mid).applyMatrix4(p.m); s.stir = true }
const gap = (d, x, y) => { const u = d.bx - d.ax, v = d.by - d.ay, l = u * u + v * v || 1, t = Math.max(0, Math.min(1, ((x - d.ax) * u + (y - d.ay) * v) / l)); return far(x, y, d.ax + u * t, d.ay + v * t) }
// f: the visitor's feet in this space's frame; pace: how fast they are going, for a runner needs a door sooner; may: whether what lies behind is there to be seen
export function swing(s, f, pace, dt, calm, may) {
  const reach = OPEN + Math.max(0, pace - 6) * .5; for (const d of s.doors) {
    if (d.off) continue; const near = f && Math.abs(f[2] - d.z) < 4.5 ? gap(d, f[0], f[1]) : 1e3; d.open = (d.stay || near < (d.open ? SHUT : reach)) && may(d);   // stay: it stands open, as in the photograph of the room
    const to = d.open ? 1 : 0; if (d.a === to && !d.v) continue
    if (calm || near > 60) { d.a = to; d.v = 0 } else { const w = d.open ? 7 : 3.6, x = d.a - to, k = (d.v + w * x) * dt, e = Math.exp(-w * dt); d.a = to + (x + k) * e; d.v = (d.v - w * k) * e; if (Math.abs(d.a - to) < .002 && Math.abs(d.v) < .02) { d.a = to; d.v = 0 } }   // a spring with just enough drag never swings past
    for (const l of d.leaves) turn(s, l, d.a) }
}
export const hide = (s, d, v) => { if (!!d.off === v) return; d.off = v; for (const l of d.leaves) l.p.off = v; s.stir = true }
// Some leaves have a strip of paint wound the wrong way round. It faces into the leaf, and was lit there: black, or not seen at all. It is turned to face outward and takes the light of the paint nearest to it on that side
function right(list, mid, T) {
  const good = [], bad = []; for (const g of list) { const p = g.attributes.position, n = g.attributes.normal, c = g.attributes.color, ix = g.index; if (!ix || !n || !c) continue; const turned = new Set(), fine = new Set()
    for (let i = 0; i < ix.count; i += 3) { const [a, b, d] = [ix.getX(i), ix.getX(i + 1), ix.getX(i + 2)], z = (p.getZ(a) + p.getZ(b) + p.getZ(d)) / 3 - mid, ux = p.getX(b) - p.getX(a), uy = p.getY(b) - p.getY(a), uz = p.getZ(b) - p.getZ(a), vx = p.getX(d) - p.getX(a), vy = p.getY(d) - p.getY(a), vz = p.getZ(d) - p.getZ(a), nz = ux * vy - uy * vx, l = Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, nz); if (Math.abs(nz) < l * .95 || Math.abs(z) < T * .5 || l === 0) continue
      if (nz * z > 0) for (const q of [a, b, d]) fine.add(q); else if (Math.abs(z) < T * 1.3) { ix.setX(i + 1, d); ix.setX(i + 2, b); for (const q of [a, b, d]) turned.add(q) } }
    for (const i of fine) if (!turned.has(i)) good.push([p.getX(i), p.getY(i), Math.sign(p.getZ(i) - mid), c.getX(i), c.getY(i), c.getZ(i)]); for (const i of turned) { n.setXYZ(i, 0, 0, Math.sign(p.getZ(i) - mid)); bad.push([c, i, p.getX(i), p.getY(i), Math.sign(p.getZ(i) - mid)]) } }
  for (const [c, i, x, y, side] of bad) { const t = [0, 0, 0]; let k = 0; for (const q of good) { if (q[2] !== side) continue; const w = 1 / ((q[0] - x) ** 2 + (q[1] - y) ** 2 + 1e-4) ** 2; k += w; for (let j = 0; j < 3; j++) t[j] += q[3 + j] * w } if (k) c.setXYZ(i, t[0] / k, t[1] / k, t[2] / k) }
}
// A leaf is lit where it hangs, shut, so the side that faces away from its own room is black. That side takes the light of the other, spread evenly. list: the shapes that make up one leaf
// inner: for the two halves of a double door, which show one side each: the side that faces the room (1 or -1) lights both
export function bothSides(list, inner) {
  const W = 5, H = 10, b = new THREE.Box3(), S = [0, 0], N = [0, 0]; for (const g of list) b.union(g.boundingBox); const mid = (b.min.z + b.max.z) / 2; right(list, mid, .019); const cell = (x, y) => [Math.max(0, Math.min(W - 1, (x - b.min.x) / (b.max.x - b.min.x) * W - .5)), Math.max(0, Math.min(H - 1, (y - b.min.y) / (b.max.y - b.min.y) * H - .5))]
  const L = list.filter(g => g.attributes.color && g.attributes.normal), each = f => { for (const g of L) { const p = g.attributes.position, n = g.attributes.normal, c = g.attributes.color; for (let i = 0; i < p.count; i++) f(p.getX(i), p.getY(i), p.getZ(i), n.getZ(i), c, i) } }
  each((x, y, z, n, c, i) => { if (Math.abs(n) > .6) { const k = n > 0 ? 1 : 0; S[k] += c.getX(i) ** 2 + c.getY(i) ** 2 + c.getZ(i) ** 2; N[k]++ } }); if (!N[0] || !N[1]) return; const l = [S[0] / N[0], S[1] / N[1]], dark = inner ? inner > 0 ? 0 : 1 : l[0] < l[1] ? 0 : 1
  // the narrow edges lay against the frame when the leaf was lit, so they are black. They take a part of the light of its better side
  const M = [0, 0, 0]; each((x, y, z, n, c, i) => { if (Math.abs(n) > .6 && (n > 0 ? 1 : 0) !== dark) for (let k = 0; k < 3; k++) M[k] += c.getComponent(i, k) ** 2 / N[1 - dark] }); const full = M[0] + M[1] + M[2]; each((x, y, z, n, c, i) => { if (Math.abs(n) < .35 && c.getX(i) ** 2 + c.getY(i) ** 2 + c.getZ(i) ** 2 < full * .3) c.setXYZ(i, ...M.map(v => Math.sqrt(v * .55))) })
  if (!inner) if (l[dark] > .013 || l[dark] > l[1 - dark] * .2) return   // dim, but lit: it faces a room of its own
  const G = Array.from({ length: W * H }, () => [0, 0, 0, 0]), all = [0, 0, 0, 0]; each((x, y, z, n, c, i) => { if (Math.abs(n) < .6 || (n > 0 ? 1 : 0) === dark) return; const [u, v] = cell(x, y), q = G[Math.round(v) * W + Math.round(u)], r = [c.getX(i) ** 2, c.getY(i) ** 2, c.getZ(i) ** 2, 1]; for (let k = 0; k < 4; k++) { q[k] += r[k]; all[k] += r[k] } })
  const at = (i, j) => { const q = G[j * W + i], e = 3; return [0, 1, 2].map(k => (q[k] + e * all[k] / all[3]) / (q[3] + e)) }   // little known places lean on the average
  each((x, y, z, n, c, i) => { const face = Math.abs(n) > .35 ? (n > 0 ? 1 : 0) : z > mid ? 1 : 0; if (face !== dark) return; const [u, v] = cell(x, y), a = Math.floor(u), d = Math.floor(v), s = u - a, t = v - d, a2 = Math.min(W - 1, a + 1), d2 = Math.min(H - 1, d + 1), A = at(a, d), B = at(a2, d), C = at(a, d2), D = at(a2, d2), k = Math.abs(n) > .6 ? 1 : .75; c.setXYZ(i, ...[0, 1, 2].map(m => Math.sqrt(k * ((A[m] * (1 - s) + B[m] * s) * (1 - t) + (C[m] * (1 - s) + D[m] * s) * t)))); c.needsUpdate = true })
}
// All leaves of a kind share one shape, lit where the first of them hangs: hung in a dim passage, it left every door of its kind grey. Where the light beside each single door is known (J.sides, from leaves.py), the shape keeps only its own modelling, a little softened, with a middle of 1. The light comes with the placing, one for each side
export function level(list) {
  const L = list.filter(g => g.attributes.color && g.attributes.normal && g.index), S = [[], []], lum = (c, i) => (c.getX(i) ** 2 + c.getY(i) ** 2 + c.getZ(i) ** 2) / 3
  for (const g of L) { const p = g.attributes.position, n = g.attributes.normal, c = g.attributes.color, q = g.index; for (let i = 0; i < q.count; i += 3) { const [a, b, d] = [q.getX(i), q.getX(i + 1), q.getX(i + 2)], z = n.getZ(a); if (Math.abs(z) < .85) continue; S[z > 0 ? 1 : 0].push([(lum(c, a) + lum(c, b) + lum(c, d)) / 3, Math.abs((p.getX(b) - p.getX(a)) * (p.getY(d) - p.getY(a)) - (p.getX(d) - p.getX(a)) * (p.getY(b) - p.getY(a)))]) } }
  const M = S.map(l => { l.sort((a, b) => a[0] - b[0]); const half = l.reduce((t, q) => t + q[1], 0) / 2; let t = 0; for (const q of l) if ((t += q[1]) >= half) return q[0]; return 0 }); if (!M[0]) M[0] = M[1]; if (!M[1]) M[1] = M[0]; if (!M[0]) return
  for (const g of L) { const n = g.attributes.normal, c = g.attributes.color; for (let i = 0; i < c.count; i++) { const z = n.getZ(i), m = z > .35 ? M[1] : z < -.35 ? M[0] : (M[0] + M[1]) / 2, v = Math.sqrt(Math.min(1.5, Math.max(.3, (lum(c, i) / m) ** .6)) / 6); c.setXYZ(i, v, v, v) } c.needsUpdate = true }
}
// ---- a plain white partition for an opening that leads to a part of the ship that is not there yet: stiles, rails and sunk panels, and a knob when it is no wider than a door. It has only the reflections for light, which are yellower than the lamplight on the walls, so its white leans to blue
let paint = null
export function board(w, h) {
  const P = [], N = [], C = [], quad = (a, b, c, d, n, k) => { for (const q of [a, b, c, a, c, d]) { P.push(q[0] * FT, q[2] * FT, -q[1] * FT); N.push(n[0], n[2], -n[1]); C.push(...k) } }, W = [.88, .96, 1.2], D = [.68, .73, .91], n = Math.max(1, Math.round(w / 2.7)), S = Math.min(.32, w / 6), rows = [[.7, h * .46], [h * .46 + .34, h - .36]], X = i => -w / 2 + w * i / n
  const flat = (x0, x1, z0, z1, y, k) => x1 > x0 && z1 > z0 && quad([x0, y, z0], [x1, y, z0], [x1, y, z1], [x0, y, z1], [0, -1, 0], k)
  for (let i = 0; i < n; i++) { const a = X(i), b = X(i + 1); flat(a, a + S, 0, h, 0, W); flat(b - S, b, 0, h, 0, W); let z = 0; for (const [p, q] of rows) { flat(a + S, b - S, z, p, 0, W); const e = .09, x0 = a + S, x1 = b - S, u0 = x0 + e, u1 = x1 - e, v0 = p + e, v1 = q - e, y = .07; quad([x0, 0, p], [x1, 0, p], [u1, y, v0], [u0, y, v0], [0, -.6, .8], W); quad([x1, 0, q], [x0, 0, q], [u0, y, v1], [u1, y, v1], [0, -.6, -.8], D); quad([x0, 0, q], [x0, 0, p], [u0, y, v0], [u0, y, v1], [.8, -.6, 0], D); quad([x1, 0, p], [x1, 0, q], [u1, y, v1], [u1, y, v0], [-.8, -.6, 0], D); flat(u0, u1, v0, v1, y, W); z = q } flat(a + S, b - S, z, h, 0, W) }
  if (w < 6) for (const x of n > 1 ? [X(1) - .2, X(1) + .2] : [w / 2 - .22]) for (let i = 0; i < 6; i++) for (let j = 0; j < 3; j++) { const q = (i, j) => { const a = i * Math.PI / 3, b = j * Math.PI / 6 + .01, r = .085; return [x + Math.cos(a) * Math.sin(b) * r, -.12 + (1 - Math.cos(b)) * .12, 3.3 + Math.sin(a) * Math.sin(b) * r] }, m = q(i + .5, j + .5), k = [m[0] - x, -.6, m[2] - 3.3], l = Math.hypot(...k); quad(q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j + 1), k.map(v => v / l), [.42, .27, .10]) }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); return g
}
// a plain shut door on a wall of the old kind of space that has none drawn. p: the middle of its foot (c), the way it faces (n), width and height
export function face(s, p) {
  if(p.store!=null)return storeDoor(s,p)
  const o = new THREE.Mesh(board(p.w, p.h), gain(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .5 }))), rim = new THREE.Mesh(new THREE.PlaneGeometry((p.w + .16) * FT, (p.h + .08) * FT).translate(0, (p.h + .08) / 2 * FT, -.1 * FT), gain(new THREE.MeshBasicMaterial({ color: new THREE.Color(.02, .019, .018) })))
  o.receiveShadow = true; o.add(rim); o.matrixAutoUpdate = false; o.matrix.set(-p.n[1], 0, p.n[0], p.c[0] * FT, 0, 1, 0, p.c[2] * FT, -p.n[0], 0, -p.n[1], -p.c[1] * FT, 0, 0, 0, 1); s.group.add(o); o.updateMatrixWorld(true); return o
}
// the colour of the leaf that hangs on the far side of a doorway: set by join.js
export const dye = {}
// one for each doorway that has neither a leaf nor a stand-in of its own. Shown only while there is nothing behind it (join.js)
export function plugs(s, list) {
  s.hatch = list.map(p => { if (!p.n[2]) return null; const g = new THREE.PlaneGeometry((p.w + 1.4) * FT, (p.h + 1.4) * FT).applyMatrix4(new THREE.Matrix4().set(-p.u[1], p.u[0], 0, p.c[0] * FT, 0, 0, 1, (p.c[2] - p.n[2] * .03) * FT, -p.u[0], -p.u[1], 0, -p.c[1] * FT, 0, 0, 0, 1)), o = new THREE.Mesh(g); o.userData.hatch = true; g.boundsTree = new MeshBVH(g); return o })   // solid, but not drawn: nobody walks up through a closed opening
  const lay = (o, p, d) => { o.matrixAutoUpdate = false; if (p.n[2]) o.matrix.set(-p.u[1], p.u[0], 0, (p.c[0] - p.u[0] * p.h / 2) * FT, 0, 0, 1, (p.c[2] - p.n[2] * .03) * FT, -p.u[0], -p.u[1], 0, -(p.c[1] - p.u[1] * p.h / 2) * FT, 0, 0, 0, 1); else o.matrix.set(-p.n[1], 0, p.n[0], (p.c[0] - p.n[0] * d) * FT, 0, 1, 0, p.c[2] * FT, -p.n[0], 0, -p.n[1], -(p.c[1] - p.n[1] * d) * FT, 0, 0, 0, 1); o.visible = false; (s.rooms?.groups.get(p.r) || s.group).add(o); return o }
  // behind a leaf of its own, darkness, so that neither its glass nor a gap shows the open sea. It goes as soon as the space beyond is drawn there. One looks down under the leaf, so a strip just below the floor closes it off there (sill: how far that reaches into the room). It must not hang lower, or it shows under the ceiling of the deck below
  const dark = (w, z0, z1, sill) => { const x = w / 2, y = -.04, g = new THREE.BufferGeometry(), P = [-x, z0, 0, x, z0, 0, x, z1, 0, -x, z0, 0, x, z1, 0, -x, z1, 0]; if (sill) P.push(-x, y, sill, x, y, sill, x, y, 0, -x, y, sill, x, y, 0, -x, y, 0); g.setAttribute('position', new THREE.Float32BufferAttribute(P.map(q => q * FT), 3)); return new THREE.Mesh(g, gain(new THREE.MeshBasicMaterial({ color: new THREE.Color(.012, .010, .008) }))) }
  // where the leaf belongs to the space beyond, the darkness is set inside that leaf as soon as it is known (join.js), so that nothing shows between the leaf and its frame
  const own = p => p.dark || s.doors.some(d => far(d.x, d.y, p.c[0], p.c[1]) < 2 && Math.abs(d.z - p.c[2]) < 1.5)
  s.backs = list.map(p => { const mine = !p.n[2] && own(p); if (p.n[2] || (!mine && p.k !== 'door')) return null; const o = lay(dark(p.w + 1.1, -.5, p.h + 1, .75), p, .27); if (!mine) o.userData.loose = d => { o.matrix.elements[12] = (p.c[0] - p.n[0] * d) * FT; o.matrix.elements[14] = -(p.c[1] - p.n[1] * d) * FT; o.updateMatrixWorld(true) }; return o })
  return s.plugs = list.map((p, i) => { if (s.backs[i] && !s.backs[i].userData.loose) return null
    const m = gain(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .5, side: THREE.DoubleSide })); if (s.rooms) { m.envMap = s.envs[s.rooms.env(p.r ?? s.rooms.at(p.c[0] + p.n[0], p.c[1] + p.n[1], p.c[2]).r)]; m.envMapIntensity = 1.05 }
    const t = dye.of?.(s.id, p); if (t) m.color.setRGB(...t.map(v => Math.min(1, v * 1.12)))   // in the colour of the real leaf, which hangs in the room beyond
    const o = new THREE.Mesh(board(p.w + .04, p.h + .02), m), b = p.n[2] ? dark(p.w + 1.1, -.5, p.h + .5) : dark(p.w + 1.1, -.5, p.h + (p.k === 'open' ? .3 : 1), .75); b.position.z = -.3 * FT; o.add(b); return lay(o, p, p.k === 'open' ? 0 : .06) })
}

// The two stores behind the after well have plain steel exterior leaves.
// Deck groups have baked vertex light only. Shade the return side from the
// store's lamp now, including the jamb recess, dogs, hinge straps and bolts.
function storeDoor(s,p){
  const o=new THREE.Group()
  o.userData.steelLeaf=true
  const w=p.w,h=p.h
  const part=(g,x,y,z,tint)=>{
    const pos=g.attributes.position,no=g.attributes.normal,C=[]
    const warm=new THREE.Color(tint)
    for(let i=0;i<pos.count;i++){
      const v=y+pos.getY(i),u=x+pos.getX(i)
      const l=new THREE.Vector3(-u+.45,8.5-v,3-z).normalize()
      const f=.31+.73*Math.max(0,l.dot(new THREE.Vector3().fromBufferAttribute(no,i)))
      const fall=(.7+.32*v/h)*(1-.13*Math.pow(Math.abs(u),4))
      const grain=.988+.012*Math.cos(v*21.4+u*23)
      C.push(...warm.clone().multiplyScalar(f*fall*grain).toArray())
    }
    g.setAttribute('color',new THREE.Float32BufferAttribute(C,3))
    const q=new THREE.Mesh(g,gain(new THREE.MeshBasicMaterial({vertexColors:true})))
    q.position.set(x,y,z);o.add(q)
  }
  const bar=(x,y,z,a,b,c,color)=>part(new THREE.BoxGeometry(a,b,c,4,6,1),x,y,z,color)
  const paint=0xe4ded1,metal=0x7b7369,bolt=0xb4a58c
  bar(0,h/2,-.085,w+.22,h+.12,.10,0x5b5145)
  bar(0,h/2,0,w-.08,h-.1,.052,paint)
  for(const a of [-1,1])bar(a*(w/2+.044),h/2,.014,.14,h+.16,.18,0xc0b9ac)
  bar(0,h+.055,.014,w+.22,.13,.18,0xc0b9ac)
  for(const y of [.75,3.19,h-.76]){
    bar(-w/2+.29,y,.07,.68,.105,.071,metal)
    part(new THREE.CylinderGeometry(.063,.063,.32,12),-w/2+.01,y,.14,metal)
    for(const a of [.18,.47])part(new THREE.SphereGeometry(.033,9,7),-w/2+a,y,.111,bolt)
    bar(w/2-.18,y,.061,.144,.25,.058,metal)
    part(new THREE.CylinderGeometry(.065,.065,.13,12).rotateX(Math.PI/2),w/2-.18,y,.147,bolt)
    bar(w/2-.015,y,.213,.45,.072,.064,metal)
  }
  o.scale.setScalar(FT)
  o.rotation.y=Math.atan2(p.n[0],-p.n[1])
  o.position.set(p.c[0]*FT,0,-p.c[1]*FT)
  s.rooms.groups.get(p.store).add(o);o.updateMatrixWorld(true)
  return o
}
