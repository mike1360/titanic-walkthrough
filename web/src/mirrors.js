// Looking glasses. The one or two that fill most of the picture show the room as it stands, drawn once more from behind the glass. All others keep the recorded reflection.
import * as THREE from 'three'; import { FT, R, cam } from './world.js'; import { U, canvas, quality } from './look.js'; import { bounds } from './section.js'
const FAR = 1e9, P = [0, 1, 2, 3].map(() => new THREE.Vector4()), pv = new THREE.Matrix4(), m1 = new THREE.Matrix4(), q = new THREE.Vector4()
const placed = (f, m, g) => { const n = f.n.clone().transformDirection(m), at = f.at.map(p => p.clone().applyMatrix4(m)); return { n, d: -n.dot(at[0]), at, area: f.area, g, mid: at[0].clone().add(at[2]).multiplyScalar(.5) } }
// every glass of a space, by room where it has rooms
function glasses(s) {
  if (s.glasses) return s.glasses; const L = s.glasses = new Map(), put = (g, f) => L.has(g) ? L.get(g).push(f) : L.set(g, [f])
  s.group.traverse(o => { if (o.userData.flats && !o.isInstancedMesh) { const g = s.rooms ? o.parent.userData.g : 0; for (const f of o.userData.flats) put(g, placed(f, o.matrixWorld, g)) } })
  for (const h of s.herd || []) for (const m of h.near) for (const f of m.userData.flats || []) for (const p of h.at) { const g = s.rooms ? p.g : 0; put(g, placed(f, p.m, g)) }
  return L
}
const blank = new THREE.DataTexture(new Uint8Array(4), 1, 1); blank.needsUpdate = true
const slots = [0, 1, 2].map(() => ({ cam: Object.assign(new THREE.PerspectiveCamera(), { matrixWorldAutoUpdate: false }), rt: null, f: null }))
export const arm = on => slots.forEach((k, i) => { const yes = on && k.f; yes ? U.uMirP.value[i].set(k.f.n.x, k.f.n.y, k.f.n.z, k.f.d) : U.uMirP.value[i].set(0, 1, 0, FAR); U['uMir' + 'ABC'[i]].value = yes ? k.rt.texture : blank })   // off: also while a glass's own picture is being drawn
// root: the first view of the picture (join.js). draw(view, target): draws the space of that view
export function reflect(root, main, draw) {
  arm(false); const s = root.s, most = Math.min(slots.length, quality.mirrors), L = most && glasses(s); if (!L?.size) { slots.forEach(k => k.f = null); return }
  pv.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); const eye = cam.position, seen = []
  for (const [g, F] of L) { if (s.rooms && !s.rooms.near(g, root.open)) continue; for (const f of F) { const h = f.n.dot(eye) + f.d; if (h < .02 || f.mid.distanceTo(eye) > 22) continue; f.at.forEach((p, i) => P[i].set(p.x, p.y, p.z, 1).applyMatrix4(pv)); const r = bounds(P, 4, [-1, -1, 1, 1]); if (!r) continue; const w = (r[2] - r[0]) * (r[3] - r[1]) / 4 * (slots.some(k => k.f === f) ? 1.35 : 1); if (w > .0022) seen.push([w, f, r]) } }
  seen.sort((x, y) => y[0] - x[0]); const pick = []; for (const e of seen) { if (pick.length >= most || pick.length && e[0] < pick[0][0] * .15) break; const o = pick.find(k => k[1].n.dot(e[1].n) > .9995 && Math.abs(k[1].n.dot(e[1].mid) + k[1].d) < .012); if (o) { o[2] = [Math.min(o[2][0], e[2][0]), Math.min(o[2][1], e[2][1]), Math.max(o[2][2], e[2][2]), Math.max(o[2][3], e[2][3])]; continue } pick.push(e) }
  // a glass keeps its slot from one picture to the next
  const free = [...slots], take = f => { const i = free.findIndex(k => k.f === f); return i < 0 ? null : free.splice(i, 1)[0] }, jobs = pick.map(e => [take(e[1]), e]); for (const j of jobs) j[0] ??= free.shift(); free.forEach(k => k.f = null)
  const W = Math.ceil(main.width * .6), H = Math.ceil(main.height * .6)
  for (const [k, [, f, r]] of jobs) {
    k.f = f; if (!k.rt || k.rt.width !== W || k.rt.height !== H || k.rt.samples !== quality.samples) { k.rt?.dispose(); k.rt = canvas(W, H); k.rt.samples = quality.samples }
    const { n, d } = f, v = k.cam; m1.set(1 - 2 * n.x * n.x, -2 * n.x * n.y, -2 * n.x * n.z, -2 * d * n.x, -2 * n.x * n.y, 1 - 2 * n.y * n.y, -2 * n.y * n.z, -2 * d * n.y, -2 * n.x * n.z, -2 * n.y * n.z, 1 - 2 * n.z * n.z, -2 * d * n.z, 0, 0, 0, 1)
    v.matrixWorldInverse.makeScale(-1, 1, 1).multiply(cam.matrixWorldInverse).multiply(m1); v.matrixWorld.copy(v.matrixWorldInverse).invert(); v.position.setFromMatrixPosition(v.matrixWorld)
    // whatever stands behind the glass is cut away: the near end of the view is the glass itself
    const M = v.projectionMatrix.copy(cam.projectionMatrix), e = M.elements; e[8] = -e[8]; q.set(n.x, n.y, n.z, d - .002).applyMatrix4(m1.copy(v.matrixWorld).transpose()); const t = 2 / (q.x * (Math.sign(q.x) + e[8]) / e[0] + q.y * (Math.sign(q.y) + e[9]) / e[5] - q.z + q.w * (1 + e[10]) / e[14]); e[2] = q.x * t; e[6] = q.y * t; e[10] = q.z * t + 1; e[14] = q.w * t; v.projectionMatrixInverse.copy(M).invert()
    const o = f.mid.clone().addScaledVector(n, .15), feet = [o.x / FT, -o.z / FT, o.y / FT]; draw({ s, cam: v, rect: [-r[2], r[1], -r[0], r[3]], gain: 1, feet, room: s.rooms?.at(feet[0], feet[1], feet[2] - 2.5) }, k.rt)
  }
  U.uMirPx.value.set(1 / main.width, 1 / main.height);
}
export const live = () => slots.filter(k => k.f).length
