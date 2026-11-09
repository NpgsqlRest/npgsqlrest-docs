// The choices made in the benchmark charts live in the address of the page (?eu=500&em=1 ...), so that a
// reader can copy the address and send somebody exactly the chart they are looking at.
export function readParam(key: string): string | null {
  if (typeof window === 'undefined') return null
  return new URLSearchParams(window.location.search).get(key)
}

export function writeParams(values: Record<string, string | number | null | undefined>) {
  if (typeof window === 'undefined') return
  const url = new URL(window.location.href)
  for (const [key, value] of Object.entries(values)) {
    if (value === null || value === undefined || value === '') url.searchParams.delete(key)
    else url.searchParams.set(key, String(value))
  }
  window.history.replaceState(window.history.state, '', url)
}
