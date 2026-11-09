import { writeFileSync } from 'node:fs'
const [, , port, out] = process.argv
const base = 'http://localhost:4188/blog/benchmarks-2026-11/'
const pages = ['index', 'overall', 'services', 'compare', 'data-types', 'minimal', 'post-body', 'nested-json', 'large-payload', 'many-parameters', 'tables', 'resources', 'dotnet', 'npgsqlrest', 'data']
const target = await (await fetch(`http://localhost:${port}/json/new?about:blank`, { method: 'PUT' })).json()
const ws = new WebSocket(target.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r))
let id = 0; const waiting = new Map(); let errors = []
ws.addEventListener('message', e => { const m = JSON.parse(e.data)
  if (m.id && waiting.has(m.id)) { waiting.get(m.id)(m.result || m.error); waiting.delete(m.id) }
  if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text)
  if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push(m.params.entry.text) })
const send = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })) })
const sleep = ms => new Promise(r => setTimeout(r, ms))
const js = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true })).result?.value
await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable')
for (const p of pages) {
  const row = [p.padEnd(16)]
  for (const [w, mobile] of [[1400, false], [390, true]]) {
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: 1200, deviceScaleFactor: 1, mobile })
    errors = []
    await send('Page.navigate', { url: base + p + '.html' }); await sleep(1800)
    const over = await js('document.documentElement.scrollWidth - window.innerWidth')
    const info = await js(`JSON.stringify({ charts: document.querySelectorAll('.bench-chart').length, rows: document.querySelectorAll('.bench-chart li').length, tools: document.querySelectorAll('.bench-explorer,.bench-compare,.bench-duel').length, warn: document.querySelectorAll('.custom-block.warning').length, emptyBars: [...document.querySelectorAll('.bench-chart li')].filter(li => !li.querySelector('.bar') && !li.classList.contains('failed')).length, nan: (document.body.innerText.match(/NaN|undefined|Infinity/g) || []).length })`)
    row.push(`${w}px: overflow ${over}, ${info}, errors ${errors.length}`)
    if (errors.length) row.push(errors[0].slice(0, 120))
  }
  console.log(row.join(' | '))
}
// the chart on a phone
await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 900, deviceScaleFactor: 2, mobile: true })
await send('Page.navigate', { url: base + 'many-parameters.html' }); await sleep(1800)
await js(`document.querySelector('.bench-explorer').scrollIntoView()`); await sleep(400)
writeFileSync(out + '/phone-chart.png', Buffer.from((await send('Page.captureScreenshot', { format: 'png' })).data, 'base64'))
ws.close()
