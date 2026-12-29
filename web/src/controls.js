// Mouse wheels and two-finger scrolling both arrive as WheelEvents. The player
// chooses which way is forward. Keep both devices usable without switching.
const clamp = (x, max) => Math.min(max, Math.max(-max, x))
const modified = e => e.ctrlKey || e.metaKey || e.altKey

export function bindHands(canvas, dots, { active, helm, look, manual, pick, prefs }) {
  let drag = null, steps = 0
  const reset = () => { drag = null; steps = 0 }

  canvas.addEventListener('pointerdown', e => {
    if (!active() || drag || modified(e) || (e.button !== 0 && e.button !== 2)) return
    const right = e.button === 2
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY, t: e.timeStamp, moved: false, right }
    canvas.setPointerCapture(e.pointerId)
    steps = 0
    if (right && !helm()) manual()
  })
  canvas.addEventListener('pointermove', e => {
    if (!drag || e.pointerId !== drag.id || !active()) return
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y
    if (!drag.moved && Math.hypot(dx, dy) < 5) return
    drag.moved = true
    drag.x = e.clientX
    drag.y = e.clientY
    const k = (e.pointerType === 'touch' ? .0052 : .0036) * prefs.speed
    look(dx * k, dy * k)
  })
  canvas.addEventListener('pointerup', e => {
    if (!drag || drag.id !== e.pointerId) return
    const tap = !drag.right && !drag.moved && e.button === 0 && e.timeStamp - drag.t < 450 &&
      Math.hypot(e.clientX - drag.x, e.clientY - drag.y) < 7
    drag = null
    if (tap && active()) pick(e)
  })
  for (const type of ['pointercancel', 'lostpointercapture']) {
    canvas.addEventListener(type, e => { if (e.pointerId === drag?.id) reset() })
  }
  canvas.addEventListener('contextmenu', e => { if (active() && !modified(e)) e.preventDefault() })

  function scroll(e) {
    // Leave browser pinch/zoom and system shortcuts alone. Only handle motion
    // over the world or a marker. Map zoom and scrolling text stay native.
    if (modified(e) || !active() || helm()) return
    e.preventDefault()
    const pad = prefs.device === 'trackpad'
    const unit = e.deltaMode === 1 ? 32 : e.deltaMode === 2 ? 120 : 1
    const x = e.deltaX * unit, y = e.deltaY * unit
    // Suppress minor cross-axis motion and tiny scroll momentum tails.
    const turn = Math.abs(x) >= Math.max(1, Math.abs(y) * .3)
    const walk = Math.abs(y) >= Math.max(1, Math.abs(x) * .3)
    if (!turn && !walk) return
    manual()
    if (turn) look(-clamp(x, 140) * (pad ? .0036 : .003) * prefs.speed, 0)
    if (walk) {
      const amount = y * (pad ? .0013 : -.0018) * (prefs.reverse ? -1 : 1)
      if (amount * steps < 0) steps = 0
      // Queue at most a quarter second of walking, even after a large flick.
      steps = clamp(steps + amount, .25)
    }
  }
  for (const el of [canvas, dots]) el.addEventListener('wheel', scroll, { passive: false })

  return {
    get dragging() { return !!drag },
    reset,
    forward(dt) {
      if ((drag?.right || steps) && (helm() || !active())) { steps = 0; return 0 }
      if (drag?.right) return 1
      if (dt <= 0 || !steps) return 0
      const step = clamp(steps, dt)
      steps -= step
      return step / dt
    }
  }
}

export function controlPanel({ touch, stop }) {
  const dialog = document.querySelector('#controls'), button = document.querySelector('#settings')
  const radios = dialog.querySelectorAll('input[name=device]')
  const slider = dialog.querySelector('#look-speed'), reverse = dialog.querySelector('#reverse')
  const prefs = { device: 'mouse', speed: 1, reverse: false }
  try {
    const saved = JSON.parse(localStorage.getItem('gs-controls'))
    if (saved?.device === 'trackpad') prefs.device = 'trackpad'
    if (Number.isFinite(saved?.speed) && saved.speed >= .5 && saved.speed <= 2) prefs.speed = saved.speed
    prefs.reverse = saved?.reverse === true
  } catch { /* Private browsing can disable storage. */ }

  function paint() {
    for (const radio of radios) radio.checked = radio.value === prefs.device
    dialog.querySelector('#mouse-tip').hidden = prefs.device !== 'mouse'
    dialog.querySelector('#pad-tip').hidden = prefs.device !== 'trackpad'
    dialog.querySelector('#touch-tip').hidden = !touch
    slider.value = Math.round(prefs.speed * 100)
    dialog.querySelector('output[for=look-speed]').value = slider.value + '%'
    reverse.checked = prefs.reverse
  }
  function update() {
    prefs.device = dialog.querySelector('input[name=device]:checked').value
    prefs.speed = Number(slider.value) / 100
    prefs.reverse = reverse.checked
    paint()
    try { localStorage.setItem('gs-controls', JSON.stringify(prefs)) } catch { }
  }
  for (const input of [...radios, slider, reverse]) input.addEventListener('input', update)
  paint()
  button.onclick = () => { stop(); dialog.showModal() }
  dialog.querySelector('.x').onclick = () => dialog.close()
  dialog.addEventListener('click', e => {
    if (e.target !== dialog) return
    const r = dialog.getBoundingClientRect()
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) dialog.close()
  })
  return {
    prefs,
    get open() { return dialog.open },
    show() { button.click() },
    get hint() {
      if (touch) return 'Drag to look around. Use the round pad to walk, or tap the floor.'
      if (prefs.device === 'trackpad') return 'Swipe with two fingers to walk or turn. Click and drag to look around.'
      return 'Drag to look. Click the floor or scroll to walk. For a trackpad, open Controls.'
    }
  }
}
