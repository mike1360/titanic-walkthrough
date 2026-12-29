// load a baked room without a browser: the same shapes that the page walks on
import fs from 'fs'; import * as THREE from 'three'; import { MeshBVH } from 'three-mesh-bvh'; import { NodeIO } from '@gltf-transform/core'; import { EXTMeshoptCompression, KHRMeshQuantization } from '@gltf-transform/extensions'; import { MeshoptDecoder } from 'meshoptimizer'
const FT = .3048, AIR = new Set((process.env.AIR || 'wire,rope,curt,lace,cloth,towel,bulb,glow,fire,sea,pillow,tap,silk,ivy,frond').split(','))
export async function room(id, PUB) {
  await MeshoptDecoder.ready; const io = new NodeIO().registerExtensions([EXTMeshoptCompression, KHRMeshQuantization]).registerDependencies({ 'meshopt.decoder': MeshoptDecoder }), J = JSON.parse(fs.readFileSync(`${PUB}/${id}/room.json`)), D = await io.read(`${PUB}/${id}/room.glb`), col = [], inst = {}
  for (const n of D.getRoot().listNodes()) { const me = n.getMesh(); if (!me) continue; const M = new THREE.Matrix4().fromArray(n.getWorldMatrix()), nm = n.getName(), im = nm.match(/^I_(.+?)(_?~|_far)?__/)
    for (const p of me.listPrimitives()) { const A = p.getAttribute('POSITION'), P = new Float32Array(A.getCount() * 3), e = [], v = new THREE.Vector3(); for (let i = 0; i < A.getCount(); i++) { A.getElement(i, e); v.set(e[0], e[1], e[2]).applyMatrix4(M).toArray(P, i * 3) }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); const I = p.getIndices(); g.setIndex(I ? Array.from(I.getArray()) : [...Array(A.getCount()).keys()]); const mn = p.getMaterial()?.getName() || '', q = mn.match(/^([tmec])_(.+?)(?:\.\d+)?$/), mat = q ? q[2] : mn
      if (im) { if (!im[2]) (inst[im[1]] ??= []).push([g, mat]); continue }
      const s = J.mats[mat] || {}; g.boundsTree = new MeshBVH(g); const o = new THREE.Mesh(g); o.matrixWorld.identity(); o.userData = { mat, kind: q?.[1], body: q?.[1] === 'c' || !s.pass, hard: q?.[1] === 'c' || !AIR.has(mat) }; o.name = nm; col.push(o) } }
  return { id, J, inst, solid: col.filter(o => o.userData.body), col: col.filter(o => o.userData.hard) }
}
// the repeated shapes at their places, for looking only
export function placed(R) { const out = []; for (const [k, l] of Object.entries(R.inst)) for (const q of R.J.inst[k] || []) for (const [g, m] of l) out.push([k, m, g, q]); return out }
