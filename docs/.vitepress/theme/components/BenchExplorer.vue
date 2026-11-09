<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import BenchChart from './BenchChart.vue'
import { testCode } from '../data/benchLinks'
import { readParam, writeParams } from '../benchUrl'

// One chart for all the tests of a kind: the reader picks the number of users, the size, and what to
// look at. A test is { u: users, p: size parameter or null, rows: [name, family, flag, rps, p99, memory, perCore] }.
type Row = [string, string, string, number, number, number, number]
type Test = { s?: string; u: number; p: number | null; rows: Row[] }

const props = withDefaults(defineProps<{
  tests: Test[]
  param?: string        // what "p" is, in words: 'Rows in the response'
  paramUnit?: string    // 'rows', 'KB', ...
  users?: number        // the selection to start with
  size?: number | null
  kind?: string         // when the tests are of several kinds: the one to start with
  params?: Record<string, [string, string]>   // kind of test -> [name of its size, unit]
  plain?: boolean       // a hand-picked set of services: ignore the platform highlight
  codeFor?: string      // the kind of test, when the tests are all of one kind: for the links to its code
  id?: string           // a short name for this chart in the address of the page (several charts can share a page)
}>(), { param: '', paramUnit: '', users: 0, size: null, kind: '', params: () => ({}), plain: false, codeFor: '', id: 'e' })

const METRICS = [
  { key: 3, label: 'Requests per second', unit: 'req/s', digits: 0, lower: false,
    note: (u: number) => `How many requests each service answered per second, with ${u} ${u === 1 ? 'user' : 'users'} sending requests at the same time.` },
  { key: 4, label: 'Slowest requests (p99)', unit: 'ms', digits: 1, lower: true,
    note: () => '99 of 100 requests were answered within this many milliseconds. It shows how slow the slow ones are.' },
  { key: 5, label: 'Memory', unit: 'MB', digits: 0, lower: true,
    note: () => 'The most memory the service used during this test, in megabytes.' },
  { key: 6, label: 'Requests per CPU core', unit: 'req/s per core', digits: 0, lower: false,
    note: () => 'Requests per second for each CPU core the service used: how much work it gets out of one core.' },
]

const kinds = computed(() => [...new Set(props.tests.map(t => t.s || ''))].filter(k => k !== ''))
const kind = ref(props.kind || kinds.value[0] || '')
const ofKind = computed(() => (kinds.value.length ? props.tests.filter(t => t.s === kind.value) : props.tests))
const userOptions = computed(() => [...new Set(ofKind.value.map(t => t.u))].sort((a, b) => a - b))
const sizeOptions = computed(() => [...new Set(ofKind.value.map(t => t.p).filter(p => p !== null))].sort((a, b) => (a as number) - (b as number)) as number[])
const sizeName = computed(() => (props.params[kind.value] ? props.params[kind.value][0] : props.param))
const sizeUnit = computed(() => (props.params[kind.value] ? props.params[kind.value][1] : props.paramUnit))

const users = ref(props.users || userOptions.value[0])
const size = ref<number | null>(props.size ?? (sizeOptions.value.length ? sizeOptions.value[0] : null))
const metric = ref(0)

// another kind of test has other load levels and sizes: keep the choice when it exists, else take the first
watch(kind, () => {
  if (!userOptions.value.includes(users.value)) users.value = userOptions.value[0]
  if (!sizeOptions.value.includes(size.value as number)) size.value = sizeOptions.value.length ? sizeOptions.value[0] : null
})

const test = computed(() =>
  ofKind.value.find(t => t.u === users.value && (t.p === size.value || sizeOptions.value.length === 0)) || ofKind.value[0])

const chartRows = computed(() => {
  const m = METRICS[metric.value]
  const rows = test.value.rows.map(r => [r[0], r[m.key], r[1], metric.value === 0 ? r[2] : (r[2] === 'x' ? 'x' : '')] as [string, number, string, string])
  const good = rows.filter(r => r[3] !== 'x').sort((a, b) => (m.lower ? a[1] - b[1] : b[1] - a[1]))
  return [...good, ...rows.filter(r => r[3] === 'x')]
})

// the choice is kept in the address of the page, so that it can be copied and sent
onMounted(() => {
  const k = readParam(props.id + 'k'), u = readParam(props.id + 'u'), s = readParam(props.id + 's'), m = readParam(props.id + 'm')
  if (k && kinds.value.includes(k)) kind.value = k
  if (u && userOptions.value.includes(Number(u))) users.value = Number(u)
  if (s && sizeOptions.value.includes(Number(s))) size.value = Number(s)
  if (m && METRICS[Number(m)]) metric.value = Number(m)
  watch([kind, users, size, metric], () => writeParams({
    [props.id + 'k']: kinds.value.length > 1 ? kind.value : null,
    [props.id + 'u']: users.value,
    [props.id + 's']: sizeOptions.value.length > 1 ? size.value : null,
    [props.id + 'm']: metric.value || null,
  }))
})

const code = computed(() => testCode[kind.value || props.codeFor])

const title = computed(() => {
  const m = METRICS[metric.value]
  const parts = [`${users.value} ${users.value === 1 ? 'user' : 'users'}`]
  if (size.value !== null && sizeOptions.value.length) parts.push(`${size.value} ${sizeUnit.value}`.trim())
  return `${m.label}: ${kind.value ? kind.value + ', ' : ''}${parts.join(', ')}`
})
</script>

<template>
  <div class="bench-explorer">
    <div class="bx-controls">
      <div v-if="kinds.length > 1" class="bx-control">
        <span class="bx-label">Kind of test</span>
        <button v-for="k in kinds" :key="k" type="button" :class="{ on: kind === k }" :aria-pressed="kind === k" @click="kind = k">{{ k }}</button>
      </div>
      <div class="bx-control">
        <span class="bx-label">Users at the same time</span>
        <button v-for="u in userOptions" :key="u" type="button" :class="{ on: users === u }" :aria-pressed="users === u" @click="users = u">{{ u }}</button>
      </div>
      <div v-if="sizeOptions.length > 1" class="bx-control">
        <span class="bx-label">{{ sizeName }}</span>
        <button v-for="s in sizeOptions" :key="s" type="button" :class="{ on: size === s }" :aria-pressed="size === s" @click="size = s">{{ s }}{{ sizeUnit === 'KB' ? ' KB' : '' }}</button>
      </div>
      <div class="bx-control">
        <span class="bx-label">Show</span>
        <button v-for="(m, i) in METRICS" :key="m.label" type="button" :class="{ on: metric === i }" :aria-pressed="metric === i" @click="metric = i">{{ m.label }}</button>
      </div>
    </div>
    <BenchChart
      :rows="chartRows"
      :title="title"
      :unit="METRICS[metric].unit"
      :digits="METRICS[metric].digits"
      :lower="METRICS[metric].lower"
      :note="METRICS[metric].note(users)"
      :plain="plain"
      :kind="kind || codeFor"
    />
    <p v-if="code" class="bx-code">
      <strong>The code of this test:</strong>
      <a :href="code.script" target="_blank" rel="noopener">the script that sends the requests</a> ·
      <a :href="code.sql" target="_blank" rel="noopener">the PostgreSQL function it calls</a> ·
      <a :href="code.file" target="_blank" rel="noopener">the same as a SQL file</a>.
      Click a service's name (↗) to open its own code for this test.
    </p>
  </div>
</template>

<style scoped>
.bench-explorer {
  margin: 16px 0 24px;
  padding: 14px 16px 4px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 10px;
}
.bx-controls {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 14px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--vp-c-divider);
}
.bx-control {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
}
.bx-label {
  min-width: 170px;
  font-size: 13px;
  font-weight: 600;
  color: var(--vp-c-text-1);
}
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
  transition: border-color 0.15s, color 0.15s, background 0.15s;
}
button:hover { border-color: var(--vp-c-brand-1); color: var(--vp-c-text-1); }
button.on {
  background: var(--vp-c-brand-1);
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-white);
}
.bench-explorer :deep(.bench-chart) { margin-top: 0; margin-bottom: 10px; }
.bx-code strong { margin-right: 4px; color: var(--vp-c-text-1); }
.bx-code {
  margin: 0 0 10px;
  padding-top: 10px;
  border-top: 1px solid var(--vp-c-divider);
  font-size: 12.5px;
  line-height: 1.6;
  color: var(--vp-c-text-2);
}
@media (max-width: 640px) {
  .bx-label { min-width: 100%; }
}
</style>
