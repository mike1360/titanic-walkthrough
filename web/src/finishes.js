// [roughness scale, diffuse gain, specular gain, velvet sheen]. Modulate the
// archive's own material properties, so each different species and dye survives.
const neutral = [1, 1, 1, 0]
const finish = {
  varnish: [.74, .83, 1.28, 0],
  wood: [.94, .98, 1.08, 0],
  metal: [.78, 1, 1.14, 0],
  iron: [.90, 1, 1.16, 0],
  glaze: [.85, 1, 1.13, 0],
  enamel: [.86, 1, 1.25, 0],
  paint: [.96, 1, 1.08, 0],
  cloth: [1.05, .97, .64, .36],
  linen: [1.08, 1, .55, .22],
  canvas: [1.05, 1, .6, .17],
  pile: [1.1, .92, .44, .60]
}
// The third-class entrance and its two-lamp F landing share one scene.
// Their light maps differ substantially. Correct that one isolated cell,
// including views through either doorway, before compositing the spaces.
export function interiorGain(id, feet, night=false){
  if(night || id!=='stair3')return 1
  return feet[2]<-46 ? .34 : 1
}
export function surface(kind, name) {
  if (/^(fs_linot|fc_lino|fc_comp|fs_lino|sf_lino)$/.test(name))return [.77,.95,1.36,0]
  if (/^(fs_board|fs_white|fc_wall|fc_steel)$/.test(name))return [.89,.92,1.27,0]
  if (/^(sf_white|sf_wb|sf_wh|fs_enamel)$/.test(name))return [.88,.89,1.31,0]
  if (kind === 'varnish' && /^(soak|oakw|sflute|oak|soak_d)$/.test(name)) return [.71, .73, 1.39, 0]
  return finish[kind] ?? neutral
}

// A broad area of cool skylight, above the A Deck stair. The glass is an
// ellipse, centred 10.4 feet aft (rooms/stairs2.py). Evaluate the reflected
// aperture through the roughness lobe. The bake already owns diffuse lighting.
// Stay inside the well and fade before the lower landings or the roof.
export const skylight = /* glsl */`
  if (uAtrium > 0. && vWp.y > -.8 && vWp.y < 6.38) {
    vec3 toDome = vec3(0.,6.38,3.17) - vWp;
    float well = (1. - smoothstep(.84,1.45,length(toDome.xz / vec2(3.1,4.7))))
                * smoothstep(-.8,.25,vWp.y);
    vec3 N = normalize((vec4(normal,0.) * viewMatrix).xyz);
    vec3 ray = reflect(normalize(vWp-cameraPosition), N);
    vec2 hit = ray.xz * toDome.y - ray.y * toDome.xz;
    float dist = length(hit/vec2(2.62,3.48)) - ray.y;
    float penumbra = .045 + material.roughness * material.roughness * length(toDome) * .82;
    float coverage = (1.-smoothstep(-penumbra,penumbra,dist)) * smoothstep(-.1,.22,ray.y);
    vec3 f0 = material.specularColor;
    vec3 F = f0 + (vec3(1.)-f0) * pow(1.-saturate(dot(normal,V)),5.);
    float spread = 1. / (1. + penumbra * penumbra * 2.);
    reflectedLight.indirectSpecular += vec3(.93,1.,1.13) * F * coverage * spread * well
      * (.4 + .85*bakedOcc) * (1. - material.metalness*.60);
  }
`

// The lamps in the archive use unlit, single-colour meshes. Give the opal
// glass a bright core and amber falloff through its thicker silhouette.
// Keep the original gain hook for lamps seen from the room next door.
export function opalGlass(m) {
  const base = m.onBeforeCompile, key = m.customProgramCacheKey()
  m.customProgramCacheKey = () => key + ':opal'
  m.onBeforeCompile = (s, renderer) => {
    base.call(m, s, renderer)
    s.vertexShader = 'varying vec3 lampN, lampV;\n' + s.vertexShader.replace('#include <project_vertex>', `
      #include <project_vertex>
      vec3 nLamp = normal;
      #ifdef USE_INSTANCING
        nLamp = mat3(instanceMatrix) * nLamp;
      #endif
      lampN = normalMatrix * nLamp;
      lampV = -mvPosition.xyz;
    `)
    s.fragmentShader = 'varying vec3 lampN, lampV;\n' + s.fragmentShader.replace('#include <opaque_fragment>', `
      float path = abs(dot(normalize(lampN), normalize(lampV)));
      float core = smoothstep(0.,1.,path);
      outgoingLight *= mix(vec3(.58,.39,.21),vec3(1.66,1.38,1.17),core) + .6*core*core;
      #include <opaque_fragment>
    `)
  }
}

// White glass scatters direct sun. Project a soft pool through the opening,
// including a broad penumbra around the 24 ribs, never a hard stencil.
// Project only the direct component. Retain the occlusion at joints and
// corners already present in the Cycles bake.
export const aperture = /* glsl */`
  uniform vec3 uSkySlope;
  float underGlass(vec3 p) {
    vec2 offset = p.xz + uSkySlope.xz * (6.14 - p.y) - vec2(0.,3.17);
    vec2 apertureUv = offset / vec2(2.62,3.48);
    float radial = length(apertureUv);
    float well = smoothstep(-.30,.30,p.y)*(1.-smoothstep(5.75,6.15,p.y))
      * (1.-smoothstep(2.65,3.25,abs(p.x))) * smoothstep(-1.10,-.70,p.z)
      * (1.-smoothstep(6.3,7.0,p.z));
    return well * (1.-smoothstep(.68,1.16,radial));
  }
`
export const transmitted = /* glsl */`
  if(uAtrium>0. && vWp.y>-.3 && vWp.y<6.15){
    float visible = underGlass(vWp);
    vec3 light = normalize(mat3(viewMatrix) * uSkySlope);
    float diffuse = saturate(dot(normal, light));
    vec2 p = (vWp.xz + uSkySlope.xz*(6.14-vWp.y)-vec2(0.,3.17))/vec2(2.62,3.48);
    float rib = cos(24. * atan(p.y,p.x+.00001));
    float penumbra = 1. - .22*smoothstep(.15,1.,rib)*smoothstep(.24,.82,length(p));
    vec3 tint = vec3(1.,.94,.82);
    vec3 pool = tint * visible * penumbra * smoothstep(.03,.54,bakedOcc);
    irradiance += pool * (diffuse*2.25 + .32);
    PhysicalMaterial lobe = material;
    lobe.roughness = max(lobe.roughness,.39);
    reflectedLight.directSpecular += pool * diffuse * BRDF_GGX(light, V, normal, lobe) * 1.36;
  }
`
