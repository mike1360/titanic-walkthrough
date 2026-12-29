// The lens is optional. Normal walking, steering and the historic photo
// alignment don't incur a blur pass. Focus uses the real, resolved depth
// after portals and mirrors have been drawn. Vignetting and bloom come later.
export const lens = { zoom: 1, exposure: 1, focus: [.5, .5], blur: 0 }
export const defocus = /* glsl */`
  uniform highp sampler2D tD;
  uniform sampler2D tC;
  uniform mat4 uPi;
  uniform vec2 uPx, uFocus;
  uniform float uBlur;
  float dioptres(vec2 uv) {
    float z = texture2D(tD,uv).r * 2. - 1.;
    vec4 p = uPi * vec4(0.,0.,z,1.);
    return -p.w / p.z;
  }
  void main(){
    float focus = dioptres(uFocus);
    float z = dioptres(vUv);
    // Signed circle of confusion for a thin lens. Cap very near blur.
    float radius = min(abs(z - focus) * uBlur,14.);
    vec3 c = texture2D(tC,vUv).rgb;
    if (radius < .6) { gl_FragColor=vec4(c,1.); return; }
    vec2 d = vec2(1.,0.);
    float total = 1.;
    vec3 sum = c;
    for(int i=1;i<=32;i++){
      d = mat2(-.73737,.67549,-.67549,-.73737) * d;
      float r = sqrt(float(i)/32.) * radius;
      vec2 uv = vUv + uPx * d * r;
      float sampleZ = dioptres(uv);
      // A distant background mustn't paint over a sharp foreground edge.
      float spread = abs(sampleZ-focus) * uBlur;
      float w = mix(1., smoothstep(r-.75,r+.75,spread),step(z,sampleZ));
      vec3 s = min(texture2D(tC,uv).rgb,vec3(12.));
      sum += s*w;
      total += w;
    }
    gl_FragColor=vec4(mix(c,sum/total,smoothstep(.6,1.65,radius)),1.);
  }
`

export function photoControls({ available, change, reset, room }) {
  const $ = id => document.getElementById(id)
  const dock = $('viewfinder'), frame = $('focus-mark')
  let shooting = false, save = false, clear
  function optics() {
    lens.zoom = shooting ? +$('zoom').value / 100 : 1
    lens.exposure = shooting ? Math.pow(2, +$('ev').value) : 1
    lens.blur = shooting ? +$('aperture').value : 0
    $('zoom-value').value = lens.zoom.toFixed(1) + '×'
    $('ev-value').value = Number($('ev').value).toFixed(1)
    change()
  }
  function show(active) {
    if (active && !available()) return
    reset()
    document.body.classList.toggle('shooting', active)
    shooting = active
    dock.hidden = !active
    frame.hidden = true
    lens.focus = [.5,.5]
    if (!active) {
      $('camera').focus({preventScroll:true})
      $('camera').blur()
    }
    optics()
  }
  for (const id of ['zoom','ev','aperture']) $(id).addEventListener('input', optics)
  $('camera').onclick = () => show(true)
  $('end-view').onclick = () => show(false)
  $('save-view').onclick = () => { save = true }
  return {
    get open() { return shooting },
    toggle() { show(!shooting) },
    focus(e) {
      lens.focus = [e.clientX / innerWidth, 1-e.clientY / innerHeight]
      if (!lens.blur) { $('aperture').value = '1'; optics() }
      frame.style.left = e.clientX+'px'
      frame.style.top = e.clientY+'px'
      frame.hidden = false
      clearTimeout(clear)
      clear = setTimeout(() => { frame.hidden = true }, 800)
    },
    finish(canvas) {
      if (!save) return
      save = false
      const file = 'Titanic-' + room() + '.png'
      canvas.toBlob(blob => {
        if (!blob) return
        const a = document.createElement('a')
        a.href = URL.createObjectURL(blob)
        a.download = file
        a.click()
        setTimeout(() => URL.revokeObjectURL(a.href), 30000)
      }, 'image/png')
    }
  }
}
