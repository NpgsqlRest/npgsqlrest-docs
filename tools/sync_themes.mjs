// The menu of colors in the header and its themes are PlumeSQL's. This brings
// them into docs/public/themes, so that the site asks no other site for them.
//   npm run themes:sync                        from plumesql.com
//   npm run themes:sync -- ../plume-website    from a copy on this computer
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

const FILES = {
  'theme.js': 'assets/js/theme.js',
  'themes.json': 'extensions/themes.json',
  'DepartureMono-Regular.woff2': 'assets/fonts/DepartureMono-Regular.woff2',
  'DepartureMono-LICENSE.txt': 'assets/fonts/DepartureMono-LICENSE.txt'
}
const from = process.argv[2]
const to = fileURLToPath(new URL('../docs/public/themes/', import.meta.url))

async function get(path) {
  if (from) return readFileSync(join(from, path))
  const r = await fetch('https://plumesql.com/' + path)
  if (!r.ok) throw new Error(`${path}: ${r.status}`)
  return Buffer.from(await r.arrayBuffer())
}

const got = {}
for (const [name, path] of Object.entries(FILES)) got[name] = await get(path)
const themes = JSON.parse(got['themes.json'])
if (themes.length < 20 || themes.some(t => !t.id || !t.name || !t.set?.bg)) throw new Error('themes.json is not the list of themes')
if (!got['theme.js'].includes('dataset')) throw new Error('theme.js is an older one, which cannot be used on another site')
mkdirSync(to, { recursive: true })
for (const [name, body] of Object.entries(got)) writeFileSync(join(to, name), body)
console.log(`${themes.length} themes`)
