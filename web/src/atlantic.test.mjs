import test from 'node:test'
import assert from 'node:assert/strict'
import { RepeatWrapping } from 'three'
import { wind, exhaust } from './atlantic.js'

test('both wind fields tile in both directions with no net slope or clipping bias', () => {
  const map = wind()
  assert.equal(map.wrapS, RepeatWrapping)
  assert.equal(map.wrapT, RepeatWrapping)
  assert.equal(map.generateMipmaps, true)
  const {data, width, height} = map.image
  for (let band = 0; band < 4; band++) {
    let sum = 0, squares = 0, clipped = 0, edge = 0, interior = 0
    const at = (x,y) => data[4*(x+y*width)+band]
    for (let y = 0; y < height; y++) for (let x = 0; x < width; x++) {
      const v = at(x,y)
      sum += v
      squares += (v - 127.5)**2
      if (v === 0 || v === 255) clipped++
      const dx = Math.abs(v - at((x+1)%width,y))
      const dy = Math.abs(v - at(x,(y+1)%height))
      if (x === width-1) edge += dx
      else interior += dx
      if (y === height-1) edge += dy
      else interior += dy
    }
    const pixels = width*height
    assert.ok(Math.abs(sum/pixels - 127.5) < 1, 'wind should not tilt the horizon')
    assert.ok(Math.sqrt(squares/pixels) > 10, 'a flat field cannot perturb the reflection')
    assert.ok(clipped/pixels < .01, 'the normal field should fit the 8-bit texture')
    assert.ok(edge/(width+height) < 1.4*interior/(2*pixels-width-height), 'a seam would repeat on every wave tile')
  }
})

test('only the three boiler funnels emit, at the working model’s raked rims', () => {
  const plume = exhaust({}, '')
  const puffs = plume.geometry.getAttribute('puff')
  const rims = new Map()
  for (let i = 0; i < puffs.count; i++) rims.set(puffs.getX(i), puffs.getY(i))
  assert.equal(rims.size, 3, 'the fourth funnel was a ventilator')
  // The centres of the openings are about 13 ft aft of the centres at deck level.
  const expected = [[-16.41,20.54], [19.40,21.18], [55.93,21.43]]
  for (const [z, height] of expected)
    assert.ok([...rims].some(([a,b]) => Math.hypot(z-a,height-b) < .10))
  assert.equal(plume.material.depthWrite, false)
  plume.geometry.dispose()
  plume.material.dispose()
})
