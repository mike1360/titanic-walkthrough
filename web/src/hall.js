// Light controls are shared between the bulbs and the staircase materials.
// Day: the torch remains luminous. The beaded bowls under the galleries
// and around the glass roof are dark, as in Rau's two views of Olympic.
export const lamps = {value: 0}

// Bounds in metres. Stair and lamp positions refer to rooms/stairs2.py.
export function ceilingBowl({ x, y, z }) {
  return y > 2.25 && z > -1.65 && (y > 5 || Math.abs(x) > 2.8 || z > 6.1)
}

export function installHallControls(root) {
  const light = root.querySelector('#lamps'), pins = root.querySelector('#pins')
  let hall = false, markers
  function update() {
    light.hidden = !hall
    pins.hidden = false
    const show = markers ?? !hall
    root.querySelector('#hall-tip').hidden = !hall
    root.body.classList.toggle('clear-hall', !show)
    light.setAttribute('aria-pressed', String(!!lamps.value))
    pins.setAttribute('aria-pressed', String(show))
    light.title = (lamps.value ? 'Turn down' : 'Light') + ' the ceiling lamps (L)'
    pins.title = (show ? 'Hide' : 'Show') + ' history markers (H)'
  }
  light.onclick = () => { lamps.value = 1 - lamps.value; update() }
  pins.onclick = () => { markers = !(markers ?? !hall); update() }
  return {
    setRoom(id) { hall = id === 'stairs2'; update() },
    key(e) {
      if (e.ctrlKey || e.metaKey || e.altKey || e.target.closest?.('input,select,textarea')) return false
      const button = e.code === 'KeyL' && hall ? light : e.code === 'KeyH' ? pins : null
      if (!button) return false
      if (!e.repeat) button.click()
      return true
    }
  }
}

// Remove much of the warm fill already baked into the upper halls.
// The galleries cut off direct sky below Boat Deck. Leave the lower floors,
// light wells over the lift cars and the covered lobby alone.
const fill = /* glsl */`
  if(uAtrium > 0. && vWp.y > -.65) {
    float zone = smoothstep(-.65,.08,vWp.y) * smoothstep(-2.1,-.78,vWp.z);
    float high = smoothstep(2.61,3.06,vWp.y);
    float edge = smoothstep(2.05,3.65,abs(vWp.x));
    float after = smoothstep(5.4,6.85,vWp.z);
    float gallery = max(edge,after);
    float upper = mix(.18,.33,high);
    float well = 1.-smoothstep(.50,1.23,length((vWp.xz-vec2(0.,2.64))/vec2(3.74,5.55)));
    float top = smoothstep(4.62,5.8,vWp.y);
    float gain = mix(.74,upper,gallery) * (1.-.4*top)
               + .12*well + .13*smoothstep(6.1,8.3,abs(vWp.x));
    vec3 filtered = vec3(.86,.97,1.13)*gain;
    bakedL *= mix(vec3(1.), mix(filtered,vec3(.84,.86,.89),uHallLamps),zone);
  }
`
// Intersect reflected rays with the arched windows of the port and starboard
// bulkheads. Centre lines, heights and width from the win_a and win_b placements.
// Broaden their angular footprint with roughness. No screen-space edge cut-off.
const windows = /* glsl */`
  if (abs(ray.x) > .06 && vWp.y > -.01 && vWp.y < 5.8) {
    float upper = step(2.78,vWp.y);
    float side = sign(ray.x);
    float plane = (27.95 + upper*.50)*.3048;
    float path = (plane - vWp.x*side)/abs(ray.x);
    vec2 yz = vWp.yz + ray.yz*path;
    float z = yz.y/.3048;
    vec4 delta = abs(vec4(z)-(upper<.5 ? vec4(.2,5.9,17.4,24.4)
        : side>0. ? vec4(.3,6.3,13.5,19.6) : vec4(-.3,6.,11.8,17.7)));
    float off = min(min(delta.x,delta.y),min(delta.z,delta.w));
    if(side<0. && upper>.5) off=min(off,abs(z-25.1));
    float spring = mix(6.15,16.4,upper)*.3048;
    float sill = (3.3+9.5*upper)*.3048;
    float edge = max(length(vec2(.3048*off, max(0.,yz.x-spring)))-.37338,sill-yz.x);
    float blur = .018+max(0.,path)*material.roughness*material.roughness*.90;
    float opening = (1.-smoothstep(-blur,blur,edge))/(1.+blur*blur*3.6);
    float clearPath = smoothstep(.05,.36,abs(ray.x))*smoothstep(.0,.16,path);
    clearPath *= smoothstep(-1.32,-.86,vWp.z)*(1.-smoothstep(8.1,8.65,vWp.z));
    float shade = mix(smoothstep(2.85,4.3,abs(vWp.x)),1.,upper);
    reflectedLight.indirectSpecular += vec3(6.6,7.7,9.) * opening * clearPath
      * F * sqrt(bakedOcc) * shade * (1. - material.metalness*.74);
  }
`

// Fasteners on the vertical face of the 0.075 ft nosing, visible in
// Rau's photo of the lower steps. Six-inch spacing is estimated. Use
// world x on the bowed fronts so the pattern survives triangulation.
const strip = /* glsl */`
  if (vWp.y>.1 && vWp.y<1.94 && abs(vWp.x)<1.89 && vWp.z>.53 && vWp.z<5.5 && gWn.z>.65) {
    float pitch = .1524;
    float rise = .3048 * 9.5 / 18.;
    vec2 local = vec2(fract(vWp.x/pitch+.5)-.5,fract((vWp.y+.01143)/rise+.5)-.5)*vec2(pitch,rise);
    float r = length(local);
    float aa = max(.00032, .58*length(fwidth(vWp.xy)));
    float spot = (1.-smoothstep(.0039-aa,.0039+aa,r))*min(1.,.007/aa);
    float slot = 1.-smoothstep(.00057-aa,.00057+aa,abs(local.y*.87+local.x*.493));
    float rim = smoothstep(.0023,.0038,r);
    diffuseColor.rgb *= 1.-spot*(.43+.48*max(rim,slot));
    roughnessFactor = mix(roughnessFactor,.53,spot);
    gDet += vec3(local*85.,0.)*spot;
  }
`

export function hallSurface(material, name) {
  const bulb = name === 'bulb'
  if (!bulb && !material.isMeshStandardMaterial) return
  const own = material.onBeforeCompile, key = material.customProgramCacheKey()
  const stripMesh = name === 'sbrass'
  const gilded = stripMesh || name === 'gilt' || name === 'giltmed'
  if (gilded) {
    material.color.multiplyScalar(stripMesh ? .66 : .70)
    material.roughness += stripMesh ? .13 : .095
  }
  if (name === 'clock' || name === 'carve') material.color.setRGB(.72,.68,.65)
  material.customProgramCacheKey = () => key + ':hall' + (stripMesh ? ':strip' : name === 'bead' ? ':bead' : '')
  material.onBeforeCompile = (s, renderer) => {
    own.call(material,s,renderer)
    s.uniforms.uHallLamps = lamps
    s.fragmentShader = 'uniform float uHallLamps;\n' + s.fragmentShader
    if (bulb) {
      // Test against the gl_bead positions in the upper halls. Leave the
      // torch, lower cut-glass bowls and lamps inside the lifts alone.
      s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', `
          vec3 pos = cameraPosition - (vec4(lampV,0.)*viewMatrix).xyz;
          if (pos.y>2.25 && pos.z> -1.65 && (pos.y>5. || abs(pos.x)>2.8 || pos.z>6.1)) {
            vec3 cool = vec3(.029,.027,.023)*(.70+.34*core);
            outgoingLight = mix(cool,outgoingLight,uHallLamps);
          }
        #include <opaque_fragment>
      `)
      return
    }
    s.fragmentShader = s.fragmentShader
      .replace('float bakedOcc =',fill+'float bakedOcc =')
      .replace('float spread = 1.',windows+'float spread = 1.')
    if (name === 'bead') s.fragmentShader = s.fragmentShader.replace('#include <aomap_fragment>', `
      #include <aomap_fragment>
      vec3 eyeN=normalize((vec4(normal,0.)*viewMatrix).xyz);
      vec3 eyeR=reflect(normalize(vWp-cameraPosition),eyeN);
      float spark=smoothstep(.69,.93,abs(eyeR.x))+.7*smoothstep(.58,.97,eyeR.y);
      if(vWp.y>2.25 && vWp.z> -1.65) reflectedLight.indirectSpecular +=
        vec3(.17,.19,.21)*spark*(1.-uHallLamps);
    `)
    // The glass beads carry their own bright vertex bake, separate from
    // the glowing bulb. A low tint still lets them reflect the windows.
    if (name === 'bead') s.fragmentShader = s.fragmentShader.replace('float bakedOcc =', `
      if(vWp.y>2.25 && vWp.z> -1.65) bakedL *= mix(vec3(.114,.134,.162),vec3(1.),uHallLamps);
      float bakedOcc =`)
    if (stripMesh) s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_maps>', strip+'\n#include <normal_fragment_maps>')
  }
}
