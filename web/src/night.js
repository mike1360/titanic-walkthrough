// After dark: stars, lit windows, and the iceberg itself.
import * as THREE from 'three'
import { me, origin, NOISE, NIGHTSKY } from './helm.js'; import { U, sheerAt } from './look.js'; import { S, v3 } from './world.js'; import { BRIGHT } from './stars.js'; import { START, RAD, MID } from './ship.js'; import { ICE } from './berg.js'
const FT = .3048, SEA = -60 * FT; let sky = null, ice = null, was = null; const rnd = (s => () => (s = (s * 16807) % 2147483647) / 2147483647)(1912)
const FAR = ' gl_Position.z=gl_Position.w*.999997; }'
function heavens() {
  const g = new THREE.Group(), dome = new THREE.Mesh(new THREE.SphereGeometry(900, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, vertexShader: 'varying vec3 vP; void main(){ vP=position; gl_Position=projectionMatrix*vec4(mat3(modelViewMatrix)*position,1.);' + FAR, fragmentShader: `varying vec3 vP; ${NIGHTSKY} void main(){ gl_FragColor=vec4(nightSky(normalize(vP).y),1.); 
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }` }))
  const L = BRIGHT.filter(s => s[0] > .3).map(s => [...s]); for (let i = 0; i < 4200; i++) { const m = 6 + Math.log10(rnd() + 1e-3) / .5; if (m > 3.6) L.push([Math.asin(rnd()) / RAD, rnd() * 360, m]) }   // the faint ones are scattered, as many of each brightness as the real sky has
  const P = [], K = []; for (const [h, a, m] of L) { const r = (a - START) * RAD, c = Math.cos(h * RAD); P.push(Math.sin(r) * c * 900, Math.sin(h * RAD) * 900, -Math.cos(r) * c * 900); K.push(m, rnd()) }
  const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); q.setAttribute('k', new THREE.Float32BufferAttribute(K, 2))
  const st = new THREE.Points(q, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uPx: { value: 1 } }, vertexShader: 'attribute vec2 k; uniform float uPx; varying float vB; void main(){ float up=normalize(position).y; vB=pow(10.,-.4*(k.x-1.6))*mix(.25,1.,smoothstep(0.,.25,up))*1.5; gl_PointSize=uPx*clamp(3.6-.42*k.x,1.5,4.6); vB*=1.9; vB=max(vB,.16); gl_Position=projectionMatrix*vec4(mat3(modelViewMatrix)*position,1.);' + FAR, fragmentShader: `varying float vB; void main(){ float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,.1,d); gl_FragColor=vec4(vec3(.86,.92,1.)*min(vB,5.)*a,1.);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }` })); dome.renderOrder = -3; st.renderOrder = -2; dome.frustumCulled = st.frustumCulled = false; st.onBeforeRender = R => st.material.uniforms.uPx.value = R.getPixelRatio(); g.add(dome, st)
  const lamp = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(v3(0, 192.2, 31.8).toArray(), 3)), new THREE.PointsMaterial({ color: new THREE.Color(9, 8, 6), size: 1.1, sizeAttenuation: true, transparent: true, map: spot(), depthWrite: false })); lamp.onBeforeRender = () => { lamp.position.y = U.uSheer.value * sheerAt(-192.2 * .3048); lamp.updateMatrixWorld() }; const fixed = new THREE.Group(); fixed.add(lamp); return { g, fixed }
}
function spot() { const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'), r = x.createRadialGradient(16, 16, 0, 16, 16, 16); r.addColorStop(0, '#fff'); r.addColorStop(.35, 'rgba(255,255,255,.7)'); r.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = r; x.fillRect(0, 0, 32, 32); return new THREE.CanvasTexture(c) }
// long and low like Gibraltar (Scarrott), highest at the end she touched, a little above her boat deck
const hs = (x, y) => { const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s) }, ns = (x, y) => { const i = Math.floor(x), j = Math.floor(y); let u = x - i, v = y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return (hs(i, j) * (1 - u) + hs(i + 1, j) * u) * (1 - v) + (hs(i, j + 1) * (1 - u) + hs(i + 1, j + 1) * u) * v }, ss = (a, b, x) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x) }
export const TOP = 66 * FT
function height(u, v) { const r = Math.hypot(u, v), g = (c, w) => Math.exp(-(((u - c) / w) ** 2)); let h = .16 + .84 * g(-.66, .24) + .34 * g(-.18, .26) + .22 * g(.42, .22); h *= 1 - .45 * v * v; const n = ns(u * 9 + 3, v * 4) * .6 + ns(u * 21, v * 9 + 5) * .28 + ns(u * 47, v * 20) * .12, ridge = 1 - Math.abs(ns(u * 6 + 9, v * 3 + 2) * 2 - 1); h *= .62 + .42 * n + .22 * ridge; return Math.min(1, h) * ss(1, u < -.5 ? .955 : .86, r) }
function iceberg() {
  const N = 300, K = 64, a = ICE.a - 2.6, b = ICE.b - 1.6, P = [], ix = []; let m = 0; const H = []; for (let i = 0; i <= K; i++) for (let j = 0; j < N; j++) { const r = 1 - (1 - i / K) ** 1.0 * 1, q = 1 - (1 - r) ** 1.7, t = j / N * 6.28318, w = 1 + .05 * (ns(Math.cos(t) * 4 + 9, Math.sin(t) * 4 + 9) - 1) * ss(-.95, -.6, Math.cos(t)), u = q * Math.cos(t), v = q * Math.sin(t), h = height(u, v); H.push(h); m = Math.max(m, h); P.push(u * a * w, h, v * b * w) }
  for (let i = 0; i < H.length; i++) P[i * 3 + 1] = H[i] / m * TOP - .4; for (let i = 0; i < K; i++) for (let j = 0; j < N; j++) { const p = i * N + j, q = i * N + (j + 1) % N; ix.push(p, q, p + N, q, q + N, p + N) }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(ix); g.computeVertexNormals()
  const o = new THREE.Mesh(g, new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { uShip: { value: new THREE.Vector3() }, uDir: { value: new THREE.Vector3() }, uO: { value: Array.from({ length: 5 }, () => new THREE.Vector2()) } }, vertexShader: 'varying vec3 vL,vN,vV,vW; void main(){ vL=position; vN=normal; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vV=cameraPosition-w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }',
    fragmentShader: `varying vec3 vL,vN,vV,vW; uniform vec3 uShip,uDir; uniform vec2 uO[5]; ${NOISE} ${NIGHTSKY}
    float hh(vec3 p){ return fb(p.xz*.16+p.y*.11,0)*1.6+fb(vec2(p.x+p.z,p.y*1.7)*.55,0)*.5+fb(vec2(p.x-p.z,p.y)*1.9,0)*.12; }
    void main(){ float d=length(vV); vec3 n=normalize(vN); float e=mix(.12,.6,clamp(d/300.,0.,1.)); vec3 g=vec3(hh(vL+vec3(e,0.,0.)),hh(vL+vec3(0.,e,0.)),hh(vL+vec3(0.,0.,e)))-hh(vL); n=normalize(n-(g-n*dot(g,n))/e*.55); vec3 v=normalize(vV);
      vec3 al=mix(vec3(.34,.50,.62),vec3(.80,.86,.90),smoothstep(-.1,.75,n.y)); float line=exp(-max(vL.y,0.)*.9); al*=1.-.45*line;
      vec3 c=al*vec3(.021,.028,.040)*(.18+.82*clamp(n.y*.6+.4,0.,1.));                     // starlight
      c+=vec3(.55,.68,.78)*.034*smoothstep(.72,1.,vL.y/${(TOP).toFixed(2)}+.25*n.y);                             // the white fringe along the top (Lee)
      vec3 s=uShip+uDir*clamp(dot(vW-uShip,uDir),-150.,70.); s.y=max(s.y,2.); vec3 l=s-vW; float q=dot(l,l); c+=al*vec3(1.,.72,.44)*7.*max(dot(n,normalize(l))*.75+.25,0.)/(q+160.);   // her own lights, close to
      c=mix(c,nightSky(0.),1.-exp(-pow(d*.00042,1.6))); gl_FragColor=vec4(c,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }` })); o.frustumCulled = false; return o
}
export function dusk(sp, on) {
  if (on === !!was) return; if (on) {
    was = { sp, S, ei: S.environmentIntensity, fog: S.fog, off: [] }; sky ??= heavens(); ice ??= iceberg(); S.matrixWorldAutoUpdate = true; if (sp.dome) sp.dome.visible = false; S.fog = null; S.environmentIntensity = .03; U.uNight.value = 1; U.uDay.value.set(.030, .040, .058); U.uGlow.value.copy(v3(0, 123.25, 4)); 
    sp.group.traverse(o => { if (o.userData.mat === 'bulbw') { was.off.push(o); o.visible = false } }); S.add(sky.g, sky.fixed, ice)
  } else { const w = was, S = w.S; was = null; S.remove(sky.g, sky.fixed, ice); U.uNight.value = 0; U.uDay.value.set(1, 1, 1); w.off.forEach(o => o.visible = true); S.matrixWorldAutoUpdate = false; if (w.sp.dome) w.sp.dome.visible = true; S.fog = w.fog; S.environmentIntensity = w.ei }
}
export const dark = () => !!was
export function stars(B) { if (!was) return; const [oe, on] = origin(), E = B.e - oe, N = B.n - on, c = Math.cos(me.psi), s = Math.sin(me.psi); sky.g.rotation.y = me.psi; ice.rotation.y = me.psi; ice.position.set(E * c - N * s, SEA, -(E * s + N * c)); ice.material.uniforms.uShip.value.set(0, 2, MID); ice.material.uniforms.uDir.value.set(0, 0, -1) }
export const iceMesh = () => ice
