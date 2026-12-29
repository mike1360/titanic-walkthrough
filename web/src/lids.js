// Where a stair or a ladder ends, the ceiling above it may have been left open as if one more flight went up, and the sky shows. A plain painted plate closes it.
// It lies a finger's breadth above the ceiling, so it is out of sight where there is one. Its light is that of the ceiling round the hole, read back once from the light map.
import * as THREE from 'three'; import { FT, R } from './world.js'
const ray = new THREE.Raycaster(); ray.firstHitOnly = true
const hit = (s, p, d, far) => { ray.ray.origin.set(p[0] * FT, p[2] * FT, -p[1] * FT); ray.ray.direction.set(d[0], d[2], -d[1]); ray.far = far * FT; return ray.intersectObjects(s.solid, false).find(h => !/^c_/.test(h.object.material.name)) }
const over = (q, x, y) => { const a = x - q.c[0], b = y - q.c[1]; return Math.abs(a * q.u[0] + b * q.u[1]) < q.h / 2 && Math.abs(b * q.u[0] - a * q.u[1]) < q.w / 2 }
// paint(name): the material of small painted parts, lit by the colour of their corners. Gives back what to call once the light map is on the card
export function lids(s, paint) {
  const W = (s.rooms && s.J.portals || []).filter(p => p.n[2]), L = []; for (const p of W) {
    if (p.n[2] < 0 || W.some(q => q.n[2] < 0 && over(q, p.c[0], p.c[1]))) continue; const r = s.rooms.by.get(p.r) || s.rooms.at(p.c[0], p.c[1], p.c[2]); if (!r) continue
    const z = r.z + r.h, at = (a, b, z) => [p.c[0] + p.u[0] * a - p.u[1] * b, p.c[1] + p.u[1] * a + p.u[0] * b, z], rim = [], keep = (h, a, b) => { if (h && h.distance > .02 * FT) rim.push({ a, b, h, n: h.object.userData.mat }) }
    for (const m of [.4, 1.2, 2.4]) { const A = p.h / 2 + m, B = p.w / 2 + m, n = Math.ceil((A + B) * 2.6); for (let i = 0; i < n; i++) { let t = i / n * 4 * (A + B), a, b; if (t < 2 * A) { a = t - A; b = -B } else if ((t -= 2 * A) < 2 * B) { a = A; b = t - B } else if ((t -= 2 * B) < 2 * A) { a = A - t; b = B } else { a = -A; b = B - (t - 2 * A) } if (s.rooms.at(...at(a, b, r.z)) === r) keep(hit(s, at(a, b, z - .3), [0, 0, 1], .5), a, b) } if (rim.length > 5) break }
    if (rim.length < 3) for (let i = 0; i < 16; i++) { const a = Math.cos(i * Math.PI / 8), b = Math.sin(i * Math.PI / 8), h = hit(s, at(0, 0, z - .5), [p.u[0] * a - p.u[1] * b, p.u[1] * a + p.u[0] * b, 0], 9); if (h) keep(h, a * h.distance / FT, b * h.distance / FT) }   // no ceiling left: the tops of the walls will do
    const count = {}; for (const q of rim) count[q.n] = (count[q.n] || 0) + 1; const name = Object.keys(count).sort((a, b) => count[b] - count[a])[0], w = p.w + .8, l = p.h + .8, g = new THREE.PlaneGeometry(w * FT, l * FT, Math.ceil(w / .7), Math.ceil(l / .7)).rotateX(Math.PI / 2), q = g.attributes.position, c = new THREE.BufferAttribute(new Float32Array(q.count * 3).fill(.3), 3); g.setAttribute('color', c)
    const m = new THREE.Mesh(g, paint(name, r)); m.position.set(p.c[0] * FT, (z + .03) * FT, -p.c[1] * FT); m.rotation.y = Math.atan2(-p.u[0], p.u[1]); (s.rooms.groups.get(r.r) || s.group).add(m); m.userData.lid = [p.c[0], p.c[1], w, l, p.u, z]; L.push({ m, rim, c, q })
  }
  s.lids = L.map(l => l.m); return async () => {
    if (!L.length) return; let map = null; s.group.traverse(o => { map ??= o.material?.lightMap }); const all = L.flatMap(l => l.rim), lit = all.filter(q => map && q.h.uv1 && /^m_/.test(q.h.object.material.name)), got = lit.length ? await glimpse(map, lit.map(q => q.h.uv1)) : []; lit.forEach((q, i) => { q.l = got[i].map(v => v * s.J.k) })
    for (const q of all) { const c = q.h.object.geometry.attributes.color; q.l ??= c ? [0, 1, 2].map(k => { const v = [q.h.face.a, q.h.face.b, q.h.face.c].reduce((t, i) => t + c.getComponent(i, k), 0) / 3; return v * v * 6 }) : null }
    for (const { m, rim, c, q } of L) { const sum = r => r.l[0] + r.l[1] + r.l[2], mid = rim.filter(r => r.l).map(sum).sort((a, b) => a - b).at(rim.length >> 1), R2 = rim.filter(r => r.l && sum(r) > mid * .3 && sum(r) < mid * 4),   // a sample at the very foot of a wall may be black
      lamps = s.lamps.map(v => m.worldToLocal(v.clone())).filter(v => v.y > -2.2 * FT && v.y < .2 * FT); for (let i = 0; i < q.count; i++) { const x = q.getX(i) / FT, y = -q.getZ(i) / FT, t = [0, 0, 0]; let n = 1e-9
      for (const r of R2) { const d = (r.a - y) ** 2 + (r.b + x) ** 2 + .3, k = 1 / (d * d); n += k; for (let j = 0; j < 3; j++) t[j] += r.l[j] * k }
      let glow = 1; for (const v of lamps) glow += 1.6 / (1 + ((v.x / FT - x) ** 2 + (-v.z / FT - y) ** 2) / 1.1); c.setXYZ(i, ...t.map(v => Math.sqrt(Math.min(6, v / n * glow) / 6))) } c.needsUpdate = true }
  }
}
// what a picture on the card holds at a few places
async function glimpse(map, uv) {
  const n = uv.length, g = new THREE.BufferGeometry(), t = new THREE.WebGLRenderTarget(n, 1, { type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthBuffer: false }); g.setAttribute('position', new THREE.Float32BufferAttribute(uv.flatMap((u, i) => [(i + .5) / n * 2 - 1, 0, 0]), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv.flatMap(u => [u.x, u.y]), 2))
  const m = new THREE.ShaderMaterial({ uniforms: { map: { value: map } }, vertexShader: 'varying vec2 q; void main(){ q=uv; gl_Position=vec4(position.xy,0.,1.); gl_PointSize=1.; }', fragmentShader: 'uniform sampler2D map; varying vec2 q; void main(){ gl_FragColor=vec4(textureLod(map,q,0.).rgb,1.); }', depthTest: false, depthWrite: false }), o = new THREE.Points(g, m), scene = new THREE.Scene(), was = R.getRenderTarget(); o.frustumCulled = false; scene.add(o)
  R.setRenderTarget(t); R.render(scene, new THREE.Camera()); R.setRenderTarget(was); const a = new Uint16Array(n * 4); await R.readRenderTargetPixelsAsync(t, 0, 0, n, 1, a); t.dispose(); g.dispose(); m.dispose(); return uv.map((u, i) => [0, 1, 2].map(k => THREE.DataUtils.fromHalfFloat(a[i * 4 + k])))
}
