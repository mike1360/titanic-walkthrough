// guesses.mjs [web folder] : writes research/GUESSES.md, every history card that is still a guess, room by room, with its reason
import { cpSync, mkdtempSync, readdirSync, readFileSync, renameSync, writeFileSync } from 'fs'
import { tmpdir } from 'os'
import { pathToFileURL, fileURLToPath } from 'url'
import { dirname, join, resolve } from 'path'
const here = dirname(fileURLToPath(import.meta.url)), web = resolve(process.argv[2] || here + '/../web')
// the page gathers its room files with a word only its builder knows, so a copy spells them out
const tmp = mkdtempSync(join(tmpdir(), 'cards-')); cpSync(web + '/src', tmp, { recursive: true }); writeFileSync(tmp + '/package.json', '{"type":"module"}')
const files = readdirSync(tmp + '/rooms').filter(f => f.endsWith('.js')).sort(), src = readFileSync(tmp + '/spaces.js', 'utf8')
writeFileSync(tmp + '/spaces.js', files.map((f, i) => `import * as R${i} from './rooms/${f}'`).join('\n') + '\n' + src.replace(/import\.meta\.glob\([^)]*\)/, `({${files.map((f, i) => `'${f}': R${i}`).join(',')}})`))
const { SPACES } = await import(pathToFileURL(tmp + '/spaces.js').href), decks = JSON.parse(readFileSync(web + '/src/deckcards.json', 'utf8'))
const plain = s => (s || '').replace(/<\/p>\s*<p>/g, ' ').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim(), rooms = [], n = { P: 0, O: 0, L: 0, G: 0 }
const add = (room, list) => { for (const c of list) n[c.grade]++; const g = list.filter(c => c.grade === 'G'); if (g.length) rooms.push([room, g]) }
for (const [id, s] of Object.entries(Array.isArray(SPACES) ? Object.fromEntries(SPACES.map(s => [s.id, s])) : SPACES)) if (s.things?.length) add(s.name || id, s.things.filter(t => t.grade))
const by = {}, DECK = { O: 'Orlop deck', T: 'Tank top' }; for (const c of decks) if (c.grade) { const d = /deck([A-Z])/.exec(c.section)?.[1]; (by[DECK[d] || d + ' Deck, cabins and passages'] ??= []).push(c) }
for (const k of Object.keys(by).sort()) add(k, by[k])
const all = n.P + n.O + n.L + n.G
let o = `# What is still a guess\n\nWritten by \`research/guesses.mjs\` from the history cards of the page.\n\n${all} cards: ${n.P} documented for Titanic, ${n.O} based on Olympic, ${n.L} likely but not proven, ${n.G} best guesses. These are the guesses.\n`
for (const [r, g] of rooms) { o += `\n## ${r}\n\n`; for (const c of g) o += `- **${plain(c.name)}.** ${plain(c.why) || plain(c.text)}\n` }
writeFileSync(here + '/GUESSES.md.tmp', o); renameSync(here + '/GUESSES.md.tmp', here + '/GUESSES.md'); console.log(all, n, rooms.length + ' rooms')
