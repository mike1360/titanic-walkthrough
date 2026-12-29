import test from 'node:test'
import assert from 'node:assert/strict'
import { graphics, resolution, fieldAngle, orbitDistance } from './optics.js'
import { surface } from './finishes.js'

test('Auto keeps fine interiors but backs off on a slow desktop, even at 1x', () => {
  const high = graphics('auto', false, 0), low = graphics('auto', false, 2)
  assert.ok(high.near > 2 && low.near < high.near)
  assert.ok(low.samples < high.samples)
  assert.ok(resolution(low, 1920, 1080, 1) < resolution(high, 1920, 1080, 1))
  assert.deepEqual(graphics('unknown', false), high)
})
test('Retina and 4K draw buffers stay within the selected memory budget', () => {
  for (const mode of ['auto','smooth','ultra']) for (const touch of [true,false]) {
    const q = graphics(mode, touch)
    for (const [w,h,d] of [[3840,2160,1],[1728,1117,2],[390,844,3],[1280,720,1]]) {
      const k = resolution(q, w,h,d)
      assert.ok(k > .3 && k <= 2)
      assert.ok(w*h*k*k <= q.pixels+1)
    }
  }
})
test('The normal view preserves the field of view, and zoom doubles projected size', () => {
  const deg = Math.PI/180
  for (const f of [60,74]) {
    assert.equal(fieldAngle(f,1), f)
    assert.ok(Math.abs(Math.tan(f*deg/2) / Math.tan(fieldAngle(f,2)*deg/2)-2)<1e-8)
  }
})
test('A closer daylight orbit still frames the ship on narrow screens and preserves the night view', () => {
  for (const aspect of [.45,.75,1,1.6,2]) {
    assert.ok(orbitDistance(aspect,false) * aspect * 2 * Math.tan(Math.PI/6) >= 280)
    assert.equal(orbitDistance(aspect,true),285)
  }
})
test('The archive finish controls sheen, not just the material name', () => {
  assert.ok(surface('varnish','soak')[0] < surface('wood','teak')[0])
  assert.ok(surface('pile','rug')[3] > surface('linen','cloth')[3])
  assert.deepEqual(surface('mirror','mirror'), [1,1,1,0])
  assert.deepEqual(surface(undefined,'unknown'), [1,1,1,0])
})
test('the twin lamps on the low F landing do not wash out the panels or affect the entrance upstairs', async()=>{
  const {interiorGain}=await import('./finishes.js')
  assert.equal(interiorGain('stair3',[3,-477,-27.5]),1)
  assert.equal(interiorGain('stairs2',[0,0,-55]),1)
  assert.ok(interiorGain('stair3',[-25,-421.7,-55.5])<.5)
  assert.equal(interiorGain('stair3',[-25,-421.7,-55.5],true),1)
})
test('polished linoleum and painted steel have a different sheen from stone and plaster',()=>{
 assert.ok(surface('stone','fs_linot')[0]<surface('stone','marble')[0])
 assert.ok(surface('paint','fc_wall')[2]>surface('paint','white')[2])
})
