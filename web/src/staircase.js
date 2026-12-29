import { M } from './helm.js'

// The texture already contains the measured 24 bays (blender/tex_stairs2.py).
// Use its coverage to separate opaque iron from daylight through white glass.
// A second sample follows the eye to show the thickness of each rib in profile.
const glass = /* glsl */`
  vec2 p = (vMapUv - .5) * 2.;
  float r = length(p);
  vec3 eye = normalize(vDomeEye);
  vec3 inward = normalize(vec3(-p.x, -min(2.6, 6. * (1. - r) + .04), -p.y));
  float facing = clamp(dot(eye, inward), .0, 1.);
  vec2 offset = (eye - inward * facing).xz * .00165 / max(.42, facing);
  float layer = texture2D(map, vMapUv).g;
  float back = texture2D(map, vMapUv - offset).g;
  float pane = smoothstep(.10, .90, min(layer, back));
  // The cornice shades the edge. Keep the cool scattered light and warmer
  // direct light separate so there is still a curve visible at the crown.
  float sun = max(0., dot(-inward, normalize(uDomeSun + vec3(0., .25, 0.))));
  float scatter = .95 - .42 * r*r - .17 * smoothstep(.88, 1., r);
  vec3 day = vec3(.76, .91, 1.06) * scatter + vec3(1.52, 1.41, 1.21) * sun * sun;
  float thickness = .67 + .33 * facing;
  // Shadow of the ribs, with a little light caught on their exposed edge.
  float softness = textureLod(map, vMapUv, 4.).g;
  vec3 whiteGlass = day * (.54 + .46 * layer) * (.28 + .81 * softness) * thickness;
  vec3 metal = vec3(.040, .035, .028) * (.62 + sun + 1.65 * max(layer - back, 0.));
  diffuseColor.rgb = mix(metal, whiteGlass * (diffuse / 4.8), pane);
`

// The dial is one flat disk. Only its perimeter sees the bake, so the shadow
// of the projecting oak rim covered the entire face. Fill from the dome,
// tapering towards the upper lip. Keep the engraved marks and both 3D hands.
const dial = /* glsl */`
  vec2 p = (vMapUv - .5) / .49;
  float shade = smoothstep(.70, .97, length(p - vec2(.02, .09)));
  // Project a soft shadow from the hands, set at 10:50 in blender/room.py.
  vec2 q = p - vec2(.016, .035);
  vec2 hour = vec2(-.574, -.819), minute = vec2(-.866, -.5);
  float h = length(q - hour * clamp(dot(q, hour), 0., .24/.44));
  float m = length(q - minute * clamp(dot(q, minute), 0., .36/.44));
  float cover = min(smoothstep(0., .068, h), smoothstep(0., .054, m));
  vec3 skylight = vec3(.60, .61, .62) * (1. - .85 * shade) * (.56 + .44 * cover);
  reflectedLight.indirectDiffuse += diffuseColor.rgb * skylight * uDay;
`

export function decorateStaircase(material, name) {
  if (name === 'clock') material.normalScale.multiplyScalar(1.42)
  if (name !== 'dome' && name !== 'dial') return
  const prior = material.onBeforeCompile, key = material.customProgramCacheKey
  material.customProgramCacheKey = () => key.call(material) + '-stairs2-' + name
  material.onBeforeCompile = (shader, renderer) => {
    prior.call(material, shader, renderer)
    if (name === 'dial') {
      shader.fragmentShader = shader.fragmentShader.replace('#include <aomap_fragment>', '#include <aomap_fragment>\n' + dial)
      return
    }
    const varying = 'varying vec3 vDomeEye;\n'
    shader.vertexShader = varying + shader.vertexShader.replace('#include <project_vertex>', `
      #include <project_vertex>
      vDomeEye = cameraPosition - (modelMatrix * vec4(transformed, 1.)).xyz;
    `)
    shader.uniforms.uDomeSun = M.uSun
    shader.fragmentShader = varying + 'uniform vec3 uDomeSun;\n' + shader.fragmentShader.replace('#include <map_fragment>', glass)
  }
}
