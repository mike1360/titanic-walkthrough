import {reviewDoors,netArea} from './plan-review.js'
import {describe} from './visits.js'
import berths from './berths.json'
import {deepSpaces} from './deep.js'
import {deckhouseSpawns, deckhouseHost, deckhouseNotes} from './deckhouse.js'
// The deck plans: a side view of the ship to choose a deck from, the deck itself to look over, a search that knows every room, and a way to go to the rooms that are built.
// openPlan({ el, spaces, here, count, go }) fills el and shows her where she is. Everything on the plans comes from public/plan.json, which blender/planweb.py writes.
//   here   { id, x, y, z, yaw } in the frame of the space she is in, or a function returning that      go(spaceId, [x, y, z, yaw, pitch] or nothing)
//   count  (space) => how many of its markers she has found      A room is built if a space claims it, or if its deck section is listed in public/decks.json
import './plan.css'
const B = import.meta.env.BASE_URL, TAU = Math.PI * 2, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), calm = () => matchMedia('(prefers-reduced-motion:reduce)').matches
const CLASS = { f: 'First class', s: 'Second class', t: 'Third class', c: 'Crew', o: 'Stores and cargo', m: 'Machinery', p: 'Passages and open decks' }
// full tint for rooms that can be visited, and the paler wash for those still to be built
const TINT = { f: ['#f1d59a', '#f3e6c8'], s: ['#c3d8bf', '#e3e6cf'], t: ['#b5d1da', '#dce3dc'], c: ['#e4c3b4', '#f0dfd0'], o: ['#d9cc9c', '#ebe3c8'], m: ['#cbc3b4', '#e5dccb'], p: ['#fffaf0', '#faf4e6'] }
const INK = '#1d1712', SEPIA = '#5a4b38', WALL = '#a3916f', PAPER = '#efe6d2', GROUND = '#f5edda', BRASS = '#b9812b', AMBER = '#e6a93f'
const DISP = '"Goudy Bookletter 1911",Georgia,serif', BODY = '"Libre Franklin Variable","Libre Franklin",sans-serif'
const DECKID = { BOAT: 'boatdeck', O: 'orlop', T: 'tank' }, OPEN = new Set(['BOATDECK', 'F-PROM', 'PROMB', 'S-PROM', 'FCSLE', 'POOP', 'WELLFWD', 'WELLAFT', 'PRIVPROM'])

let P, loading, el, $, opt, D, canvas, ctx, W = 0, H = 0, K = 1, raf = 0, anim = null, old = null, hover = null, pick = null, soul = null, lit = [], query = '', me = null, watch = 0, ringed = false
const V = { d: 0, u: 0, v: 0, s: 4 }

// ---------- the data
const run = f => { const a = new Float32Array(f.length); let u = 0, v = 0; for (let i = 0; i < f.length; i += 2) { a[i] = (u += f[i]) / 10; a[i + 1] = (v += f[i + 1]) / 10 } return a }
const trace = (c, p, shut = true) => { c.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) c.lineTo(p[i], p[i + 1]); if (shut) c.closePath() }
const inside = (u, v, p) => { let c = false; for (let i = 0, j = p.length - 2; i < p.length; j = i, i += 2) if ((p[i + 1] > v) !== (p[j + 1] > v) && u < (p[j] - p[i]) * (v - p[i + 1]) / (p[j + 1] - p[i + 1]) + p[i]) c = !c; return c }
const within = (r, u, v) => u >= r.b[0] && u <= r.b[2] && v >= r.b[1] && v <= r.b[3] && inside(u, v, r.p) && !r.h.some(h => inside(u, v, h))
const plain = t => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’'‘]/g, '').replace(/[^a-z0-9]+/g, ' ').trim()
async function load() {
  const J = await fetch(B + 'plan.json').then(r => { if (!r.ok) throw new Error('plan ' + r.status); return r.json() }), S = await fetch(B + 'decks.json').then(r => r.json()).catch(() => ({})), rooms = []
  const sections = new Map(); for (const [deck, L] of Object.entries(S || {})) if (Array.isArray(L)) for (const s of L) sections.set(s.id, { ...s, deck })
  const decks = J.decks.map((d, n) => {
    const R = d.rooms.map((o, i) => {
      const k = J.kinds[o.k], p = run(o.p), h = (o.h || []).map(run), b = [1e9, 1e9, -1e9, -1e9]; let a = 0, x = 0, y = 0
      for (let j = 0, q = p.length - 2; j < p.length; q = j, j += 2) { const c = p[q] * p[j + 1] - p[j] * p[q + 1]; a += c; x += (p[q] + p[j]) * c; y += (p[q + 1] + p[j + 1]) * c; b[0] = Math.min(b[0], p[j]); b[1] = Math.min(b[1], p[j + 1]); b[2] = Math.max(b[2], p[j]); b[3] = Math.max(b[3], p[j + 1]) }
      const c = o.c || k[1], name = o.n || k[3], num = /^[A-G]-\d+$/.test(o.s || '') ? o.s : '', short = num ? [num] : (o.s || k[4] || '').split('/').filter(Boolean), r = { i, id: o.i, d: n, k: k[0], c, star: !!(o.t || k[2]) && !num, name, num, short, line: o.l || k[5], kind: k[3], words: (o.w || '') + ' ' + k[6], p, h, b, a: Math.abs(a) / 2, m: a ? [x / 3 / a, y / 3 / a] : [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2], home: o.a, sec: o.z, at: o.g, doors: [], kids: [], mute: short[0] === '-' }
      const ref = d.id+':'+r.id
      const room=berths[ref]
      if(room && (!r.home || r.home===room[0]) && (!r.sec || r.sec===room[0])){
        r.sec=room[0]
        r.cabin=room[1]
      }
      const compartment = deepSpaces.find(q=>q.planRefs?.includes(ref))
      if (compartment) {
        r.home = compartment.id
        r.stand = compartment.planSpawns?.[ref] || compartment.spawn
        r.detail = compartment
      }
      if (d.id === 'BOAT' && deckhouseHost[r.id]) {
        r.home = deckhouseHost[r.id]
        r.stand = deckhouseSpawns[r.id]
        r.detail = deckhouseNotes[r.id]
      }
      describe(r,d.id)
      r.path = new Path2D; trace(r.path, p); h.forEach(q => trace(r.path, q)); r.hay = ' ' + plain(`${r.name} ${r.review || r.k!==k[0]?'':name} ${num} ${r.words} ${CLASS[r.c]}`) + ' '; rooms.push(r); return r
    })
    const links = reviewDoors(d), doors = new Path2D; for (let i = 0; i < links.length; i += 6) { const [a, b, u, v, g, w] = links.slice(i, i + 6), q = { a, b, u: u / 10, v: v / 10, g: g * Math.PI / 180, w: w / 10 }, x = Math.cos(q.g) * q.w * .42, y = Math.sin(q.g) * q.w * .42; doors.moveTo(q.u - x, q.v - y); doors.lineTo(q.u + x, q.v + y); if (a >= 0) R[a].doors.push(q); if (b >= 0) R[b].doors.push(q) }
    // a room standing inside another without a hole cut for it is drawn after it, and its floor is not lettered over
    R.forEach((r, i) => { for (let j = i - 1; j >= 0; j--) if (R[j].a > r.a && within(R[j], ...r.m)) { r.nest = true; R[j].kids.push(r); break } })
    const steps = new Path2D, wells = new Path2D, blocks = []
    for (const [a, b, c, e, way, n] of d.stairs) { const [u0, u1, v0, v1] = [a, b, c, e].map(q => q / 10); wells.rect(u0, v0, u1 - u0, v1 - v0); blocks.push([u0, v0, u1, v1]); for (let i = 0; i <= n; i++) if (way) { const v = v0 + (v1 - v0) * i / n; steps.moveTo(u0, v); steps.lineTo(u1, v) } else { const u = u0 + (u1 - u0) * i / n; steps.moveTo(u, v0); steps.lineTo(u, v1) } }
    const art = d.art.map(([style, from, q]) => { const p = run(q), path = new Path2D; trace(path, p, style > 0); if (style || from < 2) { const b = [1e9, 1e9, -1e9, -1e9]; for (let j = 0; j < p.length; j += 2) { b[0] = Math.min(b[0], p[j]); b[1] = Math.min(b[1], p[j + 1]); b[2] = Math.max(b[2], p[j]); b[3] = Math.max(b[3], p[j + 1]) } if (from < 5) blocks.push(b) } return { style, from, path } })
    const outline = L => { const q = new Path2D; L.forEach(f => trace(q, run(f))); return q }
    return { ...d, n, rooms: R, doors, steps, wells, blocks, art, hull: outline(d.hull), ghost: d.ghost && outline(d.ghost), ends: [Math.min(...R.map(r => r.b[0])), Math.max(...R.map(r => r.b[2]))] }
  })
  return { decks, rooms, org: J.org, sections, folk: await folk(decks, rooms).catch(e => { console.warn(e); return [] }) }
}
// the people. src/people.json, made by research/people.py: who had which room and how we know. src/everyone.json, made by research/everyone.py: all the other passengers, whose cabins nobody knows
const SURE = { P: 'Documented', S: 'From later researchers', G: 'Uncertain' }, WIKI = 'https://en.wikipedia.org/wiki/Passengers_of_the_Titanic'
async function folk(decks, rooms) {
  const [A, E] = (await Promise.all([import('./people.json'), import('./everyone.json')])).map(m => m.default), by = new Map(), deckOf = q => decks.findIndex(d => d.id === (q.includes(':') ? q.split(':')[0] : q[0]))
  for (const r of rooms) for (const k of [r.num, decks[r.d].id + ':' + r.name]) if (k) (by.get(k) || by.set(k, []).get(k)).push(r)
  const and = L => L.length > 1 ? L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1] : L[0]
  const known = A.map(e => {
    const at = [...new Set(e.r.flatMap(q => by.get(q) || []))], names = e.r.map(q => q.split(':').pop()), d = e.r.length ? deckOf(e.r[0]) : e.d ? deckOf(e.d) : -1, dk = d < 0 ? '' : decks[d].name
    const where = e.r.length ? (names.length > 4 ? names[0] + ' and others' : e.or ? names.join(' or ') : and(names)) + (e.c && dk ? ', ' + dk : '') : e.p && !/^no cabin/.test(e.p) ? cap(e.p) : 'Cabin not known'
    const s = { name: e.n, text: e.w, fate: e.f, how: e.h, g: e.g, src: e.s, or: e.or, c: e.c || 0, at, d, where, hay: ` ${plain(`${e.w} ${e.n} ${e.a || ''}`)} `, key: ` ${plain(e.n)} `, star: e.a ? 9 : 0 }; at.forEach(r => (r.who ||= []).push(s)); return s
  })
  return known.concat(E.map(([name, c, age, ok, boat, home, also]) => ({ name, text: name + (age ? ` (${age})` : ''), fate: ok ? 'Saved' + (boat ? ` in boat ${boat}.` : ', the boat is not certain.') : 'Lost.', c, at: [], d: -1, home, where: 'Cabin not known', src: [['the list of passengers', WIKI]], hay: ` ${plain(`${name} ${also || ''}`)} `, key: ` ${plain(name)} ` })))
}
const RANK = ['Crew', 'First class', 'Second class', 'Third class'], SHADE = ['c', 'f', 's', 't']
const links = L => (L || []).flatMap(([t, u], i) => { const a = node('a', '', t); a.href = u; a.target = '_blank'; a.rel = 'noopener'; return [i ? ', ' : ' Source: ', a] })
/** who had a room, what became of them, and how we know */
function told(s) { const p = node('p', 'p-who'), h = node('small', '', /^Rooms? by the plan/.test(s.how) ? s.how : s.g === 'S' ? cap(`${SURE.S}. ${s.how.replace(/^Later researchers[.;:]? ?/, '')}`.trim()) : `${SURE[s.g]}. ${s.how}`); h.append(...links(s.src)); p.append(node('b', '', s.text.replace(/\.?$/, '.')), ' ' + s.fate, h); return p }
/** the id to enter for this room, or nothing while it is still to be built */
const built = r => { const ids = opt.ids; if (r.home && ids.has(r.home)) return r.home; const s = r.sec && P.sections.get(r.sec); if (!s) return null; return ids.has(s.id) ? s.id : ids.has(s.deck) ? s.deck : opt.sections ? s.id : null }
const org = id => { const s = opt.spaces.find(q => q.id === id), o = s?.org || P.org[id] || (P.sections.has(id) ? [0, 0, -P.decks.find(d => id.startsWith('deck' + d.id))?.z || 0] : null); return o ? [o[0], o[1], o[2], (o[3] ?? P.org[id]?.[3] ?? 0) * Math.PI / 180] : null }
function whereabouts() {
  const h = typeof opt.here === 'function' ? opt.here() : opt.here, o = h && org(h.id); if (!o) return h ? { id: h.id } : null
  const c = Math.cos(o[3]), s = Math.sin(o[3]), x = o[0] + h.x * c - h.y * s, y = o[1] + h.x * s + h.y * c, z = (h.z || 0) + o[2]; let d = 0; P.decks.forEach((q, i) => { if (-q.z > z - 2.6 && Math.abs(-q.z - z) < 40 && -q.z <= z + 2.6) d = -q.z <= -P.decks[d].z ? i : d })
  let best = 1e9; P.decks.forEach((q, i) => { const e = z + q.z; if (e > -2.6 && e < best) { best = e; d = i } }); return { id: h.id, u: y, v: x, yaw: h.yaw + o[3], d }
}
const roomAt = (u, v, d = D, slack = 0) => { let b = null; for (const r of d.rooms) if ((!b || r.a < b.a) && within(r, u, v)) b = r; if (b || !slack) return b; let g = slack; for (const r of d.rooms) { const e = Math.hypot(Math.max(r.b[0] - u, 0, u - r.b[2]), Math.max(r.b[1] - v, 0, v - r.b[3])); if (e < g && r.a < 4000) { g = e; b = r } } return b }

// ---------- what a room says about itself
const cap = t => t[0].toUpperCase() + t.slice(1)
function placeOf(r) { const [u, v] = r.m, wide = r.b[1] < -12 && r.b[3] > 12, side = wide || Math.abs(v) < 7 ? '' : v > 0 ? 'starboard' : 'port', far = r.b[2] - r.b[0] > 260 ? '' : u > 200 ? 'near the bow' : u > 70 ? 'forward' : u > -265 ? 'amidships' : u > -430 ? 'aft' : 'near the stern'; return [P.decks[r.d].name, side && side + ' side', far].filter(Boolean).join(', ') }
function sizeOf(r) { const area = netArea(r), w = r.b[2] - r.b[0], h = r.b[3] - r.b[1]; if (area > .86 * w * h) return `about ${Math.round(Math.max(w, h))} by ${Math.round(Math.min(w, h))} feet`; const n = area > 3000 ? 500 : area > 600 ? 50 : 10; return `about ${(Math.round(area / n) * n).toLocaleString('en-GB')} square feet` }
const kindOf = r => r.num ? r.kind : r.c === 'p' ? '' : CLASS[r.c]

// ---------- where to stand on arriving, and which way to face
function arrival(r, id) {
  if (r.stand) return r.stand.slice()
  if (r.k==='ASHEJECTOR' && /^boiler/.test(id)) return
  if (r.cabin!==undefined && r.sec===id) return {room:r.cabin}
  const s = opt.spaces.find(q => q.id === id), o = org(id); if (!o) return
  const local = (x, y, yaw, z = -P.decks[r.d].z) => { const c = Math.cos(o[3]), n = Math.sin(o[3]), a = x - o[0], b = y - o[1], t = yaw - o[3]; return [+(a * c + b * n).toFixed(2), +(-a * n + b * c).toFixed(2), +(z - o[2]).toFixed(2), +Math.atan2(Math.sin(t), Math.cos(t)).toFixed(3), 0] }
  if (r.at) return local(r.at[0], r.at[1], r.at[2] * Math.PI / 180)
  if (s?.spawn) { const c = Math.cos(o[3]), n = Math.sin(o[3]), [x, y, z] = s.spawn; if (Math.abs((z || 0) + o[2] + P.decks[r.d].z) < 3 && within(r, o[1] + x * n + y * c, o[0] + x * c - y * n) || !s.org && !P.claims?.has(id) && P.org[id] && r.d === s.deck) return }
  let best = null; for (const q of r.doors) { const nu = -Math.sin(q.g), nv = Math.cos(q.g); for (const t of [1, -1]) if (within(r, q.u + nu * t * 1.1, q.v + nv * t * 1.1)) { let far = 1.1; while (far < 40 && within(r, q.u + nu * t * far, q.v + nv * t * far)) far += .5; const o = P.decks[r.d].rooms[q.a === r.i ? q.b : q.a], w = far + (o?.c === 'p' ? 30 : 0); if (!best || w > best.w) best = { w, far, u: q.u, v: q.v, nu: nu * t, nv: nv * t } } }
  if (best) { const k = Math.min(2.1, best.far * .42), u = best.u + best.nu * k, v = best.v + best.nv * k; let a = Math.atan2(best.nv, best.nu); if (r.a > 60 && within(r, ...r.m)) { let e = Math.atan2(r.m[1] - v, r.m[0] - u) - a; e = Math.atan2(Math.sin(e), Math.cos(e)); a += clamp(e, -.85, .85) } return local(v, u, -a) }
  const q = (r.rects ??= rects(r))[0], u = q ? (q[0] + q[2]) / 2 : r.m[0], v = q ? (q[1] + q[3]) / 2 : r.m[1]; return local(v, u, r.b[2] - r.b[0] > r.b[3] - r.b[1] ? 0 : v > 0 ? Math.PI / 2 : -Math.PI / 2)
}

// ---------- lettering: the clear rectangles in each room, and the largest wording that fits one of them
function rects(r, over) {
  const [u0, v0, u1, v1] = r.b, w = u1 - u0, h = v1 - v0, q = Math.max(.3, Math.min(w, h) / 15, Math.sqrt(w * h / 5000)), n = Math.max(1, Math.round(w / q)), m = Math.max(1, Math.round(h / q)), a = w / n, b = h / m, up = new Int16Array(n), best = new Map(), cu = (u0 + u1) / 2, cv = (v0 + v1) / 2
  const shut = P.decks[r.d].rooms.filter(o => o !== r && o.a < r.a && o.b[0] < u1 && o.b[2] > u0 && o.b[1] < v1 && o.b[3] > v0 && (r.kids.includes(o) || within(r, ...o.m))), bl = over ? [] : P.decks[r.d].blocks.filter(o => o[0] < u1 && o[2] > u0 && o[1] < v1 && o[3] > v0)
  for (let j = 0; j < m; j++) {
    const v = v0 + (j + .5) * b
    for (let i = 0; i < n; i++) { const u = u0 + (i + .5) * a; up[i] = inside(u, v, r.p) && !r.h.some(g => inside(u, v, g)) && !shut.some(o => within(o, u, v)) && !bl.some(o => u > o[0] - .4 && u < o[2] + .4 && v > o[1] - .4 && v < o[3] + .4) ? up[i] + 1 : 0 }
    const st = []; for (let i = 0; i <= n; i++) { let from = i; const t = i < n ? up[i] : 0; while (st.length && st.at(-1)[1] > t) { const [s, e] = st.pop(), wide = i - s, g = best.get(e), off = Math.hypot(u0 + (s + wide / 2) * a - cu, v0 + (j + 1 - e / 2) * b - cv); if (!g || wide > g[0] || wide === g[0] && off < g[3]) best.set(e, [wide, s, j + 1 - e, off]); from = s } if (t && (!st.length || st.at(-1)[1] < t)) st.push([from, t]) }
  }
  const out = []; let last = 0; for (const e of [...best.keys()].sort((x, y) => y - x)) { const [wide, s, t] = best.get(e); if (wide > last) { last = wide; out.push([u0 + (s + .5) * a, v0 + (t + .5) * b, u0 + (s + wide - .5) * a, v0 + (t + e - .5) * b]) } } return out.filter(o => o[2] > o[0] && o[3] > o[1])
}
const widths = new Map(), folds = new Map(), SIZES = [34, 30, 26, 23, 20, 18, 16, 14, 13, 12]
const wide = (t, f, gap) => { const k = f + t; let w = widths.get(k); if (w === undefined) { ctx.font = f; ctx.letterSpacing = '0px'; w = ctx.measureText(t).width + gap * t.length; widths.set(k, w) } return w }
function fold(t, n) { const k = n + t; let L = folds.get(k); if (L !== undefined) return L; const w = t.split(' '); L = null; if (n === 1) L = [t]; else if (w.length >= n) { let best = 1e9; const go = (i, left, acc) => { if (left === 1) { const q = [...acc, w.slice(i).join(' ')], m = Math.max(...q.map(x => x.length)); if (m < best) { best = m; L = q } return } for (let j = i + 1; j <= w.length - left + 1; j++) go(j, left - 1, [...acc, w.slice(i, j).join(' ')]) }; go(0, n, []) } folds.set(k, L); return L }
function letter(r, s) {
  if (r.mute || (r.b[2] - r.b[0]) * s < 18 || (r.b[3] - r.b[1]) * s < 13) return null
  if (r.ls === s) return r.lt; r.ls = s
  const face = r.star ? DISP : BODY, weight = r.star ? '' : r.num ? '600 ' : '500 ', top = r.star ? clamp(3.1 * s, 14, 34) : r.num ? clamp(1.9 * s, 12, 16) : clamp(1.35 * s, 12, 14), pad = 3
  const full = r.num ? r.num : r.name.split(',')[0], texts = r.star ? [[full, Math.max(16, top * .62), top], ...r.short.filter(t => t !== '-').map(t => [t, 14, top]), [full, 13, 16]] : r.num ? [[r.num, 12, top]] : [[full, 12, top], ...r.short.filter(t => t !== '-').map(t => [t, 12, top])]
  const sets = [r.rects ??= rects(r)]; if (!sets[0].length || r.star && P.decks[r.d].blocks.some(o => within(r, (o[0] + o[2]) / 2, (o[1] + o[3]) / 2))) sets.push(r.over ??= rects(r, true))
  for (const [halo, R] of sets.entries()) for (const [t, lo, hi] of texts) { const T = t.toUpperCase(); for (const z of SIZES) { if (z > hi || z < lo) continue; const f = weight + z + 'px ' + face, gap = z * (r.star ? .07 : r.num ? .02 : .045)
    for (let n = 1; n <= 4; n++) { const L = fold(T, n); if (!L) break; const w = Math.max(...L.map(q => wide(q, f, gap))), h = z * .78 + (n - 1) * z * 1.18; if (R.some(q => (q[2] - q[0]) * s >= w + pad * 2 && (q[3] - q[1]) * s >= h + pad * 2)) return r.lt = { L, f, z, gap, w, h, R: R.filter(q => (q[2] - q[0]) * s >= w + pad * 2 && (q[3] - q[1]) * s >= h + pad * 2), halo: !!halo } } } }
  return r.lt = null
}

// ---------- drawing
const edge = () => { const h = H / V.s / 2, w = W / V.s / 2, a = -580, b = 314; V.s = clamp(V.s, least(), 30); V.u = w * 2 > b - a ? (a + b) / 2 : clamp(V.u, a - 6 + w, b + 6 - w); V.v = h > 52 ? 0 : clamp(V.v, -58 + h, 58 - h) }
const least = () => Math.min(W / 920, H / 112), snug = () => clamp(H / 109, least(), 11), need = () => { raf ||= requestAnimationFrame(paint) }
const X = u => W / 2 + (u - V.u) * V.s, Y = v => H / 2 + (v - V.v) * V.s, shipAt = (x, y) => [V.u + (x - W / 2) / V.s, V.v + (y - H / 2) / V.s]
let hatch, plank
function weave(kind) { const c = document.createElement('canvas'), n = Math.round(6 * K); c.width = c.height = n; const g = c.getContext('2d'); g.strokeStyle = kind ? 'rgba(90,75,56,.13)' : 'rgba(60,48,34,.16)'; g.lineWidth = K * .8; g.beginPath(); if (kind) { g.moveTo(0, n / 2); g.lineTo(n, n / 2) } else for (const o of [-n, 0, n]) { g.moveTo(o, n); g.lineTo(o + n, 0) } g.stroke(); return ctx.createPattern(c, 'repeat') }
function paint(now) {
  raf = 0; if (!el || el.hidden || !D || !W) return
  if (anim) { const t = clamp((now - anim.t0) / anim.ms, 0, 1), k = t < .5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2; V.s = Math.exp(Math.log(anim.a.s) + (Math.log(anim.b.s) - Math.log(anim.a.s)) * k - anim.dip * Math.sin(Math.PI * k)); V.u = anim.a.u + (anim.b.u - anim.a.u) * k; V.v = anim.a.v + (anim.b.v - anim.a.v) * k; if (t >= 1) { Object.assign(V, anim.b); anim = null } else need(); edge() }
  const c = ctx, s = V.s, px = 1 / s, ship = () => c.setTransform(K * s, 0, 0, K * s, K * (W / 2 - V.u * s), K * (H / 2 - V.v * s)), flat = () => c.setTransform(K, 0, 0, K, 0, 0), [ua, va] = shipAt(-4, -4), [ub, vb] = shipAt(W + 4, H + 4), seen = r => r.b[0] < ub && r.b[2] > ua && r.b[1] < vb && r.b[3] > va, R = D.rooms.filter(seen)
  flat(); c.fillStyle = PAPER; c.fillRect(0, 0, W, H); ship(); c.lineJoin = 'miter'; c.miterLimit = 3; c.lineCap = 'butt'
  if (D.ghost) { c.strokeStyle = '#cdbf9f'; c.lineWidth = px; c.stroke(D.ghost) }
  c.strokeStyle = INK; c.lineWidth = Math.max(2.6 * px, .5); c.stroke(D.hull); c.fillStyle = GROUND; c.fill(D.hull)
  const wall = 2 * clamp(.44, .5 * px, 2.3 * px); c.lineWidth = wall
  for (const on of [false, true]) { c.strokeStyle = on ? INK : WALL; for (const r of R) if (!r.nest && !!r.on === on) c.stroke(r.path) }
  const hm = new DOMMatrix([1 / K / s, 0, 0, 1 / K / s, V.u - W / 2 / s, V.v - H / 2 / s]); hatch.setTransform(hm); plank.setTransform(hm)
  for (const r of R) { if (r.nest) { c.strokeStyle = r.on ? INK : WALL; c.stroke(r.path) } c.fillStyle = r === pick ? '#ffe3a3' : r === hover ? '#fff3d0' : TINT[r.c][r.on ? 0 : 1]; c.fill(r.path, 'evenodd'); if (r.c === 'm' && r !== pick) { c.fillStyle = hatch; c.fill(r.path, 'evenodd') } else if (OPEN.has(r.k) && s > 1.2) { c.fillStyle = plank; c.fill(r.path, 'evenodd') } }
  if (s > 2.2) { c.strokeStyle = '#fbf5e8'; c.lineWidth = wall + 1.2 * px; c.stroke(D.doors) }
  if (s > 1.9) { c.fillStyle = 'rgba(255,250,238,.75)'; c.fill(D.wells); c.strokeStyle = SEPIA; c.lineWidth = .8 * px; c.stroke(D.steps); c.stroke(D.wells) }
  for (const a of D.art) if (s >= a.from) { if (a.style === 1) { c.fillStyle = '#fffaf0'; c.fill(a.path) } c.strokeStyle = SEPIA; c.lineWidth = (a.style ? 1.1 : .8) * px; c.stroke(a.path) }
  if (lit.length) { c.strokeStyle = BRASS; c.lineWidth = Math.max(3 * px, .5); for (const r of lit) if (r.d === V.d && r !== pick && seen(r)) { c.fillStyle = 'rgba(230,169,63,.42)'; c.fill(r.path, 'evenodd'); c.stroke(r.path) } }
  if (hover && hover !== pick) { c.strokeStyle = INK; c.lineWidth = 1.6 * px; c.stroke(hover.path) }
  if (pick && pick.d === V.d) { c.strokeStyle = '#fffaf0'; c.lineWidth = 6 * px; c.stroke(pick.path); c.strokeStyle = BRASS; c.lineWidth = 3.2 * px; c.stroke(pick.path) }
  flat(); const mark = me && me.d === V.d && me.u !== undefined ? [X(me.u), Y(me.v)] : null, keep = mark ? [mark[0] - 17, mark[1] - 17, mark[0] + 17, mark[1] + 17] : null
  words(R, keep); if (mark) youAreHere(...mark); margins()
  if (old) { const t = (now - old.t0) / 170; if (t >= 1) old = null; else { c.globalAlpha = 1 - t; c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(old.c, 0, 0); c.globalAlpha = 1; flat(); need() } }
  lens()
}
function words(R, keep) {
  const c = ctx, s = V.s; c.textAlign = 'center'; c.textBaseline = 'alphabetic'; c.lineJoin = 'round'
  for (const r of R) {
    const t = letter(r, s); if (!t) continue; let best = null
    for (const q of t.R) { const a = Math.max(X(q[0]), 4), b = Math.min(X(q[2]), W - 4), e = Math.max(Y(q[1]), 4), f = Math.min(Y(q[3]), H - 4); if (b - a < t.w + 2 || f - e < t.h + 2) continue; const x = clamp(X(r.m[0]), a + t.w / 2 + 1, b - t.w / 2 - 1), y = clamp(Y(r.m[1]), e + t.h / 2 + 1, f - t.h / 2 - 1), g = Math.hypot(x - X(r.m[0]), y - Y(r.m[1])); if (!best || g < best[2]) best = [x, y, g] }
    if (!best) continue; const [x, y] = best; if (keep && x - t.w / 2 < keep[2] && x + t.w / 2 > keep[0] && y - t.h / 2 < keep[3] && y + t.h / 2 > keep[1]) continue
    c.font = t.f; c.letterSpacing = t.gap + 'px'; c.fillStyle = r.on || r === pick || r === hover ? INK : SEPIA; const step = t.z * 1.18, y0 = y - (t.L.length - 1) * step / 2 + t.z * .36
    t.L.forEach((q, i) => { const w = x + t.gap / 2; if (t.halo) { c.strokeStyle = TINT[r.c][r.on ? 0 : 1]; c.lineWidth = 5; c.strokeText(q, w, y0 + i * step) } c.fillText(q, w, y0 + i * step) })
  }
  c.letterSpacing = '0px'
}
function youAreHere(x, y) { const c = ctx, a = -me.yaw; const g = c.createRadialGradient(x, y, 6, x, y, 46); g.addColorStop(0, 'rgba(185,129,43,.62)'); g.addColorStop(1, 'rgba(185,129,43,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x, y); c.arc(x, y, 46, a - .5, a + .5); c.closePath(); c.fill(); c.beginPath(); c.arc(x, y, 8.5, 0, TAU); c.fillStyle = '#fffaf0'; c.fill(); c.beginPath(); c.arc(x, y, 7, 0, TAU); c.fillStyle = AMBER; c.fill(); c.lineWidth = 2; c.strokeStyle = INK; c.stroke() }
function margins() {   // the sides of the ship, and a scale
  const c = ctx, s = V.s, top = Y(-48.5), low = Y(48.5); c.fillStyle = '#6d5c44'; c.font = `500 12px ${BODY}`; c.letterSpacing = '1.4px'; c.textAlign = 'center'; const mid = clamp(X(-133), 90, W - 90)
  if (top > 17) c.fillText('PORT SIDE', mid, top - 7); if (H - low > 19) c.fillText('STARBOARD SIDE', mid, low + 16); c.letterSpacing = '0px'
  const n = [5, 10, 20, 50, 100, 200].find(q => q * s > 54) || 200, x = 14, y = H - 14, w = n * s; c.textAlign = 'left'; c.fillStyle = 'rgba(239,230,210,.86)'; c.fillRect(x - 6, y - 19, w + 12, 26); c.strokeStyle = SEPIA; c.lineWidth = 1.2; c.beginPath(); c.moveTo(x + .5, y - 4); c.lineTo(x + .5, y + .5); c.lineTo(x + w - .5, y + .5); c.lineTo(x + w - .5, y - 4); c.stroke(); c.fillStyle = SEPIA; c.font = `500 12px ${BODY}`; c.textAlign = 'center'; c.fillText(n + ' feet', x + w / 2, y - 5)
}
const fly = (u, v, s, ms = 720) => { const b = { ...V, u, v, s }, a = { ...V }; Object.assign(V, b); edge(); const e = { u: V.u, v: V.v, s: V.s }; Object.assign(V, a); if (calm() || !W) { Object.assign(V, e); anim = null; need(); return } const far = Math.hypot(e.u - a.u, e.v - a.v) * Math.min(a.s, e.s) / W; anim = { a: { u: a.u, v: a.v, s: a.s }, b: e, t0: performance.now(), ms: Math.min(1100, ms * (.55 + far * .3)), dip: clamp(far - 1, 0, 3) * .28 }; need() }
const zoom = (k, x = W / 2, y = H / 2, slow) => { const [u, v] = shipAt(x, y), s = clamp((anim && slow ? anim.b.s : V.s) * k, least(), 30), t = 1 / s; const cu = u - (x - W / 2) * t, cv = v - (y - H / 2) * t; if (slow) fly(cu, cv, s, 340); else { anim = null; V.s = s; V.u = cu; V.v = cv; edge(); need() } }
const whole = () => fly(-133, 0, least()), findMe = () => { if (!me || me.u === undefined) return; if (V.d !== me.d) deck(me.d); fly(me.u, 0, snug()) }

// ---------- the side view: one band for every deck, true to length
const PX = u => u + 580, PY = z => 78 + z
function profile() {
  const y = d => PY(P.decks[d].z), top = d => d ? y(d - 1) : 68, bow = z => 889 - Math.max(0, z - 20) * .42, hull = `M4 ${y(3) - 1} C10 ${y(5)} 26 ${y(6)} 44 ${y(6) + 4} L62 ${y(9) + 5} L846 ${y(9) + 5} C860 ${y(9)} 868 ${y(6)} 889 ${y(2) - 2} L772 ${y(2)} L772 ${y(3)} L715 ${y(3)} L715 ${y(2)} L148 ${y(2)} L148 ${y(3)} L108 ${y(3)} L108 ${y(2)} L3 ${y(2)} Z`
  const band = d => d === 0 ? [206, 706] : d === 1 ? [154, 706] : d === 2 ? [3, 889] : [[4, 886], [7, 881], [16, 876], [34, 871], [46, 866], [50, 860], [58, 853]][d - 3]
  const fun = [-288, -172, -54, 66].map((u, i) => `<path class="f" d="M${PX(u) - 12} ${y(0) - 4} l-5.5 -66 l24.5 0 l5.5 66 Z"/><path class="ft" d="M${PX(u) - 16.3} ${y(0) - 55} l-1.3 -15 l24.5 0 l1.3 15 Z"/>`).join('')
  return `<svg viewBox="0 -8 892 181" aria-hidden="true"><defs><clipPath id="p-shape"><path d="${hull}"/><path d="M154 ${y(1)} H706 V${y(2) + 1} H154 Z M206 ${y(0)} H706 V${y(1) + 1} H206 Z M206 68 H706 V${y(0) + 1} H206 Z"/></clipPath></defs>
  <path class="mast" d="M172 ${y(2)} L164 -4 M766 ${y(2)} L757 -4 M165 -2 L757 -2"/><path class="up" d="M206 ${y(0)} V${y(1)} H154 V${y(2)} H715 V${y(1)} L706 ${y(0)} L706 72 H640 V${y(0) - 4} H262 V${y(0)} Z"/>${fun}<path class="hull" d="${hull}"/>
  ${[1, 2].map(d => `<path class="dk up-dk" d="M${band(d)[0]} ${y(d)} H${band(d)[1]}"/>`).join('')}${[3, 4, 5, 6, 7, 8, 9].map(d => `<path class="dk" d="M${band(d)[0] + 3} ${y(d)} H${band(d)[1] - 4}"/>`).join('')}${[3.5, 4.5, 5.5].map(d => `<path class="pt" d="M56 ${(y(Math.floor(d)) + y(Math.ceil(d))) / 2} H842"/>`).join('')}
  <g clip-path="url(#p-shape)">${P.decks.map((d, i) => `<rect class="band" data-d="${i}" x="${band(i)[0]}" y="${top(i)}" width="${band(i)[1] - band(i)[0]}" height="${y(i) - top(i)}"/>`).join('')}<rect class="lens"/></g><path class="wl" d="M0 ${PY(60)} H892"/><g class="lamps"></g><g class="pins"></g><g class="here"><circle r="8.5"/><circle r="5.5"/></g></svg>`
}
let svg
function lens() { if (!svg) return; const l = svg.querySelector('.lens'), a = PX(shipAt(0, 0)[0]), b = PX(shipAt(W, 0)[0]), y0 = V.d ? PY(P.decks[V.d - 1].z) : 68; l.setAttribute('x', a.toFixed(1)); l.setAttribute('width', Math.max(8, b - a).toFixed(1)); l.setAttribute('y', y0); l.setAttribute('height', PY(P.decks[V.d].z) - y0) }
const lift = d => (d ? PY(P.decks[d - 1].z) : 70) / 2 + PY(P.decks[d].z) / 2
function lamps() { svg.querySelector('.lamps').innerHTML = lit.map(r => `<circle cx="${PX(r.m[0]).toFixed(1)}" cy="${lift(r.d)}" r="3.6"/>`).join(''); const h = svg.querySelector('.here'); h.toggleAttribute('hidden', !(me && me.u !== undefined)); h.style.display = me && me.u !== undefined ? '' : 'none'; if (me && me.u !== undefined) h.setAttribute('transform', `translate(${PX(me.u).toFixed(1)} ${lift(me.d)})`) }

// ---------- choosing
function deck(d, keepOld = true) {
  if (d < 0 || d >= P.decks.length) return; if (D && keepOld && !calm() && W && d !== V.d) { const c = document.createElement('canvas'); c.width = canvas.width; c.height = canvas.height; c.getContext('2d').drawImage(canvas, 0, 0); old = { c, t0: performance.now() } }
  V.d = d; D = P.decks[d]; hover = null; if (pick && pick.d !== d) pick = null; el.querySelectorAll('.p-decks button').forEach((b, i) => { b.setAttribute('aria-pressed', i === d) }); svg.querySelectorAll('.band').forEach((b, i) => b.classList.toggle('on', i === d)); el.querySelectorAll('.p-decks button')[d].scrollIntoView?.({ block: 'nearest', inline: 'nearest' })
  canvas.setAttribute('aria-label', `Plan of ${D.name}. Arrow keys move from room to room, Enter goes there, plus and minus zoom, Page Up and Page Down change deck.`); foot(); need()
}
function choose(r, how = 'near', who = null) {
  pick = r; soul = who; hover = null; tag(null); if (r && r.d !== V.d) deck(r.d); foot(); need(); if (!r) return
  const w = r.b[2] - r.b[0], h = r.b[3] - r.b[1], [u, v] = [(r.b[0] + r.b[2]) / 2, (r.b[1] + r.b[3]) / 2], T = anim ? anim.b : V, fit = Math.min(W * .62 / w, H * .62 / h)
  if (how === 'fly') { fly(u, v, clamp(Math.max(snug() * 1.25, 34 / Math.min(w, h)), least(), Math.max(least(), Math.min(fit, 9)))); return }
  if (w * T.s > W || h * T.s > H) return; const mx = Math.min(70, W * .14), my = Math.min(44, H * .1), a = W / 2 / T.s, b = H / 2 / T.s, du = Math.min(0, r.b[0] - mx / T.s - (T.u - a)) + Math.max(0, r.b[2] + mx / T.s - (T.u + a)), dv = Math.min(0, r.b[1] - my / T.s - (T.v - b)) + Math.max(0, r.b[3] + my / T.s - (T.v + b)); if (Math.abs(du) * T.s > 2 || Math.abs(dv) * T.s > 2) fly(T.u + du, T.v + dv, T.s, 420)
}
// shafts: nothing to stand on, though the engine and boiler rooms at the foot of theirs can be visited
const HOLLOW = /casing|^upper part of|\blift$|\btrunk\b|air shaft/i, FOOT = /^(engine|turbine|boiler)/
function leave() { const id = pick && built(pick), h = pick && !pick.stand && HOLLOW.test(pick.name); if (!id || me?.room === pick || h && !FOOT.test(id)) return; opt.go(id, h ? undefined : arrival(pick, id)) }
const node = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e }
function foot() {
  const f = $('.p-foot'); f.classList.toggle('picked', !!pick)
  if (!pick && soul) {   // somebody whose cabin is not known, or not marked on this plan
    const s = soul, a = node('div', 'p-what'), l = node('div', 'p-mid'); f.classList.add('picked'); a.append(node('h3', '', s.name), node('p', 'p-meta', `${RANK[s.c]}${s.home ? ', ' + s.home : ''}. ${s.where}.`))
    if (s.g) { l.append(told(s)); if (s.where !== 'Cabin not known' && !s.at.length) l.append(node('p', 'p-note', 'This plan has no number or place for the cabin, so it is not marked.')) }
    else { const p = node('p', 'p-who'), h = node('small', '', (s.c === 1 ? 'The printed list of first class cabins gives no number for this name.' : `No list of ${s.c === 2 ? 'second' : 'third'} class cabins has survived.${s.c === 3 ? ' Single men had their berths near the bow, women and families near the stern.' : ''}`)); h.append(...links(s.src)); p.append(node('b', '', s.text + '.'), ' ' + s.fate, h); l.append(p) }
    f.replaceChildren(a, l); return
  }
  if (!pick) {
    const k = node('ul', 'p-key'); for (const c of 'fstcomp') { const l = node('li', '', CLASS[c]); l.prepend(Object.assign(node('i'), { style: `background:${TINT[c][0]}` })); k.append(l) }
    const n = node('p', 'p-note'); const any = D?.rooms.some(r => r.on); n.textContent = [any ? 'Rooms drawn in dark ink can be visited. The paler ones are not built yet.' : 'Nothing on this deck is built yet, but every room has its name.', D?.note].filter(Boolean).join(' '); f.replaceChildren(k, n); return
  }
  const r = pick, id = built(r), a = node('div', 'p-what'), h = node('h3', '', r.name), m = node('p', 'p-meta', cap([kindOf(r), r.review && r.detail.sections.length===1 ? 'Plan '+r.review : sizeOf(r)].filter(Boolean).join(', ')) + '. ' + placeOf(r) + '.'), l = node('div', 'p-mid'), g = node('div', 'p-go'); a.append(h, m); if (r.line) l.append(node('p', 'p-line', r.line)); if (r.who) l.append(...(soul ? [soul, ...r.who.filter(s => s !== soul)] : r.who).map(told))
  if (r.detail) l.append(node('p','p-note',[r.detail.evidence,r.detail.source,r.detail.confidence].filter(Boolean).join(' · ')))
  if(r.review){
    const link = node('a','p-ref','See plans and sources ↗')
    link.href = new URL(B+'directory/review.html#'+r.review.replace(':',''),location.href)
    link.target='_blank'
    link.rel='noopener'
    l.append(link)
  }
  if (me?.room === r) g.append(node('p', 'p-state', 'You are here')); else if (id && !r.stand && HOLLOW.test(r.name) && !FOOT.test(id)) g.append(node('p', 'p-state', 'No floor to stand on')); else if (id) { const b = node('button', '', HOLLOW.test(r.name) ? 'Go to the foot' : 'Go there'); b.onclick = leave; g.append(b) } else g.append(node('p', 'p-state', 'Not built yet'))
  const s = id && opt.spaces.find(q => q.id === id); if (s?.things?.length && opt.count && !HOLLOW.test(r.name)) g.append(node('small', '', `${opt.count(s)} of ${s.things.length} markers found`)); f.replaceChildren(a, l, g)
}
function tag(r) { const t = $('.p-tag'), shown = r?.lt && r.ls === V.s && r.lt.L.join(' ') === (r.num || r.name).toUpperCase(); if (!r || shown) { t.hidden = true; return } t.textContent = r.num && r.name === 'Stateroom ' + r.num ? r.name : r.name; t.hidden = false; const w = t.offsetWidth, x = clamp(X((Math.max(r.b[0], shipAt(0, 0)[0]) + Math.min(r.b[2], shipAt(W, 0)[0])) / 2) - w / 2, 6, W - w - 6), y = Y(r.b[1]) - t.offsetHeight - 7; t.style.transform = `translate(${x | 0}px,${(y < 4 ? Math.min(Y(r.b[3]) + 7, H - 34) : y) | 0}px)` }
function step(du, dv) {   // the next room in that direction
  const from = pick || me?.d === V.d && me.room || roomAt(V.u, V.v, D, 40), at = from ? from.m : [V.u, V.v]; let best = null
  for (const r of D.rooms) { if (r === from || r.mute) continue; const a = r.m[0] - at[0], b = r.m[1] - at[1], f = a * du + b * dv, g = Math.abs(a * dv - b * du); if (f < .8) continue; const e = f + g * 2.4; if (!best || e < best[0]) best = [e, r] } if (best) choose(best[1])
}

// ---------- finding
// how far back in a line a name stands: Mr Astor comes before the nurse of Mrs Astor
const rank = (k, tok) => { const L = k.trim().split(' '), i = Math.max(0, ...tok.map(w => L.findIndex(q => q.startsWith(w)))), o = L.findIndex(q => /^(of|to|with|by)$/.test(q)); return i * 2 + (o >= 0 && o < i ? 20 : 0) }
function seek(t) {
  const q = plain(t); if (!q) return []; const cab = q.match(/^([a-g]) ?(\d{1,3})$/), num = q.match(/^\d{1,3}$/), tok = q.split(' '), G = new Map()
  for (const r of P.rooms) {
    let e = 0; const n = plain(r.name)
    if (cab) { if (!r.num) continue; const [d, m] = r.num.split('-'); if (d.toLowerCase() !== cab[1] || !m.startsWith(cab[2])) continue; e = m === cab[2] ? 1000 : 500 - +m }
    else if (num) { const m = r.num.split('-')[1]; if (!m || !m.startsWith(q)) continue; e = m === q ? 1000 : 500 - +m }
    else { if (!tok.every(w => r.hay.includes(' ' + w))) { if (!(q.length > 3 && r.hay.replace(/ /g, '').includes(q.replace(/ /g, '')))) continue; e = -40 } e += (n === q ? 160 : n.startsWith(q) ? 90 : (' ' + n + ' ').includes(' ' + q + ' ') ? 80 : tok.every(w => (' ' + n).includes(' ' + w)) ? 60 : 0) + (r.star ? 34 : 0) + (r.on ? 12 : 0) - (r.mute ? 60 : 0) + Math.log10(r.a) }
    const k = r.d + r.name; let g = G.get(k); if (!g) G.set(k, g = { e, L: [] }); g.e = Math.max(g.e, e); g.L.push(r)
  }
  const L = [...G.values()].sort((a, b) => b.e - a.e || a.L[0].d - b.L[0].d); if (cab || num || q.length < 2) return L
  const who = P.folk.filter(s => tok.every(w => s.hay.includes(' ' + w))).map(s => ({ p: s, L: s.at, e: (tok.every(w => s.key.includes(' ' + w + ' ')) ? 60 : 0) + (tok.every(w => s.key.includes(' ' + w)) ? 40 : 0) + (s.at.length ? 30 : 0) + (s.c === 1 ? 3 : 0) + (s.star || 0) - rank(s.key, tok) })).sort((a, b) => b.e - a.e || a.p.key.localeCompare(b.p.key))
  const sure = who.filter(g => g.e >= 84), rest = who.filter(g => g.e < 84); return L.length && L[0].e >= 90 ? [...L.slice(0, 3), ...sure, ...L.slice(3), ...rest] : [...sure, ...L, ...rest]   // a whole name first, then rooms, then the names that only begin like it
}
let hits = [], cursor = -1
function search(t) {
  query = t; hits = seek(t); cursor = -1; lit = t.trim() ? hits.slice(0, 40).flatMap(g => g.L) : []; if (lit.length > 260) lit = lit.slice(0, 260); lamps(); need()
  const by = P.decks.map((_, i) => lit.filter(r => r.d === i).length); el.querySelectorAll('.p-decks button').forEach((b, i) => { b.querySelector('b').textContent = by[i] || '' ; b.querySelector('b').setAttribute('aria-hidden', 'true') })
  const u = $('.p-hits'), q = $('.p-q'), on = !!t.trim(); u.hidden = !on; q.setAttribute('aria-expanded', on); q.removeAttribute('aria-activedescendant'); $('.p-none').hidden = !on || hits.length > 0
  u.replaceChildren(...hits.slice(0, 40).map((g, i) => { const r = g.p ? null : nearest(g.L), l = node('li'); l.id = 'p-hit' + i; l.setAttribute('role', 'option'); l.setAttribute('aria-selected', 'false'); const s = node('i', g.p ? 'p-soul' : ''); s.style.background = TINT[r ? r.c : SHADE[g.p.c]][0]; const w = node('span', '', r ? r.name : g.p.name), p = node('small', '', g.p ? `${g.p.where === 'Cabin not known' ? RANK[g.p.c] + ', cabin not known' : g.p.where}. ${g.p.fate}` : g.L.length > 1 ? `${P.decks[r.d].name}, ${g.L.length} of them` : placeOf(r)); if (r && !r.on) p.textContent += ', not built yet'; l.append(s, w, p); l.onpointerdown = e => e.preventDefault(); l.onclick = () => take(i); return l }))
}
const nearest = L => { const u = me?.u ?? V.u, v = me?.v ?? V.v; return L.reduce((a, b) => ((b.on ? 0 : 900) + Math.hypot(b.m[0] - u, b.m[1] - v) < (a.on ? 0 : 900) + Math.hypot(a.m[0] - u, a.m[1] - v) ? b : a)) }
function take(i) { const g = hits[i]; if (!g) return; lit = g.L; list(false); $('.p-hits').hidden = true; const q = $('.p-q'); q.setAttribute('aria-expanded', 'false'); q.blur(); lamps(); if (g.p && !g.L.length) { choose(null, 'near', g.p); if (g.p.d >= 0) deck(g.p.d) } else choose(g.p ? g.L[0] : nearest(g.L), 'fly', g.p || null); canvas.focus({ preventScroll: true }) }
function point(i) { const L = [...$('.p-hits').children]; if (!L.length) return; cursor = (i + L.length) % L.length; L.forEach((l, k) => l.setAttribute('aria-selected', k === cursor)); L[cursor].scrollIntoView({ block: 'nearest' }); $('.p-q').setAttribute('aria-activedescendant', L[cursor].id) }

// ---------- the rooms that can be visited, with the markers found in each
function list(on) {
  el.classList.toggle('listing', on); const b = $('.p-rooms'); b.textContent = on ? 'Back to the plans' : 'Rooms to visit'; b.setAttribute('aria-expanded', on); $('.p-list').hidden = !on; svg.querySelector('.pins').innerHTML = ''; if (!on) { need(); return }
  const S = opt.spaces, at = S.map(s => { const o = org(s.id); return { x: o && s.spawn ? PX(o[1] + s.spawn[0] * Math.sin(o[3]) + s.spawn[1] * Math.cos(o[3])) : s.along * 882.5 + 4, y: lift(s.deck) } }); for (let n = 0; n < 60; n++) for (const a of at) for (const b of at) if (a !== b) { const dx = a.x - b.x || .1, g = Math.hypot(dx, a.y - b.y); if (g < 13.5) { const m = (13.5 - g) / 4 * Math.sign(dx); a.x += m; b.x -= m } }
  svg.querySelector('.pins').innerHTML = S.map((s, i) => `<g class="pin${s.id === me?.id ? ' me' : ''}" data-i="${i}" transform="translate(${at[i].x.toFixed(1)} ${at[i].y})"><circle class="hit" r="13"/><circle class="dot" r="6"/></g>`).join(''); const pins = [...svg.querySelectorAll('.pin')], go = s => { if (s.id === me?.id) { list(false); findMe() } else opt.go(s.id) }
  $('.p-list ol').replaceChildren(...S.map((s, i) => { const l = node('li'), b = node('button'), t = node('span'); t.append(node('strong', '', s.name), node('small', '', s.where)); b.append(t, node('em', '', s.id === me?.id ? 'You are here' : opt.count && s.things?.length ? `${opt.count(s)} of ${s.things.length} found` : '')); if (s.id === me?.id) b.setAttribute('aria-current', 'true'); b.onclick = () => go(s); b.onmouseenter = b.onfocus = () => pins[i].classList.add('hot'); b.onmouseleave = b.onblur = () => pins[i].classList.remove('hot'); pins[i].onclick = () => go(s); pins[i].onmouseenter = () => b.classList.add('hot'); pins[i].onmouseleave = () => b.classList.remove('hot'); l.append(b); return l }))
}

// ---------- hands, wheel and keys
function listen() {
  const at = e => { const b = canvas.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top] }, pts = new Map(); let moved = 0, last = 0, pinch = null, slip = null, tm = 0
  canvas.onpointerdown = e => { canvas.setPointerCapture(e.pointerId); pts.set(e.pointerId, at(e)); moved = pts.size > 1 ? 99 : 0; anim = null; slip = null; last = performance.now(); if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = { d: Math.hypot(a[0] - b[0], a[1] - b[1]), s: V.s } } }
  canvas.onpointermove = e => {
    const p = at(e), q = pts.get(e.pointerId); if (!q) { if (e.pointerType !== 'touch') { const r = roomAt(...shipAt(...p)); if (r !== hover) { hover = r; need() } tag(r); canvas.style.cursor = r ? 'pointer' : 'grab' } return }
    if (pts.size === 2) { const [i] = [...pts.keys()].filter(k => k !== e.pointerId), o = pts.get(i), m0 = [(q[0] + o[0]) / 2, (q[1] + o[1]) / 2], m1 = [(p[0] + o[0]) / 2, (p[1] + o[1]) / 2], [u, v] = shipAt(...m0); pts.set(e.pointerId, p); V.s = clamp(pinch.s * Math.hypot(p[0] - o[0], p[1] - o[1]) / Math.max(20, pinch.d), least(), 30); V.u = u - (m1[0] - W / 2) / V.s; V.v = v - (m1[1] - H / 2) / V.s; edge(); need(); return }
    const dx = p[0] - q[0], dy = p[1] - q[1]; moved += Math.hypot(dx, dy); if (moved < 5) return; pts.set(e.pointerId, p); tag(null); hover = null; canvas.style.cursor = 'grabbing'; V.u -= dx / V.s; V.v -= dy / V.s; edge(); need(); const t = performance.now(), k = Math.max(8, t - tm); slip = [dx / k, dy / k]; tm = t
  }
  const up = e => { if (!pts.delete(e.pointerId)) return; if (pts.size) { moved = 99; pinch = null; return } canvas.style.cursor = 'grab'; if (e.type === 'pointercancel') return; if (moved < 6 && performance.now() - last < 700) { const r = roomAt(...shipAt(...at(e)), D, e.pointerType === 'touch' ? 9 / V.s : 0); lit = []; lamps(); choose(r === pick ? null : r); return } if (slip && performance.now() - tm < 60 && Math.hypot(...slip) > .25 && !calm()) fly(V.u - slip[0] * 150 / V.s, V.v - slip[1] * 150 / V.s, V.s, 700) }
  canvas.onpointerup = canvas.onpointercancel = up; canvas.onpointerleave = () => { if (!pts.size && hover) { hover = null; need() } tag(null) }; canvas.ondblclick = e => zoom(1.9, ...at(e), true)
  canvas.addEventListener('wheel', e => { e.preventDefault(); e.stopPropagation(); const k = e.deltaMode === 1 ? 18 : 1; if (!e.ctrlKey && (e.shiftKey || Math.abs(e.deltaX) > Math.abs(e.deltaY))) { anim = null; V.u += (e.deltaX || e.deltaY) * k / V.s; edge(); need() } else zoom(Math.exp(-clamp(e.deltaY * k, -120, 120) * (e.ctrlKey ? .011 : .0028)), ...at(e)); tag(null) }, { passive: false })
  canvas.onkeydown = e => {
    if (e.metaKey || e.ctrlKey || e.altKey) return; const A = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]
    if (A && e.shiftKey) fly((anim?.b.u ?? V.u) + A[0] * W * .3 / V.s, (anim?.b.v ?? V.v) + A[1] * H * .3 / V.s, anim?.b.s ?? V.s, 300); else if (A) step(...A); else if (e.key === '+' || e.key === '=') zoom(1.45, W / 2, H / 2, true); else if (e.key === '-' || e.key === '_') zoom(1 / 1.45, W / 2, H / 2, true); else if (e.key === '0') whole(); else if (e.key === 'PageUp') deck(V.d - 1); else if (e.key === 'PageDown') deck(V.d + 1); else if (e.key === 'Home') findMe(); else if (e.key === 'Enter' || e.key === ' ') leave(); else return; e.preventDefault()
  }
  el.addEventListener('keydown', e => { if (e.key !== 'Escape') e.stopPropagation() }); el.addEventListener('keyup', e => e.stopPropagation())
  const q = $('.p-q'); q.oninput = () => search(q.value); q.onfocus = () => { if (q.value.trim()) search(q.value) }; q.onblur = () => { if (!$('.p-hits').matches(':hover')) $('.p-hits').hidden = true }
  q.onkeydown = e => { if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); point(cursor + (e.key === 'ArrowDown' ? 1 : cursor < 0 ? 0 : -1)) } else if (e.key === 'Enter') { e.preventDefault(); take(Math.max(0, cursor)) } else if (e.key === 'Escape' && q.value) { e.stopPropagation(); q.value = ''; search('') } }
  $('.p-rooms').onclick = () => list(!el.classList.contains('listing')); $('.p-in').onclick = () => zoom(1.6, W / 2, H / 2, true); $('.p-out').onclick = () => zoom(1 / 1.6, W / 2, H / 2, true); $('.p-all').onclick = whole; $('.p-me').onclick = findMe
  new ResizeObserver(size).observe($('.p-stage'))
}
function slide() {   // press the side view to choose a deck and a place on it, drag along it to travel
  const at = e => { const m = svg.getScreenCTM(); return [(e.clientX - m.e) / m.a - 580, (e.clientY - m.f) / m.d - 78, m.a] }; let on = false
  svg.onpointerdown = e => { if (e.target.closest('.pin') || el.classList.contains('listing')) return; on = true; svg.setPointerCapture(e.pointerId); const [u, z, k] = at(e); let d = P.decks.findIndex(q => z <= q.z); if (d < 0) d = 9; const own = V.d ? P.decks[V.d - 1].z : -10; if (z < own - 7 / k || z > P.decks[V.d].z + 7 / k) deck(d); fly(u, V.v, V.s, 420); e.preventDefault() }
  svg.onpointermove = e => { if (!on) return; anim = null; V.u = at(e)[0]; edge(); need() }; svg.onpointerup = svg.onpointercancel = () => { on = false }
}
function size() { const s = $('.p-stage'); W = s.clientWidth; H = s.clientHeight; if (!W || !H) return; const k = Math.min(3, devicePixelRatio || 1); if (canvas.width !== Math.round(W * k) || canvas.height !== Math.round(H * k)) { canvas.width = Math.round(W * k); canvas.height = Math.round(H * k) } if (k !== K || !hatch) { K = k; hatch = weave(0); plank = weave(1) } if (ringed) { edge(); need() } }

function frame() {   // the panel itself, once
  const x = el.querySelector('.x') || node('button', 'x', 'Close'); x.textContent = 'Close'; x.setAttribute('aria-label', 'Close the deck plans'); el.classList.add('plan'); el.setAttribute('aria-label', 'Deck plans')
  el.innerHTML = `<header class="p-head"><div class="p-title"><h2>Deck plans</h2><button class="p-rooms" aria-expanded="false">Rooms to visit</button></div><div class="p-side"></div><div class="p-find"><input class="p-q" type="search" role="combobox" aria-label="Find a room, a cabin number or a person" aria-autocomplete="list" aria-expanded="false" aria-controls="p-hits" placeholder="Find a room or a person" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"><ul class="p-hits" id="p-hits" role="listbox" aria-label="Rooms and people found" hidden></ul><p class="p-none" role="status" hidden>Nothing by that name. Try a cabin number such as C-62, a surname such as Astor, or a word such as galley.</p></div></header>
  <div class="p-decks" role="group" aria-label="Decks"></div><div class="p-stage"><canvas tabindex="0" role="application"></canvas><div class="p-tag" hidden></div><div class="p-tools"><button class="p-in" aria-label="Zoom in"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3v14M3 10h14"/></svg></button><button class="p-out" aria-label="Zoom out"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10h14"/></svg></button><button class="p-all">Whole deck</button><button class="p-me">Find me</button></div></div><section class="p-foot" aria-live="polite" aria-label="About this place"></section><div class="p-list" hidden><ol></ol></div>`
  el.querySelector('.p-head').append(x); $ = s => el.querySelector(s); canvas = $('canvas'); ctx = canvas.getContext('2d', { alpha: false })
}
function fill() {
  $('.p-side').innerHTML = profile(); svg = $('.p-side svg'); $('.p-decks').replaceChildren(...P.decks.map((d, i) => { const b = node('button'), L = d.name.replace(/ Deck$/, ''); b.append(node('span', '', L.length > 1 ? L.replace('Tank top', 'Tank') : L), node('small', '', d.full === d.name ? '' : d.full), node('b')); b.setAttribute('aria-label', d.full === d.name ? d.name : `${d.name}, ${d.full}`); b.onclick = () => { deck(i); canvas.focus({ preventScroll: true }) }; return b })); listen(); slide()
}
/** opens the plans in opt.el with her place marked. Safe to call each time the panel is shown */
export async function openPlan(o) {
  opt = { ...o, ids: new Set(o.spaces.map(s => s.id)) }; const fresh = el !== o.el; el = o.el; if (fresh) { frame(); $('.p-foot').textContent = 'Unrolling the plans…' }
  try { loading ||= load(); P = await loading; if (!svg || fresh) { fill(); document.fonts?.load?.(`16px ${DISP}`).then(() => { widths.clear(); P.rooms.forEach(r => { r.ls = 0 }); need() }) } } catch (e) { console.error(e); loading = null; const f = $('.p-foot'), b = node('button', '', 'Try again'); b.onclick = () => openPlan(o); f.replaceChildren(node('p', '', 'The deck plans did not load. Check the connection, then try again.'), b); return }
  if (el.hidden) return; ringed = true; P.rooms.forEach(r => { r.on = !!built(r) }); clearInterval(watch); size(); hits = []; lit = []; pick = soul = hover = null; anim = old = null; $('.p-q').value = ''; search(''); me = whereabouts(); if (me && me.u !== undefined) me.room = roomAt(me.u, me.v, P.decks[me.d], 6); list(false)
  const s = o.spaces.find(q => q.id === me?.id); V.d = me?.d ?? s?.deck ?? 0; V.s = snug(); V.u = me?.u ?? -133; V.v = 0; deck(V.d, false); edge(); lamps(); $('.p-me').hidden = !(me && me.u !== undefined); need(); canvas.focus({ preventScroll: true })
  watch = setInterval(() => { if (el.hidden) { clearInterval(watch); return } const n = whereabouts(); if (n && me && (Math.abs(n.u - me.u) > .2 || Math.abs(n.v - me.v) > .2 || Math.abs(n.yaw - me.yaw) > .03 || n.d !== me.d)) { n.room = roomAt(n.u, n.v, P.decks[n.d], 6); me = n; lamps(); need() } }, 400)
}
if (import.meta.env.DEV) window.__plan = { get P() { return P }, V, get pick() { return pick }, get soul() { return soul }, take, search, get me() { return me }, seek, choose, deck, fly, arrival, built, letter, get hits() { return hits }, paint: () => { const t = performance.now(); paint(t); return performance.now() - t }, screen: r => [X((r.b[0] + r.b[2]) / 2), Y((r.b[1] + r.b[3]) / 2)] }
