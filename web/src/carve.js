// Rooms that were made before their neighbours have a wall, or a painted door, where the way through should be. This cuts the opening out of them, exactly along its edges, and lines it. What was cut out is kept as a lid, for as long as nothing lies beyond.
import * as THREE from 'three'; import { MeshBVH, acceleratedRaycast } from 'three-mesh-bvh'; import { FT } from './world.js'; import { gain } from './look.js'
const A = new THREE.Matrix4(), cube = new THREE.Box3(new THREE.Vector3(-1, -1, -1), new THREE.Vector3(1, 1, 1)), v = new THREE.Vector3(), ray = new THREE.Raycaster(); ray.firstHitOnly = true; ray.layers.enableAll()
// cut a flat piece in two along sign*x[k] = 1. Each corner is [x, y, z, and its shares of the triangle's three corners]
function part(p, k, sign) {
  const a = [], b = []; for (let i = 0; i < p.length; i++) { const q = p[i], r = p[(i + 1) % p.length], d = sign * q[k] - 1, e = sign * r[k] - 1; (d <= 0 ? a : b).push(q); if (d === 0) b.push(q); if (d * e < 0) { const t = d / (d - e), m = q.map((x, j) => x + (r[j] - x) * t); a.push(m); b.push(m) } } return [a, b]
}
// new small mesh out of pieces of an old one: [corner numbers of the triangle, outline]
function build(o, list) {
  const g = new THREE.BufferGeometry(), src = o.geometry.attributes, at = {}; for (const k in src) at[k] = []
  for (const [tri, p] of list) for (let i = 1; i < p.length - 1; i++) for (const q of [p[0], p[i], p[i + 1]]) for (const k in src) { const s = src[k]; for (let c = 0; c < s.itemSize; c++) at[k].push(q[3] * s.getComponent(tri[0], c) + q[4] * s.getComponent(tri[1], c) + q[5] * s.getComponent(tri[2], c)) }
  for (const k in src) g.setAttribute(k, new THREE.Float32BufferAttribute(at[k], src[k].itemSize)); const e = new THREE.Mesh(g, o.material); e.matrixAutoUpdate = false; e.matrix.copy(o.matrix); e.matrixWorld.copy(o.matrixWorld); e.layers.mask = o.layers.mask; e.renderOrder = o.renderOrder; e.userData.mat = o.userData.mat; return e
}
// everything a straight line meets, near and far faces alike
const line = new THREE.Ray(), inv = new THREE.Matrix4(), q = new THREE.Vector3()
function through(s, from, dir, far) { const o = from.clone(), l = []; for (const m of s.solid) { if (!m.geometry.boundsTree) continue; inv.copy(m.matrixWorld).invert(); line.origin.copy(o).applyMatrix4(inv); line.direction.set(...dir).transformDirection(inv); for (const h of m.geometry.boundsTree.raycast(line, THREE.DoubleSide)) { const t = q.copy(h.point).applyMatrix4(m.matrixWorld).distanceTo(o); if (t < far) l.push(t) } } return l.sort((a, b) => a - b) }
// s: the space; w: the doorway in its frame, n pointing into it
export function carve(s, w) {
  const at = (x, y, z) => v.set((w.c[0] + w.u[0] * x + w.n[0] * y) * FT, (w.c[2] + z) * FT, -(w.c[1] + w.u[1] * x + w.n[1] * y) * FT)
  // how far out the face of the wall lies, felt with rays all round the opening, from the doorway into the room. The first thing met is the wall's back, and what follows close behind it, its face
  const d = []; for (const [x, z] of [[-1, .2], [-1, .5], [-1, .8], [1, .2], [1, .5], [1, .8], [-.5, 1.07], [0, 1.07], [.5, 1.07]]) { const l = through(s, at(x * (w.w / 2 + .45), -.9, z * w.h), [w.n[0], 0, -w.n[1]], 5.3 * FT).map(q => q / FT - .9); if (l.length) d.push(l.filter((q, i) => i === 0 || q - l[0] < .9).at(-1)) }
  d.sort((a, b) => a - b); const mid = d[d.length >> 1], wall = d.length > 5 && d.filter(q => Math.abs(q - mid) < .5).length > 5, face = wall ? mid : 0   // no wall: an open way already
  const y0 = Math.min(-.75, face - .5), y1 = face + .95, z0 = .04, W = w.w / 2, L = new THREE.Group(), out = []; L.matrixAutoUpdate = false
  // from metres to a box that runs from -1 to 1
  const box = (W, y0, y1, z0, h) => new THREE.Matrix4().set(w.u[0] / FT / W, 0, -w.u[1] / FT / W, -(w.c[0] * w.u[0] + w.c[1] * w.u[1]) / W, w.n[0] / FT * 2 / (y1 - y0), 0, -w.n[1] / FT * 2 / (y1 - y0), (-(w.c[0] * w.n[0] + w.c[1] * w.n[1]) - (y0 + y1) / 2) * 2 / (y1 - y0), 0, 2 / FT / (h - z0), 0, (-w.c[2] - (z0 + h) / 2) * 2 / (h - z0), 0, 0, 0, 1)
  const X = box(W, y0, y1, z0, w.h), X2 = box(W + 5, -5, -.3, -1, w.h + 4)   // X2: some rooms are cased in black behind their walls. That goes too, wide enough for a slanting look through the doorway
  const list = []; s.group.traverse(o => { if (o.isMesh && !o.isInstancedMesh && o.geometry.index && o.parent !== s.casts && o.frustumCulled && !o.userData.move && !o.userData.rim) list.push(...(o.userData.mat === 'dark' ? [[o, X2], [o, X]] : [[o, X]])) }); const casts = s.casts
  for (const [o, X] of list) {
    const g = o.geometry, ix = g.index, pos = g.attributes.position; A.multiplyMatrices(X, o.matrixWorld); if (!g.boundingBox) g.computeBoundingBox(); if (!g.boundingBox.clone().applyMatrix4(A).intersectsBox(cube)) continue
    const keep = [], gone = [], P = i => { v.fromBufferAttribute(pos, i).applyMatrix4(A); return [v.x, v.y, v.z] }, one = i => {
      const t = [ix.getX(i * 3), ix.getX(i * 3 + 1), ix.getX(i * 3 + 2)]; if (t[0] === t[1]) return false; let p = t.map((q, j) => [...P(q), +(j === 0), +(j === 1), +(j === 2)]); for (const k of [0, 1, 2]) if (p.every(q => q[k] <= -1) || p.every(q => q[k] >= 1)) return false
      const rest = [], free = p.findIndex(q => Math.max(Math.abs(q[0]), Math.abs(q[1]), Math.abs(q[2])) > 1); for (const k of [0, 1, 2]) for (const sign of [1, -1]) { const [a, b] = part(p, k, sign); if (b.length > 2) rest.push(b); p = a; if (p.length < 3) return false }
      gone.push([t, p]); for (const r of rest) keep.push([t, r]); const c = t[Math.max(0, free)]; for (let k = 0; k < 3; k++) ix.setX(i * 3 + k, c); ix.addUpdateRange(i * 3, 3); return false }
    if (g.boundsTree) g.boundsTree.shapecast({ intersectsBounds: b => new THREE.Box3().copy(b).applyMatrix4(A).intersectsBox(cube), intersectsTriangle: (_, i) => one(i) }); else for (let i = 0; i < ix.count / 3; i++) one(i)
    if (!gone.length) continue; ix.needsUpdate = true; const seen = o.material.visible !== false
    if (keep.length) { const e = build(o, keep); e.geometry.boundsTree = new MeshBVH(e.geometry); e.raycast = acceleratedRaycast; e.geometry.computeBoundingSphere(); s.group.add(e); if (s.solid.includes(o)) s.solid.push(e); if (s.col.includes(o)) s.col.push(e); if (s.noshadow?.includes(o)) s.noshadow.push(e) }
    if (seen) { const e = build(o, gone); e.geometry.computeBoundingSphere(); L.add(e); if (s.noshadow?.includes(o)) s.noshadow.push(e) }
  }
  // furniture that stood in the opening
  for (const h of s.herd || []) for (const p of h.at) { v.copy(p.s.center).applyMatrix4(X); if (Math.max(Math.abs(v.x), Math.abs(v.y), Math.abs(v.z)) < 1) out.push(p) }
  s.group.add(L); const rim = wall ? trim(s, w, face, WOOD.has(s.id)) : new THREE.Group(); s.group.add(rim); s.group.updateMatrixWorld(true); return { lid: L, rim, out, face, cut: L.children.length }
}
const WOOD = new Set(['stairs', 'stairs2', 'lounge'])
// the paint for it is made ready with the room, so that cutting a doorway later on costs no time
export function primer(s) { const g = new THREE.BufferGeometry(), z = new Float32Array(9); for (const k of ['position', 'normal', 'color']) g.setAttribute(k, new THREE.BufferAttribute(z, 3)); s.paint = gain(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: WOOD.has(s.id) ? .42 : .55, side: THREE.DoubleSide })); const o = new THREE.Mesh(g, s.paint); o.visible = false; o.userData.rim = true; return o }
// a plain lining and frame round the opening, so that no raw edge is seen
function trim(s, w, face, wood) {
  const P = [], N = [], C = [], c = wood ? [.34, .17, .065] : [.83, .81, .76], quad = (a, b, d, e, n) => { for (const q of [a, b, d, a, d, e]) { P.push((w.c[0] + w.u[0] * q[0] + w.n[0] * q[1]) * FT, (w.c[2] + q[2]) * FT, -(w.c[1] + w.u[1] * q[0] + w.n[1] * q[1]) * FT); N.push(w.u[0] * n[0] + w.n[0] * n[1], n[2], -(w.u[1] * n[0] + w.n[1] * n[1])); C.push(...c) } }
  const W = w.w / 2, H = w.h, y0 = Math.min(face, 0) - .05, y1 = face + .07, S = .34, K = W + S, T = H + S
  for (const s of [-1, 1]) { quad([s * W, y0, 0], [s * W, y1, 0], [s * W, y1, H], [s * W, y0, H], [-s, 0, 0]); quad([s * W, y1, 0], [s * K, y1, 0], [s * K, y1, T], [s * W, y1, T], [0, 1, 0]); quad([s * K, y1, 0], [s * K, face - .05, 0], [s * K, face - .05, T], [s * K, y1, T], [s, 0, 0]) }
  if (y1 - y0 > .5) {   // a short passage: with a floor, and closed off round its far end
    const Q = W + .8, Z = H + .8; quad([-W, y0, .02], [W, y0, .02], [W, face, .02], [-W, face, .02], [0, 0, 1]); quad([-Q, y0, H], [Q, y0, H], [Q, y0, Z], [-Q, y0, Z], [0, -1, 0]); for (const s of [-1, 1]) quad([s * W, y0, 0], [s * Q, y0, 0], [s * Q, y0, H], [s * W, y0, H], [0, -1, 0]) }
  quad([-W, y0, H], [W, y0, H], [W, y1, H], [-W, y1, H], [0, 0, -1]); quad([-W, y1, H], [W, y1, H], [W, y1, T], [-W, y1, T], [0, 1, 0]); quad([-K, y1, T], [K, y1, T], [K, face - .05, T], [-K, face - .05, T], [0, 0, 1])
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); const o = new THREE.Mesh(g, s.paint); o.matrixAutoUpdate = false; o.userData.rim = true; return o
}
