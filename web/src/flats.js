// Measured while a room is being loaded: the page lets go of its own copy of the shapes once they are on the graphics card
import * as THREE from 'three'
const up = new THREE.Vector3(0, 1, 0), a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3()
export const glass = n => /mirror/.test(n || '')
// the flat faces of a piece of glass: {n, d: n·x+d=0, the four corners, area}. Bevels and edges are too small to count. The files are packed so tightly that a pane may lie a hair out of flat, so each face is the mean of its triangles
export function faces(g, m) {   // m: how the shape is set in the ship, for its scale
  const K = m ? 1 / m.getMaxScaleOnAxis() : 1, F = [], p = g.attributes.position, ix = g.index, s = g.drawRange.start, e = Math.min(ix ? ix.count : p.count, s + g.drawRange.count)
  for (let i = s; i < e; i += 3) {
    const [x, y, z] = [0, 1, 2].map(k => ix ? ix.getX(i + k) : i + k); a.fromBufferAttribute(p, x); b.fromBufferAttribute(p, y); c.fromBufferAttribute(p, z); const n = b.clone().sub(a).cross(c.clone().sub(a)), l = n.length(); if (l < 2e-5 * K * K) continue; n.divideScalar(l); const d = -n.dot(a)
    let f = F.filter(f => f.n.dot(n) > .997 && Math.abs(f.n.dot(a) + f.d) < .025 * K).sort((p, q) => q.n.dot(n) - p.n.dot(n))[0]; if (!f) F.push(f = { n, d, area: 0, sum: new THREE.Vector3(), mid: new THREE.Vector3(), pts: [] }); f.area += l / 2; f.sum.addScaledVector(n, l / 2); f.mid.addScaledVector(a, l / 6).addScaledVector(b, l / 6).addScaledVector(c, l / 6); f.pts.push(a.clone(), b.clone(), c.clone()) }
  const out = []; for (const f of F) {
    const n = f.sum.normalize(), d = -n.dot(f.mid.divideScalar(f.area)), u = Math.abs(n.y) > .95 ? new THREE.Vector3(1, 0, 0) : up.clone().cross(n).normalize(), v = n.clone().cross(u), o = n.clone().multiplyScalar(-d)
    // panes that lie in one plane but do not touch are told apart, so that nothing is drawn for a pane out of sight
    let B = []; for (let i = 0; i < f.pts.length; i += 3) { const t = f.pts.slice(i, i + 3), X = t.map(p => p.dot(u)), Y = t.map(p => p.dot(v)); B.push([Math.min(...X), Math.min(...Y), Math.max(...X), Math.max(...Y), Math.abs((X[1] - X[0]) * (Y[2] - Y[0]) - (X[2] - X[0]) * (Y[1] - Y[0])) / 2]) }
    for (let again = true; again;) { again = false; const C = []; for (const b of B) { const q = C.find(q => b[0] < q[2] + .01 * K && b[2] > q[0] - .01 * K && b[1] < q[3] + .01 * K && b[3] > q[1] - .01 * K); if (!q) { C.push(b); continue } q[0] = Math.min(q[0], b[0]); q[1] = Math.min(q[1], b[1]); q[2] = Math.max(q[2], b[2]); q[3] = Math.max(q[3], b[3]); q[4] += b[4]; again = true } B = C }
    for (const [x0, y0, x1, y1, area] of B) if (area > .03 * K * K) out.push({ n, d, area: area / K / K, at: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]].map(([x, y]) => o.clone().addScaledVector(u, x).addScaledVector(v, y)) })
  }
  return out
}
