// The moving sea: carries the ship's motion to the water, sky, sun, wake and dials.
import * as THREE from 'three'
import { ship, step, heading, HARD, KN, RAD, MID } from './ship.js'
import { U, sunMoved } from './look.js'
const FT = .3048, TAU = Math.PI * 2, mod = (a, b) => ((a % b) + b) % b, B = import.meta.env.BASE_URL
export const NIGHTSKY = 'vec3 nightSky(float y){ y=clamp(y,0.,1.); return mix(vec3(.040,.054,.080),vec3(.0075,.0125,.028),pow(y,.40)); }'
export const me = ship(), T = { quick: 1, held: false, drive: null }   // the one ship; time runs quick× as fast; held: the sea waits (reduced motion, until someone steers)
export const ORDER_AT = { 'Full ahead': 154, 'Half ahead': 126, 'Slow ahead': 98, 'Dead slow ahead': 68, 'Stand by': 36, 'Stop': 0, 'Dead slow astern': -68, 'Slow astern': -98, 'Half astern': -126, 'Full astern': -154 }
export const WHEEL = 1.3 / 10   // turn of the wheel for each degree of rudder, by eye
// ---- the swell: nine waves. Their phases are worked out here in full precision, so she can sail for hours
export const WAVE = []; { let x = .8, y = .6, f = .11, a = .075; for (let i = 0; i < 9; i++) { WAVE.push({ x, y, f, a, w: Math.sqrt(9.8 * f), p: i * 1.7 }); [x, y] = [.32 * x + .95 * y, -.95 * x + .32 * y]; f *= 1.62; a *= .86 } }
const SUN0 = new THREE.Vector3(-.62, .70, -.35).normalize(), UP = new THREE.Vector3(0, 1, 0)
export const M = { uRot: { value: new THREE.Vector2(1, 0) }, uO: { value: Array.from({ length: 20 }, () => new THREE.Vector2()) }, uWay: { value: 1 }, uPh: { value: new Float32Array(9) }, uSun: { value: SUN0.clone() }, uNight: U.uNight }
// the foam and ripple noise has five layers; each gets its own offset, folded to the 64 cells after which it repeats
const fold = (out, at, x, y) => { for (let i = 0; i < 5; i++) { out[at + i].set(mod(x, 64), mod(y, 64)); [x, y] = [1.6 * x - 1.2 * y, 1.2 * x + 1.6 * y] } }
// ---- wake: where the stern has been, newest first, in the water's own frame
export const origin = () => [me.e + Math.sin(me.psi) * MID, me.n + Math.cos(me.psi) * MID]   // the model's own zero point, ahead of her middle
const STERN = -567 * FT + MID, STEP = 7, KEEP = 200; const trail = []
const sternAt = () => [me.e + Math.sin(me.psi) * STERN, me.n + Math.cos(me.psi) * STERN]
{ for (let i = 0; i < KEEP; i++) trail.push({ e: 0, n: STERN - (i + 1) * STEP, s: -(i + 1) * STEP, k: 1 }) }
let far = 0
export function afresh() { Object.assign(me, ship(), { standby: false }); far = 0; trail.length = 0; for (let i = 0; i < KEEP; i++) trail.push({ e: 0, n: STERN - (i + 1) * STEP, s: -(i + 1) * STEP, k: 1 }) }   // back to her first course
export function sail(dt, clock) {
  if (!T.held) for (let t = Math.min(dt, .12) * T.quick; t > 1e-6; t -= .1) (T.drive || step)(me, Math.min(.1, t))
  const c = Math.cos(me.psi), s = Math.sin(me.psi), [e, n] = sternAt(), q = trail[0], d = Math.hypot(e - q.e, n - q.n); if (d > STEP) { far += d; trail.unshift({ e, n, s: far, k: Math.min(1, Math.abs(me.u) / 9) }); trail.length = Math.min(trail.length, KEEP) }
  const [oe, on] = origin(); M.uRot.value.set(c, s); [.9, .055, .42].forEach((k, i) => fold(M.uO.value, i * 5, oe * k, -on * k)); fold(M.uO.value, 15, 0, -me.run * .35); M.uWay.value = Math.min(1.1, Math.abs(me.u) / 11)
  WAVE.forEach((w, i) => { M.uPh.value[i] = mod((oe * w.x - on * w.y) * w.f + clock * w.w + w.p, TAU * 2) }); M.uSun.value.copy(SUN0).applyAxisAngle(UP, me.psi)
}
// ---- what one place on board sees of it
export function outside(sp) { sunMoved(me.psi); sp.wake?.(); if (sp.moves?.w1) dials(sp) }
export function wake(z, fog, m) {
  const g = new THREE.BufferGeometry(), N = KEEP + 1, P = new Float32Array(N * 6), A = new Float32Array(N * 8), ix = []; for (let i = 0; i < N - 1; i++) { const a = i * 2; ix.push(a, a + 1, a + 2, a + 1, a + 3, a + 2) }
  g.setAttribute('position', new THREE.BufferAttribute(P, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('w', new THREE.BufferAttribute(A, 4).setUsage(THREE.DynamicDrawUsage)); g.setIndex(ix)
  const mt = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -40, uniforms: { uNight: U.uNight, uGain: U.uGain, uFog: { value: new THREE.Color(fog[0]) }, uO: { value: Array.from({ length: 5 }, () => new THREE.Vector2()) } },
    vertexShader: 'attribute vec4 w; varying vec4 vA; varying float vD; void main(){ vA=w; vec4 p=modelViewMatrix*vec4(position,1.); vD=length(p.xyz); gl_Position=projectionMatrix*p; }',
    fragmentShader: `varying vec4 vA; varying float vD; uniform vec3 uFog; uniform float uNight,uGain; uniform vec2 uO[5]; ${NOISE} ${NIGHTSKY}
      void main(){
        // A broad, aerated track with broken lanes of foam left by the screws.
        // The noise stays in the water as the stern and the newest row move.
        float back=vA.y, span=13.+back*.052;
        vec2 uv=vec2(vA.x*.46,vA.z*.3);
        float n=fb(uv,0), swirl=fb(vec2(.55*uv.x,uv.y)+2.*n,0);
        float across=abs(vA.x)/span;
        float edge=1.-smoothstep(.48,1.,across+.36*(swirl-.5));
        float lanes=1.-smoothstep(.02,.35,abs(across-.30+.25*(swirl-.5)));
        float foam=smoothstep(.35,.79,n+.23*lanes+.16*swirl-.12*across);
        float fall=exp(-back/520.)*(1.-smoothstep(920.,1350.,back));
        float a=edge*fall*(.40+.63*foam)*vA.w;
        vec3 wash=mix(vec3(.055,.27,.30),vec3(1.17,1.22,1.23),foam*foam);
        vec3 c=mix(wash*mix(1.,.065,uNight),mix(uFog*vec3(.61,.71,.79),nightSky(0.),uNight),1.-exp(-pow(vD*mix(.00057,.00115,uNight),1.45)));
        gl_FragColor=vec4(c*uGain,min(a,.95));
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` })
  const o = new THREE.Mesh(g, mt); o.frustumCulled = false; o.renderOrder = 1; if (m) { o.matrixAutoUpdate = false; o.matrix.fromArray(m).invert() }
  return [o, () => {
    const c = Math.cos(me.psi), s = Math.sin(me.psi), [e0, n0] = sternAt(), [oe, on] = origin(), line = [{ e: e0, n: n0, s: far + Math.hypot(e0 - trail[0].e, n0 - trail[0].n), k: Math.min(1, Math.abs(me.u) / 9) }, ...trail]; let back = 0; fold(mt.uniforms.uO.value, 0, 0, far * .3)
    for (let i = 0; i < N; i++) { const p = line[Math.min(i, line.length - 1)], a = line[Math.max(0, i - 1)], b = line[Math.min(line.length - 1, i + 1)]; if (i) back += Math.hypot(p.e - a.e, p.n - a.n); let te = a.e - b.e, tn = a.n - b.n; const l = Math.hypot(te, tn) || 1; te /= l; tn /= l; const h = 13 + back * .052
      for (const k of [0, 1]) { const d = k ? h : -h, E = p.e + tn * d - oe, Nn = p.n - te * d - on, j = i * 2 + k; P[j * 3] = E * c - Nn * s; P[j * 3 + 1] = z + .02; P[j * 3 + 2] = -(E * s + Nn * c); A[j * 4] = d; A[j * 4 + 1] = back; A[j * 4 + 2] = p.s - far; A[j * 4 + 3] = p.k } }
    g.attributes.position.needsUpdate = g.attributes.w.needsUpdate = true }]
}
export const NOISE = `float h1(vec2 p){ p=mod(p,64.); p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
      float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y); }
      float fb(vec2 p,int o){ float a=.5,s=0.; for(int i=0;i<5;i++){ s+=a*ns(p+uO[o+i]); p=mat2(1.6,1.2,-1.2,1.6)*p; a*=.5; } return s; }`
// ---- dials: rudder pointer, compass cards, wheels and telegraphs
const face = new Image(); face.src = B + 'tex/d_helm0.jpg'
function dials(sp) {
  const D = sp.dials ??= (() => { const by = {}; sp.group.traverse(o => { const k = o.material?.map && Object.keys(sp.J.mats).find(n => ['helmd', 'card'].includes(n) && o.userData.mat === n); if (k) by[k] = o.material }); const c = document.createElement('canvas'); c.width = c.height = 512; const t = new THREE.CanvasTexture(c); t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (by.helmd) { by.helmd.map = t; sp.used.push(t) } if (by.card) by.card.map.center.set(.5, .5); return { x: c.getContext('2d'), t, card: by.card, last: null } })()
  if (D.card) D.card.map.rotation = -heading(me) * RAD
  const a = Math.round(me.rudder * 4) / 4; if (a !== D.last && face.complete && face.naturalWidth) { D.last = a; const x = D.x; x.setTransform(1, 0, 0, 1, 0, 0); x.drawImage(face, 0, 0, 512, 512); x.translate(256, 256); x.rotate(a * 2.2 * RAD); x.fillStyle = 'rgb(150,24,20)'; x.beginPath(); x.moveTo(-7, 20); x.lineTo(7, 20); x.lineTo(2, -150); x.lineTo(-2, -150); x.fill(); x.fillStyle = 'rgb(26,22,18)'; x.beginPath(); x.arc(0, 0, 17, 0, 7); x.fill(); D.t.needsUpdate = true }
  for (const k of ['w1', 'w2']) sp.moves[k].to = me.helm * WHEEL; for (const k of ['th0', 'th4']) sp.moves[k].to = ORDER_AT[me.standby ? 'Stand by' : me.order] * RAD
}
export const steer = d => { me.helm = Math.max(-HARD, Math.min(HARD, d)) }
export const knots = () => me.u / KN
if (import.meta.hot) import.meta.hot.accept(() => location.reload())
