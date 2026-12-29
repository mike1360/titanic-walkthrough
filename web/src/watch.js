// The iceberg encounter as the visitor meets it: the choice, the warnings, and what came of it.
import { me, T, afresh } from './helm.js'; import { clearTrack, lockHelm } from './wheel.js'; import { encounter, advance, replay, past, fate, COMP, SEEN } from './berg.js'; import { dusk, dark, stars, iceMesh } from './night.js'; import { bell, grind, sound, wakeSound } from './sound.js'; import { KN, FT, RAD } from './ship.js'
const $ = s => document.querySelector(s); let E = null, how = null, from = 'near', step = 0, act = {}, done = false, rings = 0, lead = 0
export const watch = o => Object.assign(act, o), on = () => !!E, running = () => !!E && !done, state = () => E
const LEAD = 9   // seconds of quiet before the bell
const ask = v => { $('#night').hidden = !v; if (v) $('#w-take').focus() }
export function choose() { act.clear(); $('#result').hidden = true; ask(true) }
export async function begin(mode, dist) {
  ask(false); $('#result').hidden = true; how = mode; from = dist; wakeSound(); if (!await act.bridge()) return
  afresh(); clearTrack(); E = encounter(from, me); step = 0; done = false; lead = LEAD; T.held = false; T.quick = 1; $('#quick').setAttribute('aria-pressed', false); $('#quick').hidden = true
  T.drive = (s, dt) => { if (done) { act.step(s, dt); return } if (lead > 0) { lead -= dt; act.step(s, dt); E.berg.n += s.u * dt; return } mode === 'see' ? replay(E, dt) : advance(E, dt) }
  dusk(act.room(), true); lockHelm(true); $('#iceb').textContent = 'Back to daylight'; document.body.classList.add('night'); act.hint(from === 'near' ? 'Sunday 14 April 1912, 11.40 at night. No moon, and the sea is flat calm.' : 'The same night, but this time the ice is seen sooner.', 9)
}
export function finish() { if (!E) return; E = null; T.drive = null; grind(false); dusk(null, false); lockHelm(false); afresh(); clearTrack(); $('#quick').hidden = false; $('#result').hidden = true; $('#iceb').textContent = 'The iceberg'; document.body.classList.remove('night') }
const say = (n, t, s) => { if (step < n) { step = n; act.hint(t, s) } }
export function tend() {
  if (!E) return; stars(E.berg); if (done) return; if (lead > 0) return
  if (step < 1) { bell(3); say(1, 'Three bells from the crow’s nest. “Iceberg, right ahead.”' + (how === 'take' ? ' She is yours to steer.' : ''), 7); if (how === 'take') lockHelm(false) }
  if (how === 'see') { if (E.t > 3) say(2, '“Hard-a-starboard.” The wheel goes hard over, and her bow will swing to port. The telegraph rings for full speed astern.', 12); if (E.t > 20) say(3, 'She is slow to answer. It takes most of a minute for the bow to come round.', 12) }
  if (E.hit) { const side = E.hit.side > 0 ? 'starboard' : 'port', hard = !E.hit.glance; if (step < 6) { step = 5; grind(true, hard); say(6, hard ? 'She runs straight onto the ice. The bow crumples and she grinds to a stop.' : E.hit.ft < 120 ? `She strikes on the ${side} bow. A long grinding along her side.` : `The bow clears, but her side swings onto the ice.`, 9) } if (E.hit.clear || E.over) { grind(false); if (how === 'see' && E.ported) say(7, '“Hard-a-port,” to swing her stern clear of the ice.', 9) } }
  if (past(E) && (!E.hit || E.over || E.t - (E.hit.clear ?? E.t) > 8)) end()
}
const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a.at(-1), lower = s => s.replace(/^(Boiler|After|Shaft|Turbine|Electric|Recip|Fore)/, c => c.toLowerCase())
function end() {
  done = true; grind(false); lockHelm(false); if (E.hit) { me.order = 'Stop'; me.standby = false } const f = fate(E.open), n = [...E.open].sort((a, b) => a - b), h = E.hit, q = x => Math.abs(x).toFixed(0), see = how === 'see'
  const title = f === 'clear' ? 'She goes clear' : f === 'floats' ? 'She is hurt, but she would float' : f === 'sinks' ? (see ? 'What happened that night' : 'She would sink') : 'No one can say'
  const what = !h ? `She passed the ice with ${gap(E.gap)} to spare.` : !h.glance ? `She met the ice head on at ${q(h.kn)} knots, and about ${q(E.crush)} feet of her bow was crushed.` : `She struck ${h.ft < 120 ? `on the ${h.side > 0 ? 'starboard' : 'port'} bow` : `along her ${h.side > 0 ? 'starboard' : 'port'} side`} at ${q(h.kn)} knots, ${q(h.t)} seconds after the bell. The ice opened ${n.length === 1 ? 'one compartment' : n.length + ' compartments'}.`
  const why = f === 'clear' ? (from === 'near' ? 'At 500 yards there is almost no room for this. A second or two either way changes the ending.' : 'With more warning, the same ship and the same wheel are enough.')
    : f === 'floats' ? (!h.glance ? 'Edward Wilding, who helped design her, told the inquiry that she would have reached harbour after a blow like this. He also said that the men in the bow, mostly firemen and trimmers asleep there, would have been killed.' : 'The inquiry found that she could float with any two neighbouring compartments flooded, or with the first four.')
    : f === 'sinks' ? (see ? 'The inquiry found the first six compartments open to the sea. She could float with the first four flooded, but not with the fifth. She went down in 2 hours and 40 minutes.' : 'That is more than she could bear. The inquiry found that she could float with any two neighbouring compartments flooded, or with the first four, but not with the fifth as well.')
    : 'The inquiry did not cover this mix of flooded compartments. She was only sure to float with any two neighbours flooded, or with the first four.'
  $('#result h2').textContent = title; $('#result .what').textContent = what; $('#result .why').textContent = why; plan(); $('#result .which').textContent = n.length ? `Open to the sea: ${list(n.map(i => lower(COMP[i][0]).replace('No. ', 'No.\u00a0').replace(/ (\d)$/, '\u00a0$1')))}.` : ''
  $('#result .note').textContent = see ? 'The berg’s size and place are worked out so that the orders given that night lead to the damage found by the inquiry.' : 'This is a model, not a verdict. It is fitted to the evidence of 1912, and small changes in its guesses would change close calls.'; $('#w-see').hidden = see; $('#w-again').textContent = see ? 'Take the wheel yourself' : 'Try again'; act.clear(); act.hint(null); $('#result').hidden = false; $('#result').scrollTop = 0; $('#result h2').focus()
}
const gap = m => { const f = m / FT; return f < 1.5 ? 'about a foot' : f < 100 ? `about ${f.toFixed(0)} feet` : f < 3000 ? `about ${(Math.round(f / 50) * 50).toLocaleString('en-US')} feet` : `about ${(f / 6076).toFixed(1)} sea miles` }
function plan() {   // her side, divided as she was, with the opened compartments filled
  const W = 640, tot = COMP.reduce((a, c) => a + c[1], 0); let x = W - 4, o = ''; COMP.forEach(([n, l], i) => { const w = l / tot * (W - 8); x -= w; o += `<rect x="${x.toFixed(1)}" y="22" width="${w.toFixed(1)}" height="46" fill="${E.open.has(i) ? '#1f4a56' : 'none'}" stroke="#1d1712" stroke-width="1.4"/>` })
  $('#result .plan').innerHTML = `<svg viewBox="0 0 ${W} 98" role="img" aria-label="${E.open.size} of her 16 compartments open to the sea"><defs><clipPath id="hullc"><path d="M4 22H636L630 56Q626 68 612 68H34Q12 66 8 44Z"/></clipPath></defs><g clip-path="url(#hullc)">${o}</g><path d="M4 22H636L630 56Q626 68 612 68H34Q12 66 8 44Z" fill="none" stroke="#1d1712" stroke-width="2.4"/><text x="4" y="92">Stern</text><text x="636" y="92" text-anchor="end">Bow</text></svg>`
}
$('#w-take').onclick = () => begin('take', dist()); $('#w-watch').onclick = () => begin('see', 'near'); $('#w-no').onclick = () => ask(false); $('#w-again').onclick = () => how === 'see' ? choose() : begin('take', from); $('#w-other').onclick = choose; $('#w-see').onclick = () => begin('see', 'near'); $('#w-day').onclick = () => { finish(); act.hint('Daylight again.', 5) }; $('#w-look').onclick = () => { $('#result').hidden = true }
const dist = () => document.querySelector('input[name=seen]:checked').value; $('#w-sound').onchange = e => { sound.on = e.target.checked }
export const nightUp = () => !$('#night').hidden, shut = () => ask(false)
export const berg = () => dark() ? iceMesh() : null
