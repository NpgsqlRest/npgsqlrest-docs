// The pictures behind the hero of the front page: the examples' SQL, and the JSON it
// answers with, open in the real PlumeSQL. Makes docs/public/hero/{dark,light}-N.webp.
//   node tools/hero_shots.mjs      needs PlumeSQL, ../plume (for its Playwright) and ImageMagick
import { execFileSync, spawn } from 'node:child_process'
import { randomBytes } from 'node:crypto'
import { mkdirSync, mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = fileURLToPath(new URL('..', import.meta.url))
const APP = process.env.PLUMESQL || '/Applications/PlumeSQL.app/Contents/MacOS/plumesql'
const { chromium } = createRequire(join(ROOT, '../plume/web/e2e/lib.mjs'))('playwright')

// PlumeSQL with a home folder and files of its own, so that it never sees yours
async function launch(files, theme, scale) {
  const home = mkdtempSync(join(tmpdir(), 'hero-app-')), ws = join(home, 'sql'), global = join(home, 'Library/Application Support/plumesql')
  mkdirSync(ws)
  mkdirSync(global, { recursive: true })
  for (const [name, text] of Object.entries(files)) writeFileSync(join(ws, name), text)
  writeFileSync(join(global, 'settings.json'), JSON.stringify({ theme, 'editor.liveParse': 'off', 'editor.statementLensShow': 'off', 'editor.minimap': 'off', 'editor.renderWhitespace': 'none', 'marketplace.suggest': 'off', 'marketplace.readAhead': 'off', 'update.showReleaseNotes': 'off', 'update.checkOnStartup': 'off', 'docs.download': 'online' }))
  writeFileSync(join(global, 'bootstrap.json'), JSON.stringify({ applied: { welcome: new Date().toISOString(), 'discord-community': new Date().toISOString() } }))
  const url = 'http://127.0.0.1:7611/', token = randomBytes(24).toString('hex')
  const server = spawn(APP, ['-no-open', '-port', '7611', '-dir', ws], { cwd: ws, stdio: 'ignore', env: { PATH: process.env.PATH, HOME: home, ZDOTDIR: home, PLUMESQL_KEYRING: 'file', PLUMESQL_TOKEN: token } })
  for (let i = 0; ; i++) {
    if (await fetch(url).then(r => r.ok, () => false)) break
    if (i > 80) { server.kill(); throw new Error('PlumeSQL did not start') }
    await new Promise(r => setTimeout(r, 150))
  }
  const browser = await chromium.launch({ channel: 'chrome' })
  const page = await browser.newPage({ viewport: { width: 1200, height: 800 }, deviceScaleFactor: scale, colorScheme: theme })
  await page.goto(`${url}?t=${token}`, { waitUntil: 'domcontentloaded' })
  await page.waitForTimeout(2500)
  return { page, close: async () => { await browser.close(); server.kill(); await new Promise(r => server.once('exit', r)); rmSync(home, { recursive: true, force: true }) } }
}

const example = path => readFileSync(join(ROOT, 'examples', path), 'utf8')
const json = value => JSON.stringify(value, null, 2) + '\n'
const author = (authorId, firstName, lastName, books) => ({ author: { authorId, firstName, lastName }, books })

// Three rows of five, SQL and JSON in turn
const FILES = {
  'get-authors-and-books.sql': example('12_custom_types_sql_file/sql/get-authors-and-books.sql'),
  'authors-and-books.json': json([author(1, 'George', 'Orwell', [{ bookId: 1, title: '1984', authorId: 1 }, { bookId: 2, title: 'Animal Farm', authorId: 1 }])]),
  'login.sql': example('8_simple_chat_client_sql_file/sql/login.sql'),
  'claims.json': json({ userId: '1', username: 'alice', email: 'alice@example.com' }),
  'who-am-i.sql': example('3_security_and_auth_sql_file/sql/who-am-i.sql'),

  'users.json': json([{ userId: 1, username: 'alice', email: 'alice@example.com', active: true }, { userId: 2, username: 'bob', email: 'bob@example.com', active: true }]),
  'get-uploads.sql': `/*\nHTTP GET\n@authorize\n@param $1 type text\n@param $2 _user_id text = null\n*/\nselect row_data\nfrom example_7.csv_uploads\nwhere $1 = 'csv' and ($2::int is null or user_id = $2::int)\nunion all\nselect row_data\nfrom example_7.excel_uploads\nwhere $1 = 'excel' and ($2::int is null or user_id = $2::int)\norder by 1;\n`,
  'config.json': example('1_my_first_function_sql_file/config.json'),
  'get_weather.sql': `create function get_weather(_city text)\nreturns text\nlanguage sql as $$\n  select format('Weather for %s: sunny, 22C', _city);\n$$;\n\ncomment on function get_weather(_city text) is '\nHTTP GET /api/weather\n@mcp Get the current weather for a city.\n';\n`,
  'weather-tool.json': json({ name: 'get_weather', description: 'Get the current weather for a city.', inputSchema: { type: 'object', properties: { city: { type: 'string' } } } }),

  'csv-upload.sql': `/*\nHTTP POST\n@authorize\n@upload for csv\n@param $1 meta json = null\n@param meta is upload metadata\n@delimiters = ,;\n@row_command = select example_7.csv_upload_row($1,$2,$3,$4)\n*/\nselect $1;\n`,
  'message.json': json({ message_id: 42, user_id: 1, username: 'alice', message_text: 'Hello from SQL', created_at: '2026-12-30T10:15:00+01:00' }),
  'get-authors-with-details.sql': example('12_custom_types_sql_file/sql/get-authors-with-details.sql'),
  'posts.json': json([{ username: 'alice', content: 'Hello, World!', createdAt: '2026-12-29T09:30:00' }, { username: 'bob', content: 'SQL is the API', createdAt: '2026-12-30T11:05:00' }]),
  'get_users.sql': `create function get_users(_department_id int)\nreturns table (id int, name text, email text)\nlanguage sql\nbegin atomic;\nselect id, name, email\nfrom users\nwhere department_id = _department_id;\nend;\n\ncomment on function get_users(int) is '\nHTTP GET\n@authorize\n@cached';\n`
}
const W = 480, H = 280, BAR = 32, GAP = 22, SCALE = 1.5, PER_ROW = 5
const LOOKS = {
  dark: { bar: '#161622', edge: '#5dd9d140', text: '#9399b2' },
  light: { bar: '#eef0f3', edge: '#0d737740', text: '#67676c' }
}

const tmp = mkdtempSync(join(tmpdir(), 'hero-')), out = join(ROOT, 'docs/public/hero')
mkdirSync(out, { recursive: true })
for (const [theme, look] of Object.entries(LOOKS)) {
  const app = await launch(FILES, theme, SCALE)
  try {
    const { page } = app, shots = []
    await page.addStyleTag({ content: '.monaco-editor .current-line, .monaco-editor .current-line-margin, .monaco-editor .cursors-layer, .monaco-editor .margin-view-overlays .codicon { visibility: hidden !important }' })
    await page.getByText('Show All', { exact: true }).first().click()
    await page.waitForTimeout(600)
    for (const name of Object.keys(FILES)) {
      await page.locator(`[data-row="f|~files/${name}"]`).first().dblclick({ timeout: 8000 })
      await page.waitForTimeout(900)
      await page.mouse.move(600, 790)
      const editor = await page.locator('.editor .monaco-editor').first().boundingBox()
      const picture = await page.screenshot({ clip: { x: editor.x + 26, y: editor.y + 4, width: W - 2, height: H - BAR } })
      shots.push({ name, src: 'data:image/png;base64,' + picture.toString('base64') })
    }
    // The windows: a bar with the file's name over each picture, five to a strip
    const sheet = await page.context().browser().newPage({ deviceScaleFactor: SCALE })
    await sheet.setViewportSize({ width: (W + GAP) * PER_ROW, height: H })
    for (let n = 0; n * PER_ROW < shots.length; n++) {
      await sheet.setContent(`<style>
        body { margin: 0; display: flex; font: 12px ui-monospace, Menlo, monospace; color: ${look.text} }
        div { box-sizing: border-box; flex: none; width: ${W}px; height: ${H}px; margin-right: ${GAP}px; overflow: hidden; border: 1px solid ${look.edge}; border-radius: 10px; background: ${look.bar} }
        p { margin: 0; height: ${BAR - 2}px; display: flex; align-items: center; gap: 7px; padding: 0 12px }
        i { width: 10px; height: 10px; border-radius: 5px } span { margin-left: auto } img { display: block; width: ${W - 2}px }
      </style>` + shots.slice(n * PER_ROW, (n + 1) * PER_ROW).map(s => `<div><p><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><span>${s.name}</span></p><img src="${s.src}"></div>`).join(''))
      const png = join(tmp, 'strip.png'), dest = join(out, `${theme}-${n + 1}.webp`)
      await sheet.waitForTimeout(300)
      await sheet.screenshot({ path: png, omitBackground: true })
      execFileSync('magick', [png, '-quality', '50', dest])
      console.log(dest, Math.round(statSync(dest).size / 1024), 'KB')
    }
  } finally { await app.close() }
}
rmSync(tmp, { recursive: true })
