import { ref } from 'vue'
import { readParam, writeParams } from './benchUrl'

// The platform a reader has chosen to follow through the benchmark series. Shared by every chart on a
// page and remembered between pages (localStorage), so "show me Python" is asked once.
const KEY = 'bench-highlight'
export const benchHighlight = ref<string>('')

let loaded = false
export function loadBenchHighlight() {
  if (loaded || typeof window === 'undefined') return
  loaded = true
  // a platform named in the address (?hl=Python) wins over the remembered one
  const fromUrl = readParam('hl')
  if (fromUrl && BENCH_FAMILIES.includes(fromUrl)) {
    benchHighlight.value = fromUrl
    return
  }
  try {
    benchHighlight.value = window.localStorage.getItem(KEY) || ''
  } catch {
    /* private mode: the choice lasts for the page */
  }
}

export function setBenchHighlight(value: string) {
  benchHighlight.value = value
  writeParams({ hl: value || null })
  try {
    window.localStorage.setItem(KEY, value)
  } catch {
    /* ignore */
  }
}

export const BENCH_FAMILIES = [
  'NpgsqlRest', '.NET', 'Go', 'Rust', 'Java', 'Node.js', 'Bun & Deno', 'Python', 'PHP', 'PostgREST', 'GraphQL',
]
