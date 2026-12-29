// PUB=public_try serves quick trial rooms beside the finished ones, without reloading other people's pages
// STILL=1 serves the files as they are at first use: for long tests, while others go on editing
// a new file in src/rooms is picked up by the next page load, no restart needed
const rooms = { name: 'rooms', configureServer(s) { for (const e of ['add', 'unlink']) s.watcher.on(e, f => { if (/src\/rooms\//.test(f)) for (const m of s.moduleGraph.getModulesByFile(new URL('./src/spaces.js', import.meta.url).pathname.replace(/%20/g, ' ')) || []) s.moduleGraph.invalidateModule(m) }) } }
export default { cacheDir: process.env.STILL ? 'node_modules/.vite-still-' + process.env.STILL : undefined, publicDir: process.env.PUB || 'public', plugins: [rooms], server: { hmr: process.env.PUB || process.env.STILL ? false : undefined, watch: process.env.STILL ? null : undefined } }
