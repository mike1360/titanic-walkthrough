import {ports,sidelight} from './sidelight.js'
import { lens, defocus } from './lens.js'
import { graphics } from './optics.js'
import { surface, skylight, aperture, transmitted } from './finishes.js'
// How surfaces and light behave: fine detail on every material, live sunlight with shadows, lamp glints, reflections that fit the room, and the final picture.
import * as THREE from 'three'
import { FullScreenQuad } from 'three/examples/jsm/postprocessing/Pass.js'; import { common } from './kit.js'
const glsl = String.raw, V3 = THREE.Vector3, V4 = THREE.Vector4
// ---- what each material is made of: detail sheet, metres per repeat, slope, sheen variation, tone variation
const KIND = { paint: ['paint', .81, .155, .13, .015], enamel: ['paint', .55, .105, .11, .009], linen: ['cloth', .07, .45, .05, .035], metal: ['metal', .42, .16, .22, .05], wood: ['wood', .62, .26, .20, .16], varnish: ['wood', .55, .12, .13, .10], cloth: ['cloth', .11, .55, .08, .11], pile: ['cloth', .06, .7, .05, .12], canvas: ['cloth', .16, .45, .08, .07], stone: ['stone', .7, .10, .055, .05], glaze: ['stone', .5, .09, .10, .03], iron: ['iron', .5, .55, .24, .16], glass: ['stone', 1.6, .05, .02, 0], mirror: ['stone', 1.6, .003, 0, 0] }
const OF = {}; const say = (k, l) => l.split(' ').forEach(n => OF[n] = k)
say('paint', 'white paint paint2 farwhite hull buff fblack mast boat roof bolt trim frame ceil b_white name sign cased wpaint wlm'); say('enamel', 'wall mould carve_b64 gold beam white_trim'); say('metal', 'gilt giltmed brass steel steelg nickel copper amber bronze rail iron_s b_brass w1_brass w2_brass th0_brass th1_brass th2_brass th3_brass th4_brass tap_m bras dark'); say('wood', 'b_teak b_teakw plank fardeck teak teakd teakw floor board grate wood lattice carve oakd'); say('varnish', 'walnut burr wal2 inlay oak oak_trim oak_d clock mahog oakp oakt ash w1_teak w2_teak'); say('cloth', 'tap curt pad sash cloth couch cover blue blue_d wicker leather saddle silk open'); say('linen', 'linen lace towel shade tread paper'); say('pile', 'carpet'); say('canvas', 'canvas rope'); say('enamel', 'cmould trel ttop orn bead band scale strap guil lampsq cwhite'); say('varnish', 'ostrap oguil oband oakg soak soak_d oakc lion ebony'); say('metal', 'sbrass nail silver'); say('linen', 'napkin'); say('stone', 'chinaw ivory'); say('cloth', 'rose tapes rug green'); say('stone', 'marble china slate floorA floorB lino bfloor'); say('glaze', 'panel border square check brick star gauge tele telep dock dockp card listd helmd clockf'); say('iron', 'b_iron plate iron shell coal soot pipe cherub'); say('glass', 'glass mirror glassv glassg dial')
say('mirror', 'mirror'); say('cloth', 'shadeR'); say('enamel', 'skirt')
const sheets = {}, sheet = n => sheets[n] ??= common(`tex/x_${n}.jpg`)
// ---- shared light state, set per room
const depthTex = n => { const r = new THREE.WebGLRenderTarget(n, n, { depthBuffer: true, format: THREE.RedFormat }); r.depthTexture = new THREE.DepthTexture(n, n, THREE.UnsignedShortType);   // three.js wants a colour picture too: the smallest there is. 16 bits of depth are steps of 4 mm over the 260 m a map is deep
  r.depthTexture.compareFunction = THREE.LessEqualCompare; r.depthTexture.minFilter = r.depthTexture.magFilter = THREE.LinearFilter; r.texture.generateMipmaps = false; return r }
const NL = 6, NN = 10
// The decks of the real ship rose in a long curve towards both ends (sheer). Rooms and decks are walked level here; seen from outside, every point is lifted to where the curve has it. Read from the builders' side view of 1911 (research/plans/siderows.py), its size checked on a photograph of 10 April 1912
export const SHEER = `
uniform float uSheer; float sheer(float z){ float p=clamp(-z/91.44000,-1.93,1.05); return ((((0.13498*p+0.35690)*p+0.17692)*p+0.79315)*p+1.21298)*p+0.35366; }`, sheerAt = z => { const p = Math.max(-1.93, Math.min(1.05, -z / 91.44000)); return ((((0.13498 * p + 0.35690) * p + 0.17692) * p + 0.79315) * p + 1.21298) * p + 0.35366 }, LIFT = z => `if(uSheer>0.){ mvPosition.xyz+=mat3(viewMatrix)*vec3(0.,uSheer*sheer(${z}),0.); gl_Position=projectionMatrix*mvPosition; }`
export const U = { uPorts:ports, uPortRoom:{value:-1}, uSkySlope: { value: new V3(0,1,0) }, uAtrium: { value: 0 }, uSheer: { value: 0 }, uMirA: { value: null }, uMirB: { value: null }, uMirC: { value: null }, uMirP: { value: [0, 1, 2].map(() => new THREE.Vector4(0, 1, 0, 1e9)) }, uMirPx: { value: new THREE.Vector2(1, 1) }, uSunD: { value: new V3(0, 1, 0) }, uSunC: { value: new V3() }, uShN: { value: null }, uShF: { value: null }, uMN: { value: new THREE.Matrix4() }, uMF: { value: new THREE.Matrix4() }, uL: { value: Array.from({ length: NL }, () => new V4()) }, uLC: { value: new V3(1, .72, .42) }, uBox0: { value: new V3() }, uBox1: { value: new V3() }, uBoxP: { value: new V4() }, uOcc: { value: 1 }, uDay: { value: new V3(1, 1, 1) }, uNight: { value: 0 }, uGlow: { value: new V3() }, uNL: { value: Array.from({ length: NN }, () => new V4()) }, uGain: { value: 1 }, uOut: { value: new V4(0, 0, 0, 1e9) } }
const PARS = glsl`
${aperture}
uniform vec4 uPorts[4]; uniform float uPortRoom; uniform float uOcc,uNight,uGain,uAtrium; uniform vec4 uFinish; uniform vec3 uDay,uGlow; uniform vec3 uSunD,uSunC,uLC,uBox0,uBox1; uniform vec4 uBoxP; uniform vec4 uL[${NL}],uNL[${NN}]; uniform sampler2D uX; uniform vec4 uXp; uniform float uXs;
vec3 gWn; vec3 gDet;
vec3 xSamp(vec2 p){ return texture2D(uX,p).rgb; }
// detail from three sides, blended; returns slope in world space (xyz) and height
vec4 detail(vec3 p,vec3 n,float s){ vec3 w=pow(abs(n),vec3(6.)); w/=w.x+w.y+w.z; vec3 a=xSamp(p.zy/s),b=xSamp(p.xz/s),c=xSamp(p.xy/s); vec2 A=a.rg*2.-1.,Bb=b.rg*2.-1.,C=c.rg*2.-1.;
  vec3 g=vec3(0.,A.y,A.x)*w.x+vec3(Bb.x,0.,Bb.y)*w.y+vec3(C.x,C.y,0.)*w.z; return vec4(g,dot(vec3(a.b,b.b,c.b),w)); }
`
const SUN = glsl`
uniform highp sampler2DShadow uShN,uShF; uniform mat4 uMN,uMF;
float sh9(highp sampler2DShadow t,vec3 c,float r){ float s=0.; for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++) s+=texture(t,vec3(c.xy+vec2(i,j)*r,c.z)); return s/9.; }
float sunlight(vec3 p,vec3 n){ vec3 a=(uMN*vec4(p+n*.022,1.)).xyz; vec2 e=abs(a.xy-.5); float k=smoothstep(.46,.495,max(e.x,e.y)); float s=1.;
  if(k<1.) s=sh9(uShN,vec3(a.xy,a.z-.00012),1.35/4096.); if(k>0.){ vec3 b=(uMF*vec4(p+n*.10,1.)).xyz; float f=sh9(uShF,vec3(b.xy,b.z-.0005),1./4096.); s=mix(s,f,k); } return s; }
`
// wood: the fine grain follows the grain of the board's own picture (every picture has it along u), whichever way the board runs. Without a picture it runs up and down. The pictures in ALONGV have it along v
const ALONGV = /^(board|dk_sill|fs_teak|mahog|rail|walnut|fc_wboards|fc_wpinep?|fc_pinep?|fc_boards|oakp?|sf_oal|fc_oakw|oakd|oakt)$/
const upright = s => { const i = s.indexOf('vec4 detail('); if (i < 0) throw new Error('shader hook missing: detail'); return s.slice(0, i) + glsl`vec3 gU;
vec4 detail(vec3 p,vec3 n,float s){ vec3 w=pow(abs(n),vec3(6.)); w/=w.x+w.y+w.z; vec3 q=abs(gU); float ka=step(q.z,q.y),kb=step(q.x,q.z),kc=step(q.x,q.y); vec3 a=xSamp(mix(p.zy,p.yz,ka)/s),b=xSamp(mix(p.xz,p.zx,kb)/s),c=xSamp(mix(p.xy,p.yx,kc)/s); vec2 A=a.rg*2.-1.,Bb=b.rg*2.-1.,C=c.rg*2.-1.;
  vec3 g=mix(vec3(0.,A.y,A.x),vec3(0.,A.x,A.y),ka)*w.x+mix(vec3(Bb.x,0.,Bb.y),vec3(Bb.y,0.,Bb.x),kb)*w.y+mix(vec3(C.x,C.y,0.),vec3(C.y,C.x,0.),kc)*w.z; return vec4(g,dot(vec3(a.b,b.b,c.b),w)); }
` }
// deck planks run bow to stern, so their grain does too
const foreaft = s => once(s, 'kb=step(q.x,q.z)', 'kb=1.')
const once = (s, a, b) => { if (!s.includes(a)) throw new Error('shader hook missing: ' + a); return s.replace(a, b) }
const traits = (m, name, o) => { const K = KIND[o.kind || OF[name] || (m.metalness > .5 ? 'metal' : 'paint')], sun = !!o.sun; return { K, sun, cloth: K[0] === 'cloth', plate: /^(white|paint|paint2|farwhite|hull|buff|wall|glass)$/.test(name), grain: /plank|fardeck/.test(name) ? 2 : K[0] !== 'wood' ? 0 : ALONGV.test(name) ? 3 : 1, deck: !!o.deck, lit: !sun ? 0 : name === 'glass' ? 1 : /^(tele|telep|card|helmd|clockf|course|listd)$/.test(name) ? 2 : name === 'red' ? 3 : name === 'green' ? 4 : 0 } }
// what makes one shader differ from another. Materials that only differ in their numbers share a program, so a room next door is ready sooner
export const sort = (m, name, o = {}) => { const t = traits(m, name, o); return [+t.sun, +t.cloth, +t.plate, t.grain, +t.deck, t.lit, +/glass|mirror/.test(name) + +/mirror/.test(name)].join('') }
// a looking glass that is drawn live (mirrors.js) shows the picture made from behind it, a little greyer than the room, as old silvering is
const GLASS = glsl` { vec3 mn=normalize((vec4(nonPerturbedNormal,0.)*viewMatrix).xyz); vec2 uv=gl_FragCoord.xy*uMirPx; uv.x=1.-uv.x; for(int i=0;i<3;i++){ vec4 P=uMirP[i]; if(P.w>1e8||abs(dot(vWp,P.xyz)+P.w)>.03||dot(mn,P.xyz)<.985) continue; gl_FragColor.rgb=(i==0?texture2D(uMirA,uv):i==1?texture2D(uMirB,uv):texture2D(uMirC,uv)).rgb*vec3(.90,.925,.905); break; } }`
const BOXED = glsl` if(uBoxP.w>0.){ vec3 ir=1./(reflectVec+vec3(1e-5)); vec3 t2=max((uBox1-vWp)*ir,(uBox0-vWp)*ir); float t=min(min(t2.x,t2.y),t2.z); reflectVec=mix(reflectVec,normalize(vWp+reflectVec*max(t,.01)-uBoxP.xyz),uBoxP.w); }`
// every space has its own exposure. Seen from the room next door its colours are brought to that room's exposure (uGain); this is for the plain materials
// The panes of a door carry the bright daylight one sees from indoors. From the deck they are dark glass by day and warm after dark. uOut: the plane of the doorway one looks in through (join.js)
export function veil(m) { const own = m.onBeforeCompile, key = m.customProgramCacheKey; m.onBeforeCompile = (s, R) => { own.call(m, s, R); s.uniforms.uOut = U.uOut; s.uniforms.uNight = U.uNight
  s.vertexShader = once(once(s.vertexShader, '#include <common>', '#include <common>\nvarying vec3 vOut;'), '#include <project_vertex>', '#include <project_vertex>\nvec4 qO=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nqO=instanceMatrix*qO;\n#endif\nvOut=(modelMatrix*qO).xyz;')
  s.fragmentShader = once(once(s.fragmentShader, '#include <common>', '#include <common>\nvarying vec3 vOut; uniform vec4 uOut; uniform float uNight;'), '#include <fog_fragment>', 'if(abs(dot(vOut,uOut.xyz)-uOut.w)<1.) gl_FragColor.rgb=mix(vec3(.030,.038,.045),vec3(.30,.19,.085),uNight);\n#include <fog_fragment>') }; m.customProgramCacheKey = () => key.call(m) + 'veil'; return m }
export function gain(m, key = '') { const own = m.onBeforeCompile; m.onBeforeCompile = (s, R) => { own.call(m, s, R); s.uniforms.uGain = U.uGain; s.uniforms.uSheer = U.uSheer; s.vertexShader = once(once(s.vertexShader, '#include <common>', '#include <common>\n' + SHEER), '#include <project_vertex>', '#include <project_vertex>\n{ vec4 qS=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nqS=instanceMatrix*qS;\n#endif\n' + LIFT('(modelMatrix*qS).z') + ' }'); s.fragmentShader = once(once(s.fragmentShader, '#include <common>', '#include <common>\nuniform float uGain;'), '#include <fog_fragment>', '#include <fog_fragment>\n gl_FragColor.rgb*=uGain;') }; m.customProgramCacheKey = () => 'gain' + key; return m }
export function finish(m, name, s, mode, o = {}, known) {   // s: three's shader source object; called from inside the material's own patch. known: the text is there already, only its numbers are missing
  const { K, sun, cloth, plate, grain, deck, lit: at } = traits(m, name, o)
  Object.assign(s.uniforms, U, { uFinish: { value: new V4(...surface(o.kind || OF[name] || (m.metalness > .5 ? 'metal' : 'paint'), name)) }, uX: { value: sheet(K[0]) }, uXp: { value: new V4(K[2], K[3], K[4], 0) }, uXs: { value: K[1] } }); if (deck) s.uniforms.uRooms = o.deck; if (known) return s
  s.fragmentShader = once(s.fragmentShader, 'varying vec3 vWp;', 'varying vec3 vWp;' + (grain === 2 ? foreaft(upright(PARS)) : grain ? upright(PARS) : PARS) + (sun ? SUN : ''))
  if (/mirror/.test(name)) s.fragmentShader = once(s.fragmentShader, 'varying vec3 vWp;', 'varying vec3 vWp; uniform sampler2D uMirA,uMirB,uMirC; uniform vec4 uMirP[3]; uniform vec2 uMirPx;')
  // sheen
  s.fragmentShader = once(s.fragmentShader, '#include <roughnessmap_fragment>', glsl`#include <roughnessmap_fragment>
    gWn=normalize(cross(dFdx(vWp),dFdy(vWp)));${grain ? `
    #ifdef USE_MAP
    { vec2 q=vec2(dFdx(vMapUv.${grain === 3 ? 'x' : 'y'}),dFdy(vMapUv.${grain === 3 ? 'x' : 'y'})); gU=dFdx(vWp)*q.y-dFdy(vWp)*q.x; }
    #else
    gU=vec3(.001,1.,0.);
    #endif
   ` : ''} vec4 xd=detail(vWp,gWn,uXs); vec4 xb=detail(vWp*vec3(1.,.8,1.)+3.1,gWn,uXs*7.3); float xt=(xd.a-.5)*1.3+(xb.a-.5)*1.1; gDet=xd.xyz*uXp.x${plate ? '+xb.xyz*uXp.x*.32' : ''};
    diffuseColor.rgb*=uFinish.y*max(.35,1.+xt*uXp.z*2.);
    roughnessFactor=clamp(roughnessFactor*uFinish.x+xt*uXp.y*1.55,.045,1.);
    ${grain ? `
      #ifdef USE_MAP
        // Open pores in the darker portions diffuse a broader reflection.
        float grainL=dot(diffuseColor.rgb,vec3(.2126,.7152,.0722));
        float pore=clamp((grainL-.21)*.55,-.075,.085);
        diffuseColor.rgb*=1.+pore;
        roughnessFactor=clamp(roughnessFactor-pore,.15,1.);
      #endif
    ` : ''}`)
  s.fragmentShader = once(s.fragmentShader, '#include <normal_fragment_maps>', glsl`#include <normal_fragment_maps>
    { float far=clamp(1.35-length(vViewPosition)*.135,.0,1.); normal=normalize(normal-(viewMatrix*vec4(gDet*(.07+.93*far),0.)).xyz);
      // Filter high-frequency specular detail in screen space. Keep a
      // highlight sharp on a smooth rail and widen it on a distant bevel.
      vec3 nx=dFdx(normal), ny=dFdy(normal);
      float variance=min(.035,.105*(dot(nx,nx)+dot(ny,ny)));
      roughnessFactor=sqrt(min(1.,roughnessFactor*roughnessFactor+variance)); }`)
  // by day the round side lights in the black hull catch the sky, as in every photograph of her; after dark: lit windows and ports aft of the bridge, lamps behind the dials, the side lights
  const lit = ['', 'vec3 cl=floor(vWp/vec3(3.,2.2,2.3)); float on=vWp.y>-.2?.62+.2*sin(vWp.z*.41+vWp.x*.7):fract(sin(dot(cl,vec3(12.99,78.23,37.72)))*43758.5); totalEmissiveRadiance+=vec3(1.,.62,.28)*uNight*step(-14.,vWp.z)*step(.42,on)*(.10+.32*on); totalEmissiveRadiance+=vec3(.19,.22,.24)*(1.-uNight)*step(vWp.y,-8.69);', 'totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.66,.34)*uNight*.55;', 'totalEmissiveRadiance+=vec3(.42,.012,.008)*uNight;', 'totalEmissiveRadiance+=vec3(.012,.30,.11)*uNight;'][at]
  if (lit) s.fragmentShader = once(s.fragmentShader, '#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n' + lit)
  // reflections that line up with the walls of the room
  const sh = THREE.ShaderChunk.envmap_physical_pars_fragment, hook = 'reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );'; if (!sh.includes(hook)) throw new Error('reflection hook missing')
  s.fragmentShader = once(s.fragmentShader, '#include <envmap_physical_pars_fragment>', sh.replace(hook, hook + (deck ? BOXED.replace(/uBox/g, 'vBox') : BOXED)))
  if (deck) {   // a deck section holds many rooms: each looks up its own walls by its draw group (section.js)
    s.vertexShader = once(s.vertexShader, 'varying vec3 vWp;', glsl`varying vec3 vWp; uniform highp sampler2D uRooms; flat varying vec3 vBox0,vBox1; flat varying vec4 vBoxP; flat varying float vOccK,vCell;
      #ifdef USE_INSTANCING
        attribute float aRoom;
      #else
        attribute vec2 uv2;
      #endif`)
    s.vertexShader = once(s.vertexShader, '#include <project_vertex>', glsl`#include <project_vertex>
      #ifdef USE_INSTANCING
        int rm=int(aRoom);
      #else
        int rm=int(uv2.x*2048.);
      #endif
      vec4 b0=texelFetch(uRooms,ivec2(0,rm),0); vBox0=b0.xyz; vOccK=b0.w; vCell=float(rm); vBox1=texelFetch(uRooms,ivec2(1,rm),0).xyz; vBoxP=texelFetch(uRooms,ivec2(2,rm),0);`)
    s.fragmentShader = once(s.fragmentShader, 'varying vec3 vWp;', 'varying vec3 vWp; flat varying vec3 vBox0,vBox1; flat varying vec4 vBoxP; flat varying float vOccK,vCell;').replace('*1.5*uOcc', '*1.5*vOccK') }
  s.fragmentShader = once(s.fragmentShader, '#include <fog_fragment>', '#include <fog_fragment>\n gl_FragColor.rgb*=uGain' + (deck ? '*vec3(.97,1.09,1.36)' : '') + ';' + (/mirror/.test(name) ? GLASS : ''))   // the lamps burn at (1.36,1,.56): in the plain decks the eye makes up half of that, so white enamel looks white
  // glints from the nearest lamps, sunlight, and the soft edge of cloth
  s.fragmentShader = once(s.fragmentShader, '#include <lights_fragment_end>', glsl`
    { vec3 V=normalize(vViewPosition); IncidentLight li; li.visible=true;
      for(int i=0;i<${NL};i++){ if(uL[i].w<=0.) continue; vec3 d=(viewMatrix*vec4(uL[i].xyz,1.)).xyz+vViewPosition; float q=dot(d,d); li.direction=normalize(d); float nl=saturate(dot(normal,li.direction)); if(nl<=0.) continue; float r2=clamp(.012/q,0.,.2); PhysicalMaterial mm=material; mm.roughness=min(1.,sqrt(material.roughness*material.roughness+r2)); reflectedLight.directSpecular+=nl*uLC*uL[i].w*1.55/(q+.25)*sqrt(bakedOcc)*BRDF_GGX(li.direction,V,normal,mm); }
      ${sun ? 'float sl=dot(nonPerturbedNormal,(viewMatrix*vec4(uSunD,0.)).xyz); if(sl>-.05){ li.direction=normalize((viewMatrix*vec4(uSunD,0.)).xyz); li.color=uSunC*sunlight(vWp,normalize((vec4(nonPerturbedNormal,0.)*viewMatrix).xyz))*smoothstep(-.05,.08,sl); RE_Direct(li,geometryPosition,geometryNormal,geometryViewDir,geometryClearcoatNormal,material,reflectedLight); }' : ''}
      ${deck ? 'if(vCell==uPortRoom){'+sidelight+'}' : sidelight}
      ${skylight}
      ${transmitted}
      ${cloth ? `
        // Pile scatters back towards the viewer, strongest across the nap.
        float rim=pow(1.-saturate(dot(normal,V)),2.);
        vec3 fibre=sqrt(max(diffuseColor.rgb,vec3(.005)));
        reflectedLight.indirectDiffuse+=irradiance*RECIPROCAL_PI*fibre*rim*uFinish.w;
      ` : ''}
    }
    #include <lights_fragment_end>`)
  return s
}
export const toLamps = glsl`{ vec3 sum=vec3(0.); for(int i=0;i<${NL};i++) if(uL[i].w>0.){ vec3 d=(viewMatrix*vec4(uL[i].xyz,1.)).xyz+vViewPosition; sum+=d/(dot(d,d)*length(d)+.3)*uL[i].w; } float ls=length(sum); toL=normalize(mix(toL,sum/max(ls,1e-4),clamp(ls*2.5,0.,.85))); }`
// ---- lamps: found from the glowing parts of the model. room: in a deck section, the draw group each vertex belongs to
export async function lampsOf(list, room, rest) {
  const c = new Map(), p = new V3(); for (const o of list) { const a = o.geometry.attributes.position, w = room && o.geometry.attributes.uv2; for (let i = 0; i < a.count; i += 2) { if (rest && !(i & 8191)) await rest(); p.fromBufferAttribute(a, i).applyMatrix4(o.matrixWorld); const g = w ? Math.floor(w.getX(i) * 2048) : 0, k = ((g * 2048 + Math.round(p.x / .7) + 1024) * 2048 + Math.round(p.y / .7) + 1024) * 2048 + Math.round(p.z / .7) + 1024; let e = c.get(k); e ? (e.p.add(p), e.n++) : c.set(k, { p: p.clone(), n: 1, g }) } }
  const L = [...c.values()].map(e => ({ p: e.p.divideScalar(e.n), n: e.n, g: e.g })), out = []; for (const e of L.sort((a, b) => b.n - a.n)) if (!out.some(q => q.distanceTo(e.p) < .75)) { e.p.room = e.g; out.push(e.p) } return out }
// the lamps on the deck houses light the walls and the planks round them after dark. Forward of the bridge everything was kept dark
export const deckLamps = glsl`for(int i=0;i<${NN};i++) if(uNL[i].w>0.){ vec3 nl=uNL[i].xyz-vWp; float q=dot(nl,nl); bakedL+=vec3(1.,.66,.36)*uNL[i].w*uNight*max(0.,.10+.90*dot(gWn,nl)/sqrt(q))/(.30+q); }`
export function nightLamps(l, p) { const s = l.map(q => [q.distanceToSquared(p), q]).sort((a, b) => a[0] - b[0]), m = Math.sqrt(s[Math.min(NN, s.length - 1)]?.[0] ?? 1e4); U.uNL.value.forEach((v, i) => { const e = s[i]; if (!e) { v.w = 0; return } v.set(e[1].x, e[1].y, e[1].z, 1.3 * (s.length <= NN ? 1 : THREE.MathUtils.clamp((m - Math.sqrt(e[0])) / (m * .3), 0, 1))) }) }
// the nearest few give their glints. They fade as they pass out of the nearest few, so nothing jumps
export function setLamps(l, p, c, power = 1) { U.uLC.value.set(...(c || [1, .72, .42])); const s = l.map(q => [q.distanceToSquared(p), q]).sort((a, b) => a[0] - b[0]), m = Math.sqrt(s[Math.min(NL, s.length - 1)]?.[0] ?? 1e4); U.uL.value.forEach((v, i) => { const e = s[i]; if (!e) { v.w = 0; return } v.set(e[1].x, e[1].y, e[1].z, power * (s.length <= NL ? 1 : THREE.MathUtils.clamp((m - Math.sqrt(e[0])) / (m * .25), 0, 1))) }) }
export function setBox(b) { if (!b) { U.uBoxP.value.w = 0; return } U.uBox0.value.copy(b.min); U.uBox1.value.copy(b.max); U.uBoxP.value.set(b.at.x, b.at.y, b.at.z, 1) }
// ---- live sun. Two rooms at most keep their shadow maps: the one the visitor is in and one seen through a door
const pool = [], BOW = new V3(0, 0, -1); let angle = 0, turn = 0; export const sunMoved = a => { angle = a }; const oc = new THREE.OrthographicCamera(), dm = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, colorWrite: false }), SC = new THREE.Scene(); SC.overrideMaterial = dm; SC.matrixWorldAutoUpdate = false
const bias = new THREE.Matrix4().set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1), was = new THREE.Color()
function shot(R, room, rt, M, c, hx, hy, dep) { oc.left = -hx; oc.right = hx; oc.top = hy; oc.bottom = -hy; oc.near = 0; oc.far = dep * 2; oc.position.copy(c).addScaledVector(U.uSunD.value, dep); oc.up.copy(BOW); oc.lookAt(c); oc.updateMatrixWorld(true); oc.updateProjectionMatrix(); M.multiplyMatrices(bias, oc.projectionMatrix).multiply(oc.matrixWorldInverse)
  const hid = [...room.noshadow || [], ...(room.plugs || []).filter(Boolean)],   // the stand-ins in the openings go as soon as the deck beyond is there, but the shadow map would keep them
    vis = hid.map(o => o.visible), at = R.getRenderTarget(), auto = R.autoClear, par = room.group.parent; hid.forEach(o => o.visible = false); if (room.casts) room.casts.visible = true
  SC.add(room.group); R.autoClear = false; R.setRenderTarget(rt); R.clear(); R.render(SC, oc); const few = at?.samples; if (at?.fine) at.samples = at.fine; R.setRenderTarget(at); if (at) at.samples = few;   /* in the middle of a picture: back to its fine copy */ R.autoClear = auto; par ? par.add(room.group) : SC.remove(room.group); hid.forEach((o, i) => o.visible = vis[i]); if (room.casts) room.casts.visible = false }
// four open decks can be in one picture (the Boat Deck and the promenades below it): two have fine maps, two have maps of half the size, and the deck the visitor stands on always has fine ones
const pair = (room, n, here) => { let q = pool.find(m => m.room === room); if (q && here && q.n < n) { q.room = null; q = null }
  if (!q) { const want = here || pool.filter(m => m.n === n).length < 2 ? n : n / 2, L = pool.filter(m => m.n === want).sort((a, b) => a.t - b.t); q = L.find(m => !m.room) || (L.length > 1 ? L[0] : null); if (!q) pool.push(q = { n: want, near: depthTex(want), far: depthTex(want), N: new THREE.Matrix4(), F: new THREE.Matrix4() }) }
  if (q.room !== room) { q.room = room; q.cell = q.cellF = '' } q.t = ++turn; return q }
export const sunGone = room => { const i = pool.findIndex(q => q.room === room); if (i < 0) return; for (const t of [pool[i].near, pool[i].far]) { t.depthTexture.dispose(); t.dispose() } pool.splice(i, 1) }
// p: the eye, in the room's own frame. Draws the shadow maps again only when the eye or the sun has moved far enough
export function sunShadows(R, room, p, small, here) { if (!room.J?.sun || U.uNight.value) return; const q = pair(room, small ? 2048 : 4096, here); U.uShN.value = q.near.depthTexture; U.uShF.value = q.far.depthTexture; U.uMN.value = q.N; U.uMF.value = q.F
  const by = (a, d) => Math.round(a / d), kf = 'f' + by(angle, small ? .03 : .012); if (q.cellF !== kf) { q.cellF = kf; const b = room.whole ??= room.col.reduce((b, o) => b.expandByObject(o), new THREE.Box3()), c = b.getCenter(new V3()); shot(R, room, q.far, q.F, c, 45, (b.max.z - b.min.z) / 2 + 12, 160) }
  const g = 5, c = [p.x, p.y, p.z].map(v => Math.round(v / g)), k = c.join() + ',' + by(angle, small ? .008 : .0015); if (k === q.cell) return; q.cell = k; shot(R, room, q.near, q.N, new V3(...c).multiplyScalar(g), 27, 27, 130) }
// ---- the picture: contact shading, glow, tone, sharpening
const quad = new FullScreenQuad(), VS = 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }', mk = (u, f, d = {}) => new THREE.ShaderMaterial({ uniforms: u, vertexShader: VS, fragmentShader: 'varying vec2 vUv;\n' + f, depthTest: false, depthWrite: false, toneMapped: false, defines: d })
const RT = (w, h, o = {}) => new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: false, ...o }), GLOW = { type: THREE.UnsignedInt101111Type, format: THREE.RGBFormat }   // the glow is blurred anyway, 32 bits a pixel do
const ign = 'float ign(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }'
const AO = mk({ tD: { value: null }, uPi: { value: new THREE.Matrix4() }, uP: { value: new THREE.Matrix4() }, uPx: { value: new THREE.Vector2() }, uF: { value: new THREE.Vector2() }, uR: { value: .42 } }, glsl`
  uniform highp sampler2D tD; uniform mat4 uPi,uP; uniform vec2 uPx,uF; uniform float uR; ${ign}
  vec3 pos(vec2 u){ vec2 z=vec2(textureSize(tD,0)); u=(floor(u*z+.25)+.5)/z; float d=texture2D(tD,u).r;   // pixel centres, or flat surfaces shade themselves at a shallow angle
    float z1=1./(uF.x+(1.-d)*uF.y); vec2 q=u*2.-1.; return vec3((q.x*uPi[0][0]+uPi[3][0])*z1,(q.y*uPi[1][1]+uPi[3][1])*z1,-z1); }   // distance worked out from 1-d, which stays exact far away
  void main(){ float d=texture2D(tD,vUv).r; if(d>=.99999){ gl_FragColor=vec4(1.,0.,0.,1.); return; } vec3 p=pos(vUv),r=pos(vUv+vec2(uPx.x,0.)),l=pos(vUv-vec2(uPx.x,0.)),t=pos(vUv+vec2(0.,uPx.y)),b=pos(vUv-vec2(0.,uPx.y));
    vec3 dx=abs(r.z-p.z)<abs(p.z-l.z)?r-p:p-l, dy=abs(t.z-p.z)<abs(p.z-b.z)?t-p:p-b; vec3 n=normalize(cross(dx,dy)),V=normalize(-p); float er=p.z*p.z*uF.y*2.4e-7, fade=1.-smoothstep(22.,55.,-p.z); if(fade<=0.){ gl_FragColor=vec4(1.,-p.z,0.,1.); return; } float R=min(uR,-p.z*.35), pr=R*uP[1][1]*.5/-p.z; float nz=ign(gl_FragCoord.xy), nz2=fract(nz*7.13+.31), vis=0.;
    if(pr<.002){ gl_FragColor=vec4(1.,-p.z,0.,1.); return; } pr=min(pr,.22); float asp=uPx.x/uPx.y;
    for(int s=0;s<3;s++){ float a=(float(s)+nz)*1.0472; vec2 w=vec2(cos(a),sin(a)); vec3 D=vec3(w,0.),o=D-dot(D,V)*V,ax=normalize(cross(o,V)),pn=n-ax*dot(n,ax); float pl=length(pn); float cn=clamp(dot(pn,V)/max(pl,1e-4),-1.,1.),g=sign(dot(o,pn))*acos(cn); vec2 h=vec2(-1.);
      for(int k=0;k<2;k++){ float sg=k==0?-1.:1.; float lo=cos(g+sg*1.5708); float c=lo; for(int j=0;j<5;j++){ float q=(float(j)+nz2)/5.; q=q*q+.01; vec3 S=pos(vUv+w*vec2(asp,1.)*sg*q*pr)-p; float L=length(S); if(L<1e-5) continue; float hc=dot(S/L,V)-.02-er/L; c=max(c,mix(hc,lo,max(smoothstep(R*.35,R,L),1.-smoothstep(.016,.054,dot(S,n)))));   // a moulding half an inch deep is no corner: it drew dotted lines
        } if(k==0) h.x=-acos(clamp(c,-1.,1.)); else h.y=acos(clamp(c,-1.,1.)); }
      h.x=g+max(h.x-g,-1.5708); h.y=g+min(h.y-g,1.5708); vis+=pl*.25*((cn+2.*h.x*sin(g)-cos(2.*h.x-g))+(cn+2.*h.y*sin(g)-cos(2.*h.y-g))); }
    gl_FragColor=vec4(mix(1.,clamp(vis/3.,0.,1.),fade),-p.z,0.,1.); }`)
// A bevel seen on its edge is one or two points wide: its slope cannot be read from the depth there, and it showed as a dashed dark line. Shade that is dark in one place and light on both sides of it is no corner
const CL = mk({ tA: { value: null }, uPx: { value: new THREE.Vector2() } }, glsl`uniform sampler2D tA; uniform vec2 uPx; void main(){ vec2 c=texture2D(tA,vUv).rg; float v=c.r,e=.03*c.g+.02; for(int i=0;i<4;i++){ vec2 d=i==0?vec2(1.,0.):i==1?vec2(0.,1.):i==2?vec2(1.,1.):vec2(1.,-1.); for(int k=2;k<=3;k++){ vec2 o=d*float(k)*uPx,p=texture2D(tA,vUv+o).rg,q=texture2D(tA,vUv-o).rg; if(abs(p.g-c.g)<e&&abs(q.g-c.g)<e&&min(p.r,q.r)>c.r+.07) v=max(v,(p.r+q.r)*.5); } } gl_FragColor=vec4(v,c.g,0.,1.); }`)
const BL = mk({ tA: { value: null }, uPx: { value: new THREE.Vector2() } }, glsl`uniform sampler2D tA; uniform vec2 uPx; void main(){ vec2 c=texture2D(tA,vUv).rg; float s=c.r,w=1.; for(int i=-2;i<=2;i++) for(int j=-2;j<=2;j++){ if(i==0&&j==0) continue; vec2 q=texture2D(tA,vUv+vec2(i,j)*uPx).rg; float k=exp(-abs(q.g-c.g)/(.03*c.g+.02)); s+=q.r*k; w+=k; } gl_FragColor=vec4(s/w,c.g,0.,1.); }`)
const DN = mk({ tA: { value: null }, uPx: { value: new THREE.Vector2() }, uE: { value: 0 } }, glsl`uniform sampler2D tA; uniform vec2 uPx; uniform float uE; vec3 s(vec2 o){ vec3 c=min(texture2D(tA,vUv+o*uPx).rgb,vec3(60.)); if(uE>0.){ c*=uE; float l=max(c.r,max(c.g,c.b)); c*=smoothstep(.75,2.2,l); c/=1.+l*.12; } return c; } void main(){ vec3 c=s(vec2(0.))*.25+(s(vec2(1.))+s(vec2(-1.))+s(vec2(1.,-1.))+s(vec2(-1.,1.)))*.1875; gl_FragColor=vec4(c,1.); }`)
const UP = mk({ tA: { value: null }, tB: { value: null }, uPx: { value: new THREE.Vector2() } }, glsl`uniform sampler2D tA,tB; uniform vec2 uPx; void main(){ vec3 c=vec3(0.); for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++) c+=texture2D(tA,vUv+vec2(i,j)*uPx).rgb*float((2-abs(i))*(2-abs(j))); gl_FragColor=vec4(texture2D(tB,vUv).rgb+c/16.*.85,1.); }`)
const FIN = mk({ uNight: U.uNight, tC: { value: null }, tA: { value: null }, tG: { value: null }, tD: { value: null }, uPi: { value: new THREE.Matrix4() }, uPx: { value: new THREE.Vector2() }, uE: { value: 1 }, uT: { value: 0 }, uAO: { value: 1 }, uG: { value: .1 } }, glsl`
  uniform sampler2D tC,tA,tG; uniform highp sampler2D tD; uniform mat4 uPi; uniform vec2 uPx; uniform float uE,uT,uAO,uG,uNight; ${ign}
  vec3 fit(vec3 c){ c*=uE/mix(.59,.53,uNight); c=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777)*c; c=(c*(c+.0245786)-.000090537)/(c*(.983729*c+.4329510)+.238081); return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*c,0.,1.); }
  float ao(){ if(uAO<=0.) return 1.; float d=texture2D(tD,vUv).r; if(d>=.99999) return 1.; vec4 v=uPi*vec4(vec3(vUv,d)*2.-1.,1.); float z=-v.z/v.w; vec2 sz=vec2(textureSize(tA,0)),f=vUv*sz-.5,b=floor(f); f-=b; float s=0.,w=1e-4; for(int i=0;i<2;i++) for(int j=0;j<2;j++){ vec2 q=texture2D(tA,(b+vec2(i,j)+.5)/sz).rg; float k=(i==0?1.-f.x:f.x)*(j==0?1.-f.y:f.y)*exp(-abs(q.g-z)/(.03*z+.02))+1e-5; s+=q.r*k; w+=k; } return mix(1.,s/w,uAO); }
  void main(){ vec3 c=texture2D(tC,vUv).rgb; float a=pow(max(.001,ao()),1.37); vec3 alb=clamp(c*uE,0.,.64); vec3 mb=max(vec3(a),((a*(2.0404*alb-.3324)-(4.7951*alb-.6417))*a+(2.7552*alb+.6903))*a); c*=mb; c+=texture2D(tG,vUv).rgb*uG/uE; c=fit(c);
    vec3 e=fit(texture2D(tC,vUv+vec2(uPx.x,0.)).rgb*mb)+fit(texture2D(tC,vUv-vec2(uPx.x,0.)).rgb*mb)+fit(texture2D(tC,vUv+vec2(0.,uPx.y)).rgb*mb)+fit(texture2D(tC,vUv-vec2(0.,uPx.y)).rgb*mb); c=clamp(c+clamp(c-e*.25,-.06,.06)*.24,0.,1.);
    float lum=dot(c,vec3(.2126,.7152,.0722));
    c=mix(vec3(lum),c,.945) * vec3(.995,1.005,1.04);
    c=mix(c,vec3(1.),vec3(.0018,.0024,.0035)*(1.-lum)*(1.-uNight));
    vec2 q=vUv-.5; c*=1.-dot(q,q)*.42; c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); c+=(ign(gl_FragCoord.xy+fract(uT)*71.)-.5)*.011; gl_FragColor=vec4(c,1.); }`)
let main, aoA, aoB, aoC, G = [], dim = ''
export const eye = { k: 1 }   // how far the eyes have opened
export const quality = { ...graphics('auto', matchMedia('(pointer: coarse)').matches), bloom: 1 }
const DOF = mk({
  tD: { value: null }, tC: { value: null }, uPi: { value: new THREE.Matrix4() },
  uPx: { value: new THREE.Vector2() }, uFocus: { value: new THREE.Vector2() }, uBlur: { value: 0 }
}, defocus)
let lensTarget
function focus(R, cam, s) {
  if (!lens.blur) {
    if (lensTarget) { lensTarget.dispose(); lensTarget = null }
    return main
  }
  lensTarget ??= RT(s.x, s.y)
  lensTarget.setSize(s.x, s.y)
  const u = DOF.uniforms
  u.uPx.value.set(1/s.x, 1/s.y)
  u.uPi.value.copy(cam.projectionMatrixInverse)
  u.uFocus.value.set(...lens.focus)
  u.uBlur.value = s.y * .0065 * lens.blur * lens.zoom ** 2
  u.tD.value = main.depthTexture
  u.tC.value = main.texture
  pass(R, DOF, lensTarget)
  return lensTarget
}
// stencil: one bit for each space in the picture, set where its doorways show (join.js)
export const canvas = (w, h) => RT(w, h, { samples: quality.samples, depthBuffer: true, stencilBuffer: true })
function size(R) { const s = R.getDrawingBufferSize(new THREE.Vector2()), k = [s.x, s.y, quality.samples].join(); if (k === dim) return s; dim = k; [main, aoA, aoB, aoC, ...G].forEach(t => t?.dispose()); main = canvas(s.x, s.y); main.depthTexture = new THREE.DepthTexture(s.x, s.y, THREE.UnsignedInt248Type); main.depthTexture.format = THREE.DepthStencilFormat; const h = [Math.ceil(s.x / 2), Math.ceil(s.y / 2)], o = { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, format: THREE.RGFormat }; aoA = RT(...h, o); aoB = RT(...h, o); aoC = RT(...h, o); G = []; let w = h[0], v = h[1]; for (let i = 0; i < 6; i++) { G.push(RT(w, v, GLOW), RT(w, v, GLOW)); w = Math.ceil(w / 2); v = Math.ceil(v / 2) } return s }
const pass = (R, m, t) => { quad.material = m; R.setRenderTarget(t); quad.render(R) }
export const target = R => (size(R), main)
export function picture(R, paint, cam, t) {
  const s = size(R), E = R.toneMappingExposure * eye.k * lens.exposure; R.setRenderTarget(main); paint(main); const px = (m, r) => m.uniforms.uPx.value.set(1 / r.width, 1 / r.height)
  if (quality.ao) { AO.uniforms.tD.value = main.depthTexture; AO.uniforms.uPi.value.copy(cam.projectionMatrixInverse); AO.uniforms.uP.value.copy(cam.projectionMatrix); { const P = cam.projectionMatrix.elements; AO.uniforms.uF.value.set((1 + P[10]) / P[14], -2 / P[14]) } px(AO, aoA); pass(R, AO, aoA); CL.uniforms.tA.value = aoA.texture; px(CL, aoA); pass(R, CL, aoC); BL.uniforms.tA.value = aoC.texture; px(BL, aoC); pass(R, BL, aoB) }
  const colour = focus(R, cam, s)
  if (quality.bloom) { let src = colour; for (let i = 0; i < 6; i++) { DN.uniforms.tA.value = src.texture; px(DN, src); DN.uniforms.uE.value = i ? 0 : E; pass(R, DN, G[i * 2]); src = G[i * 2] } let up = G[10]; for (let i = 4; i >= 0; i--) { UP.uniforms.tA.value = up.texture; UP.uniforms.tB.value = G[i * 2].texture; px(UP, up); pass(R, UP, G[i * 2 + 1]); up = G[i * 2 + 1] } FIN.uniforms.tG.value = up.texture }
  const u = FIN.uniforms; u.tC.value = colour.texture; u.tA.value = aoB.texture; u.tD.value = main.depthTexture; u.uPi.value.copy(cam.projectionMatrixInverse); u.uPx.value.set(1 / s.x, 1 / s.y); u.uE.value = E; u.uT.value = t; u.uAO.value = quality.ao ? (lens.blur ? .55 : 1) : 0; u.uG.value = quality.bloom ? .049 : 0; pass(R, FIN, null)
}
