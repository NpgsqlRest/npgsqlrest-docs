<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { benchHighlight, loadBenchHighlight } from '../benchHighlight'
import { endpointCode, serviceCode } from '../data/benchLinks'

// One ranked horizontal bar chart. A row is [name, value, family, flag?]:
//   flag 'k'  the load generator was at its CPU limit in this test (the number is capped by it)
//   flag 'p'  PostgreSQL was at its CPU limit
//   flag 'x'  the test failed (more than 1% of the requests): no bar
type Row = [string, number, string, string?]

const props = withDefaults(defineProps<{
  rows: Row[]
  unit?: string
  title?: string
  digits?: number
  lower?: boolean   // lower is better (latency, memory): the best row is the shortest bar
  note?: string     // one sentence in plain words: what a bar is
  plain?: boolean   // do not react to the platform highlight (a chart with a hand-picked set of services)
  kind?: string     // the kind of test shown: the name of a service then links to the line that handles it
}>(), { unit: '', title: '', digits: 0, lower: false, note: '', plain: false, kind: '' })

onMounted(loadBenchHighlight)

const max = computed(() => Math.max(1e-9, ...props.rows.filter(r => r[3] !== 'x').map(r => r[1])))
const format = (v: number) => v.toLocaleString('en-US', { minimumFractionDigits: props.digits, maximumFractionDigits: props.digits })
const flagTitle: Record<string, string> = {
  k: 'The load generator was at its CPU limit in this test: this number is capped by it, not by the service',
  p: 'PostgreSQL was at its CPU limit in this test: this number is capped by the database, not by the service',
}
const flagText: Record<string, string> = { k: 'k6 limit', p: 'PG limit' }

// the code of a service: the line that handles this kind of test when it is known, else its source file
const codeOf = (name: string) => (props.kind && endpointCode[name] && endpointCode[name][props.kind]) || serviceCode[name]
</script>

<template>
  <figure class="bench-chart" :class="{ filtered: !plain && benchHighlight !== '' }">
    <figcaption v-if="title">{{ title }}</figcaption>
    <p class="how">
      <span class="dir" :class="{ down: lower }">{{ lower ? '↓ shorter bar is better' : '↑ longer bar is better' }}</span>
      <span v-if="note">{{ note }}</span>
    </p>
    <ol>
      <li
        v-for="(r, i) in rows"
        :key="r[0]"
        :class="['fam-' + r[2].toLowerCase().replace(/[^a-z]+/g, '-'), { hit: !plain && benchHighlight === r[2], failed: r[3] === 'x' }]"
      >
        <span class="rank">{{ i + 1 }}</span>
        <a v-if="codeOf(r[0])" class="name" :href="codeOf(r[0])" target="_blank" rel="noopener" :title="kind ? 'Open the code of ' + r[0] + ' for this test' : 'Open the code of ' + r[0]">{{ r[0] }}<span class="arrow" aria-hidden="true"> ↗</span></a>
        <span v-else class="name" :title="r[2]">{{ r[0] }}</span>
        <span class="track">
          <span v-if="r[3] !== 'x'" class="bar" :style="{ width: Math.max(0.5, (r[1] / max) * 100) + '%' }"></span>
        </span>
        <span class="value">
          <template v-if="r[3] === 'x'">failed</template>
          <template v-else>{{ format(r[1]) }}<small v-if="unit"> {{ unit }}</small></template>
          <em v-if="r[3] && flagText[r[3]]" :title="flagTitle[r[3]]">{{ flagText[r[3]] }}</em>
        </span>
      </li>
    </ol>
  </figure>
</template>

<style scoped>
.bench-chart {
  margin: 16px 0 24px;
  font-size: 13px;
  --fam: var(--vp-c-text-3);
}
.bench-chart figcaption {
  font-weight: 600;
  font-size: 14px;
  margin-bottom: 8px;
  color: var(--vp-c-text-1);
}
.bench-chart figcaption { margin-bottom: 4px; }
.how {
  margin: 0 0 10px;
  font-size: 12.5px;
  line-height: 1.5;
  color: var(--vp-c-text-2);
}
.how .dir {
  display: inline-block;
  margin-right: 8px;
  padding: 0 7px;
  border-radius: 999px;
  font-size: 11.5px;
  font-weight: 600;
  color: var(--vp-c-green-1, #3a9d5d);
  border: 1px solid currentColor;
  white-space: nowrap;
}
.how .dir.down { color: var(--vp-c-brand-1); }
.bench-chart ol {
  list-style: none;
  margin: 0;
  padding: 0;
}
.bench-chart li {
  display: grid;
  grid-template-columns: 22px minmax(120px, 230px) minmax(60px, 1fr) minmax(96px, auto);
  align-items: center;
  gap: 8px;
  margin: 0;
  padding: 2px 4px;
  border-radius: 4px;
  line-height: 1.5;
}
.bench-chart li + li { margin-top: 1px; }
.rank {
  color: var(--vp-c-text-3);
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-size: 11.5px;
}
.name {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  color: var(--vp-c-text-1);
}
.track {
  display: block;
  height: 12px;
  background: var(--vp-c-default-soft);
  border-radius: 3px;
  overflow: hidden;
}
.bar {
  display: block;
  height: 100%;
  background: var(--fam);
  border-radius: 3px;
}
.value {
  text-align: right;
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
  color: var(--vp-c-text-1);
}
.value small { color: var(--vp-c-text-3); font-size: 11px; margin-left: 3px; }
.value em {
  font-style: normal;
  font-size: 10px;
  margin-left: 6px;
  padding: 1px 5px;
  border-radius: 3px;
  border: 1px solid var(--vp-c-divider);
  color: var(--vp-c-text-2);
  cursor: help;
}
li.failed .value { color: var(--vp-c-danger-1); }
a.name { color: var(--vp-c-text-1); text-decoration: underline dotted var(--vp-c-text-3); text-underline-offset: 3px; font-weight: inherit; }
a.name:hover { color: var(--vp-c-brand-1); text-decoration: underline; }
a.name .arrow { color: var(--vp-c-text-3); font-size: 11px; font-weight: 400; }
a.name:hover .arrow { color: var(--vp-c-brand-1); }

/* one colour per platform, the same in every chart of the series */
.fam-npgsqlrest { --fam: #3e8ed0; }
.fam--net { --fam: #7e57c2; }
.fam-go { --fam: #00acc1; }
.fam-rust { --fam: #d97a45; }
.fam-java { --fam: #c0504d; }
.fam-node-js { --fam: #6aa84f; }
.fam-bun-deno { --fam: #a8a23a; }
.fam-python { --fam: #e0b030; }
.fam-php { --fam: #8e7cc3; }
.fam-postgrest { --fam: #5d7b9d; }
.fam-graphql { --fam: #d16ba5; }

.bench-chart li.fam-npgsqlrest .name { font-weight: 600; }

/* a platform is chosen: its rows stay, the others step back */
.bench-chart.filtered li:not(.hit) { opacity: 0.32; }
.bench-chart.filtered li.hit { background: var(--vp-c-brand-soft); }
.bench-chart.filtered li.hit .name { font-weight: 600; }

@media (max-width: 640px) {
  .bench-chart li { grid-template-columns: 18px 1fr auto; column-gap: 6px; row-gap: 0; padding: 3px 2px; }
  .bench-chart .name { grid-column: 2 / -1; white-space: normal; }
  .bench-chart .track { grid-column: 2; }
  .bench-chart .value { grid-column: 3; }
  .bench-chart .rank { grid-row: 1 / span 2; align-self: start; padding-top: 2px; }
  .value em { display: none; }
}
</style>
