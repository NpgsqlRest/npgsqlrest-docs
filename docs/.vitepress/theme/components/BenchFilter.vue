<script setup lang="ts">
import { nextTick, onMounted, watch } from 'vue'
import { BENCH_FAMILIES, benchHighlight, loadBenchHighlight, setBenchHighlight } from '../benchHighlight'
import { servicePlatform } from '../data/benchLinks'

// The highlight also applies to the ordinary tables of the page: a row whose first cell is a service (or a
// platform) is recognised by its text. Tables that have no such rows are left alone.
function platformOfRow(row: HTMLTableRowElement): string | null {
  // the service is in the first column, or in the second when the first is a position number
  for (const cell of [row.cells[0], row.cells[1]]) {
    if (!cell) continue
    const text = (cell.textContent || '').replace(/[†↗]/g, '').trim()
    if (BENCH_FAMILIES.includes(text)) return text
    if (servicePlatform[text]) return servicePlatform[text]
  }
  return null
}

function highlightTables() {
  if (typeof document === 'undefined') return
  document.querySelectorAll<HTMLTableElement>('.vp-doc table').forEach(table => {
    const rows = [...table.tBodies].flatMap(b => [...b.rows])
    const platforms = rows.map(platformOfRow)
    const applies = benchHighlight.value !== '' && platforms.some(p => p !== null)
    table.classList.toggle('bench-filtered', applies)
    rows.forEach((row, i) => row.classList.toggle('bench-hit', applies && platforms[i] === benchHighlight.value))
  })
}

onMounted(() => {
  loadBenchHighlight()
  nextTick(highlightTables)
  watch(benchHighlight, () => nextTick(highlightTables))
})
</script>

<template>
  <div class="bench-filter" role="group" aria-label="Highlight a platform in the charts">
    <span class="bench-filter-label">Highlight:</span>
    <button type="button" :class="{ on: benchHighlight === '' }" @click="setBenchHighlight('')">All</button>
    <button
      v-for="f in BENCH_FAMILIES"
      :key="f"
      type="button"
      :class="{ on: benchHighlight === f }"
      :aria-pressed="benchHighlight === f"
      @click="setBenchHighlight(benchHighlight === f ? '' : f)"
    >{{ f }}</button>
  </div>
</template>

<style scoped>
.bench-filter {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  margin: 16px 0 20px;
  padding: 10px 12px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  /* solid, so that the page does not show through while it sticks to the top */
  background: var(--vp-c-bg);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12);
  position: sticky;
  top: calc(var(--vp-nav-height) + 4px);
  z-index: 5;
}
@media (max-width: 640px) {
  .bench-filter { position: static; }
}
.bench-filter-label {
  font-size: 13px;
  color: var(--vp-c-text-2);
  margin-right: 2px;
}
.bench-filter button {
  font-size: 12.5px;
  line-height: 1;
  padding: 6px 10px;
  border-radius: 999px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-2);
  cursor: pointer;
  transition: border-color 0.15s, color 0.15s, background 0.15s;
}
.bench-filter button:hover {
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-text-1);
}
.bench-filter button.on {
  background: var(--vp-c-brand-1);
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-white);
}
</style>
