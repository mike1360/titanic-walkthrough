// Fetching and unpacking the ship without holding up the picture. Heavy work goes to other threads, or takes turns between frames.
import * as THREE from 'three'; import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'; import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js'
import { MeshBVH, acceleratedRaycast } from 'three-mesh-bvh'; import { free, jobs, pack } from './heavy.js'; import { squeezer } from './squeeze.js'
const B = import.meta.env.BASE_URL
// ---- taking turns. The next room loads in slices of a few milliseconds, one after each frame. When someone waits behind the veil it stops being polite
const SLICE = 4; let line = [], hurry = 0, began = 0
const go = r => { began = performance.now(); r() }
export const breathe = () => hurry ? null : new Promise(r => line.push(r))
export const rest = () => hurry || performance.now() - began < SLICE ? null : breathe()
export const pump = () => { const r = line.shift(); if (r) go(r) }
export const rush = d => { hurry += d; if (hurry) { const l = line; line = []; l.forEach(go) } }
// ---- other threads
const open = new Map(); let count = 0, crew = null
// each one answers a first call before it is given work. If none does, the work is done here
const hire = () => crew ??= Promise.all(Array.from({ length: Math.max(1, Math.min(3, (navigator.hardwareConcurrency || 2) - 2)) }, () => new Promise(up => { try { const w = new Worker(new URL('./heavy.worker.js', import.meta.url), { type: 'module' }); w.load = 0; w.onerror = () => up(null); w.onmessage = ({ data: { id, out, err } }) => { if (!id) return up(w); const j = open.get(id); if (!j) return; open.delete(id); w.load -= j.size; err ? j.no(new Error(err)) : j.ok(out) }; w.postMessage({ id: 0 }) } catch { up(null) } }))).then(l => { l = l.filter(Boolean); if (!l.length) console.warn('Working on one thread.'); return l })
// What is handed over is copied first and then belongs to the other thread, which lets go of it at once (heavy.js: free): left to the browser, whole decks' worth of old numbers pile up
const given = a => { const c = pack(a); c.array = c.array.slice(); return c }, sent = q => [q.pos?.array.buffer, q.uv?.array.buffer, q.index?.buffer, q.buf].filter(Boolean)
export const job = async (kind, q, size = 1) => { const l = await hire(); if (!l.length) return (await jobs[kind](q))[0]; const id = ++count, w = l.reduce((a, b) => b.load < a.load ? b : a); w.load += size; return new Promise((ok, no) => { open.set(id, { ok, no, size }); w.postMessage({ id, kind, q }, sent(q)) }) }
// ---- search trees, for walking and clicking
export async function tree(o) { const g = o.geometry; if (!g.boundsTree) { const t = await job('tree', { pos: given(g.attributes.position), index: g.index?.array.slice() }, g.attributes.position.count); if (g.index) { g.boundsTree = MeshBVH.deserialize(t, g); free(t.index) } else { g.setIndex(new THREE.BufferAttribute(t.index, 1)); g.boundsTree = MeshBVH.deserialize(t, g, { setIndex: false }) } } o.raycast = acceleratedRaycast; return o }
// a deck's mesh, sorted into rooms: gives the runs of triangles, one for each draw group
export async function split(o) { const g = o.geometry, { runs, tree: t } = await job('split', { pos: given(g.attributes.position), uv: given(g.attributes.uv2), index: g.index?.array.slice() }, g.attributes.position.count); g.setIndex(new THREE.BufferAttribute(t.index, 1)); g.boundsTree = MeshBVH.deserialize(t, g, { setIndex: false }); o.raycast = acceleratedRaycast; return runs }
// Once the graphics card has a shape, the page keeps only what walking and clicking need: the corners and triangles of what can be hit. hits: those shapes; all: every shape of the space
export function slim(hits, all) {
  const hold = a => a.data || a, keep = new Set(); for (const g of hits) for (const a of [g.attributes.position, g.index]) if (a) keep.add(hold(a).array.buffer)
  for (const g of all) for (const a of [...Object.values(g.attributes), g.index]) { if (!a) continue; const h = hold(a); if (keep.has(h.array.buffer)) continue; free(h.array); h.array = new h.array.constructor(0) }
}
// and when a space goes, its numbers go with it
export function forget(list) { for (const { geometry: g, instanceMatrix: a, instanceColor: b, userData: u } of list) { for (const q of [a, b, u?.room, u?.back, ...(g ? [...Object.values(g.attributes), g.index] : [])]) if (q) free((q.data || q).array); const t = g?.boundsTree; if (t) { for (const r of t._roots || []) free(r); free(t._indirectBuffer) } } }
// ---- files
const get = async f => { const r = await fetch(B + f); if (!r.ok || /html/.test(r.headers.get('content-type'))) throw new Error('not found: ' + f); return r }
export const json = f => get(f).then(r => r.json())
const raw = f => get(f).then(r => r.blob()).then(b => b.arrayBuffer())   // by way of a blob: Chrome keeps a second copy of whatever is read straight into memory, for minutes
export const bin = f => raw(f).catch(() => null)
// pictures are shared between rooms, and go when the last room that uses them goes
const shelf = new Map(), BAND = 1 << 20   // how many pixels go to the graphics card in one frame
export function picture(f, srgb = true, rep = false, set) {
  const key = [f, srgb, rep, set || ''].join(); let e = shelf.get(key)
  if (!e) { const t = new THREE.ExternalTexture(); e = { t, n: 0, key, srgb, rep, set, kind: srgb ? 'colour' : set === 'three' ? 'plain' : 'slope' }; shelf.set(key, e); t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; if (e.kind === 'slope') t.format = THREE.RGFormat; if (set === 'lm') t.channel = 1; e.ready = get(f).then(r => r.blob()).then(b => { e.packed = b }) }
  e.n++; return e
}
// a picture that every space uses, and that stays (the sheets of fine detail in look.js): three numbers a pixel, no colour
const always = []; export const common = f => { const e = picture(f, false, true, 'three'); e.ready.catch(() => console.warn('no ' + f)); always.push(e); return e.t }
const put = e => { if (--e.n) return; shelf.delete(e.key); if (e.t.sourceTexture) R.getContext().deleteTexture(e.t.sourceTexture); e.t.sourceTexture = null }
// A picture is unpacked just before it is needed and let go at once, for a whole deck's worth of unpacked pictures fills hundreds of megabytes. Large ones go up a band at a time. The slope of a surface needs two numbers, not four: the third follows from them
const unpack = e => e.done ??= (async () => {
  const how = { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }; let b = await createImageBitmap(e.packed, how); e.packed = null; if (squeeze && (b.width | b.height) & 3) { const c = await createImageBitmap(b, { ...how, resizeWidth: b.width + 3 & ~3, resizeHeight: b.height + 3 & ~3, resizeQuality: 'high' }); b.close(); b = c } await rest()   // squeezed pictures are made of blocks of four by four
  const { width: w, height: h } = b, G = R.getContext(), st = R.state, T = G.TEXTURE_2D, sky = e.set === 'sky', n = sky ? 1 : Math.floor(Math.log2(Math.max(w, h))) + 1, rows = Math.max(1, Math.floor(BAND / w)); let id = G.createTexture(); const at = () => st.bindTexture(T, id)
  const two = e.kind === 'slope' && !squeeze; at(); G.texStorage2D(T, n, e.srgb ? G.SRGB8_ALPHA8 : two ? G.RG8 : G.RGBA8, w, h); for (let y = 0; y < h; y += rows) { if (y) await breathe(); at(); st.pixelStorei(G.UNPACK_ALIGNMENT, 4); st.pixelStorei(G.UNPACK_SKIP_ROWS, y); G.texSubImage2D(T, 0, 0, y, w, Math.min(rows, h - y), two ? G.RG : G.RGBA, G.UNSIGNED_BYTE, b); st.pixelStorei(G.UNPACK_SKIP_ROWS, 0) }
  b.close(); if (n > 1) { if (h > rows) await breathe(); at(); G.generateMipmap(T) } if (squeeze) { const q = await squeeze(id, w, h, n, e.kind, () => hurry ? new Promise(r => setTimeout(r)) : breathe()); G.deleteTexture(id); id = q; at() }
  G.texParameteri(T, G.TEXTURE_WRAP_S, e.rep || sky ? G.REPEAT : G.CLAMP_TO_EDGE); G.texParameteri(T, G.TEXTURE_WRAP_T, e.rep ? G.REPEAT : G.CLAMP_TO_EDGE); G.texParameteri(T, G.TEXTURE_MAG_FILTER, G.LINEAR); G.texParameteri(T, G.TEXTURE_MIN_FILTER, sky ? G.LINEAR : G.LINEAR_MIPMAP_LINEAR); const X = G.getExtension('EXT_texture_filter_anisotropic'); if (X && !sky) G.texParameterf(T, X.TEXTURE_MAX_ANISOTROPY_EXT, R.capabilities.getMaxAnisotropy())
  st.unbindTexture(); if (e.n) e.t.sourceTexture = id; else G.deleteTexture(id)
})()
let R, pm, squeeze; const mesh = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder); export const begin = r => { R = r; squeeze = squeezer(r); hire(); MeshoptDecoder.ready.then(() => MeshoptDecoder.useWorkers(2)) }
// reflections are kept in 32 bits a pixel (three numbers with a floating point), half of what three.js takes for them
const mirror = () => pm ??= Object.assign(new THREE.PMREMGenerator(R), { _allocateTarget() { const t = THREE.PMREMGenerator.prototype._allocateTarget.call(this); t.texture.type = THREE.UnsignedInt101111Type; t.texture.format = THREE.RGBFormat; return t } })
// everything one room asks for. tell: how far along it is, 0 to 1
export function basket(tell) {
  let a = 0, b = 0, top = 0; const pics = [], used = [], todo = [], step = p => { b++; p.then(() => { a++; top = Math.max(top, a / Math.max(b, 6)); tell?.(top) }, () => { }); return p }
  return { used, json, step, tex(f, srgb, rep, set) { const e = picture(f, !!srgb || srgb === undefined, !!rep, set); pics.push(e); todo.push(step(e.ready)); return e.t },
    async hdr(f, curve) { const d = await step(job(curve ? 'glow' : 'hdr', { buf: await raw(f), curve }, 4e5)); await breathe(); const e = new THREE.DataTexture(d.data, d.width, d.height, THREE.RGBAFormat, THREE.HalfFloatType); e.colorSpace = THREE.LinearSRGBColorSpace; e.minFilter = e.magFilter = THREE.LinearFilter; e.flipY = true; e.mapping = THREE.EquirectangularReflectionMapping; e.needsUpdate = true; const t = mirror().fromEquirectangular(e); e.dispose(); free(d.data); used.push(t); return t.texture },
    async model(f) { const r = await step(raw(f)); await rest(); const g = await step(mesh.parseAsync(r, '')); free(r); return g },
    async pictures() { await Promise.all([...todo, ...always.map(e => e.ready.catch(() => { }))]); const l = [...always, ...pics].filter(e => !e.t.sourceTexture && (e.packed || e.done)), turn = async () => { for (let e; e = l.shift();) { await breathe(); await unpack(e) } }; await Promise.all(hurry ? [turn(), turn(), turn(), turn()] : [turn(), turn()]) },
    empty() { pics.forEach(put); used.forEach(t => t.dispose()); pics.length = used.length = 0 } }
}
