import {stores} from './service.js'
// One ship out of many files: where each space lies, what shows through its doorways, and walking from one into the next without a break.
import * as lifts from './lifts.js'; import * as THREE from 'three'; import { FT, R, S, cam, touch, dress, fresh, herds, load, space, spaces, tide, touring, trim } from './world.js'; import { SPACES, HOME } from './spaces.js'; import { U, nightLamps } from './look.js'; import { json } from './kit.js'
import { opening, bounds, both } from './section.js'; import { swing, hide, face as panel, dye } from './doors.js'; import { lean, asIn, clear, fits, floor } from './body.js'; import { carve } from './carve.js'; import { feel } from './nav.js'; import { CLIMBS } from './climbs.js'
import { arm, reflect } from './mirrors.js'
// ---- the plan of the ship. decks.json: which section of a deck holds a given y; portals.json, if there is one: every space's doorways, so that rooms made before there were any know theirs
const DEEP = { deckA: 9.5, deckB: 18.5, deckC: 27.5, deckD: 38, deckE: 47, deckF: 55.5, deckG: 63.5, orlop: 71, tank: 79 }, known = {}, dyes = {}, made = new Map(), dead = new Set(); let decks = {}
dye.of = (id, p) => { const r = dyes[p.to] ? p.to : resolve(id, p), l = r && r !== id && dyes[r]; if (!l) return; const T = between(r, id); let b, m = 3; for (const q of l) { const c = T.at(q.c), e = Math.hypot(c[0] - p.c[0], c[1] - p.c[1], (c[2] - p.c[2]) / 2); if (e < m) { m = e; b = q } } return b?.t }
// portals.json names every space that is built. What it leaves out is not asked for: its doors stay shut, and it is not on the map
export let built = () => true
export const chart = Promise.all([json('decks.json').then(d => decks = d).catch(() => { }), json('portals.json').then(d => { Object.assign(known, d); for (const id in d) { const l = d[id].filter(p => p.t); if (l.length) dyes[id] = l } }).catch(() => { })]).then(() => {
  if (Object.keys(known).length) {
    for (const s of SPACES) if (s.id.startsWith('deep')) known[s.id] ??= []
    const on = new Set([...Object.keys(known), HOME]); built = id => on.has(id) || live(id); for (const id of [...SPACES.map(s => s.id), ...Object.values(decks).flat().map(q => q.id)]) if (!on.has(id)) dead.add(id) }
  for (const s of SPACES) if (s.portals) known[s.id] = [...(known[s.id] || []), ...s.portals] })
const live = id => !!space(id)
// a space that has loaded after all is there, whatever the list says
export const alive = id => { if (dead.delete(id)) tide.n++ }
const deckOf = id => Object.keys(decks).find(k => decks[k].some(q => q.id === id))
// A Deck forward opens off the new staircase. Until that is there, its passage doors lead to the old one by the old kind of door (its counterpart is in spaces.js)
// It is the same with the crew's quarters under the forecastle, which open onto the forward well deck
const BACK = { deckC5: stores.map(q=>q.outbound), deckC1: [-10.7, 10.2].map(x => ({ at: [x, 192.1, 4.9], from: [x, 195.2, 0], to: 'boatdeck', name: 'Out to the forward well deck', arrive: [x, 188.8, -27.5, Math.PI, 0] })), ...(HOME === 'stairs' ? { deckA1: [-1, 1].map(s => ({ at: [s * 12.45, 22.1, 4.9], from: [s * 12.45, 24.7, 0], to: 'stairs', name: 'Aft to the Grand Staircase', arrive: [-21.4, -5.2, 0, Math.PI, 0] })) } : {}) }
// a space's page entry. A section of deck that has none gets a plain one
export function entry(id) {
  const e = SPACES.find(s => s.id === id) || made.get(id); if (e) return e; const k = deckOf(id); if (!k) return null
  const q = decks[k].find(q => q.id === id), n = Object.keys(DEEP).indexOf(k), name = q.name || (n < 7 ? k.at(-1) + ' Deck' : n === 7 ? 'The orlop deck' : 'The tank top'), o = { id, name, where: q.where || '', along: ((q.y0 + q.y1) / 2 + 570) / 882, deck: n + 1, org: [0, 0, -DEEP[k]], things: [], doors: BACK[id] || [], plain: true }; made.set(id, o); return o
}
// where to set down a visitor who comes by the map to a stretch of deck without a place of its own: upright in one of its longest passages, with the longest view along it. Failing that, just inside its first doorway, or in the middle of it
const eyes = new THREE.Raycaster(); eyes.firstHitOnly = true
export function foyer(s) {
  const p = s.J?.portals?.find(p => !p.n[2]), r = s.rooms?.list[0], long = r => Math.max(r.x1 - r.x0, r.y1 - r.y0), all = (s.rooms?.list || []).filter(r => !/STAIR/.test(r.k)).sort((a, b) => long(b) - long(a)), ways = all.filter(r => /CORR|ROAD|PASS|ENTRANCE|LOBBY/.test(r.k)); let best = null, top = 12
  for (const [i, r] of [...ways.slice(0, 3), ...all.slice(0, 3)].entries()) { if (i === 3 && best) break; const n = Math.ceil((r.x1 - r.x0) / 5), m = Math.ceil((r.y1 - r.y0) / 5); for (let k = 0; k < Math.min(n * m, 300); k++) { const x = r.x0 + (r.x1 - r.x0) * (k % n + .5) / n, y = r.y0 + (r.y1 - r.y0) * (Math.floor(k / n) + .5) / m; if (s.rooms.at(x, y, r.z) !== r) continue; const g = floor(x, y, r.z); if (g === null || Math.abs(g - r.z) > 1 || !fits(x, y, g, 5.6)) continue
    for (const [a, b] of [[0, 1], [0, -1], [1, 0], [-1, 0]]) { eyes.ray.origin.set(x * FT, (g + 4.6) * FT, -y * FT); eyes.ray.direction.set(a, 0, -b); eyes.far = 90 * FT; const h = eyes.intersectObjects(s.solid, false)[0]; let d = 3; while (d < (h ? h.distance / FT : 90) && s.rooms.at(x + a * d, y + b * d, r.z) === r && !s.doors.some(q => Math.abs(q.x - x - a * d) < 1.6 && Math.abs(q.y - y - b * d) < 1.6)) d += 3; const q = d * (1 - i % 3 * .15); if (q > top) { top = q; best = [x, y, g, Math.atan2(-a, b), 0] } } } }
  return best || (p ? [p.c[0] + p.n[0] * 4, p.c[1] + p.n[1] * 4, p.c[2], Math.atan2(-p.n[0], p.n[1]), 0] : r ? [(r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, r.z, 0, 0] : [0, 0, 0, 0, 0])
}
const org = id => entry(id)?.org || [0, 0, 0]
// ---- what is behind a door that does not open yet
// two places have a first version on the map that is not joined to its neighbours. Their doors say so
const FIRST = { ...(HOME === 'stairs' ? { stairs2: 'stairs' } : {}), ...(SPACES.some(s => s.id === 'boiler3') ? {} : { boiler3: 'boiler' }) }
const APART = {}   // pairs of spaces whose doors must stay shut because one of them does not follow the plan
// what lies behind a closed way is there all the same: 1, the ship map leads to it; 2, one has to walk round
// the plans call the open well decks on C Deck a part of the promenade. On this page they belong to the open deck
const wells = (s, w) => w.to === 'prom' && org(s.id)[2] < -20
const near = (s, w) => { const q = wells(s, w) ? 'boatdeck' : FIRST[w.to] || w.to, y = w.c[1] + org(s.id)[1]; return SPACES.some(e => e.id === q) ? built(q) ? 1 : 0 : (decks[q] || (built(q) && entry(q) ? [{ y0: -1e3, y1: 1e3, id: q }] : [])).some(e => e.id !== s.id && y > e.y0 - 1 && y < e.y1 + 1 && built(e.id)) ? 2 : 0 }
const SOON = { stairs2: 'The Grand Staircase', cafe: 'The Café Parisien', dlobby: 'The stair hall by the first class lifts', palmp: 'The port verandah', baths: 'The Turkish baths', officers: 'The officers’ quarters', reading: 'The reading and writing room', afterstair: 'The after staircase', smoking: 'The first class smoking room', restaurant: 'The restaurant', restrecep: 'The restaurant reception room', suites: 'The parlour suites', library2: 'The second class library', smoke2: 'The second class smoking room', dining2: 'The second class dining saloon', stair2f: 'The forward second class staircase', stair2a: 'The after second class staircase', galley: 'The galleys and pantries', general3: 'The third class general room', smoke3: 'The third class smoking room', dining3: 'The third class dining saloon', open3: 'The third class open space', stair3: 'The third class staircase', squash: 'The squash racquet court', mail: 'The mail room', engine: 'The engine room', turbine: 'The turbine room', dynamo: 'The electric engine room', tunnels: 'The shaft tunnels', holds: 'The cargo holds', prom: 'The promenade' }
function called(s, w) {
  if (wells(s, w)) return 'The open deck'; const e = SPACES.find(e => e.id === w.to); if (e) return e.name; if (SOON[w.to]) return SOON[w.to]; const b = /^boiler(\d)$/.exec(w.to); if (b) return 'Boiler room ' + b[1]
  const k = decks[w.to] || DEEP[w.to] ? w.to : deckOf(w.to) || w.to.replace(/^(deck[A-G]).*/, '$1'), n = k === 'orlop' ? 'The orlop deck' : k === 'tank' ? 'The tank top' : DEEP[k] ? k.at(-1) + ' Deck' : 'Another part of the ship'
  return s.rooms && Math.abs(w.n[1]) > .7 && k === deckOf(s.id) ? `${n}, further ${w.n[1] > 0 ? 'aft' : 'forward'}` : n
}
// the doorways of a space that lead nowhere yet, each with a place to stand and what to say
// ladders and spiral stairs between decks: each is kept by the deck it rises from and can be taken from either end
let rungs = { key: '', of: '', l: [] }
export function climbs(s) {
  const key = s.id + '|' + tide.n; if (rungs.key === key) return rungs.l; const l = [...(CLIMBS[s.id] || [])]
  for (const w of ways(s)) { if (!flat(w) || !w.id || !w.fl) continue; const nb = space(w.id), up = w.n[2] < 0, c = nb && (up ? s : nb).J?.climbs?.find(c => c.id === w.fl); if (!c) continue; const to = called(s, w).replace(/^The /, 'the '); l.push({ id: c.id, fl: c.id, ends: [up ? 0 : 1], name: ['Climb up to ' + to, 'Climb down to ' + to], p: up ? c.p : c.p.map(between(w.id, s.id).at) }) }
  const of = s.id + '|' + l.map(c => c.id + c.ends).join(); if (rungs.of === of) { rungs.key = key; return rungs.l } rungs = { key, of, l }; return l
}
// t.face: the door to draw where the old wall shows none, as long as the place behind it is there
export const faces = (s, doors) => { s.faces ??= doors.filter(t => t.face && built(t.to)).map(t => panel(s, t.face)) }
export const signs = s => ways(s).filter(w => !w.id && !w.made && !w.cut && !BACK[s.id]?.some(t => built(t.to) && Math.hypot(t.at[0] - w.c[0], t.at[1] - w.c[1]) < 2)).map(w => flat(w) ? { way: w, name: called(s, w), at: [w.c[0], w.c[1], w.c[2] + (w.n[2] > 0 ? 2.6 : -2.4)], from: [w.c[0] + w.u[0] * (w.h / 2 + 2.2) * w.n[2], w.c[1] + w.u[1] * (w.h / 2 + 2.2) * w.n[2], w.n[2] > 0 ? w.c[2] : 0], look: [w.c[0], w.c[1], w.c[2]] } : ({ way: w, name: called(s, w), at: [w.c[0] + w.n[0] * .4, w.c[1] + w.n[1] * .4, w.c[2] + 4.9], from: [w.c[0] + w.n[0] * 2.8, w.c[1] + w.n[1] * 2.8, w.c[2]], look: [w.c[0], w.c[1], w.c[2] + 4.6] }))
// what lies behind the door the visitor stands before and looks at, by name. The middle of the picture has to fall on the doorway
export function behind(s, me) {
  const X = -Math.sin(me.yaw), Y = Math.cos(me.yaw), at = s.rooms; let best = '', bd = 7.5
  const meets = (x, y, z, u, w) => { const n = X * u[1] - Y * u[0]; if (Math.abs(z - me.z) > 3 || Math.abs(n) < .5) return false; const a = x - me.x, b = y - me.y, t = (a * u[1] - b * u[0]) / n; if (t < .3 || t > bd || Math.abs((X * t - a) * u[0] + (Y * t - b) * u[1]) > w / 2 + .2) return false; bd = t; return true }
  for (const d of at?.here?.doors || []) { const r = d.leaf && at.by.get(d.a === at.here.r ? d.b : d.a); if (r && r !== at.here && meets(d.x, d.y, d.z ?? at.here.z, d.u, d.w)) best = at.label(r) }
  for (const w of ways(s)) { if (flat(w) || !w.id || (at && w.r !== undefined && w.r !== at.here?.r)) continue; const nb = space(w.id); if (!w.doors.length && !(nb && facing(s, w, nb)?.doors.length)) continue; if (meets(...w.c, w.u, w.w)) best = nb?.rooms ? nb.rooms.label(nb.rooms.at(...between(s.id, w.id).at(out(w, w.off + 1.4)))) : called(s, w) }
  return best
}
// a marker that jumps to another room is not needed where one can now walk through the doorway
export const leads = (s, t) => ways(s).some(w => !flat(w) && w.id && [t.from, t.at].some(p => Math.hypot(p[0] - w.c[0], p[1] - w.c[1]) < 5 && Math.abs(p[2] - w.c[2]) < 6))
// from one space's frame to another's. org: [x, y, z] of its own zero point in the ship, and degrees anticlockwise seen from above when it is turned
const memo = new Map()
export function between(a, b) {
  const key = a + '>' + b; let T = memo.get(key); if (T) return T
  const [ax, ay, az, ad = 0] = org(a), [bx, by, bz, bd = 0] = org(b), K = Math.PI / 180, t = (ad - bd) * K, c = Math.cos(t), s = Math.sin(t), qc = Math.cos(bd * K), qs = Math.sin(bd * K), dx = ax - bx, dy = ay - by, X = dx * qc + dy * qs, Y = dy * qc - dx * qs, Z = az - bz
  T = { turn: t, c, s, at: p => [c * p[0] - s * p[1] + X, s * p[0] + c * p[1] + Y, p[2] + Z], way: u => [c * u[0] - s * u[1], s * u[0] + c * u[1]], M: new THREE.Matrix4().makeRotationY(t).setPosition(X * FT, Z * FT, -Y * FT) }; memo.set(key, T); return T
}
// ---- doorways
// an opening in a floor or a ceiling (n points up or down): u is the way up the stairs, h its length along that, w across
const flat = p => !!p.n[2], against = (a, b) => a[0] * b[0] + a[1] * b[1] + (a[2] || 0) * (b[2] || 0) < -.7, way3 = (T, p) => [...T.way(p.n), p.n[2] || 0]
const within = (w, x, y, m = 0) => { const a = x - w.c[0], b = y - w.c[1]; return Math.abs(a * w.u[0] + b * w.u[1]) < w.h / 2 + m && Math.abs(b * w.u[0] - a * w.u[1]) < w.w / 2 + m }
const meets = (id, c, n) => known[id]?.some(v => gone(v.c, c) < 2.6 && against(v.n, n))
const out = (p, l) => [p.c[0] - p.n[0] * l, p.c[1] - p.n[1] * l, p.c[2] - (p.n[2] || 0) * l], gone = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2])
function resolve(id, p) {
  if (dead.has(p.to)) return null; if (p.to !== id && entry(p.to)) return flat(p) && !meets(p.to, between(id, p.to).at(p.c), way3(between(id, p.to), p)) ? null : p.to; const l = decks[p.to]; if (!l) return null   // where two sections hold the same y, the one that has this doorway too, or else the one it lies deeper in
  const o = org(id), T = (o[3] || 0) * Math.PI / 180, q = out(p, 1.5), y = Math.sin(T) * q[0] + Math.cos(T) * q[1] + o[1], miss = e => Math.max(e.y0 - y, y - e.y1, -20), has = e => { const T = between(id, e.id), c = T.at(p.c), n = way3(T, p); return !known[e.id] ? 1 : meets(e.id, c, n) ? 0 : 2 }
  const e = l.filter(e => e.id !== id && miss(e) < 4).map(e => [has(e), miss(e), e.id]).sort((a, b) => a[0] - b[0] || a[1] - b[1])[0]; return e && !dead.has(e[2]) && e[0] !== 2 && !(flat(p) && e[0]) ? e[2] : null   // 2: that stretch is built, but has no doorway here: what lies behind is still to come
}
// named rooms have the better doorway, so where two linings meet theirs is seen, from both sides alike
export const wins = (a, b) => !!a.J?.rooms === !!b.J?.rooms ? a.id < b.id : !a.J?.rooms
// A room made before its neighbours may be shorter or narrower than the plan. A doorway that would open onto nothing in it stays shut
const firm = new Map()
function sound(s, w, nb) {
  const T = between(s.id, nb.id), old = w.made ? s : nb; if (old.rooms || (!w.made && meets(nb.id, T.at(w.c), way3(T, w)))) return true; const o = org(s.id), key = [s.id, nb.id].sort() + w.c.map((x, i) => Math.round((x + o[i]) / 3)); let k = firm.get(key)
  if (k === undefined) firm.set(key, k = asIn(old, () => [1.2, 2, 3, 4, 5, 6].some(l => { const [x, y, z] = w.made ? out(w, -l) : T.at(out(w, l)), g = floor(x, y, z, 1.2, 1.2); return g !== null && fits(x, y, g) }))); return k
}
// every way out of a space: its own doorways, and the far side of those that other spaces have into it. Worked out again when a space comes or goes
export function ways(s) {
  if (s.tide === tide.n) return s.ways; s.tide = tide.n; for (const [id, q] of spaces()) if (q.J?.portals) known[id] = [...q.J.portals, ...(entry(id)?.portals || [])]; const mine = [...(s.J?.portals || []), ...(entry(s.id)?.portals || [])]
  const W = s.ways = mine.map(p => ({ ...p, fl: p.id, id: resolve(s.id, p), off: flat(p) ? .04 : .175, doors: [] }))
  for (const id in known) { if (id === s.id || dead.has(id) || !entry(id)) continue; for (const p of known[id]) { if (p.to !== s.id && !decks[p.to]?.some(q => q.id === s.id)) continue; if (resolve(id, p) !== s.id) continue
    const T = between(id, s.id), c = T.at(p.c), n = way3(T, p), w = W.find(w => gone(w.c, c) < 2.6 && against(w.n, n)); if (flat(p)) { if (w) w.id = id; continue } if (w) { w.id = id; w.off = Math.max(0, Math.min(.6, ((w.c[0] - c[0]) * w.n[0] + (w.c[1] - c[1]) * w.n[1]) / 2)) } else W.push({ ...p, c: T.at(out(p, .35)), u: T.way(p.u), n: [-n[0], -n[1]], id, to: id, off: .175, doors: [], made: true, r: undefined }) } }
  for (const w of W) { if (w.id && APART[s.id] === w.id) w.id = null; const nb = w.id && w.id !== s.id && !flat(w) && space(w.id); if (nb && !sound(s, w, nb)) w.id = null; w.lost = w.id ? 0 : near(s, w); w.cut = flat(w) && !w.id && !!entry(s.id)?.through?.some(t => t.to === w.to) }   // cut: a stair that carries on in another file by an instant change of place. It stays open
  for (const d of s.doors || []) { d.way = null; const w = W.filter(w => !flat(w) && Math.abs(w.c[2] - d.z) < 1.5).map(w => [Math.hypot(w.c[0] - d.x, w.c[1] - d.y), w]).sort((a, b) => a[0] - b[0])[0]; if (w && w[0] < 2) { d.way = w[1]; w[1].doors.push(d) } }
  // one leaf to a doorway: a real one before a plain stand-in, then the better room's
  for (const w of W) { const nb = w.id && space(w.id), theirs = nb && nb !== s ? facing(s, w, nb)?.doors || [] : []; for (const d of w.doors) hide(s, d, w.off < .3 && theirs.some(e => d.standin === e.standin ? !wins(s, nb) : !!d.standin)); const b = s.backs?.[W.indexOf(w)]; if (b && !b.moved && w.off >= .3 && theirs.length) { b.moved = true; const q = (2 * w.off - .34) * FT; b.matrix.elements[12] -= w.n[0] * q; b.matrix.elements[14] += w.n[1] * q; b.updateMatrixWorld(true) } }
  // a room that has no doorway here itself gets one cut, as soon as there is something to see through it
  if (!s.rooms) { const cuts = s.cuts ??= new Map(), on = new Set(); for (const w of W) if (w.made && space(w.id)) { const k = w.c.map(x => Math.round(x * 4)).join(); on.add(k); if (!cuts.has(k)) cuts.set(k, carve(s, w)); w.face = Math.max(0, cuts.get(k).face) } for (const [k, c] of cuts) { const o = on.has(k); c.lid.visible = !o; c.rim.visible = o; for (const p of c.out) p.off = o } s.stir = true }
  s.shut = (s.hatch || []).filter((o, i) => o && !W[i].id && !W[i].cut); s.plugs?.forEach((o, i) => { if (o) o.visible = !W[i].cut && !(W[i].id && space(W[i].id)) })   // an opening with no leaf of its own is closed off until there is something beyond
  return W
}
// the same doorway as the space beyond has it
function facing(s, w, nb) { ways(nb); const c = between(s.id, nb.id).at(w.c); return nb.ways?.find(v => v.id === s.id && gone(v.c, c) < 2.6) }
const leaves = w => w ? w.doors.filter(d => !d.off) : []
// ---- what is in the picture: the space the visitor is in, and those that show through its doorways, and through theirs
const FULL = [-1, -1, 1, 1], BIAS = .004, V = [], cams = [], pv = new THREE.Matrix4(), m4 = new THREE.Matrix4(), box = [0, 1, 2, 3, 4, 5, 6, 7].map(() => new THREE.Vector4())
const eyeOf = c => { const e = c.matrixWorld.elements; return [e[12] / FT, -e[14] / FT, e[13] / FT] }
const lens = (c, bias) => { c.projectionMatrix.copy(cam.projectionMatrix); c.projectionMatrix.elements[14] *= 1 + bias; c.projectionMatrixInverse.copy(c.projectionMatrix).invert() }
// a leaf seen as a box, for the doors that stand out into the room from the space beyond
const solid = (l, rect) => { const b = l.p.h.box, m = m4.multiplyMatrices(pv, l.p.m); let i = 0, all = null; for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) box[i++].set(x, y, z, 1).applyMatrix4(m); for (const f of [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]) { const r = bounds(f.map(k => box[k]), 4, rect); if (r) all = both(all, r) } return all }
export const seen = V
// what an opening in the floor or the ceiling shows; all of the picture while the eye passes through it
// from one open deck to the next the planking runs on: the opening reaches below the floor, or a thread of sea shows along the joint
const dip = (w, s) => w.k === 'open' && s.J?.sun && space(w.id)?.J?.sun ? 1.6 : .15
const LIP = .7   // the hole in the deck may be a little larger than the plan says. Whatever is nearer hides the rest
const shaft = (pv, eye, w, c, rect) => { if (Math.abs(eye[2] - w.c[2]) < .8 && within(w, eye[0], eye[1], .4)) return rect; [[1, 1], [1, -1], [-1, -1], [-1, 1]].forEach(([i, j], k) => { const a = i * (w.h / 2 + LIP), b = j * (w.w / 2 + LIP); box[k].set((c[0] + w.u[0] * a - w.u[1] * b) * FT, c[2] * FT, -(c[1] + w.u[1] * a + w.u[0] * b) * FT, 1).applyMatrix4(pv) }); return bounds(box, 4, rect) }
export function look(s, me, alone) {
  cam.updateMatrixWorld(); V.length = 0; V.push({ s, cam, rect: FULL, bit: 1, bias: 0, gain: 1, feet: [me.x, me.y, me.z], marks: [], deep: 0 }); const night = !!U.uNight.value, px = R.domElement
  for (let i = 0; i < V.length; i++) {
    const v = V[i], eye = eyeOf(v.cam); pv.multiplyMatrices(v.cam.projectionMatrix, v.cam.matrixWorldInverse); const at = v.s.rooms
    if (at) { if (!i) { at.here = at.at(me.x, me.y, me.z + Math.max(0, me.eye - 2.2), at.here);   /* by the eyes: on a ladder the feet are still a deck below */ v.starts = [[at.here, FULL]] } v.open = v.shut ? new Map(v.starts.map(([r, q]) => [r.r, q])) : at.see(pv, eye, v.starts, night) }
    v.s.backs?.forEach(o => { if (o) o.visible = true }); if (alone || v.shut || v.deep > 2) continue; const T0 = pv.clone()
    for (const w of ways(v.s)) {
      if (!w.id || w.id === s.id || w.id === v.from) continue; const nb = space(w.id); if (!nb) continue; let rect = v.rect; const front = (eye[0] - w.c[0]) * w.n[0] + (eye[1] - w.c[1]) * w.n[1] + (eye[2] - w.c[2]) * (w.n[2] || 0) + w.off; if (front < -.6) continue
      if (at) { const r = at.by.get(w.r) || (w.in ??= at.at(...out(w, -1.2), at.here)); rect = v.open.get(r.r); if (!rect) continue }
      const c = out(w, w.off), tw = facing(v.s, w, nb), mine = leaves(w), theirs = leaves(tw); let q = flat(w) ? shaft(T0, eye, w, c, rect) : opening(T0, eye, c[0], c[1], w.u, w.w + .6, c[2] - dip(w, v.s), c[2] + w.h + .4, rect, .5); const full = q === rect; if (front < 0 && !full) continue
      const T = between(v.s.id, w.id), clear = d => d.a > .004 || (d.glass && front < 40); if (!night && mine.length && !mine.some(clear)) continue; const shut = night || (theirs.length > 0 && !theirs.some(clear)); if (night && mine.length) continue
      if (theirs.length) { pv.multiplyMatrices(T0, between(w.id, v.s.id).M); for (const d of theirs) for (const l of d.leaves) { const r = solid(l, rect); if (r) q = both(q, r) } }
      if (!q || (q[2] - q[0]) * px.width < 5 || (q[3] - q[1]) * px.height < 5) continue
      const start = nb.rooms && [nb.rooms.by.get(tw?.r) || nb.rooms.at(...T.at(out(w, w.off + 1.4))), q], mark = { w, c, full, bit: v.bit, cam: v.cam, doors: theirs, v }, b = v.s.backs?.[v.s.ways.indexOf(w)]; if (b && !shut) b.visible = false; else if (b?.userData.loose && theirs.length) { const l = theirs[0], q = between(w.id, v.s.id).at([l.x, l.y, l.z]); b.userData.loose((w.c[0] - q[0]) * w.n[0] + (w.c[1] - q[1]) * w.n[1] + .2);   /* behind the whole leaf: some hang with their face on the line of the hinges */ b.userData.loose = null } let e = V.find((e, j) => j > i && e.s === nb)
      if (e) { e.rect = both(e.rect, q); e.marks.push(mark); e.shut &&= shut; if (start) e.starts.push(start); continue }
      if (V.length > 7) continue; const c2 = cams[V.length] ??= Object.assign(new THREE.PerspectiveCamera(), { matrixWorldAutoUpdate: false }); e = { s: nb, cam: c2, rect: q, bit: 1 << V.length, bias: v.bias + (wins(nb, v.s) ? BIAS : -BIAS), gain: nb.exposure / s.exposure, feet: T.at(v.feet), marks: [mark], starts: start && [start], deep: v.deep + 1, from: v.s.id, shut }
      c2.matrixWorld.multiplyMatrices(T.M, v.cam.matrixWorld); c2.matrixWorldInverse.copy(c2.matrixWorld).invert(); c2.position.setFromMatrixPosition(c2.matrixWorld); lens(c2, e.bias); V.push(e)
    }
  }
  for (const v of V) if (v.s.J?.sun && !v.shut) dress(v.s, v.cam.position, v.feet, v.gain)   // shadow maps are drawn before the picture is begun
  return V
}
// ---- drawing. All in one picture, so that contact shading, glow and tone run over the lot: first the solid things here, then each space beyond, held to its doorways by a stencil, and last the glass and water here
const sheet = new THREE.Scene(), unit = new THREE.PlaneGeometry(1, 1), cube = new THREE.BoxGeometry(1, 1, 1), stamp = f => new THREE.ShaderMaterial({ side: THREE.DoubleSide, colorWrite: false, depthWrite: false, stencilWrite: true, stencilFunc: THREE.EqualStencilFunc, stencilZPass: THREE.ReplaceStencilOp, vertexShader: `void main(){ gl_Position=${f}; }`, fragmentShader: 'void main(){ gl_FragColor=vec4(1.); }' })
const FLAT = stamp('projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.)'), OVER = stamp('vec4(position.xy*2.,-1.,1.)'), stamps = [], sc = new THREE.Vector4(); sheet.matrixWorldAutoUpdate = false
const press = (n, geo, mat) => { const o = stamps[n] ??= (() => { const o = new THREE.Mesh(geo, mat); o.frustumCulled = false; o.matrixAutoUpdate = false; sheet.add(o); return o })(); o.geometry = geo; o.material = mat; o.visible = true; return o.matrixWorld }
// looking in from the open deck: the plane of the nearest doorway, for the panes of its door
const outside = v => { const o = U.uOut.value; o.set(0, 0, 0, 1e9); if (!v?.from || v.s.J?.sun || !space(v.from)?.J?.sun) return; const e = eyeOf(v.cam); let b = 1e9; for (const w of ways(v.s)) if (w.id === v.from && !w.n[2]) { const d = Math.hypot(e[0] - w.c[0], e[1] - w.c[1], e[2] - w.c[2]); if (d < b) { b = d; o.set(w.n[0], 0, -w.n[1], (w.n[0] * w.c[0] + w.n[1] * w.c[1]) * FT) } } }
// after dark a shut door stands in the light of the deck, not in the light of the room it was made with
const day = new THREE.Vector3(), duskOn = v => { const o = U.uNight.value && space(v.from); if (!o?.walls?.length) return false; const M = between(v.from, v.s.id).M; day.copy(U.uDay.value); U.uDay.value.multiplyScalar(5); nightLamps((v.s.dusk ??= {})[v.from] ??= o.walls.map(p => p.clone().applyMatrix4(M)), v.cam.position); return true }
function mark(v) {
  for (const k of v.marks) {
    let n = 0; if (k.full) press(n++, unit, OVER); else if (flat(k.w)) { const { w, c } = k, h = w.h + LIP * 2, l = w.w + LIP * 2; press(n++, unit, FLAT).set(-w.u[1] * l * FT, w.u[0] * h * FT, 0, c[0] * FT, 0, 0, 1, c[2] * FT, -w.u[0] * l * FT, -w.u[1] * h * FT, 0, -c[1] * FT, 0, 0, 0, 1) } else { const { w, c } = k, d = dip(w, k.v.s), h = w.h + .3 + d, l = w.w + .6; press(n++, unit, FLAT).set(w.u[0] * l * FT, 0, 0, c[0] * FT, 0, h * FT, 0, (c[2] - d + h / 2) * FT, -w.u[1] * l * FT, 0, 1, -c[1] * FT, 0, 0, 0, 1) }
    for (const [cm, m] of [[k.cam, 0], [v.cam, 1]]) { if (m) { n = 0; for (const d of k.doors) for (const l of d.leaves) { const b = l.p.h.box; press(n++, cube, FLAT).multiplyMatrices(l.p.m, m4.makeScale(b.max.x - b.min.x + .03, b.max.y - b.min.y + .03, b.max.z - b.min.z + .03).setPosition((b.min.x + b.max.x) / 2, (b.min.y + b.max.y) / 2, (b.min.z + b.max.z) / 2)) } }
      if (!n) continue; for (let i = n; i < stamps.length; i++) stamps[i].visible = false; for (const q of [FLAT, OVER]) { q.stencilRef = k.bit | v.bit; q.stencilFuncMask = k.bit; q.stencilWriteMask = v.bit } R.render(sheet, cm) }
  }
}
const furnish = v => { if (v.s.rooms) v.s.rooms.set(v.open); herds(v.s, v.cam, v.rect === FULL ? null : v.rect) }
// the room a looking glass shows, on a picture of its own
function inGlass(v, rt) {
  const s = v.s, b = (s.backs || []).map(o => o?.visible), eye = eyeOf(v.cam), at = s.rooms, q = R.state.buffers.stencil; if (at) { if (!v.room) return; pv.multiplyMatrices(v.cam.projectionMatrix, v.cam.matrixWorldInverse); v.open = at.see(pv, eye, [[v.room, v.rect]], false) }
  s.backs?.forEach(o => { if (o) o.visible = true }); R.setRenderTarget(rt); R.autoClear = false; R.setClearColor(U.uNight.value ? 0 : s.back, 1); q.setClear(1); R.clear(true, true, true); furnish(v); dress(s, cam.position, V[0].feet, 1); v.cam.layers.enableAll(); R.render(s.scene, v.cam); s.backs?.forEach((o, i) => { if (o) o.visible = b[i] })
}
export function paint(main) {
  reflect(V[0], main, inGlass); R.setRenderTarget(main); arm(true)
  const root = V[0], q = R.state.buffers.stencil, n = main.samples, W = main.width, H = main.height; R.autoClear = false; R.setClearColor(U.uNight.value ? 0 : root.s.back, 1); q.setClear(1); R.clear(true, true, true); furnish(root); dress(root.s, cam.position, root.feet, 1)
  if (V.length < 2) { cam.layers.enableAll(); R.render(root.s.scene, cam); return }
  main.fine = n; main.samples = 0; cam.layers.set(0); R.render(root.s.scene, cam); arm(false)   // the glasses stand in this space only. samples 0: the soft edges are worked out once, after the last piece
  for (const v of V.slice(1)) {
    const [a, b, c, d] = v.rect, x = Math.max(0, Math.floor((a + 1) / 2 * W) - 2), y = Math.max(0, Math.floor((b + 1) / 2 * H) - 2); R.state.scissor(sc.set(x, y, Math.min(W, Math.ceil((c + 1) / 2 * W) + 2) - x, Math.min(H, Math.ceil((d + 1) / 2 * H) + 2) - y)); R.state.setScissorTest(true)
    mark(v); q.setTest(true); q.setMask(0); q.setFunc(THREE.EqualStencilFunc, v.bit, v.bit); q.setOp(THREE.KeepStencilOp, THREE.KeepStencilOp, THREE.KeepStencilOp); q.setLocked(true)
    furnish(v); outside(v); dress(v.s, v.cam.position, v.feet, v.gain); const dark = v.shut && duskOn(v); if (v.shut) v.cam.layers.set(2); else { v.cam.layers.set(0); v.cam.layers.enable(1) } R.render(v.s.scene, v.cam); if (dark) U.uDay.value.copy(day); q.setLocked(false); q.setTest(false); R.state.setScissorTest(false)
  }
  outside(); main.samples = n; main.fine = 0; arm(true); dress(root.s, cam.position, root.feet, 1); cam.layers.set(1); R.render(root.s.scene, cam); cam.layers.enableAll()
}
// ---- doors, here and next door
export function tend(s, me, pace, dt, calm, shut) {
  const f = [me.x, me.y, me.z], can = s => d => !shut && (!d.way || !!(d.way.id && space(d.way.id))) && lifts.may(s, d); lifts.run(s, me, dt); if (s.J?.lifts) lifts.wait(s, f, dt); ways(s); swing(s, f, pace, dt, calm, can(s)); for (const [id, q] of spaces()) if (q !== s && q.doors?.length) { ways(q); const g = s.ways.some(w => w.id === id) ? between(s.id, id).at(f) : null; if (q.J?.lifts) lifts.wait(q, g, dt); swing(q, g, pace, dt, calm, can(q)) }
}
// ---- stepping through. The way the visitor has just taken, if any
let was = null
// between decks it is the eye that decides: once it is past the level of the upper floor, the visitor is on the other deck. fl: the ladder being climbed
export function through(s, me, fl) {
  const p = [me.x, me.y, me.z], o = was; was = { s, p }; for (const w of ways(s)) if (flat(w) && w.id && (fl ? w.fl === fl : within(w, me.x, me.y, .8))) { const e = me.z + (me.eye ?? 5.35) - w.c[2]; if (w.n[2] > 0 ? e < -.06 : e > .06) return w }
  if (fl || !o || o.s !== s || gone(o.p, p) > 4.5) return null
  for (const w of ways(s)) { if (flat(w)) continue; const f = q => (q[0] - w.c[0]) * w.n[0] + (q[1] - w.c[1]) * w.n[1] + w.off + .06, a = f(o.p), b = f(p); if (b >= 0 || a < -1.6) continue; const t = a > 0 ? a / (a - b) : 1, x = o.p[0] + (p[0] - o.p[0]) * t - w.c[0], y = o.p[1] + (p[1] - o.p[1]) * t - w.c[1]; if (Math.abs(x * w.u[0] + y * w.u[1]) < w.w / 2 + .5 && me.z > w.c[2] - 2.5 && me.z < w.c[2] + w.h) return w } return null
}
export const landed = (s, me) => { was = { s, p: [me.x, me.y, me.z] }; held = '' }
// ---- walking. In a doorway the visitor meets the walls and floors of both spaces
let held = '', self = null
export function reach(s, me) { self = me; const l = []; for (const w of ways(s)) { const nb = w.id && space(w.id); if (nb && flat(w)) { if (within(w, me.x, me.y, 2.6) && !l.includes(nb)) l.push(nb) } else if (nb && Math.abs(me.z - w.c[2]) < 4 && Math.abs((me.x - w.c[0]) * w.n[0] + (me.y - w.c[1]) * w.n[1] + w.off) < 2.4 + (w.face || 0) && Math.abs((me.x - w.c[0]) * w.u[0] + (me.y - w.c[1]) * w.u[1]) < w.w / 2 + 1 && !l.includes(nb)) l.push(nb) } const k = s.id + '|' + tide.n + '|' + l.map(q => q.id).join(); if (k !== held) { held = k; lean(s, l.map(q => [q, between(s.id, q.id)])); clear(s.ways.filter(w => !flat(w) && l.some(q => q.id === w.id))) } }
const over = (w, x, y, z) => Math.abs((x - w.c[0]) * w.u[0] + (y - w.c[1]) * w.u[1]) < w.w / 2 + .3 && z > w.c[2] - 3 && z < w.c[2] + w.h
// a room's bounds, let out at its doorways. Where nothing lies beyond, the doorway is shut: no nearer than an arm's length, but always free to step back
export const limits = (s, base) => (x, y, z) => {
  // Intermediate treads in the galley spiral have their own floor even if
  // the next flight beyond this well has yet to stream in.
  if ((s.id==='deckA2'||s.id==='deckC4') && Math.abs(x+8.23)<.43 && Math.abs(y+278)<.40 && Math.abs(z)<.12) return true
  for (const w of ways(s)) { if (flat(w)) { if (within(w, x, y, .2) && (w.n[2] > 0 ? Math.abs(z - w.c[2]) < 2 : z > w.c[2] - 6.4)) { if (w.id && space(w.id)) return true; if (!self || !within(w, self.x, self.y, .2)) return false } continue } const d = (x - w.c[0]) * w.n[0] + (y - w.c[1]) * w.n[1]; if (d < 2 + (w.face || 0) && d > -1.6 && over(w, x, y, z)) return !!w.id || d > Math.min(.85, self ? (self.x - w.c[0]) * w.n[0] + (self.y - w.c[1]) * w.n[1] - 1e-3 : .85) } return base ? base(x, y, z) : true }
// the threshold itself, should neither side have laid a sill
export const sill = s => (x, y, z) => { for (const w of ways(s)) { if (flat(w)) continue; const d = (x - w.c[0]) * w.n[0] + (y - w.c[1]) * w.n[1]; if (d < .7 + (w.face || 0) && d > -w.off * 2 - .7 && Math.abs(z - w.c[2]) < 1.3 && over(w, x, y, z)) return w.c[2] } return null }
// ---- fetching what lies ahead: whatever is behind a doorway within 30 ft, the nearest first; along open passages, sooner
let next = 0; const ROOM = touch ? 1 : 4   // besides the present one: with five a walk along F Deck held 1.3 GB, with four it stays under 1.2
// after a jump across the ship there may be too many in memory. On a phone, all but the present one go before the next is fetched
export const tidy = before => { if (!before) trim(ROOM + 1); else if (touch) trim(1) }
export function ahead(s, me, t, joins, reach = 30) {
  if (t < next) return; next = t + .25; const L = []; for (const w of ways(s)) if (w.id) { const d = Math.hypot(me.x - w.c[0], me.y - w.c[1], (me.z - w.c[2]) * 1.5) - w.w / 2; if (d < (w.k === 'open' ? 130 : reach)) L.push([d, w.id]) }
  for (const { box: b, to } of joins || []) { const d = Math.hypot(Math.max(b[0] - me.x, me.x - b[1], 0), Math.max(b[2] - me.y, me.y - b[3], 0), Math.max(b[4] - me.z, me.z - b[5], 0)); if (d < 30) L.push([d, to]) }
  const far = lifts.wants(s, me); if (far) L.push([-1, far]); const want = [...new Set(L.sort((a, b) => a[0] - b[0]).map(q => q[1]))].filter(id => !dead.has(id) && id !== s.id).slice(0, ROOM); for (const id of [...want].reverse()) { const q = space(id); if (q) fresh(q) } fresh(s); if (touring()) return
  const id = want.find(id => !space(id)); if (!id) return; const keep = new Set(want); trim(ROOM, keep); load(id).catch(e => { console.info('Not on the page yet:', id, e.message); dead.add(id); tide.n++; if (!/^not found/.test(e.message)) setTimeout(() => { dead.delete(id); tide.n++ }, 2e4) })
}
// ---- what a click falls on: something here, a shut door, or a place seen through an open doorway
const tip = new THREE.Vector2(), P0 = new THREE.Vector3()
const passes = (r, w, c, cm) => { r.setFromCamera(tip, cm); const o = r.ray.origin, d = r.ray.direction; if (flat(w)) { const t = (c[2] * FT - o.y) / d.y; if (!(t > 0) || d.y * w.n[2] >= 0) return 0; P0.copy(d).multiplyScalar(t).add(o); return within(w, P0.x / FT, -P0.z / FT, .05) ? t : 0 } const dn = d.x * w.n[0] - d.z * w.n[1], t = ((c[0] * FT - o.x) * w.n[0] + (c[1] * FT + o.z) * w.n[1]) / dn; if (!(t > 0) || dn >= 0) return 0; P0.copy(d).multiplyScalar(t).add(o); const x = (P0.x / FT - c[0]) * w.u[0] + (-P0.z / FT - c[1]) * w.u[1], z = P0.y / FT - c[2]; return Math.abs(x) < w.w / 2 + .1 && z > -.2 && z < w.h + .1 ? t : 0 }
const lets = (r, v) => !v.marks.length || v.marks.some(k => (k.full || passes(r, k.w, k.c, k.cam)) && lets(r, k.v))
// the doorways a click went through, from here to there: the same place may show through several
const trail = (r, v) => { if (!v.marks.length) return []; const k = v.marks.find(k => (k.full || passes(r, k.w, k.c, k.cam)) && lets(r, k.v)) || v.marks[0]; return [...trail(r, k.v), k] }
// an opening to walk through: the place beyond is there, and no leaf on either side is shut
const ajar = (s, w) => { const nb = w.id && space(w.id); return !!nb && [leaves(w), leaves(facing(s, w, nb))].every(l => !l.length || l.some(d => d.a > .004)) }
export function pick(r, x, y) {
  tip.set(x, y); r.layers.enableAll(); let best = null; const hits = v => { r.setFromCamera(tip, v.cam); r.far = v.s.far || 60; return r.intersectObjects(v.s.solid, false)[0] }
  for (const v of V) { if (v.shut || !lets(r, v)) continue; const h = hits(v); if (h && (!best || h.distance < best.h.distance)) best = { h, v } }
  // a shut door is no solid thing: of those the click goes through, the nearest counts, and only if nothing stands before it. That goes for the doors cut into an older room's wall as well
  const root = V[0]; let door = null, near = best ? best.h.distance + .1 : Infinity; if (root) for (const w of ways(root.s)) { if (flat(w) || (w.made && !space(w.id)) || ajar(root.s, w)) continue; const t = passes(r, w, w.c, root.cam); if (t && t < near) { near = t; door = w } }
  if (door) return { door }; if (best) best.legs = trail(r, best.v); return best
}
// through a door that is still shut, to a little way inside the place behind it: it opens as one comes near. null where nothing is there yet
export function beyond(w, me) { const nb = w.id && space(w.id), v = V[0]; if (!nb || !v || flat(w)) return null; const [x, y, z] = between(v.s.id, nb.id).at(out(w, w.off * 2 + 2.6)); return trek({ h: { point: new THREE.Vector3(x * FT, z * FT, -y * FT) }, v: { s: nb, marks: [] }, legs: [{ w, v }] }, me) }
// a stair that runs on past the opening is in the maps of both decks: the places on it that lie in both
const sharedSteps = new Map()
function common(s, nb, w) {
  if (!s.nav || !nb.nav) return null; const key = [s.id, nb.id, ...w.c].join('|'); if (sharedSteps.has(key)) return sharedSteps.get(key); const T = between(s.id, nb.id), L = []
  for (let k = 0; k < s.nav.n; k++) { const q = s.nav.pos(k); if (Math.abs(q.z - w.c[2]) > 9 || !within(w, q.x, q.y, 5)) continue; const t = T.at([q.x, q.y, q.z]), m = nb.nav.near(...t); if (m == null) continue; const r = nb.nav.pos(m); if (Math.hypot(r.x - t[0], r.y - t[1]) < .5 && Math.abs(r.z - t[2]) < .35) L.push([q, r]) }
  sharedSteps.set(key, L); return L
}
// a wide opening is crossed where the way to the place clicked on goes through it, or a little to one side, wherever there is a floor
function wide(s, nb, w, p, to, T, leg) {
  const off = (x, y) => (x - w.c[0]) * w.n[0] + (y - w.c[1]) * w.n[1], a = off(p.x, p.y), b = off(to[0], to[1]), t = Math.abs(a - b) < .1 ? .5 : Math.min(1, Math.max(0, a / (a - b))), m = w.w / 2 - 1.3
  const side = (p.x + (to[0] - p.x) * t - w.c[0]) * w.u[0] + (p.y + (to[1] - p.y) * t - w.c[1]) * w.u[1]
  for (const d of [0, -3, 3, -7, 7, -12, 12, -20, 20]) { const l = Math.min(m, Math.max(-m, side)) + d; if (Math.abs(l) > m) continue; const at = k => [w.c[0] + w.u[0] * l + w.n[0] * k, w.c[1] + w.u[1] * l + w.n[1] * k], [x, y] = at(1.1), z = asIn(s, () => floor(x, y, p.z, 6, 2)); if (z === null || !asIn(s, () => fits(x, y, z))) continue
    const q = T.at([...at(-w.off * 2 - 1.1), z]), g = asIn(nb, () => floor(q[0], q[1], q[2], 3, 1.5)); if (g === null || !asIn(nb, () => fits(q[0], q[1], g))) continue; if (leg([x, y, z])) return { x: q[0], y: q[1], z: g } }
  return null
}
// the way there, through the doorways between, all in the frame of the space the visitor is in
export function trek({ h, v, legs = [] }, me) {
  const root = V[0].s, to = [h.point.x / FT, -h.point.z / FT, h.point.y / FT], way = []; let s = root, p = { x: me.x, y: me.y, z: me.z, swim: me.swim }
  const leg = (q, last) => { const T = between(s.id, root.id), r = asIn(s, () => s.nav ? (s.nav.join(CLIMBS[s.id] || []), s.nav.route(p, ...q)) : feel(p, ...q)); if (!r) return false; for (const n of last ? r : [...r, { x: q[0], y: q[1], z: q[2] }]) { const [x, y, z] = T.at([n.x, n.y, n.z]); way.push({ ...n, x, y, z }) } return true }
  const step = () => { const [x, y, z] = between(s.id, root.id).at([p.x, p.y, p.z]); way.push({ x, y, z }) }   // over the threshold, even if the place clicked on lies right behind it
  for (const [n, { w, v: e }] of legs.entries()) {
    if (flat(w)) { const nb = space(w.id), L = common(e.s, nb, w), goal = n < legs.length - 1 ? legs[n + 1].w.c : to; if (L?.length) {
      const far = ([q, r]) => Math.hypot(q.x - p.x, q.y - p.y, (q.z - p.z) * 2) + Math.hypot(r.x - goal[0], r.y - goal[1], (r.z - goal[2]) * 2), D = L.map(c => [far(c), c]).sort((a, b) => a[0] - b[0]), T3 = []; for (const [, c] of D) { if (T3.every(o => Math.hypot(o[0].x - c[0].x, o[0].y - c[0].y) > 3)) T3.push(c); if (T3.length > 4) break }
      const on = T3.find(([q]) => { const k = way.length; if (leg([q.x, q.y, q.z])) return true; way.length = k; return false }); if (on) { s = nb; p = { x: on[1].x, y: on[1].y, z: on[1].z }; continue } } }
    if (flat(w)) {   // to the head or the foot of the stairs, and along the treads to the other end. A ladder is only walked up to
      const nb = space(w.id), T = between(e.s.id, nb.id), down = w.n[2] > 0, R = between(e.s.id, root.id), L = climbs(e.s).find(l => l.fl === w.fl); if (L) return leg(L.p.at(-L.ends[0]), true) || way.length ? way : null
      const k = w.h / 2 + 1, l = w.w > 5 ? ((p.x - w.c[0]) * w.u[1] - (p.y - w.c[1]) * w.u[0] < 0 ? -1 : 1) * w.w / 4 : 0 /* a wide stair has a rail down its middle: keep to one side */, top = [w.c[0] + w.u[0] * k + w.u[1] * l, w.c[1] + w.u[1] * k - w.u[0] * l, w.c[2]], low = down ? nb : e.s, t = down ? T.at(top) : top, u = down ? T.way(w.u) : w.u
      const foot = asIn(low, () => { let [x, y, z] = t, level = 0; for (let i = 0; i < 70; i++) { x -= u[0] * .5; y -= u[1] * .5; const g = floor(x, y, z, 1.4, .3); if (g === null) { if (i < 8) continue; return null } level = Math.abs(g - z) < .03 ? level + 1 : 0; z = g; if (level > 3 && z < t[2] - 3) return [x, y, z] } return null }); if (!foot) return null
      const g = down ? top : foot; if (Math.hypot(p.x - g[0], p.y - g[1]) < 3.2) { p = { x: g[0], y: g[1], z: g[2] }; step() } else if (!leg(g)) return null; const far = down ? between(nb.id, root.id).at(foot) : R.at(top); way.push({ x: far[0], y: far[1], z: far[2] }); const q = down ? foot : T.at(top); s = nb; p = { x: q[0], y: q[1], z: q[2] }; continue
    }
    const nb = space(w.id), T = between(e.s.id, nb.id); if (w.w > 6) { const on = wide(e.s, nb, w, p, between(root.id, e.s.id).at(to), T, leg); if (on) { s = nb; p = on; step(); continue } }
    if (!leg(out(w, -1.1))) return null; const q = T.at(out(w, w.off * 2 + 1.1)); s = nb; p = { x: q[0], y: q[1], z: q[2] }; step() } return leg(to, true) || way.length ? way : null
}
