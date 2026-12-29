import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync, readdirSync, existsSync} from 'node:fs'
import {shots} from './photos.js'

const base = new URL('../public/', import.meta.url)
const read = path => readFileSync(new URL(path, base), 'utf8')

test('the public photograph controls only offer installed comparisons', () => {
  const rooms = Object.keys(JSON.parse(read('portals.json')))
  const pictures = new Set(rooms.flatMap(id => shots(id).map(v => v.f)))
  assert.ok(pictures.has('photoA.jpg'))
  assert.ok(pictures.has('photos/deck_port.jpg'))
  for (const path of pictures) assert.ok(existsSync(new URL(path, base)), path)
  for (const file of readdirSync(new URL('photos/', base))) {
    if (file.endsWith('.jpg')) assert.ok(pictures.has('photos/' + file), file)
  }
})

test('making-of illustrations and embedded fonts are available locally', () => {
  const html = read('making/index.html')
  const images = [...html.matchAll(/(?:src|href)="(i\/[^"]+)"/g)]
  assert.ok(images.length > 0)
  for (const [, path] of images) assert.ok(existsSync(new URL('making/' + path, base)), path)
  for (const font of ['franklin', 'goudy']) {
    assert.ok(existsSync(new URL('making/f/' + font + '.woff2', base)))
  }
})
