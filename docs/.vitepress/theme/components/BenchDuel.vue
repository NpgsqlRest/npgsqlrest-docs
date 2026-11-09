<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { endpointCode, serviceCode } from '../data/benchLinks'
import { readParam, writeParams } from '../benchUrl'

// Any two services, side by side, in every kind of test.
// services: [name, platform, speed score], in leaderboard order.
// tests: { s: kind, u: users, p: size or null, v: per service [requests/s, p99 ms, memory MB, requests/s per core] }
//        (one size per kind: the size of its main test), main: the users of the main test.
type Values = [number, number, number, number]
type Test = { s: string; u: number; p: number | null; main: boolean; v: Values[] }

const props = defineProps<{
  tests: Test[]
  services: [string, string, number][]
  params: Record<string, [string, string]>
  first: string
  second: string
}>()

const METRICS = [
  { label: 'Requests per second', unit: 'req/s', digits: 0, lower: false },
  { label: 'Slowest requests (p99)', unit: 'ms', digits: 1, lower: true },
  { label: 'Memory', unit: 'MB', digits: 0, lower: true },
  { label: 'Requests per CPU core', unit: 'req/s per core', digits: 0, lower: false },
]
const LOADS = ['Main test', 'Fewest users', 'Most users']
const NOTES = [
  'How many requests were answered per second. More is better.',
  '99 of 100 requests were answered within this many milliseconds. Less is better.',
  'The most memory used during the test. Less is better.',
  'How much work one CPU core delivers. More is better.',
]

const names = computed(() => props.services.map(s => s[0]))
const a = ref(props.first)
const b = ref(props.second)
const metric = ref(0)
const load = ref(0)

onMounted(() => {
  const qa = readParam('a'), qb = readParam('b'), qm = readParam('m'), ql = readParam('l')
  if (qa && names.value.includes(qa)) a.value = qa
  if (qb && names.value.includes(qb)) b.value = qb
  if (qm && METRICS[Number(qm)]) metric.value = Number(qm)
  if (ql && LOADS[Number(ql)]) load.value = Number(ql)
  watch([a, b, metric, load], () => writeParams({ a: a.value, b: b.value, m: metric.value || null, l: load.value || null }))
})

const ia = computed(() => names.value.indexOf(a.value))
const ib = computed(() => names.value.indexOf(b.value))
const kinds = computed(() => [...new Set(props.tests.map(t => t.s))])

const rows = computed(() => kinds.value.map(kind => {
  const ofKind = props.tests.filter(t => t.s === kind).sort((x, y) => x.u - y.u)
  const test = load.value === 0 ? (ofKind.find(t => t.main) || ofKind[0]) : load.value === 1 ? ofKind[0] : ofKind[ofKind.length - 1]
  const p = props.params[kind]
  const parts = [`${test.u} ${test.u === 1 ? 'user' : 'users'}`]
  if (test.p !== null && p) parts.push(p[1] === 'KB' ? `${test.p} KB` : `${test.p} ${p[1]}`)
  const va = test.v[ia.value][metric.value], vb = test.v[ib.value][metric.value]
  return { kind, sub: parts.join(', '), va, vb, max: Math.max(va, vb, 1e-9) }
}))

const format = (v: number) => v.toLocaleString('en-US', { minimumFractionDigits: METRICS[metric.value].digits, maximumFractionDigits: METRICS[metric.value].digits })

function verdict(first: number, second: number) {
  if (!first || !second) return { text: '', cls: 'same' }
  const change = (second / first - 1) * 100
  const better = METRICS[metric.value].lower ? change < 0 : change > 0
  if (Math.abs(change) < 3) return { text: 'about the same', cls: 'same' }
  return { text: `${change > 0 ? '+' : '−'}${Math.abs(change).toFixed(0)}% ${better ? 'better' : 'worse'}`, cls: better ? 'better' : 'worse' }
}

const wins = computed(() => {
  let first = 0, second = 0, same = 0
  for (const r of rows.value) {
    const v = verdict(r.va, r.vb).cls
    if (v === 'better') second++
    else if (v === 'worse') first++
    else same++
  }
  return { first, second, same }
})

const codeOf = (name: string, kind: string) => (endpointCode[name] && endpointCode[name][kind]) || serviceCode[name] || ''
const swap = () => { const t = a.value; a.value = b.value; b.value = t }
</script>

<template>
  <div class="bench-duel">
    <div class="pick">
      <label>
        <span class="who"><span class="key old"></span>First service</span>
        <select v-model="a">
          <option v-for="s in services" :key="s[0]" :value="s[0]">{{ s[0] }} · speed score {{ s[2] }}%</option>
        </select>
      </label>
      <button type="button" class="swap" title="Swap the two" @click="swap">⇄</button>
      <label>
        <span class="who"><span class="key new"></span>Second service</span>
        <select v-model="b">
          <option v-for="s in services" :key="s[0]" :value="s[0]">{{ s[0] }} · speed score {{ s[2] }}%</option>
        </select>
      </label>
    </div>
    <div class="bx-controls">
      <div class="bx-control">
        <span class="bx-label">Show</span>
        <button v-for="(m, i) in METRICS" :key="m.label" type="button" :class="{ on: metric === i }" :aria-pressed="metric === i" @click="metric = i">{{ m.label }}</button>
      </div>
      <div class="bx-control">
        <span class="bx-label">How many users</span>
        <button v-for="(l, i) in LOADS" :key="l" type="button" :class="{ on: load === i }" :aria-pressed="load === i" @click="load = i">{{ l }}</button>
      </div>
    </div>

    <p class="summary">
      <strong>{{ METRICS[metric].label }}:</strong>{{ ' ' }}
      <template v-if="a === b">pick two different services.</template>
      <template v-else>
        <strong>{{ b }}</strong> is better in {{ wins.second }} of {{ rows.length }} kinds of test,
        <strong>{{ a }}</strong> in {{ wins.first }}<template v-if="wins.same">, and they are about the same in {{ wins.same }}</template>.
      </template>
      <span class="how">{{ NOTES[metric] }}</span>
    </p>

    <div v-for="r in rows" :key="r.kind" class="bc-group">
      <div class="bc-name">{{ r.kind }}<small>{{ r.sub }}</small></div>
      <div class="bc-bars">
        <div class="bc-row">
          <a v-if="codeOf(a, r.kind)" class="bc-series" :href="codeOf(a, r.kind)" target="_blank" rel="noopener" :title="'Open the code of ' + a + ' for this test'">{{ a }}<span class="arrow" aria-hidden="true"> ↗</span></a>
          <span class="bc-track"><span class="bc-bar old" :style="{ width: Math.max(0.5, r.va / r.max * 100) + '%' }"></span></span>
          <span class="bc-value">{{ format(r.va) }}<small> {{ METRICS[metric].unit }}</small></span>
        </div>
        <div class="bc-row">
          <a v-if="codeOf(b, r.kind)" class="bc-series strong" :href="codeOf(b, r.kind)" target="_blank" rel="noopener" :title="'Open the code of ' + b + ' for this test'">{{ b }}<span class="arrow" aria-hidden="true"> ↗</span></a>
          <span class="bc-track"><span class="bc-bar new" :style="{ width: Math.max(0.5, r.vb / r.max * 100) + '%' }"></span></span>
          <span class="bc-value">{{ format(r.vb) }}<small> {{ METRICS[metric].unit }}</small></span>
        </div>
      </div>
      <div class="bc-verdict" :class="verdict(r.va, r.vb).cls">{{ verdict(r.va, r.vb).text }}</div>
    </div>
  </div>
</template>

<style scoped>
.bench-duel { margin: 16px 0 24px; padding: 14px 16px 10px; border: 1px solid var(--vp-c-divider); border-radius: 10px; font-size: 13px; }
.pick { display: grid; grid-template-columns: 1fr auto 1fr; gap: 10px; align-items: end; margin-bottom: 14px; }
.pick label { display: flex; flex-direction: column; gap: 5px; min-width: 0; }
.who { font-weight: 600; color: var(--vp-c-text-1); }
select {
  width: 100%;
  padding: 8px 10px;
  border-radius: 6px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: 14px;
  appearance: auto;
}
.swap { height: 36px; padding: 0 12px; font-size: 16px; }
.bx-controls { display: flex; flex-direction: column; gap: 8px; margin-bottom: 14px; padding-bottom: 12px; border-bottom: 1px solid var(--vp-c-divider); }
.bx-control { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
.bx-label { min-width: 130px; font-size: 13px; font-weight: 600; color: var(--vp-c-text-1); }
button { font-size: 13px; line-height: 1; padding: 7px 12px; border-radius: 6px; border: 1px solid var(--vp-c-divider); background: var(--vp-c-bg); color: var(--vp-c-text-2); cursor: pointer; }
button:hover { border-color: var(--vp-c-brand-1); color: var(--vp-c-text-1); }
button.on { background: var(--vp-c-brand-1); border-color: var(--vp-c-brand-1); color: var(--vp-c-white); }
.summary { margin: 0 0 10px; font-size: 13.5px; line-height: 1.6; color: var(--vp-c-text-1); }
.summary .how { display: block; font-size: 12.5px; color: var(--vp-c-text-2); }
.key { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 6px; vertical-align: -1px; }
.key.old, .bc-bar.old { background: var(--vp-c-text-3); }
.key.new, .bc-bar.new { background: #3e8ed0; }
.bc-group { display: grid; grid-template-columns: minmax(110px, 150px) 1fr minmax(118px, auto); align-items: center; gap: 12px; padding: 8px 0; border-top: 1px solid var(--vp-c-divider); }
.bc-name { font-weight: 600; color: var(--vp-c-text-1); line-height: 1.35; }
.bc-name small { display: block; font-weight: 400; font-size: 11.5px; color: var(--vp-c-text-3); }
.bc-row { display: grid; grid-template-columns: minmax(90px, 210px) 1fr minmax(100px, auto); align-items: center; gap: 8px; line-height: 1.7; }
.bc-series { color: var(--vp-c-text-2); font-size: 12px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; text-decoration: underline dotted; text-underline-offset: 3px; }
.bc-series.strong { color: var(--vp-c-text-1); font-weight: 600; }
a.bc-series:hover { color: var(--vp-c-brand-1); }
.arrow { color: var(--vp-c-text-3); font-size: 11px; font-weight: 400; }
.bc-track { display: block; height: 12px; background: var(--vp-c-default-soft); border-radius: 3px; overflow: hidden; }
.bc-bar { display: block; height: 100%; border-radius: 3px; }
.bc-value { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; color: var(--vp-c-text-1); }
.bc-value small { color: var(--vp-c-text-3); font-size: 11px; margin-left: 3px; }
.bc-verdict { justify-self: end; padding: 3px 9px; border-radius: 999px; font-size: 12px; font-weight: 600; white-space: nowrap; border: 1px solid currentColor; }
.bc-verdict.better { color: var(--vp-c-green-1, #3a9d5d); }
.bc-verdict.worse { color: var(--vp-c-danger-1, #d9534f); }
.bc-verdict.same { color: var(--vp-c-text-3); }
@media (max-width: 640px) {
  .pick { grid-template-columns: 1fr; }
  .swap { justify-self: start; }
  .bc-group { grid-template-columns: 1fr; gap: 4px; }
  .bc-row { grid-template-columns: 1fr; gap: 2px; }
  .bc-value { text-align: left; }
  .bc-verdict { justify-self: start; }
  .bx-label { min-width: 100%; }
}
</style>
