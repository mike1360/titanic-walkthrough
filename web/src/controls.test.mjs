// Run with node --test src/controls.test.mjs. Test browser-style events with
// the same listener functions used in the walkthrough, without a WebGL canvas.
import test from 'node:test'
import assert from 'node:assert/strict'
import { bindHands } from './controls.js'

function rig(device = 'mouse') {
  const canvas = new EventTarget(), dots = new EventTarget()
  canvas.setPointerCapture = () => {}
  const state = { active: true, helm: false, clicks: 0, yaw: 0, pitch: 0, manual: 0 }
  const prefs = { device, speed: 1, reverse: false }
  const hands = bindHands(canvas, dots, {
    prefs, active: () => state.active, helm: () => state.helm,
    look(x, y) { state.yaw += x; state.pitch += y },
    manual() { state.manual++ }, pick() { state.clicks++ }
  })
  function send(type, props = {}, target = canvas) {
    const event = Object.assign(new Event(type, { cancelable: true }), {
      pointerId: 1, pointerType: 'mouse', button: 0, clientX: 30, clientY: 30,
      deltaMode: 0, deltaX: 0, deltaY: 0, ...props
    })
    target.dispatchEvent(event)
    return event.defaultPrevented
  }
  function travel(fps = 60) {
    let total = 0
    for (let i = 0; i < fps; i++) total += hands.forward(1 / fps) / fps
    return total
  }
  return { send, travel, hands, state, prefs, dots }
}

test('primary click and touch tap still pick, even with a little jitter', () => {
  const { send, state } = rig()
  for (const pointerType of ['mouse', 'touch']) {
    send('pointerdown', { pointerType })
    send('pointerup', { pointerType, clientX: 32 })
  }
  assert.equal(state.clicks, 2)
})

test('right hold walks until released and never selects a floor or a telegraph', () => {
  const { send, state, hands } = rig()
  send('pointerdown', { button: 2 })
  const held = hands.forward(1 / 60)
  send('pointerup', { button: 2 })
  assert.equal(state.clicks, 0)
  assert.equal(held, 1)
  assert.equal(hands.forward(1 / 60), 0)
})

test('drag back to the starting point still counts as a drag', () => {
  const { send, state } = rig()
  send('pointerdown')
  send('pointermove', { clientX: 160, clientY: 125 })
  assert.ok(state.yaw > 0 && state.pitch > 0)
  send('pointermove')
  send('pointerup')
  assert.equal(state.clicks, 0)
})

test('two-finger swipe turns without a click or drift, vertical swipe walks', () => {
  const { send, travel, state, dots } = rig('trackpad')
  assert.equal(send('wheel', { deltaX: 80, deltaY: 3 }, dots), true)
  assert.ok(state.yaw < 0)
  const yaw = state.yaw
  assert.equal(travel(), 0)
  send('wheel', { deltaX: 3, deltaY: 80 })
  assert.equal(state.yaw, yaw)
  assert.ok(travel() > 0)
  send('wheel', { deltaY: -80 })
  assert.ok(travel() < 0)
  assert.equal(state.clicks, 0)
})

test('mouse wheel steps are independent of frame rate and expire, even on large scrolls', () => {
  const { send, travel } = rig()
  send('wheel', { deltaY: -100 })
  const step = travel(30)
  assert.ok(step > 0)
  send('wheel', { deltaY: -100 })
  assert.ok(Math.abs(step - travel(144)) < 1e-8)
  for (const deltaMode of [0, 1, 2]) {
    send('wheel', { deltaMode, deltaY: 10000 })
    const back = travel()
    assert.ok(back < 0 && back > -.35)
    assert.equal(travel(), 0)
  }
})

test('reverse and sensitivity adjust the gestures without changing a click', () => {
  const { send, state, prefs, travel } = rig('trackpad')
  send('wheel', { deltaX: 80 })
  const angle = state.yaw
  prefs.speed = 1.5
  prefs.reverse = true
  send('wheel', { deltaX: 80 })
  assert.ok(Math.abs(state.yaw - angle * 2.5) < 1e-8)
  send('wheel', { deltaY: 30 })
  assert.ok(travel() < 0)
})

test('pinch zoom, browser shortcuts, inactive views and steering cannot start a walk', () => {
  const { send, state, travel } = rig()
  for (const key of ['ctrlKey', 'metaKey', 'altKey']) assert.equal(send('wheel', { deltaY: 90, [key]: true }), false)
  state.active = false
  assert.equal(send('wheel', { deltaY: -90 }), false)
  state.active = true
  assert.equal(travel(), 0)
  state.helm = true
  send('wheel', { deltaY: -90 })
  send('pointerdown', { button: 2 })
  assert.equal(travel(), 0)
  send('pointerup', { button: 2 })
  state.helm = false
  assert.equal(travel(), 0)
  assert.equal(state.manual, 0)
  assert.equal(state.clicks, 0)
})

test('losing pointer capture, cancelling, focus change and picking clear held movement', () => {
  const { send, hands, travel, state } = rig()
  for (const type of ['lostpointercapture', 'pointercancel']) {
    send('pointerdown', { button: 2 })
    send(type)
    assert.equal(travel(), 0)
  }
  send('wheel', { deltaY: -100 })
  hands.reset()
  assert.equal(travel(), 0)
  send('wheel', { deltaY: -100 })
  send('pointerdown')
  send('pointerup')
  assert.equal(travel(), 0)
  assert.equal(state.clicks, 1)
})
