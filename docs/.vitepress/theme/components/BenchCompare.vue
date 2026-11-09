<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { endpointCode, serviceCode, testCode } from '../data/benchLinks'
import { readParam, writeParams } from '../benchUrl'

// Two versions of the same thing, side by side (".NET 10" and ".NET 11", or "3.21" and "4.1"), for several
// variants (groups), in any test the reader picks.
// A test is { s: kind of test, u: users, p: size or null, v: one entry per group: [[old values], [new values]] }
// and the values are [requests/s, p99 ms, memory MB, requests/s per core].
type Values = [number, number, number, number]
type Test = { s: string; u: number; p: number | null; v: [Values, Values][] }

const props = defineProps<{
  tests: Test[]
  groups: string[]                       // 'Plain Npgsql', 'Dapper', 'EF Core'
  series: [string, string]               // ['.NET 10', '.NET 11']: the old one first
  params: Record<string, [string, string]>   // kind of test -> [name of its size, unit]
  names?: [string, string][]             // per group: the names of the old and of the new service, for the links to their code
  kind?: string
  users?: number
  size?: number | null
  id?: string                            // a short name for this chart in the address of the page
}>()

const METRICS = [
  { label: 'Requests per second', unit: 'req/s', digits: 0, lower: false, note: 'How many requests were answered per second. More is better.' },
  { label: 'Slowest requests (p99)', unit: 'ms', digits: 1, lower: true, note: '99 of 100 requests were answered within this many milliseconds. Less is better.' },
  { label: 'Memory', unit: 'MB', digits: 0, lower: true, note: 'The most memory used during the test. Less is better.' },
  { label: 'Requests per CPU core', unit: 'req/s per core', digits: 0, lower: false, note: 'How much work one CPU core delivers. More is better: the same traffic needs less processor.' },
]

const kinds = computed(() => [...new Set(props.tests.map(t => t.s))])
const kind = ref(props.kind || kinds.value[0])
const ofKind = computed(() => props.tests.filter(t => t.s === kind.value))
const userOptions = computed(() => [...new Set(ofKind.value.map(t => t.u))].sort((a, b) => a - b))
const sizeOptions = computed(() => [...new Set(ofKind.value.map(t => t.p).filter(p => p !== null))].sort((a, b) => (a as number) - (b as number)) as number[])
const users = ref(props.users || userOptions.value[0])
const size = ref<number | null>(props.size ?? null)
const metric = ref(0)

// another kind of test has other load levels and sizes: keep the choice when it exists, else take the first
watch(kind, () => {
  if (!userOptions.value.includes(users.value)) users.value = userOptions.value[0]
  if (!sizeOptions.value.includes(size.value as number)) size.value = sizeOptions.value.length ? sizeOptions.value[0] : null
}, { immediate: true })

const test = computed(() =>
  ofKind.value.find(t => t.u === users.value && (sizeOptions.value.length === 0 || t.p === size.value)) || ofKind.value[0])
const max = computed(() => Math.max(1e-9, ...test.value.v.flatMap(g => [g[0][metric.value], g[1][metric.value]])))
const format = (v: number) => v.toLocaleString('en-US', { minimumFractionDigits: METRICS[metric.value].digits, maximumFractionDigits: METRICS[metric.value].digits })

function verdict(oldValue: number, newValue: number) {
  if (!oldValue || !newValue) return { text: '', cls: 'same' }
  const change = (newValue / oldValue - 1) * 100
  const better = METRICS[metric.value].lower ? change < 0 : change > 0
  if (Math.abs(change) < 3) return { text: 'about the same', cls: 'same' }
  const sign = change > 0 ? '+' : '−'
  return { text: `${sign}${Math.abs(change).toFixed(0)}% ${better ? 'better' : 'worse'}`, cls: better ? 'better' : 'worse' }
}

// the choice is kept in the address of the page, so that it can be copied and sent
onMounted(() => {
  const id = props.id || 'c'
  const k = readParam(id + 'k'), u = readParam(id + 'u'), s = readParam(id + 's'), m = readParam(id + 'm')
  if (k && kinds.value.includes(k)) kind.value = k
  if (u && userOptions.value.includes(Number(u))) users.value = Number(u)
  if (s && sizeOptions.value.includes(Number(s))) size.value = Number(s)
  if (m && METRICS[Number(m)]) metric.value = Number(m)
  watch([kind, users, size, metric], () => writeParams({
    [id + 'k']: kind.value, [id + 'u']: users.value,
    [id + 's']: sizeOptions.value.length > 1 ? size.value : null, [id + 'm']: metric.value || null,
  }))
})

const code = computed(() => testCode[kind.value])

// the line where a service handles the chosen kind of test (else its source file)
function codeOf(group: number, which: 0 | 1) {
  const name = props.names && props.names[group] ? props.names[group][which] : ''
  return (endpointCode[name] && endpointCode[name][kind.value]) || serviceCode[name] || ''
}

const title = computed(() => {
  const parts = [`${users.value} ${users.value === 1 ? 'user' : 'users'}`]
  const p = props.params[kind.value]
  if (size.value !== null && sizeOptions.value.length) parts.push(p && p[1] === 'KB' ? `${size.value} KB` : `${size.value} ${p ? p[1] : ''}`.trim())
  return `${METRICS[metric.value].label} — ${kind.value}, ${parts.join(', ')}`
})
</script>

<template>
  <div class="bench-compare">
    <div class="bx-controls">
      <div class="bx-control">
        <span class="bx-label">Kind of test</span>
        <button v-for="k in kinds" :key="k" type="button" :class="{ on: kind === k }" :aria-pressed="kind === k" @click="kind = k">{{ k }}</button>
      </div>
      <div class="bx-control">
        <span class="bx-label">Users at the same time</span>
        <button v-for="u in userOptions" :key="u" type="button" :class="{ on: users === u }" :aria-pressed="users === u" @click="users = u">{{ u }}</button>
      </div>
      <div v-if="sizeOptions.length > 1" class="bx-control">
        <span class="bx-label">{{ params[kind] ? params[kind][0] : 'Size' }}</span>
        <button v-for="s in sizeOptions" :key="s" type="button" :class="{ on: size === s }" :aria-pressed="size === s" @click="size = s">{{ s }}{{ params[kind] && params[kind][1] === 'KB' ? ' KB' : '' }}</button>
      </div>
      <div class="bx-control">
        <span class="bx-label">Show</span>
        <button v-for="(m, i) in METRICS" :key="m.label" type="button" :class="{ on: metric === i }" :aria-pressed="metric === i" @click="metric = i">{{ m.label }}</button>
      </div>
    </div>

    <p class="bc-title">{{ title }}</p>
    <p class="bc-note">
      <span class="key old"></span>{{ series[0] }}
      <span class="key new"></span>{{ series[1] }}
      <span class="bc-how">{{ METRICS[metric].note }} The label on the right says how {{ series[1] }} did against {{ series[0] }}.</span>
    </p>

    <div v-for="(g, i) in groups" :key="g" class="bc-group">
      <div class="bc-name">{{ g }}</div>
      <div class="bc-bars">
        <div class="bc-row">
          <a v-if="codeOf(i, 0)" class="bc-series" :href="codeOf(i, 0)" target="_blank" rel="noopener" :title="'Open the code of ' + g + ' on ' + series[0] + ' for this test'">{{ series[0] }}<span class="arrow" aria-hidden="true"> ↗</span></a>
          <span v-else class="bc-series">{{ series[0] }}</span>
          <span class="bc-track"><span class="bc-bar old" :style="{ width: Math.max(0.5, test.v[i][0][metric] / max * 100) + '%' }"></span></span>
          <span class="bc-value">{{ format(test.v[i][0][metric]) }}<small> {{ METRICS[metric].unit }}</small></span>
        </div>
        <div class="bc-row">
          <a v-if="codeOf(i, 1)" class="bc-series strong" :href="codeOf(i, 1)" target="_blank" rel="noopener" :title="'Open the code of ' + g + ' on ' + series[1] + ' for this test'">{{ series[1] }}<span class="arrow" aria-hidden="true"> ↗</span></a>
          <span v-else class="bc-series strong">{{ series[1] }}</span>
          <span class="bc-track"><span class="bc-bar new" :style="{ width: Math.max(0.5, test.v[i][1][metric] / max * 100) + '%' }"></span></span>
          <span class="bc-value">{{ format(test.v[i][1][metric]) }}<small> {{ METRICS[metric].unit }}</small></span>
        </div>
      </div>
      <div class="bc-verdict" :class="verdict(test.v[i][0][metric], test.v[i][1][metric]).cls">{{ verdict(test.v[i][0][metric], test.v[i][1][metric]).text }}</div>
    </div>
    <p v-if="code" class="bc-code">
      <strong>The code of this test:</strong>
      <a :href="code.script" target="_blank" rel="noopener">the script that sends the requests</a> ·
      <a :href="code.sql" target="_blank" rel="noopener">the PostgreSQL function it calls</a> ·
      <a :href="code.file" target="_blank" rel="noopener">the same as a SQL file</a>.
      <template v-if="names">Click <strong>{{ series[0] }} ↗</strong> or <strong>{{ series[1] }} ↗</strong> next to a bar to open that service's own code for this test.</template>
    </p>
  </div>
</template>

<style scoped>
.bench-compare {
  margin: 16px 0 24px;
  padding: 14px 16px 10px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 10px;
  font-size: 13px;
}
.bx-controls {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 14px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--vp-c-divider);
}
.bx-control { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
.bx-label { min-width: 170px; font-size: 13px; font-weight: 600; color: var(--vp-c-text-1); }
button {
  font-size: 13px;
  line-height: 1;
  padding: 7px 12px;
  border-radius: 6px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-2);
  cursor: pointer;
  font-variant-numeric: tabular-nums;
}
button:hover { border-color: var(--vp-c-brand-1); color: var(--vp-c-text-1); }
button.on { background: var(--vp-c-brand-1); border-color: var(--vp-c-brand-1); color: var(--vp-c-white); }
.bc-title { margin: 0 0 4px; font-weight: 600; font-size: 14px; color: var(--vp-c-text-1); line-height: 1.4; }
.bc-note { margin: 0 0 12px; font-size: 12.5px; line-height: 1.6; color: var(--vp-c-text-2); }
.bc-how { margin-left: 4px; }
.key { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin: 0 5px 0 0; vertical-align: -1px; }
.key.new { margin-left: 12px; }
.key.old, .bc-bar.old { background: var(--vp-c-text-3); }
.key.new, .bc-bar.new { background: #7e57c2; }
.bc-group {
  display: grid;
  grid-template-columns: minmax(110px, 170px) 1fr minmax(120px, auto);
  align-items: center;
  gap: 12px;
  padding: 8px 0;
  border-top: 1px solid var(--vp-c-divider);
}
.bc-name { font-weight: 600; color: var(--vp-c-text-1); }
.bc-row { display: grid; grid-template-columns: 74px 1fr minmax(110px, auto); align-items: center; gap: 8px; line-height: 1.7; }
.bc-series { color: var(--vp-c-text-2); font-size: 12px; white-space: nowrap; }
.bc-series.strong { color: var(--vp-c-text-1); font-weight: 600; }
a.bc-series { color: var(--vp-c-text-2); text-decoration: underline dotted; text-underline-offset: 3px; }
a.bc-series.strong { color: var(--vp-c-text-1); }
a.bc-series:hover { color: var(--vp-c-brand-1); }
.arrow { color: var(--vp-c-text-3); font-size: 11px; font-weight: 400; }
a:hover .arrow { color: var(--vp-c-brand-1); }
.bc-code strong { margin-right: 4px; color: var(--vp-c-text-1); }
.bc-code {
  margin: 4px 0 4px;
  padding-top: 10px;
  border-top: 1px solid var(--vp-c-divider);
  font-size: 12.5px;
  line-height: 1.6;
  color: var(--vp-c-text-2);
}
.bc-track { display: block; height: 12px; background: var(--vp-c-default-soft); border-radius: 3px; overflow: hidden; }
.bc-bar { display: block; height: 100%; border-radius: 3px; }
.bc-value { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; color: var(--vp-c-text-1); }
.bc-value small { color: var(--vp-c-text-3); font-size: 11px; margin-left: 3px; }
.bc-verdict {
  justify-self: end;
  padding: 3px 9px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 600;
  white-space: nowrap;
  border: 1px solid currentColor;
}
.bc-verdict.better { color: var(--vp-c-green-1, #3a9d5d); }
.bc-verdict.worse { color: var(--vp-c-danger-1, #d9534f); }
.bc-verdict.same { color: var(--vp-c-text-3); }
@media (max-width: 640px) {
  .bx-label { min-width: 100%; }
  .bc-group { grid-template-columns: 1fr; gap: 4px; }
  .bc-verdict { justify-self: start; }
}
</style>
