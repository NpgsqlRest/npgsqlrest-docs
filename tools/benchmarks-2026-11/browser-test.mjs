// Browser test of the benchmark series: clicks the charts, reopens a shared address, checks code links, light mode and
// phone width. Build to a folder, serve it on port 4188, start Chrome with --headless=new --remote-debugging-port=9333,
// then: node browser-test.mjs 9333 <folder for screenshots>
import { writeFileSync } from 'node:fs'
const [, , port, out] = process.argv
const base = 'http://localhost:4188/blog/benchmarks-2026-11/'
const target = await (await fetch(`http://localhost:${port}/json/new?about:blank`, { method: 'PUT' })).json()
const ws = new WebSocket(target.webSocketDebuggerUrl)
await new Promise(r => ws.addEventListener('open', r))
let id = 0; const waiting = new Map(); const errors = []
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data)
  if (m.id && waiting.has(m.id)) { waiting.get(m.id)(m.result || m.error); waiting.delete(m.id) }
  if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text)
  if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push(m.params.entry.text + ' ' + (m.params.entry.url || ''))
})
const send = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })) })
const sleep = ms => new Promise(r => setTimeout(r, ms))
const js = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true })).result?.value
const go = async url => { await send('Page.navigate', { url }); await sleep(2500) }
const shot = async (name, full = false) => {
  const r = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: full })
  writeFileSync(`${out}/${name}.png`, Buffer.from(r.data, 'base64'))
}
const click = (scope, text) => js(`(() => { const b = [...document.querySelectorAll('${scope} button')].find(b => b.textContent.trim() === ${JSON.stringify(text)}); if (!b) return 'NO BUTTON ${text}'; b.click(); return 'ok' })()`)
await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable')
await send('Emulation.setDeviceMetricsOverride', { width: 1400, height: 1500, deviceScaleFactor: 1, mobile: false })
const log = (...a) => console.log(...a)

// 1. a test page: click through the explorer
await go(base + 'data-types.html')
log('explorer title at start:', await js(`document.querySelector('.bench-explorer figcaption').textContent`))
log(await click('.bench-explorer', '200'), await click('.bench-explorer', '500'), await click('.bench-explorer', 'Memory')); await sleep(300)
log('after clicks:', await js(`document.querySelector('.bench-explorer figcaption').textContent`), '| first row:', await js(`document.querySelector('.bench-explorer li').innerText.replace(/\\s+/g,' ')`))
const shared = await js('location.href'); log('address:', shared)
await go(shared)
log('reopened address shows:', await js(`document.querySelector('.bench-explorer figcaption').textContent`))
log(await click('.bench-filter', 'Python')); await sleep(200)
log('highlighted rows:', await js(`document.querySelectorAll('.bench-explorer li.hit').length`), '| address:', await js('location.search'))
await click('.bench-filter', 'All')

// 2. the .NET page: the comparison follows the test, and so do the code links
await go(base + 'dotnet.html')
log(await click('.bench-compare', 'Minimal request')); await sleep(300)
log('.NET compare title:', await js(`document.querySelector('.bc-title').textContent`))
log('verdicts:', await js(`[...document.querySelectorAll('.bench-compare .bc-verdict')].map(v => v.textContent).join(' | ')`))
log('code link of plain Npgsql on .NET 11:', await js(`document.querySelectorAll('.bench-compare a.bc-series')[1].href`))
log('rows dimmed by a highlight from another page:', await js(`document.querySelectorAll('.bench-chart.filtered').length`))
await shot('dotnet')

// 3. compare any two
await go(base + 'compare.html')
log('duel summary:', await js(`document.querySelector('.bench-duel .summary').innerText.replace(/\\s+/g,' ')`))
await js(`(() => { const s = document.querySelectorAll('.bench-duel select')[1]; s.value = 'Actix-web 4.20 (Rust)'; s.dispatchEvent(new Event('change')); })()`)
await click('.bench-duel', 'Memory'); await sleep(300)
log('after picking Actix + Memory:', await js(`document.querySelector('.bench-duel .summary').innerText.replace(/\\s+/g,' ')`))
log('address:', await js('location.search'))
await shot('compare')

// 4. light mode
await js(`localStorage.setItem('vitepress-theme-appearance', 'light')`)
await go(base + 'overall.html'); await shot('light-overall')
await go(base + 'dotnet.html'); await shot('light-dotnet')
await js(`localStorage.setItem('vitepress-theme-appearance', 'dark')`)

// 5. a phone
await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 1700, deviceScaleFactor: 2, mobile: true })
await go(base + 'minimal.html'); await js('window.scrollTo(0, 1500)'); await sleep(300); await shot('phone-minimal')
log('phone: page wider than the screen by', await js('document.documentElement.scrollWidth - window.innerWidth'), 'px')
await go(base + 'compare.html'); await shot('phone-compare')
log('phone compare: wider by', await js('document.documentElement.scrollWidth - window.innerWidth'), 'px')
await go(base + 'services.html'); log('phone scorecards: wider by', await js('document.documentElement.scrollWidth - window.innerWidth'), 'px')

log('errors in the browser console:', errors.length ? errors.slice(0, 6) : 'none')
ws.close()
