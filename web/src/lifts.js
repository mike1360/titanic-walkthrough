// The three first class lifts, one cage to each way, from A Deck to E Deck. A cage comes to whoever waits at a gate. Inside, the visitor picks a deck and rides there at the real speed, a hundred feet a minute.
// Both rooms that the ways run through draw all three cages; where they are is kept once, in feet above A Deck
import * as THREE from 'three'; import { FT, space, spaces } from './world.js'; import { MeshBVH } from 'three-mesh-bvh'
const SPEED = 100 / 60, CALL = 5, pos = {}, near = {}; let going = null, everywhere = false
const base = s => s.J.lifts.decks[0][1], here = (s, k, z) => Math.abs(pos[k] + base(s) - z) < .05
const boxes = L => { const P = [], I = []; for (const [x0, x1, y0, y1, z0, z1] of L) { const o = P.length / 3; for (const z of [z0, z1]) for (const y of [y0, y1]) for (const x of [x0, x1]) P.push(x * FT, z * FT, -y * FT); for (const f of [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]) I.push(o + f[0], o + f[1], o + f[2], o + f[0], o + f[2], o + f[3]) } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.boundsTree = new MeshBVH(g); return new THREE.Mesh(g) }
const cell = (x, y, z) => boxes([[x - 2.75, x + 2.75, y - .1, y + 6.1, z - .12, z + .012], [x - 2.8, x - 2.62, y, y + 6, z, z + 7], [x + 2.62, x + 2.8, y, y + 6, z, z + 7], [x - 2.7, x + 2.7, y - .12, y + .04, z, z + 7], [x - 1.95, x + 1.95, y, y + 1.5, z, z + 1.5]])
const bar = g => boxes([[g.x - g.w / 2 - .1, g.x + g.w / 2 + .1, g.y - .12, g.y + .12, g.z - .1, g.z + 7]])
const V = new THREE.Vector3(), set = (s, p, z) => { p.p.y = z * FT; p.m.makeRotationY(p.deg * Math.PI / 180).setPosition(p.p); p.s.center.copy(p.h.mid).applyMatrix4(p.m); s.stir = true }
// put cages, ropes, gates and what stops a visitor where they belong in one room
function arrange(s) {
  const J = s.J.lifts; if (!s.lift) { s.lift = { bars: {}, at: {}, fold: {} }; for (const c of J.cars) pos[c.k] ??= c.z - base(s); for (const g of J.gates) for (const d of s.doors) if (d.leaves.some(l => g.sw.includes(l.i))) d.lift = g; s.lift.doors = J.gates.map(g => s.doors.find(d => d.lift === g)) }
  // a cage's own folding gate opens and shuts with the gates of the landing it stands at
  const L = s.lift; for (const c of J.cars) { if (c.l === undefined) continue; const g = J.gates.find(g => g.k === c.k && here(s, c.k, g.z)), d = g && s.doors.find(d => d.lift === g), a = d ? Math.round(d.a * 200) / 200 : 0, z = pos[c.k] + base(s), id = a + ':' + z; if (L.fold[c.k] === id) continue; L.fold[c.k] = id
    const f = 1 - .87 * a, x = c.x - 2.2; for (let i = 0; i < 12; i++) { const p = s.place.gbar[c.b + i]; p.p.x = (x + .4 * f * i) * FT; set(s, p, z) } const p = s.place.glat[c.l]; p.p.y = z * FT; p.m.makeScale(f, 1, 1).setPosition(p.p); V.copy(p.h.mid); V.x *= f; p.s.center.copy(V).add(p.p); s.stir = true }
  for (const c of J.cars) { const z = pos[c.k] + base(s); if (L.at[c.k] === z) continue; L.at[c.k] = z; set(s, s.place.liftcar[c.i], z); for (const r of J.ropes) if (r.k === c.k) { const p = s.place.ropes[r.i]; p.off = r.z - 1.02 < z + 6.6; s.stir = true } }
  const key = J.gates.map((g, i) => everywhere || (L.doors[i] ? may(s, L.doors[i]) : here(s, g.k, g.z) && going?.k !== g.k) ? 1 : 0).join(''); if (key === L.key) return false; L.key = key; const car = J.cars[0]
  s.bars = J.gates.map((g, i) => key[i] === '1' ? L.bars['c' + i] ??= cell(g.x, car.y, g.z) : L.bars['b' + i] ??= bar(g)); return true
}
// a gate opens where a cage stands, once what lies beyond has come as well
export const may = (s, d) => !d.lift || (here(s, d.lift.k, d.lift.z) && going?.k !== d.lift.k && (!d.way || !!(d.way.id && space(d.way.id))))
// f: the visitor's feet in this room's frame. Whoever waits in front of a shut gate is seen, and the cage comes
export function wait(s, f, dt) {
  if (!f || going) return; for (const g of s.J.lifts.gates) { const id = g.k + ':' + g.z, by = Math.abs(f[2] - g.z) < 2 && Math.hypot(f[0] - g.x, f[1] - g.y - 1.6) < 2.6 && !here(s, g.k, g.z); near[id] = by ? (near[id] || 0) + dt : 0; if (near[id] > .9) { near[id] = 0; going = { k: g.k, to: g.z - base(s), empty: true }; H.hint('The lift is coming.'); return } }
}
const step = dt => { const d = going.to - pos[going.k], q = Math.min(Math.abs(d), going.v * dt), z = Math.sign(d) * q; pos[going.k] += z; if (Math.abs(going.to - pos[going.k]) < .002) pos[going.k] = going.to; return z }
let H = { hint() { }, body() { } }, box = null, leave = 0
const inside = (s, me) => s.J?.lifts?.cars.find(c => { const z = pos[c.k] + base(s); return Math.abs(me.x - c.x) < 2.7 && me.y > c.y && me.y < c.y + 5.9 && Math.abs(me.z - z) < .6 })
// a way on foot that begins or ends in a cage. find: from the visitor (or another place) to a point, as main.js knows it
const stop = (s, [x, y, z]) => { const J = s.J?.lifts, c = J?.cars.find(c => Math.abs(x - c.x) < 2.8 && y > c.y - .2 && y < c.y + 6.1 && z > pos[c.k] + base(s) - .6 && z < pos[c.k] + base(s) + 6.6), g = c && J.gates.find(g => g.k === c.k && here(s, c.k, g.z)); return g && { out: [g.x, g.y + 2.2, g.z], in: { x: c.x, y: c.y + 3.3, z: g.z } } }
export function way(s, me, to, find) { const a = stop(s, [me.x, me.y, me.z]), b = stop(s, to); if (!a && !b) return find(me, ...to); if (a && b && a.in.x === b.in.x && a.in.z === b.in.z) return [{ x: to[0], y: Math.min(to[1], a.in.y + 1.8), z: a.in.z }]; const o = a && { x: a.out[0], y: a.out[1], z: a.out[2] }, r = find(o ? { ...me, ...o } : me, ...(b ? b.out : to)); return r && [...(o ? [o] : []), ...r, ...(b ? [b.in] : [])] }
// the room at the other end of the ways, wanted as soon as someone stands in a cage
export const wants = (s, me) => s.J?.lifts && inside(s, me) ? s.J.lifts.over.to : null
export const reset = (s, all) => { everywhere = all; if (s.J?.lifts) { s.lift && (s.lift.key = ''); arrange(s) } H.body() }
// every frame, from join.js: s is the room the visitor is in
export function run(s, me, dt) {
  if (leave) { const c = !going && inside(s, me), g = c && s.J.lifts.gates.find(g => g.k === c.k && here(s, c.k, g.z)), d = g && s.lift.doors[s.J.lifts.gates.indexOf(g)]; if (!c || (leave -= dt) < 0) leave = 0; else if (d?.a > .9) { leave = 0; H.out(g) } }
  if (going?.empty) { going.v ??= SPEED * CALL; step(dt); if (pos[going.k] === going.to) going = null }
  let turned = false; for (const [, q] of spaces()) if (q.J?.lifts && q.place) turned = arrange(q) || turned; if (turned) H.body()
  const c = !going && inside(s, me); if (box && box.hidden === !!c) { box.hidden = !c; if (c) { const now = pos[c.k]; for (const b of box.querySelectorAll('button')) b.disabled = Math.abs(+b.dataset.z - now) < .1; box.car = c } }
}
// hooks from main.js: hint, body (gather what stops the visitor again), ride (take the visitor's movement over: a function to call each frame), pass (into the other room), done (arrived), out (walk out of the gate)
export function hooks(h, decks) {
  H = h; box = document.createElement('section'); box.id = 'lift'; box.hidden = true; box.setAttribute('aria-label', 'Lift'); box.innerHTML = '<p>Which deck?</p><div>' + decks.map(([n, z]) => `<button data-z="${z}">${n}<span> Deck</span></button>`).join('') + '</div>'; document.body.append(box)
  box.onclick = e => { const b = e.target.closest('button'); if (!b || going) return; b.blur(); go(box.car, +b.dataset.z) }
}
function go(c, to) {
  const k = c.k; going = { k, to, v: 0 }; box.hidden = true; let t = 0; H.hint(null)
  H.ride((dt, s, me) => {   // returns the way up or down in this frame
    t += dt; const q = 1 - Math.exp(-dt * 3); me.x += (c.x - me.x) * q; me.y += (c.y + 3.3 - me.y) * q; if (t < 1.1) return 0   // the gates shut first
    const left = Math.abs(to - pos[k]); going.v = Math.min(SPEED, going.v + dt * 1.2, Math.max(.25, left * 1.5)); const O = s.J.lifts.over, z = pos[k] + base(s), down = to < pos[k], cross = down ? z > O.z && to + base(s) < O.z : z < O.z && to + base(s) > O.z
    const over = cross && (down ? z - going.v * dt <= O.z : z + going.v * dt >= O.z); if (over && !space(O.to)) return 0   // the cage waits there until the room below or above has come
    const d = step(dt); if (over) { me.z += d; H.pass(O.to, O.dz); return 0 }
    if (pos[k] === to) { going = null; leave = 20; H.done() } return d
  })
}
