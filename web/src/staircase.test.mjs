import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync, existsSync } from 'node:fs'
import { Vector3 } from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'
import stairs from './rooms/stairs2.js'

const room = new URL('../public/stairs2/room.glb', import.meta.url)
const stepCard = stairs.things.find(({ id }) => id === 'steps')
test('A Deck has twelve lower and seven upper tread heights including the landing', { skip: !existsSync(room) }, async () => {
  const file = readFileSync(room)
  const model = await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
    .parseAsync(file.buffer.slice(file.byteOffset,file.byteOffset + file.byteLength),'')
  model.scene.updateMatrixWorld(true)
  const v = new Vector3(), steps = new Set()
  model.scene.traverse(o => {
    if (!o.material?.name.startsWith('t_tread')) return
    const points = o.geometry.attributes.position
    for (let i = 0; i < points.count; i++) {
      const y = v.fromBufferAttribute(points,i).applyMatrix4(o.matrixWorld).y / .0254
      if (y > 1 && y < 115) steps.add(Math.round(y))
    }
  })
  const heights = [...steps].sort((a,b) => a-b)
  assert.deepEqual(heights, [6,13,19,25,32,38,44,51,57,63,70,76,81,87,92,98,103,109,114])
})
test('the model and the documented average rise are distinguished', () => {
  assert.match(stepCard.text, /average/i)
  assert.match(stepCard.why, /four inches/i)
  assert.doesNotMatch(stepCard.text, /each step is six/i)
})
test('only the legible portion of the Olympic sign is attributed to Rau', () => {
  assert.match(stairs.things.find(c => c.id === 'st-sign').why, /ELEV\b/)
})

test('the turned bezel leaves all sixty minute marks visible',async () => {
  const { clockCase } = await import('./joinery.js')
  const section = clockCase()
  // Dial has an outer track at 96% of the sheet's width, 98% UV coverage.
  const track = .44 * .3048 * .96 / .98
  assert.ok(Math.min(...section.map(p=>p.x))>track)
  assert.ok(Math.max(...section.map(p=>p.x))<=.161)
})
