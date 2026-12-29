import * as THREE from 'three'

// Two tileable normal fields. Pick integral wavenumbers so they wrap at
// exactly the same point as the high-precision motion offsets in helm.js.
// The long swells evolve independently of both fields. Short choppy waves
// disappear into the mip chain instead of sparkling at the horizon.
let slope
export function wind() {
  if (slope) return slope
  const n = 128, field = new Float32Array(n*n*4), phase = new Float32Array(n)
  let seed = 1912
  const rand = () => (seed = seed * 16807 % 2147483647) / 2147483647
  for (let i = 0; i < n; i++) phase[i] = Math.cos(i*Math.PI*2/n)
  for (let i = 0; i < 128; i++) {
    const dir = rand()*Math.PI, radius = 6 * 9 ** rand()
    const a = Math.round(Math.cos(dir)*radius), b = Math.round(Math.sin(dir)*radius)
    const start = Math.floor(rand()*n), channel = 2*(i&1)
    for (let y = 0; y < n; y++) {
      let t = y*b + start
      for (let j = 4*y*n+channel; j < 4*(y+1)*n; j += 4) {
        const v = phase[t & (n-1)] / radius
        field[j] += v*a
        field[j+1] += v*b
        t += a
      }
    }
  }
  const data = new Uint8ClampedArray(field.length)
  for (let i = 0; i < field.length; i++) data[i] = 127.5 + field[i]*9.5
  slope = new THREE.DataTexture(data, n, n)
  slope.wrapT = slope.wrapS = THREE.RepeatWrapping
  slope.minFilter = THREE.LinearMipmapLinearFilter
  slope.magFilter = THREE.LinearFilter
  slope.generateMipmaps = true
  slope.needsUpdate = true
  return slope
}

// The panorama supplies the same clouds to both the sky and the waves. The
// very bright centre of the sun was clipped in the JPG, so draw it in HDR.
export const daylight = /* glsl */ `
  uniform sampler2D tSky;
  uniform float uK;
  vec3 skyAt(vec3 dir) {
    vec2 uv=vec2(atan(dir.z,dir.x)*.15915494+.5,.5-asin(clamp(dir.y,.002,1.))*.31830989);
    vec3 c=textureLod(tSky,uv,0.).rgb*uK;
    float clear=1.-smoothstep(.16,1.,c.r);
    c*=mix(vec3(1.1,1.08,1.04),vec3(.59,.80,1.05),clear);
    return c;
  }
`

export const waves = /* glsl */ `
  uniform sampler2D tWave;
  // Approximate the ship, at water level, by two tapered bands. This also
  // works from the outside camera, where nothing is behind the eye to sample.
  float breadth(float z) {
    float q=clamp((164.592-z)/6.096,0.,43.);
    int i=int(min(q,42.));
    return mix(HB[i],HB[i+1],q-float(i))*.3048;
  }
  float profile(vec2 p, vec3 ray, out vec2 panel) {
    vec2 r=ray.xz/max(.028,ray.y);
    vec2 lo=(-vec2(14.,95.)-p)/(r+vec2(1e-6));
    vec2 hi=(vec2(14.,165.)-p)/(r+vec2(1e-6));
    vec2 nearHit=min(lo,hi), farHit=max(lo,hi);
    float h=max(0.,max(nearHit.x,nearHit.y));
    panel=vec2(0.);
    if(h>min(23.,min(farHit.x,farHit.y))) return 0.;
    vec2 q=p+h*r;
    float off=max(0.,abs(q.x)-breadth(q.y));
    h+=off/max(.12,abs(r.x)+.17*abs(r.y));
    q=p+h*r;
    float deck=smoothstep(-44.,-35.,q.y)*(1.-smoothstep(112.,123.,q.y));
    panel=vec2(q.y,h);
    return (1.-smoothstep(10.+deck*7.,13.+deck*10.,h))
         *(1.-smoothstep(-1.,2.,max(abs(q.x)-breadth(q.y),abs(q.y-35.)-129.)));
  }

  void main(){
    mat2 turn=mat2(uRot.x,uRot.y,-uRot.y,uRot.x);
    vec2 p=turn*vW.xz;
    float d=length(vC-vW), footprint=length(fwidth(p));
    vec3 v=normalize(vC-vW);
    vec2 longUV=(p*.055+uO[5]+vec2(.20,.07)*uTime)/64.;
    vec2 shortUV=(p*.42+uO[10]+vec2(-.35,.17)*uTime)/64.;
    vec2 capUV=(p*.90+uO[0]+vec2(.72,.09)*uTime)/64.;
    vec4 bands=texture2D(tWave,longUV)-.5;
    vec2 ripples=texture2D(tWave,shortUV+bands.ba*.003).ba-.5;
    vec2 capillary=texture2D(tWave,capUV).rg-.5;
    if(inside(vW)) discard;
    vec3 horizon=mix(uFog*vec3(.61,.71,.79),nightSky(0.),uNight);
    if(d>4800.){ gl_FragColor=vec4(horizon*uGain,1.); return; }

    // Bend the long swells by their neighbours. Filter by footprint so the
    // horizon does not glitter when the camera turns.
    vec2 g=vec2(0.), dir=vec2(.8,.6);
    float f=.11,a=.028,crest=0.;
    for(int i=0;i<9;i++){
      float ph=dot(p+bands.rg*4.-g*1.3,dir)*f+uPh[i];
      float k=a*(1.-smoothstep(.75,3.,footprint*f));
      float peak=sin(ph);
      g+=dir*cos(ph)*(1.+.46*peak)*k;
      crest+=peak*k;
      dir=mat2(.32,-.95,.95,.32)*dir;
      f*=1.62; a*=.86;
    }
    vec2 ripple=bands.rg+bands.ba;
    vec2 grain=vec2(ns(p*.90+uO[0]+uTime*.32),ns(p*.90+uO[0]+9.-uTime*.24))-.5;
    g+=bands.rg*.19+bands.ba*.19+ripples*.22+capillary*.15+grain*.135/(1.+3.*footprint);
    g=g*turn;
    float aft=vW.z+95.4, x=abs(vW.x);
    float spread=max(.1,aft*.345), bow=x-spread;

    // The first crest peels away from the bow. Several weaker waves inside
    // it trail aft. The stern wake follows the ship’s course in helm.js.
    float motion=uWay*smoothstep(0.,12.,aft)*(1.-smoothstep(260.,480.,aft));
    float delta=bow+4.*ripple.x;
    float curl=motion*exp(-abs(delta)*.052)*smoothstep(-2.,5.,-delta);
    g+=vec2(sign(vW.x),-.345)*(.083*cos(delta*.77)+.052*cos(delta*1.8))*curl;
    g*=1.-.68*uNight;

    vec3 n=normalize(vec3(-g.x,1.,-g.y)), r=reflect(-v,n);
    float nv=clamp(dot(n,v),0.,1.);
    float fresnel=.022+.978*pow(1.-nv,5.);
    r.y=abs(r.y);
    vec3 skyRay=r; skyRay.xz=turn*r.xz;
    vec3 sky=uNight>0. ? nightSky(r.y) : skyAt(skyRay);
    // Gentle blue-green transmission in the upper slopes. Keep the troughs
    // dark, and let the strong reflected light come from the actual sky.
    float tip=smoothstep(-.20,.23,crest-.85*dot(g,uSun.xz)+.14*bands.b);
    vec3 body=mix(vec3(.003,.019,.032),vec3(.015,.083,.099),tip);
    float bs=0., shadow=0., foam=0., lights=0.;
    if(abs(vW.z-35.)<310. && x<180.) {
      vec2 panel, unused;
      bs=profile(vW.xz,r,panel)*(1.-smoothstep(130.,180.,x))
                    *(1.-smoothstep(255.,310.,abs(vW.z-35.)));
      if(uNight>0.) {
        // Warm broken reflections under the lit midships windows. Project
        // onto the side profile, leaving the stem and the dark bridge clear.
        vec2 ports=(panel-vec2(0.,3.5))/vec2(2.35,2.85);
        float lit=smoothstep(-20.,-8.,panel.x)*(1.-smoothstep(110.,125.,panel.x))
                  *smoothstep(1.,4.,panel.y)*(1.-smoothstep(14.,18.,panel.y));
        float opening=1.-smoothstep(.08,.42,length(fract(ports)-.5));
        lights=lit*bs*opening*step(.42,h1(floor(ports)));
      } else {
        shadow=profile(vW.xz,uSun,unused);
        float white=smoothstep(9.4,12.,panel.y);
        sky=mix(sky,mix(vec3(.015,.021,.034),vec3(.54,.51,.46),white),bs*.91);
      }
      body*=1.-shadow*.56;
      // Use the same breadth table as the hull cutout, with aerated water
      // trailing behind the counter instead of stopping abruptly at it.
      float edge=x-breadth(vW.z);
      float side=uWay*smoothstep(-.4,2.,aft)*(1.-smoothstep(254.,288.,aft));
      float bubbles=fb(vW.xz*vec2(.9,.35),15);
      float trail=max(0.,edge+4.*(bubbles-.5));
      float rolling=side*exp(-trail/(1.8+.030*max(aft,0.)));
      float breaking=motion*exp(-abs(delta+2.)*.25)
                   *(.36+.43*sin(aft*.36-delta*.52)+ripple.y)
                   *(1.-smoothstep(38.,330.,aft));
      breaking=max(0.,breaking);
      float wash=clamp(rolling*1.40+breaking*.72+curl*.14,0.,1.);
      foam=smoothstep(.38,.96,.96*rolling+.57*breaking+1.12*(bubbles-.32));
      foam*=smoothstep(.02,.28,wash);
      body=mix(body,vec3(.055,.26,.31),wash*.84);
    }
    vec3 c;
    if(uNight>0.) {
      vec3 dark=mix(vec3(.003,.0055,.009),nightSky(r.y)*(1.-bs*.86),min(.94,fresnel));
      dark+=vec3(.62,.34,.14)*lights*fresnel;
      c=mix(dark,vec3(.066,.070,.071),foam*.88);
    } else {
      float mu=clamp(dot(r,uSun),0.,1.);
      vec3 glint=vec3(1.,.89,.71)*(pow(mu,2300.)*36.+pow(mu,240.)*1.25)*(1.-shadow);
      float grazing=.63-.29*smoothstep(1.,13.,footprint);
      c=mix(body,sky,min(.62,fresnel*grazing))+glint;
      // As a pixel starts to span several waves, blend in an average of the
      // reflected sky instead of leaving a few evenly spaced stripes.
      c=mix(c,vec3(.105,.164,.210),smoothstep(4.,27.,footprint)*.76);
      // Whitecaps concentrate on steep crests and disintegrate into streaks.
      float patches=.5+ripple.y*.27+fb(p*.42,10)*.64-.32+.32*grain.y;
      float caps=smoothstep(.77,.95,patches+crest*.77)*(1.-smoothstep(.55,4.,footprint));
      c=mix(c,vec3(1.18,1.25,1.30)*(1.-shadow*.61),clamp(foam+caps*.61,0.,1.));
    }
    float haze=1.-exp(-pow(d*mix(.00057,.00115,uNight),1.45));
    c=mix(c,horizon,haze);
    gl_FragColor=vec4(c*uGain,1.);
  }`

// Three working boiler uptakes, one ventilator. Centres and rake from
// blender/rooms/boatdeck2.py, funnel(). The particles share one draw call
// and the ship clock, which also holds the smoke still for reduced motion.
export function exhaust(uniforms, sheer) {
  const g = new THREE.InstancedBufferGeometry()
  g.setAttribute('position', new THREE.Float32BufferAttribute([-1,-1,0, 1,-1,0, 1,1,0, -1,1,0], 3))
  g.setIndex([0,1,2, 2,3,0])
  const particles = []
  for (const [at, top] of [[66.43,67.4],[-50.65,69.5],[-170.31,70.3]]) {
    const z = (.2017*(top-5)-at)*.3048
    for (let i = 0; i < 56; i++) particles.push(z, top*.3048, (i+.2*Math.sin(z))/56, i*37.19+z)
  }
  g.setAttribute('puff', new THREE.InstancedBufferAttribute(new Float32Array(particles), 4))
  const mat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false,
    uniforms,
    vertexShader: /* glsl */ `
      ${sheer}
      uniform float uClock, uWay;
      attribute vec4 puff;
      varying vec2 vUv;
      varying float vFade, vSeed;
      void main(){
        float age=fract(uClock/12.+puff.z);
        float radius=2.7+age*13.;
        float phase=puff.w+age*3.;
        vec3 pos=vec3(0.,puff.y+uSheer*sheer(puff.x),puff.x);
        // Exhaust rises quickly clear of the rim and streams astern.
        float rise=1.-exp(-age*11.);
        pos.y+=rise*6.+age*13.;
        pos.z+=age*135.*uWay*(.16+.84*rise);
        pos.x+=age*11.+sin(phase)*radius*.42;
        pos.y+=sin(phase*.7)*radius*.25;
        vec4 view=modelViewMatrix*vec4(pos,1.);
        view.xy+=position.xy*radius;
        gl_Position=projectionMatrix*view;
        float a=cos(phase), b=sin(phase);
        vUv=mat2(a,b,-b,a)*position.xy;
        vFade=smoothstep(0.,.024,age)*(1.-smoothstep(.14,1.,age))/(1.+age*5.);
        vSeed=puff.w;
      }`,
    fragmentShader: /* glsl */ `
      varying vec2 vUv;
      varying float vFade, vSeed;
      uniform float uGain, uNight;
      float hash(vec2 p){
        vec3 q=fract(p.xyx*vec3(.1031,.1030,.0973));
        q+=dot(q,q.yzx+33.33);
        return fract((q.x+q.y)*q.z);
      }
      float noiseAt(vec2 p){
        vec2 i=floor(p),f=fract(p);
        f=f*f*(3.-2.*f);
        return mix(mix(hash(i),hash(i+vec2(1.,0.)),f.x),
                   mix(hash(i+vec2(0.,1.)),hash(i+vec2(1.)),f.x),f.y);
      }
      void main(){
        vec2 q=vUv*3.+vSeed;
        float n=.58*noiseAt(q)+.26*noiseAt(q*2.5)+.16*noiseAt(q*6.);
        float density=1.-smoothstep(.03,.96,dot(vUv,vUv)+.9*(n-.4));
        vec3 color=mix(vec3(.055,.050,.045),vec3(.28,.26,.24),n);
        gl_FragColor=vec4(color*uGain,.235*density*vFade*(1.-uNight));
      }`
  })
  const plume = new THREE.Mesh(g, mat)
  plume.frustumCulled = false
  plume.layers.set(1)
  return plume
}
