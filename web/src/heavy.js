// Work that would hold up the picture, done on another thread (heavy.worker.js): search trees for walking and clicking, reflections, and sorting a deck into its rooms.
import { BufferAttribute, BufferGeometry, DataUtils, InterleavedBuffer, InterleavedBufferAttribute } from 'three'; import { MeshBVH } from 'three-mesh-bvh'; import { HDRLoader } from 'three/examples/jsm/loaders/HDRLoader.js'
export const pack = a => a.isInterleavedBufferAttribute ? { array: a.data.array, stride: a.data.stride, at: a.offset, size: a.itemSize, norm: a.normalized } : { array: a.array, size: a.itemSize, norm: a.normalized }
// gives a block of memory back at once, instead of whenever the browser gets round to it
export const free = a => { const b = a?.buffer || a; if (b?.byteLength) b.transfer?.(0) }
const open = a => a.stride ? new InterleavedBufferAttribute(new InterleavedBuffer(a.array, a.stride), a.size, a.at, a.norm) : new BufferAttribute(a.array, a.size, a.norm)
const plant = (pos, index, indirect) => { const g = new BufferGeometry(); g.setAttribute('position', pos); g.setIndex(new BufferAttribute(index, 1)); const t = new MeshBVH(g, { indirect }); return MeshBVH.serialize(t, { cloneBuffers: false }) }
const whole = (n, big) => { const a = big ? new Uint32Array(n) : new Uint16Array(n); for (let i = 0; i < n; i++) a[i] = i; return a }
export const jobs = {
  tree({ pos, index }) { const p = open(pos), t = plant(p, index || whole(p.count, p.count > 65535), false); return [t, [...t.roots, t.index.buffer]] },
  // one mesh holds a material for a whole deck. Its triangles are put in order of draw group (floor of u × 2048 in the third UV set), so that each room is one run of them
  split({ pos, uv, index }) {
    const p = open(pos), w = open(uv), ix = index || whole(p.count, p.count > 65535), n = ix.length / 3, room = new Uint16Array(n), many = new Uint32Array(2049); for (let i = 0; i < n; i++) many[(room[i] = Math.max(0, Math.min(2047, Math.floor(w.getX(ix[i * 3]) * 2048)))) + 1]++
    const runs = []; for (let r = 0; r < 2048; r++) { if (many[r + 1]) runs.push({ r, start: many[r] * 3, count: many[r + 1] * 3 }); many[r + 1] += many[r] }
    const out = new ix.constructor(ix.length); for (let i = 0; i < n; i++) { const k = many[room[i]]++ * 3; out[k] = ix[i * 3]; out[k + 1] = ix[i * 3 + 1]; out[k + 2] = ix[i * 3 + 2] }
    for (const q of runs) { const a = [1e9, 1e9, 1e9], b = [-1e9, -1e9, -1e9]; for (let k = q.start; k < q.start + q.count; k++) { const v = [p.getX(out[k]), p.getY(out[k]), p.getZ(out[k])]; for (let j = 0; j < 3; j++) { a[j] = Math.min(a[j], v[j]); b[j] = Math.max(b[j], v[j]) } } q.min = a; q.max = b }
    const t = plant(p, out, true); return [{ runs, tree: t }, [...t.roots, t.index.buffer, t.indirectBuffer.buffer]] },
  // the picture that polished things mirror, kept as a small JPEG on a logarithmic scale (blender/envpic.py): brightness = s × (e^(y × ln(1 + M/s)) − 1)
  async glow({ buf, curve: [s, M] }) {
    const p = await createImageBitmap(new Blob([buf], { type: 'image/jpeg' }), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), { width, height } = p, g = new OffscreenCanvas(width, height).getContext('2d', { willReadFrequently: true }); g.drawImage(p, 0, 0); p.close()
    const d = g.getImageData(0, 0, width, height).data, n = Math.log1p(M / s), t = new Uint16Array(256), a = new Uint16Array(d.length); for (let i = 0; i < 256; i++) t[i] = DataUtils.toHalfFloat(Math.min(65000, s * Math.expm1(i / 255 * n)))
    for (let i = 0; i < d.length; i += 4) { a[i] = t[d[i]]; a[i + 1] = t[d[i + 1]]; a[i + 2] = t[d[i + 2]]; a[i + 3] = 15360 } return [{ width, height, data: a }, [a.buffer]] },
  hdr({ buf }) { const { width, height, data } = new HDRLoader().parse(buf); return [{ width, height, data }, [data.buffer]] }
}
