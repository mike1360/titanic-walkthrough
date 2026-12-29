import {rigStores} from './deep-stores.js'
import {selectLights,collectLights} from './sidelight.js'
import {ash} from './ash.js'
import {applyLayouts,refitSolids} from './service.js'
import { fitDeckhouses } from './deckhouse.js'
import { outfit,finishOutfit } from './outfit.js'
import { fitClock, softenCarving } from './joinery.js'
import { lamps, hallSurface, ceilingBowl } from './hall.js'
import { opalGlass, interiorGain } from './finishes.js'
import { decorateStaircase } from './staircase.js'
import * as THREE from 'three'
import { M, WAVE, NOISE, NIGHTSKY, wake } from './helm.js'; import { SHEER, LIFT, finish, sort, gain, veil, toLamps, deckLamps, nightLamps, lampsOf, setLamps, setBox, sunShadows, sunGone, canvas, quality, U } from './look.js'
import { begin, basket, bin, breathe, forget, rest, rush, slim, split, tree } from './kit.js'; import { SPACES } from './spaces.js'; import { rooms as roomsOf } from './section.js'; import { hinge, plugs, bothSides, level } from './doors.js'; import { primer } from './carve.js'; import { lids } from './lids.js'; import { Nav } from './nav.js'
import { faces, glass } from './flats.js'
export const FT = .3048, B = import.meta.env.BASE_URL, touch = matchMedia('(pointer:coarse)').matches
export const v3 = (x, y, z) => new THREE.Vector3(x * FT, z * FT, -y * FT)           // ship feet -> scene metres
export const R = new THREE.WebGLRenderer({ canvas: document.querySelector('#c'), antialias: false, depth: false, stencil: false, powerPreference: 'high-performance' }); R.toneMapping = THREE.ACESFilmicToneMapping; R.debug.checkShaderErrors = new URLSearchParams(location.search).has('check'); begin(R)   // asking the graphics card for its remarks holds everything up. With ?check in the address it is asked
// every space has a scene of its own, so its light and air stay as they are while the visitor looks in from next door. S is the one the visitor is in
export let S = new THREE.Scene(); export const cam = new THREE.PerspectiveCamera(60, 1, .06, 1500); cam.rotation.order = 'YXZ'
export const time = { value: 0 }
const rgb = c => new THREE.Color().setRGB(...c), std = o => new THREE.MeshStandardMaterial(o)
// ---- baked light. 'map' reads the lightmap, 'vertex' reads light kept in vertex colour. toward: where light mostly arrives from, so carving and grain stay readable
const recipes = new Map()   // the finished text of each kind of shader: a section has hundreds of materials and only some forty kinds
function patch(m, mode, toward, wet, name = '', opt = {}) {
  m.onBeforeCompile = s => {
    const kind = m.customProgramCacheKey(), known = recipes.get(kind); if (known) { [s.vertexShader, s.fragmentShader] = known; if (wet) { s.uniforms.uTime = time; s.uniforms.uWet = { value: new THREE.Vector4(...wet.rect) }; s.uniforms.uWZ = { value: wet.z } } finish(m, name, s, mode, opt, true); return }
    const maps = THREE.ShaderChunk.lights_fragment_maps.replace('irradiance += getIBLIrradiance( geometryNormal );', '').replace('irradiance += lightMapIrradiance;', 'irradiance += lightMapIrradiance;').replace('radiance += iblRadiance;', 'radiance += iblRadiance * mix(bakedOcc, sqrt(bakedOcc), material.metalness) * uFinish.z;')
    if (wet) { s.uniforms.uTime = time; s.uniforms.uWet = { value: new THREE.Vector4(...wet.rect) }; s.uniforms.uWZ = { value: wet.z } }
    const own = mode === 'map' && opt.ls   // each surface uses the whole range of the light picture; how far it was stretched comes with its corners (lightpic.py)
    if (own) { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n#ifndef USE_UV3\nattribute vec2 uv3;\n#endif\nvarying float vLs;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvLs=uv3.x;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vLs;') }
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;' + (wet ? 'uniform vec4 uWet;uniform float uWZ;' : SHEER)).replace('#include <project_vertex>', (wet ? 'vWp=(modelMatrix*vec4(transformed,1.)).xyz; if(cameraPosition.y>uWZ&&vWp.y<uWZ&&vWp.x>uWet.x&&vWp.x<uWet.y&&vWp.z>uWet.z&&vWp.z<uWet.w){transformed.y+=(uWZ-vWp.y)*.2/modelMatrix[1][1];}\n#include <project_vertex>' : '#include <project_vertex>\nvec4 qW=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nqW=instanceMatrix*qW;\n#endif\nvWp=(modelMatrix*qW).xyz;\n' + LIFT('vWp.z')))
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;' + (wet ? 'uniform float uTime,uWZ;uniform vec4 uWet;' + CAUSTIC : '')).replace('#include <color_fragment>', mode === 'vertex' ? '' : '#include <color_fragment>')
      .replace('#include <lights_fragment_maps>', `
        vec3 bakedL = ${mode === 'vertex' ? 'vColor.rgb*vColor.rgb*6.0' : `texture2D( lightMap, vLightMapUv ).rgb * ${own ? 'vLs * ' : ''}lightMapIntensity / PI`};
        vec3 toL = ${toward ? `normalize((viewMatrix*vec4(${toward.join(',')},1.)).xyz - (viewMatrix*vec4(vWp,1.)).xyz)` : 'normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz*.9+nonPerturbedNormal+normalize(vViewPosition)*.35)'};
        ${toLamps}
        bakedL *= uDay; if(uNight>0.){ vec3 gl=vWp-uGlow; bakedL+=vec3(1.,.64,.35)*.15*uNight/(.55+dot(gl,gl)); ${deckLamps} } bakedL *= clamp(1. + .75*(dot(normal,toL)-dot(nonPerturbedNormal,toL)), .3, 1.9);
        ${wet ? 'float dep=uWZ-vWp.y; if(dep>0.&&vWp.x>uWet.x&&vWp.x<uWet.y&&vWp.z>uWet.z&&vWp.z<uWet.w){ float way=dep*(1.+.6/max(.25,abs(normalize(cameraPosition-vWp).y))); diffuseColor.rgb*=exp(-way*vec3(.62,.13,.10)); material.diffuseContribution=diffuseColor.rgb; bakedL*=.78+1.15*caustic(vWp.xz+vWp.y*.6,uTime)*smoothstep(0.,.25,dep); }' : ''}
        float bakedOcc = ${/glass|mirror/.test(name) ? '1.' : 'clamp(dot(bakedL,vec3(.333))*1.5*uOcc, 0.04, 1.0)'};
        ` + maps.replace('vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;', 'vec3 lightMapIrradiance = bakedL*PI;') + (mode === 'vertex' ? '\nirradiance += bakedL*PI;' : ''))
    finish(m, name, s, mode, opt); recipes.set(kind, [s.vertexShader, s.fragmentShader])
  }; m.customProgramCacheKey = () => mode + (mode === 'map' && opt.ls ? 's' : '') + sort(m, name, opt) + (wet ? 'w' : ''); return m
}
// a door shows each of its sides the light of its own room
const leaves = new WeakMap(); function leafy(m) { let c = leaves.get(m); if (!c) { c = m.clone(); c.from = m; const own = m.onBeforeCompile, key = m.customProgramCacheKey; c.onBeforeCompile = (s, R) => { own.call(m, s, R); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 iBack;').replace('#include <color_vertex>', '#include <color_vertex>\nvColor.rgb*=mix(iBack,vec3(1.),smoothstep(-.35,.35,normal.z));') }; c.customProgramCacheKey = () => key.call(m) + 'L'; leaves.set(m, c) } return c }
const CAUSTIC = `float caustic(vec2 p,float t){ p*=1.9; float c=0.; for(int k=0;k<2;k++){ vec2 q=p*(1.+.7*float(k))+vec2(3.7,1.9)*float(k); float s=t*(.55+.2*float(k)); for(int n=0;n<3;n++){ q+=vec2(sin(q.y*1.25+s),cos(q.x*1.1-s*.8))*.62; q=mat2(.8,-.6,.6,.8)*q; } float l=1.-abs(sin(q.x)*.5+sin(q.y)*.5); c+=pow(l,7.); } return c*.62; }`
const WAVES = `vec2 wv(vec2 p,float t){ vec2 g=vec2(0.); vec2 d=vec2(1.,.3); float f=2.1,a=.030; for(int n=0;n<6;n++){ float q=dot(p,d)*f+t*(.7+.35*float(n)); g+=d*cos(q)*a; d=mat2(.38,-.92,.92,.38)*d; f*=1.42; a*=.80; } return g; }`
function water(w) {
  const [x0, x1, z0, z1] = w.rect, m = std({ color: '#0d3b40', roughness: .035, metalness: 0, transparent: true, envMapIntensity: 1.25, side: THREE.DoubleSide })
  m.onBeforeCompile = s => { s.uniforms.uTime = time; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <project_vertex>', '#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;')
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;uniform float uTime;' + WAVES).replace('#include <normal_fragment_maps>', 'vec2 gw=wv(vWp.xz,uTime); normal=normalize((viewMatrix*vec4(-gw.x,1.,-gw.y,0.)).xyz);').replace('#include <opaque_fragment>', 'float fr=pow(1.-abs(dot(normal,normalize(vViewPosition))),4.); if(cameraPosition.y<vWp.y) fr=min(fr*1.5,.55); diffuseColor.a=clamp(.10+.90*fr,0.,.96); outgoingLight*=1.+1.6*fr;\n#include <opaque_fragment>') }
  const q = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0).rotateX(-Math.PI / 2), gain(m, 'water')); q.position.set((x0 + x1) / 2, w.z, (z0 + z1) / 2); q.renderOrder = 2; return q
}
// ---- open water: long swell and chop, moving and turning as the ship steers (helm.js), foam along the hull
import { daylight, waves, wind, exhaust } from './atlantic.js'
function sea(z, fog, turn, sky) {
  const m = new THREE.ShaderMaterial({ uniforms: { ...M, tWave: { value: wind() }, tSky: sky.tSky, uK: sky.uK, uTime: time, uGain: U.uGain, uM: { value: new THREE.Matrix4().fromArray(turn || [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]) }, uFog: { value: new THREE.Color(fog[0]) }  },
    vertexShader: 'varying vec3 vW,vC; uniform mat4 uM; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=(uM*w).xyz; vC=(uM*vec4(cameraPosition,1.)).xyz; gl_Position=projectionMatrix*viewMatrix*w; }',
    fragmentShader: `varying vec3 vW,vC; uniform float uTime,uWay,uPh[9]; uniform vec2 uRot,uO[20]; uniform vec3 uFog,uSun; uniform float uNight,uGain;
      ${NOISE} ${NIGHTSKY}
      const float HB[44]=float[44](1.4,10.7,20.5,27.7,32.1,36.4,39.4,41.3,43.1,43.9,44.8,45.2,45.4,45.7,45.9,46.0,46.1,46.3,46.1,46.1,46.0,45.9,45.8,45.6,45.5,45.5,45.4,45.4,44.9,44.6,43.9,43.6,42.6,41.5,39.3,35.9,32.9,28.5,25.2,17.5,13.6,7.5,2.4,0.0);   // half the ship's breadth at the water in feet, every 20 ft from the stern (y -540): no sea inside her
      bool inside(vec3 p){ float q=(-p.z/.3048+540.)/20.; if(q<0.||q>43.) return false; int i=int(min(q,42.)); return abs(p.x)/.3048<mix(HB[i],HB[i+1],q-float(i))+.2; }
      ${daylight}
      ${waves}` })
  const f = m.clone(); f.uniforms = m.uniforms; f.vertexShader = m.vertexShader.replace(/}\s*$/, ' gl_Position.z=gl_Position.w*.999995; }')   // beyond the camera's far limit, out to the horizon
  return [new THREE.Mesh(new THREE.CircleGeometry(1100, 64).rotateX(-Math.PI / 2), m), new THREE.Mesh(new THREE.RingGeometry(1080, 60000, 96, 8).rotateX(-Math.PI / 2), f)].map(q => { q.position.y = z; q.frustumCulled = false; q.renderOrder = 8; return q })   // after everything solid, so that only the water in sight is worked out
}
// ---- the sky, drawn last and furthest away, so it only fills what nothing else covers. It turns as the ship does (uRot), and by the room's own turn
function dome(tex, k, turn = 0) {
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3))
  const o = new THREE.Mesh(g, new THREE.ShaderMaterial({ depthWrite: false, uniforms: { tSky: { value: tex }, uK: { value: k ?? 1 }, uTurn: { value: new THREE.Vector2(Math.cos(turn), Math.sin(turn)) }, uRot: M.uRot, uGain: U.uGain },
    vertexShader: 'varying vec3 vD; void main(){ gl_Position=vec4(position.xy,.999997,1.); vD=transpose(mat3(viewMatrix))*(inverse(projectionMatrix)*vec4(position.xy,1.,1.)).xyz; }',
    fragmentShader: `varying vec3 vD; uniform float uGain; uniform vec2 uRot,uTurn;
      ${daylight}
      void main(){
        vec3 d=normalize(vD);
        d.xz=mat2(uTurn.x,-uTurn.y,uTurn.y,uTurn.x)*d.xz;
        d.xz=mat2(uRot.x,uRot.y,-uRot.y,uRot.x)*d.xz;
        float mu=clamp(dot(d,normalize(vec3(-.62,.70,-.35))),0.,1.);
        float sun=22.*smoothstep(.999979,.999996,mu)+1.2*pow(mu,1600.)+.50*pow(mu,20.);
        gl_FragColor=vec4((skyAt(d)+vec3(1.,.90,.76)*sun)*uGain,1.);
      }` }))
  o.frustumCulled = false; o.renderOrder = 10; return o
}
// ---- one loaded space: { scene, group, solid, col, envs, exposure, lamps, herd, doors, rooms }
const AIR = new Set(['wire', 'rope', 'curt', 'lace', 'cloth', 'towel', 'bulb', 'glow', 'fire', 'sea', 'pillow', 'tap', 'silk', 'ivy', 'frond'])   // things a visitor passes through
// a wheel or lever: turns about its own spindle, angle measured from straight up
const moved = m => { const p = v3(...m.p), a = m.a[0] ? new THREE.Vector3(-1, 0, 0) : new THREE.Vector3(0, 0, -1), M = new THREE.Matrix4(); return k => M.makeRotationAxis(a, k).multiply(new THREE.Matrix4().makeTranslation(-p.x, -p.y, -p.z)).premultiply(new THREE.Matrix4().makeTranslation(p.x, p.y, p.z)) }
export function moveParts(s, dt) { for (const q of Object.values(s.moves || {})) { if (Math.abs(q.to - q.at) < 1e-4) continue; q.at += (q.to - q.at) * (1 - Math.exp(-dt * (q.id[0] === 'w' ? 2.6 : 7))); const M = q.turn(q.at - q.was); for (const [o, b] of q.parts) { o.matrix.multiplyMatrices(M, b); o.matrixWorld.copy(o.matrix) } } }
// which pieces of furniture are in view, and how finely each is drawn. c: the camera, in the space's own frame; rect: the part of the picture a doorway leaves open
const fr = new THREE.Frustum(), pm = new THREE.Matrix4(), nm = new THREE.Matrix4()
export function herds(s, c, rect) {
  if (!s.herd?.length) return; pm.multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse); if (rect) { const [a, b, x, y] = rect, w = x - a, h = y - b; pm.premultiply(nm.set(2 / w, 0, 0, -(x + a) / w, 0, 2 / h, 0, -(y + b) / h, 0, 0, 1, 0, 0, 0, 0, 1)) }
  if (!s.stir && s.seen?.equals(pm)) return; s.stir = false; (s.seen ??= new THREE.Matrix4()).copy(pm); fr.setFromProjectionMatrix(pm); const e = nm.copy(c.matrixWorld).elements, X = e[12], Y = e[13], Z = e[14], rooms = s.rooms?.shown
  for (const h of s.herd) {
    let a = 0, b = 0; const lim = ((touch ? 2.2 : 4.2) * quality.near + h.size * 1.2) ** 2, put = p => { if (p.off || !fr.intersectsSphere(p.s)) return; const q = p.s.center, fine = !h.far.length || (q.x - X) ** 2 + (q.y - Y) ** 2 + (q.z - Z) ** 2 < lim, i = fine ? a++ : b++; for (const m of fine ? h.near : h.far) { m.setMatrixAt(i, p.m); if (m.userData.lit) m.setColorAt(i, p.c); if (m.userData.room) m.userData.room.setX(i, p.g); if (m.userData.back) m.userData.back.setXYZ(i, ...p.b) } }
    if (rooms) { for (const g of h.by.keys()) if (rooms.has(g)) h.by.get(g).forEach(put) } else h.at.forEach(put)
    for (const [l, n] of [[h.near, a], [h.far, b]]) for (const m of l) { m.count = n; m.visible = n > 0; if (n) for (const [q, k] of [[m.instanceMatrix, 16], [m.instanceColor, 3], [m.userData.room, 1], [m.userData.back, 3]]) if (q) { q.clearUpdateRanges(); q.addUpdateRange(0, n * k); q.needsUpdate = true } }
  }
}
const UNIT = new THREE.Vector3(1,1,1)
async function room(id, tell) {
  const k = basket(tell), { tex, used } = k, J = applyLayouts(id,await k.json(`${id}/room.json`)), deck = J.rooms && roomsOf(J), [g, nav0, ...envs] = await Promise.all([k.model(`${id}/room.glb`), deck ? null : bin(id + '/nav.bin'), ...J.probes.map((_, i) => J.envs ? k.hdr(`${id}/env${i}.jpg`, J.envs[i]) : k.hdr(`${id}/env${i}.hdr`))])
  const group = new THREE.Group(), solid = [], col = [], spots = [], walls = [], cache = {}, list = [], glow = [], noshadow = [], moves = {}, w = J.water && { z: J.water.z * FT, rect: [J.water.rect[0] * FT, J.water.rect[1] * FT, -J.water.rect[3] * FT, -J.water.rect[2] * FT] }, opt = s => ({ sun: !!J.sun, kind: s.k, deck: deck?.boxes, ls: !!J.ls }); let lm, wk
  let navbuf = nav0
  if (deck) { refitSolids(J,g.scene,THREE); await outfit(id,J,g,k) }
  g.scene.updateMatrixWorld(true); g.scene.traverse(o => o.isMesh && list.push(o))
  // in a deck section every room keeps the reflection recorded in a room like it, so a material is made once for each
  const kin = new Map(), lit = (m, e, many) => { if (!many && !(deck && m.isMeshStandardMaterial)) return m; if (!kin.has(m)) kin.set(m, {}); return kin.get(m)[e + (many ? 'i' : '')] ??= (() => { const c = m.clone(); c.from = m; c.onBeforeCompile = m.onBeforeCompile; c.customProgramCacheKey = m.customProgramCacheKey; if (deck && m.isMeshStandardMaterial) { c.envMap = envs[e]; c.envMapIntensity = m.envMapIntensity === 1 ? 1.05 : m.envMapIntensity } return c })() }   // many: for repeated shapes, which need a program of their own
  const sets = {}, jobs = []   // repeated furniture: one shape drawn at many places, a simpler one further off
  for (const o of list) {
    await rest(); const [, kind, n] = o.material.name.match(/^([tmec])_(.+?)(?:\.\d+)?$/), s = J.mats[n] ??= (kind === 'c' || console.warn('no material', id, n), { k: '', col: [.5, .5, .5], rough: .6, metal: 0, emit: 1 }), key = kind + n
    if (kind === 'c') { o.material = new THREE.MeshBasicMaterial({ visible: false }); o.matrixAutoUpdate = false; group.attach(o); solid.push(o); col.push(o); o.userData.mat = n; noshadow.push(o); continue }   // unseen boxes round the furniture, for walking and clicking
    if (/^(dk_sill|fs_teak)$/.test(n)) { const q = o.geometry.attributes.uv; if (q && !q.turned) { for (let i = 0; i < q.count; i++) q.setXY(i, q.getY(i), q.getX(i)); q.turned = 1 } }   // the walnut sheet has its grain up the picture: turn it so that it runs along these boards
    if (n === 'pane' && !s.tex) cache[key] ??= gain(std({ color: '#0a1211', roughness: .02, metalness: 0, opacity: .07, transparent: true, depthWrite: false, side: THREE.DoubleSide, envMapIntensity: .8, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor }))   // clear glass: what is behind it, plus a reflection
    if (!cache[key]) {
      const p = { color: s.tint ? rgb(s.tint) : s.tex ? '#fff' : rgb(s.col), roughness: s.rough, metalness: s.metal }; if (s.tex) p.map = tex('tex/' + s.tex, true, true); if (s.nrm) { p.normalMap = tex('tex/' + s.nrm, false, true); p.normalScale = new THREE.Vector2(s.ns, s.ns) } if (s.two) p.side = THREE.DoubleSide; if (s.alpha) p.alphaTest = .45; if (/(silver|bronze)$/.test(n)) { p.metalness = .6; p.roughness = Math.max(.3, p.roughness) }   // flat knives and forks would mirror one dark wall: worn silver scatters some light
      if (s.env) p.envMapIntensity = s.env
      if (kind === 'e') cache[key] = (/^dayg/.test(n) ? veil : q => q)(gain(s.glow === false ? new THREE.MeshBasicMaterial({ ...(s.tex ? { map: p.map } : {}), color: rgb(s.tex ? [s.emit, s.emit, s.emit] : s.col.map(c => c * s.emit * .55)), side: p.side ?? THREE.FrontSide }) : new THREE.MeshBasicMaterial({ ...(s.tex ? { map: p.map } : {}), side: p.side ?? THREE.FrontSide, color: rgb(s.col.map(c => c * Math.min(3.2, s.emit * .5))) })))
      else if (kind === 'm') { lm ??= tex(`${id}/lm.jpg`, true, false, 'lm'); cache[key] = patch(std({ ...p, lightMap: lm, lightMapIntensity: J.k * Math.PI }), 'map', null, s.wet && w, n, opt(s)) } else cache[key] = patch(std({ ...p, vertexColors: true }), 'vertex', null, s.wet && w, n, opt(s))
      if (kind === 'e' && !s.tex && /bulb|^globe$/.test(n)) opalGlass(cache[key])
      if (id === 'stairs2') { hallSurface(cache[key], n); decorateStaircase(cache[key], n) }
    }
    if (s.fire && !cache[key].userData.f) { const c0 = cache[key].color.clone(), h = n.length; cache[key].userData.f = 1; o.onBeforeRender = () => { const t = time.value; cache[key].color.copy(c0).multiplyScalar(.86 + .09 * Math.sin(t * 5.1 + h) + .06 * Math.sin(t * 11.7 + h * 2) + .04 * Math.sin(t * 23.3)) } }
    const im = o.name.match(/^I_(.+?)(_?~|_far)?__/) || (o.parent?.name || '').match(/^I_(.+?)(_?~|_far)?__/)
    if (im) { const q = sets[im[1]] ??= { at: J.inst[im[1]], near: [], far: [] }; (im[2] ? q.far : q.near).push([o.geometry, o.matrixWorld.clone(), cache[key], kind, n]); continue }
    const body = !s.pass, hard = !AIR.has(n); if (kind === 'e' && s.glow !== false && !s.fire) glow.push(o); o.userData.mat = n; o.matrixAutoUpdate = false
    if (deck) {   // the whole mesh stays out of sight, for walking and clicking; what is drawn is one piece of it for each room
      o.matrix.copy(o.matrixWorld); o.matrixWorldAutoUpdate = false; if (body) solid.push(o); if (hard) col.push(o); jobs.push(split(o).then(runs => { for (const q of runs) { const e = deck.piece(q, o, lit(cache[key], deck.env(q.r))); if (glass(n)) e.userData.flats = faces(e.geometry, o.matrixWorld); if (n === 'pane') { e.renderOrder = 3; e.layers.set(1) } if (/glass|sea|pane/.test(n)) noshadow.push(e) } })); continue }
    if (/glass|sea|pane/.test(n)) noshadow.push(o); if (n === 'pane') { o.renderOrder = 3; o.layers.set(1) } o.material = cache[key]; if (glass(n)) o.userData.flats = faces(o.geometry, o.matrixWorld); group.attach(o); if (body) solid.push(o); if (hard) col.push(o)
    if (J.move?.[n]) { const m = J.move[n], id = n.split('_')[0], q = moves[id] ??= { id, at: m.at, to: m.at, was: m.at, turn: moved(m), hub: v3(...m.p), parts: [] }; q.parts.push([o, o.matrix.clone()]); o.userData.move = q }
  }
  if (id === 'stairs2') fitClock(group,list.find(o=>o.userData.mat==='dial'),list.find(o=>o.userData.mat==='soak_d'))
  await Promise.all(jobs); if (deck) group.add(...deck.groups.values())
  // place: where each placing went, for the doors
  const herd = [], place = {}, plain = new Map(), swings = new Set([...(J.swing || []), ...(J.standins || [])].map(q => q.s))
  const shape = async (geo, mw) => {   // turned and set as in the file, in one go over the corners with pauses
    let g2 = plain.get(geo); if (g2) return g2; g2 = new THREE.BufferGeometry(); g2.setIndex(geo.index); for (const k in geo.attributes) g2.setAttribute(k, geo.attributes[k]); const b = g2.boundingBox = new THREE.Box3(), nm = new THREE.Matrix3().getNormalMatrix(mw), v = new THREE.Vector3()
    for (const k of ['position', 'normal']) { const q = geo.attributes[k], f = new Float32Array(q.count * 3); for (let i = 0; i < q.count; i++) { if (!(i & 2047)) await rest(); v.fromBufferAttribute(q, i); if (k === 'position') b.expandByPoint(v.applyMatrix4(mw)); else v.applyNormalMatrix(nm); v.toArray(f, i * 3) } g2.setAttribute(k, new THREE.BufferAttribute(f, 3)) } g2.boundingSphere = b.getBoundingSphere(new THREE.Sphere()); plain.set(geo, g2); return g2 }
  // leaves that hang in doorways to other spaces had nothing beyond them when they were lit. side: which side of such a leaf looks into this space (1 or -1), if that is so for every leaf of its shape
  const side = new Map(); for (const q of [...(J.swing || []), ...(J.standins || [])]) { const a = sets[q.s]?.at[q.i]; if (!a) continue; const p = J.portals?.find(p => !p.n[2] && Math.hypot(p.c[0] - a[0], p.c[1] - a[1]) < p.w / 2 + .5 && Math.abs(p.c[2] - a[2]) < 1.5), r = a[3] * Math.PI / 180, v = p ? Math.sign(Math.sin(r) * p.n[0] - Math.cos(r) * p.n[1]) || 1 : 0; side.set(q.s, side.has(q.s) && side.get(q.s) !== v ? 0 : v) }
  // a stand-in may have one leaf where the doorway is wide enough for two: the other half is hung on the far side, and opens the same way
  const twins = []; for (const q of J.standins || []) { const e = sets[q.s], a = e?.at[q.i], p = q.x !== undefined && J.portals?.find(p => !p.n[2] && Math.hypot(p.c[0] - q.x, p.c[1] - q.y) < .6); if (!a || !p || J.standins.some(o => o !== q && o.x === q.x && o.y === q.y)) continue; const b = new THREE.Box3(); for (const l of e.near) { l[0].boundingBox || l[0].computeBoundingBox(); b.union(l[0].boundingBox.clone().applyMatrix4(l[1])) } if (p.w < b.max.x / FT * 1.6) continue
    const off = (a[0] - q.x) * p.n[0] + (a[1] - q.y) * p.n[1], c = [...a]; c[0] = 2 * q.x - a[0] + 2 * off * p.n[0]; c[1] = 2 * q.y - a[1] + 2 * off * p.n[1]; c[3] = a[3] + 180; e.at.push(c); const sd = J.sides?.[q.s]; if (sd) sd.push([...sd[q.i]].reverse()); const r = a[3] * Math.PI / 180; twins.push({ ...q, i: e.at.length - 1, t: -(q.t || 1), inner: Math.sign(Math.sin(r) * p.n[0] - Math.cos(r) * p.n[1]) || 1 }) } J.standins?.push(...twins)
  for (const [name, q] of Object.entries(sets)) {
    const two = J.sides?.[name]?.length === q.at.length ? J.sides[name] : null, all = place[name] = q.at.map((p, i) => ({ p: v3(p[0], p[1], p[2]), deg: p[3], m: new THREE.Matrix4().makeRotationY(p[3] * Math.PI / 180).scale(p.fit ? new THREE.Vector3(...p.fit) : UNIT).setPosition(v3(p[0], p[1], p[2])), c: new THREE.Color().setRGB(...(two ? two[i][0] : [p[4], p[5], p[6]])), b: two && two[i][1].map((v, k) => v / Math.max(two[i][0][k], .01)), g: p[7] ?? 0 })), kinds = new Map(); for (const p of all) { const e = deck ? deck.env(p.g) : 0; kinds.has(e) ? kinds.get(e).push(p) : kinds.set(e, [p]) }
    for (const l of [q.near, q.far]) for (const e of l) { await rest(); e[0] = await shape(e[0], e[1]) }
    if (id === 'stairs2' && /^(fin|col)/.test(name))
      for (const [g,,,,n] of q.near) if (n==='soak_d') softenCarving(g)
    if (swings.has(name)) for (const l of [q.near, q.far]) bothSides(l.map(e => e[0]), twins.find(t => t.s === name)?.inner || side.get(name)); if (two) for (const l of [q.near, q.far]) if (l.length) level(l.map(e => e[0])); const b = new THREE.Box3(); for (const e of q.near) b.union(e[0].boundingBox); const mid = b.getCenter(new THREE.Vector3()), size = b.getSize(new THREE.Vector3()).length()
    for (const [e, at] of kinds) {
      const mk = l => l.map(([geo, , mt, kind, n]) => { const g2 = deck || two ? Object.assign(new THREE.BufferGeometry(), { boundingBox: geo.boundingBox }) : geo; if (deck || two) { for (const k in geo.attributes) g2.setAttribute(k, geo.attributes[k]); g2.setIndex(geo.index) } const i = new THREE.InstancedMesh(g2, two && kind !== 'e' ? leafy(lit(mt, e, true)) : lit(mt, e, true), at.length); if (two && kind !== 'e') g2.setAttribute('iBack', i.userData.back = new THREE.InstancedBufferAttribute(new Float32Array(at.length * 3), 3)); i.frustumCulled = false; i.boundingSphere = new THREE.Sphere(); i.userData.lit = kind !== 'e'; i.userData.mat = n; if (glass(n) && l === q.near) i.userData.flats = faces(geo); if (kind !== 'e') i.setColorAt(0, at[0].c); if (deck) { i.userData.room = new THREE.InstancedBufferAttribute(new Float32Array(at.length), 1); g2.setAttribute('aRoom', i.userData.room) } if (n === 'pane') { i.renderOrder = 3; i.layers.set(1) } if (swings.has(name)) i.layers.enable(2); noshadow.push(i); group.add(i); return i })
      const near = mk(q.near), far = mk(q.far), h = { name, at, near, far, size, mid, box: b, glass: q.near.some(e => e[4] === 'pane') }; if (deck) { h.by = new Map(); for (const p of at) h.by.has(p.g) ? h.by.get(p.g).push(p) : h.by.set(p.g, [p]) }
      for (const p of at) { p.s = new THREE.Sphere(mid.clone().applyMatrix4(p.m), size / 2); p.h = h } herd.push(h)
    }
    const wl = J.sun && q.near.find(l => l[4] === 'lampg'); if (wl) { const c = wl[0].boundingBox.getCenter(new THREE.Vector3()); for (const p of all) { const d = c.clone().applyMatrix4(p.m); if (d.z > -14 && d.y > -.5) walls.push(d) } }
    const e = q.near.find(l => l[3] === 'e'); if (e && /bulb/.test(e[4])) { const c = e[0].boundingBox.getCenter(new THREE.Vector3()); for (const p of all) { const q = c.clone().applyMatrix4(p.m); q.room = p.g; spots.push(q) } }
  }
  if (id === 'deckA2') {
    const path = J.climbs?.find(q => q.id === 'fl_gal_boat')?.p
    if (path) path[path.length-1] = [-6,-274.9,9.5]
  }
  if (/^boiler/.test(id)) ash({id,group,solid,col,J,herd,patch})
  if (id === 'boatdeck' || id === 'officers' || id === 'deckA2' || id === 'deckB3' || id === 'deckC4' || id === 'deckD3') {
    navbuf = await fitDeckhouses({id, group, solid, col, herd, J, tex, navbuf, glow, noshadow, patch})
  }
  if (J.sun && herd.length) {   // shadows are cast by every piece, also those out of view. The simpler shape will do
    const casts = new THREE.Group(); casts.visible = false; for (const h of herd) for (const m of h.far.length ? h.far : h.near) if (m.userData.lit && !m.layers.isEnabled(1)) { const i = new THREE.InstancedMesh(m.geometry, m.material, h.at.length); h.at.forEach((p, k) => i.setMatrixAt(k, p.m)); i.frustumCulled = false; casts.add(i) } group.add(casts); group.casts = casts }
  if (w) { const q = water(w); q.layers.set(1); group.add(q) }
  if (id === 'boatdeck') {
    const smoke = exhaust({ uClock: time, uWay: M.uWay, uGain: U.uGain, uNight: U.uNight, uSheer: U.uSheer }, SHEER)
    group.add(smoke); noshadow.push(smoke)
  }
  if (J.sky || J.sea) {
    const o = dome(tex(J.sky?.f ?? 'tex/d_sky.jpg', true, false, 'sky'), J.sky?.k ?? 2, turned(id))
    group.add(o); noshadow.push(o); group.dome = o
  }
  if (J.sea) { const q = sea(J.sea.z * FT, J.fog, J.sea.m, group.dome.material.uniforms), [o, go] = wake(J.sea.z * FT, J.fog, J.sea.m); o.layers.set(1); group.add(...q, o); noshadow.push(...q, o); wk = go }
  if(deck) finishOutfit(deck,J)
  if(id==='deckC5') rigStores(deck)
  await Promise.all([...new Set([...solid, ...col])].map(tree)); const own = [...plain.values(), ...(deck ? list.map(o => o.geometry) : [])]; for (const g of plain.keys()) if (!own.includes(g)) own.push(g)
  return { ports:collectLights(id,group,herd,deck), id, own, group, casts: group.casts, dome: group.dome, navbuf, solid, col, envs, probes: J.probes, exposure: J.exposure, far: J.far, fog: J.fog, bg: J.bg, k, used, J, moves, wake: wk, noshadow, herd, place, rooms: deck, lamps: [...await lampsOf(glow, !!deck, rest), ...spots], walls }
}
async function stairs(tell) {
  const k = basket(tell), { tex, json, used } = k, [g, N, K, env, navbuf] = await Promise.all([k.model('ship/ship.glb'), json('ship/nav.json'), json('ship/lm.json'), k.hdr('ship/env.hdr'), bin('ship/nav.bin')])
  const group = new THREE.Group(), solid = [], col = [], lm = n => ({ lightMap: tex(`ship/lm_${n}.jpg`, true, false, 'lm'), lightMapIntensity: K[n] * Math.PI }), D = ['0.', '6.2', '3.5']
  const oak = { map: tex('tex/oak.jpg', 1, 1), normalMap: tex('tex/oak_n.jpg', 0, 1), roughnessMap: tex('tex/oak_r.jpg', 0, 1), roughness: 1, normalScale: new THREE.Vector2(.5, .5) }
  const V = (o, n) => patch(std({ vertexColors: true, ...o }), 'vertex', null, null, n), L = (o, n) => patch(std({ ...o, ...lm(n) }), 'map', null, null, n), c = (...a) => rgb(a), v2 = n => new THREE.Vector2(n, n)
  const M = { oak: L(oak, 'oak'), white: L({ color: c(.82, .80, .75), roughness: .6 }, 'white'), tread: L({ color: c(.50, .41, .29), roughness: .5 }, 'tread'), floorA: L({ map: tex('tex/floorA.jpg'), roughness: .27 }, 'floorA'), floorB: L({ map: tex('tex/floorB.jpg'), roughness: .27 }, 'floorB'),
    oak_trim: V({ ...oak }, 'oak_trim'), white_trim: V({ color: c(.82, .80, .75), roughness: .6 }, 'oak_trim'), carve: V({ map: tex('tex/orn_a.jpg'), normalMap: tex('tex/orn_n.jpg', 0), normalScale: v2(.75), roughness: .58 }, 'carve'), clock: V({ map: tex('tex/clock_a.jpg'), normalMap: tex('tex/clock_n.jpg', 0), normalScale: v2(.8), roughness: .62 }, 'clock'), oak_d: V({ color: c(.23, .115, .045), roughness: .42 }, 'oak_d'), iron: V({ color: c(.03, .027, .025), roughness: .42, metalness: .6 }, 'iron'), gilt: V({ color: c(.70, .46, .19), roughness: .36, metalness: .85 }, 'gilt'), giltmed: V({ color: c(.70, .46, .19), normalMap: tex('tex/orn_n.jpg', 0), normalScale: v2(1.5), roughness: .34, metalness: .85 }, 'giltmed'), brass: V({ color: c(.72, .53, .27), roughness: .3, metalness: .9 }, 'brass'),
    cherub: V({ color: c(.16, .085, .045), roughness: .34, metalness: .75 }, 'cherub'), blue: V({ color: c(.035, .09, .17), roughness: .85 }, 'blue'), paint: V({ map: tex('tex/painting.jpg'), roughness: .4 }, 'paint'), blue_d: V({ color: c(.02, .05, .1), roughness: .6 }, 'blue_d'), wicker: V({ map: tex('tex/wicker.jpg', 1, 1), roughness: .65 }, 'wicker'),
    dial: gain(std({ map: tex('tex/dial.jpg'), roughness: .3, emissive: c(.5, .47, .4), emissiveMap: tex('tex/dial.jpg') })), dome: gain(new THREE.MeshBasicMaterial({ map: tex('tex/dome.jpg'), color: c(2.6, 2.65, 2.7) })), daylight: gain(new THREE.MeshBasicMaterial({ color: c(2.3, 2.5, 2.7) })), lampglow: gain(std({ color: c(1, .75, .5), emissive: c(1.9, 1.25, .66), roughness: .35 })), crystal: gain(std({ color: c(.95, .9, .8), emissive: c(.62, .42, .24), roughness: .08, metalness: .1 })) }
  const parts = [], list = []; g.scene.updateMatrixWorld(true); g.scene.traverse(o => o.isMesh && list.push(o))
  for (const o of list) {
    await rest(); const mn = o.material.name.replace(/^x_/, ''), lamp = mn.startsWith('lamp_'), k = mn.replace(/^(main|lower|lamp)_/, ''), mt = M[k]; if (!mt) { console.warn('no material for', mn); continue }
    if (lamp) { parts.push([o.geometry, o.matrixWorld.clone(), k === 'gilt' ? gain(std({ color: c(.62, .41, .17), roughness: .36, metalness: .9 })) : mt]); continue }
    o.material = mt; if (k === 'wicker' || k === 'lampglow') mt.side = THREE.DoubleSide; o.matrixAutoUpdate = false; group.attach(o); if (['oak', 'floorA', 'floorB', 'tread', 'white', 'oak_trim'].includes(k)) solid.push(o); if (['oak', 'floorA', 'floorB', 'tread', 'white', 'oak_trim', 'blue', 'wicker', 'cherub', 'clock'].includes(k)) col.push(o)
  }
  for (const [geo, mw, mt] of parts) { const im = new THREE.InstancedMesh(geo, mt, N.lamps.length); N.lamps.forEach((p, i) => { const t = v3(...p); im.setMatrixAt(i, new THREE.Matrix4().makeTranslation(t.x, t.y, t.z).multiply(mw)) }); im.computeBoundingSphere(); group.add(im) }
  await Promise.all([...new Set([...solid, ...col])].map(tree)); return { id: 'stairs', k, lamps: N.lamps.map(p => v3(p[0], p[1], p[2] - .5)), group, navbuf, cams: N.cams, solid, col, envs: [env], probes: [[3, -20.5, 6.5]], exposure: .76, used }
}
// ---- making a space ready to be drawn without a hitch: every program, picture and shape is used once, a little at a time, in a picture too small to see
const eye0 = new THREE.PerspectiveCamera(60, 1, .06, 1500); let mini = null
async function warm(s) {
  const all = []; s.scene.traverse(o => { if ((o.isMesh || o.isPoints) && o.material.visible !== false && o.parent !== s.casts) all.push(o) }); if (mini?.samples !== quality.samples) { mini?.dispose(); mini = canvas(16, 16) }
  const inside = f => { const t = R.getRenderTarget(), a = R.autoClear, x = R.toneMappingExposure; R.setRenderTarget(mini); R.autoClear = false; f(); R.autoClear = a; R.setRenderTarget(t) }
  const waits = [], done = new Set(); for (const o of all) { if (done.has(o.material)) continue; done.add(o.material); await rest(); inside(() => waits.push(R.compileAsync(o, eye0, s.scene))) } await Promise.all(waits)
  if (s.J?.sun) { await breathe(); dress(s, new THREE.Vector3(), [0, 0, 0], 1) }
  eye0.layers.set(31); const sets = s.rooms ? [...[...s.rooms.groups.values()].map(g => g.children), ...all.filter(o => !s.rooms.groups.has(o.parent?.userData.g)).map(o => [o])] : all.map(o => [o])   // in a deck section, a room at a time
  for (const l of sets) { await rest(); const up = l[0]?.parent, shown = up?.visible, was = l.map(o => [o.frustumCulled, o.visible, o.count]); if (up) up.visible = true; for (const o of l) { o.frustumCulled = false; o.visible = true; if (o.isInstancedMesh) o.count = 1; o.layers.enable(31) } inside(() => R.render(s.scene, eye0)); l.forEach((o, i) => { [o.frustumCulled, o.visible] = was[i]; if (o.isInstancedMesh) o.count = was[i][2]; o.layers.disable(31) }); if (up) up.visible = shown }
}
async function ready(s) {
  const q = s.scene = new THREE.Scene(); q.add(s.group); q.matrixWorldAutoUpdate = false; if (!s.rooms) q.environment = s.envs[0]; q.environmentIntensity = 1.05; if (s.fog) q.fog = new THREE.FogExp2(s.fog[0], s.fog[1]); s.back = new THREE.Color(s.bg || '#1a130d'); s.group.updateMatrixWorld(true)
  s.boxes = await boxes(s); s.rooms?.settle(s); s.nav = s.navbuf && await Nav.grow(s.navbuf, rest); hinge(s); plugs(s, [...(s.J?.portals || []), ...(SPACES.find(e => e.id === s.id)?.portals || [])]); if (!s.rooms) s.group.add(primer(s)); s.group.updateMatrixWorld(true); const light = lids(s, (n, r) => { const q = s.J.mats[n] || { col: [.8, .8, .76], rough: .6 }, m = patch(std({ color: rgb(q.tint || q.col), roughness: q.rough, vertexColors: true }), 'vertex', null, null, n, { sun: !!s.J.sun, kind: q.k, deck: s.rooms.boxes }); m.envMap = s.envs[s.rooms.env(r.r)]; m.envMapIntensity = 1.05; return m }); s.group.updateMatrixWorld(true); herds(s, eye0); await s.k.pictures(); await warm(s); await light().catch(e => console.warn('ceiling plates keep a plain light', e.message)); if (s.own) { slim([...s.solid, ...s.col].map(o => o.geometry), s.own); s.own = null } s.stir = true; return s
}
// ---- the spaces in memory, oldest first
const live = new Map(), coming = new Map(); let cur = null, last = null; export const tide = { n: 1 }, touring = () => coming.size, space = id => live.get(id), spaces = () => live   // tide goes up whenever a space comes or goes
const turned = id => (SPACES.find(s => s.id === id)?.org?.[3] || 0) * Math.PI / 180   // how far a space's own frame is turned in the ship
export function load(id, tell) {
  if (live.has(id)) return Promise.resolve(live.get(id)); let q = coming.get(id); if (q) { if (tell) q.tell = tell; return q.p }
  q = { tell }; coming.set(id, q); q.p = (id === 'stairs' ? stairs : a => room(id, a))(k => q.tell?.(k)).then(ready).then(s => { live.set(id, s); tide.n++; return s }).catch(e => { q.tell = null; throw e }).finally(() => coming.delete(id)); return q.p
}
export const fresh = s => { if (live.delete(s.id)) live.set(s.id, s) }   // lately used
// let go of what is furthest from use, so that at most n stay besides those in keep
export function trim(n, keep) { for (const [id, s] of [...live]) { if (live.size <= n) return; if (s === cur || keep?.has(id)) continue; live.delete(id); tide.n++; clear(s) } }
async function clear(s) { sunGone(s); const g = []; s.scene.traverse(m => g.push(m)); g.push(...s.solid, ...s.col); for (const m of g) { await rest(); m.geometry?.dispose(); if (m.material) { m.material.dispose(); m.material.from?.dispose() } if (m.isInstancedMesh) m.dispose() } s.k.empty(); s.rooms?.boxes.value?.dispose(); await breathe(); forget(g) }
export function use(s) { cur = s; S = s.scene; fresh(s); R.toneMappingExposure = s.exposure }
export async function show(id, tell) { rush(1); try { const s = await load(id, tell); use(s); return s } finally { rush(-1) } }
// ---- everything the materials share, set for one space just before it is drawn. e: the eye in its own frame (metres), f: the feet (feet), k: its exposure against the picture's
export function dress(s, e, f, k) {
  // The light through the white roof is spread towards the vertical.
  U.uPortRoom.value=s.rooms?.here?.r??-1
  selectLights(s.ports,e,s.rooms?.here?.r,U.uNight.value,U.uPorts.value)
  U.uAtrium.value = s.id === 'stairs2' && !U.uNight.value ? 1 : 0
  if (U.uAtrium.value) U.uSkySlope.value.copy(M.uSun.value).multiplyScalar(.49).setY(1)
  U.uGain.value = k * interiorGain(s.id,f,U.uNight.value); const night = U.uNight.value; if (s.J?.sun && !night) { U.uSunD.value.copy(M.uSun.value); if (turned(s.id)) U.uSunD.value.applyAxisAngle(UP, -turned(s.id)); U.uSunC.value.set(...s.J.sun.c); sunShadows(R, s, e, touch, s === cur) } else U.uSunC.value.set(0, 0, 0)
  const i = nearest(s, f); if (!s.rooms && s.scene.environment !== s.envs[i]) s.scene.environment = s.envs[i]; setBox(s.boxes?.[i]); shade(s, i); nightLamps(night && s.walls || [], e); setLamps(night ? [] : s.rooms ? s.rooms.lamps(s) : s.lamps, e, s.J?.lampc, s.J?.lampw ?? .5)
  if (U.uAtrium.value && !lamps.value) for (const v of U.uL.value) if (ceilingBowl(v)) v.w = 0
}
const UP = new THREE.Vector3(0, 1, 0)
// under cover the recorded reflection is already dim, so it is not dimmed again
const zone = (s, p) => s.J?.eye?.find(e => p[0] > e[0] && p[0] < e[1] && p[1] > e[2] && p[1] < e[3])?.[6] || 1
const shade = (s, i) => { U.uOcc.value = zone(s, s.probes[i]) ** 2 * (/^(recep|saloon)$/.test(s.id) ? s.exposure / 1.1 : 1) }   // low-lit rooms: keep the brass bright
const nearest = (s, f) => { let b = 0, d = 1e9; if (s.envs.length > 1) s.probes.forEach((p, i) => { const q = (p[0] - f[0]) ** 2 + (p[1] - f[1]) ** 2 + (3 * Math.max(0, Math.abs(p[2] - f[2] - 5) - 3)) ** 2; if (q < d) { d = q; b = i } }); return b }

// the walls around each place a reflection was recorded, felt out with rays
async function boxes(s) {
  if (s.rooms) return null; const indoors = p => !s.J?.sun || s.J.eye?.some(e => e[6] > 2.5 && p[0] > e[0] && p[0] < e[1] && p[1] > e[2] && p[1] < e[3]); const ray = new THREE.Raycaster(), out = []; ray.firstHitOnly = true; ray.layers.enableAll(); const med = a => a.sort((x, y) => x - y)[Math.floor(a.length * .6)]
  for (const p of s.probes) { if (!indoors(p)) { out.push(null); continue } const at = v3(...p), min = new THREE.Vector3(), max = new THREE.Vector3(); for (const [k, i] of [['x', 0], ['y', 1], ['z', 2]]) for (const g of [1, -1]) { await rest(); const h = []; for (let u = -2; u <= 2; u++) for (let v = -2; v <= 2; v++) { const d = new THREE.Vector3(); d[k] = g; d[['x', 'y', 'z'][(i + 1) % 3]] = u * .16; d[['x', 'y', 'z'][(i + 2) % 3]] = v * .16; ray.set(at, d.normalize()); const q = ray.intersectObjects(s.solid, false)[0]; if (q) h.push(Math.abs(q.point[k] - at[k])) } (g > 0 ? max : min)[k] = at[k] + g * (h.length ? med(h) : 8) } out.push({ min, max, at }) }
  return out
}
