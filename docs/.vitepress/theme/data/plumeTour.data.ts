import { defineLoader } from 'vitepress'

// Build-time lookup of the current PlumeSQL tour video for the home page news.
// The video is re-uploaded from time to time and each upload gets a new
// YouTube id; https://plumesql.com/tour/ always points at the current one
// (a meta-refresh page to https://youtu.be/<id>). That page can't be framed
// as a player (YouTube only allows /embed/<id> in an iframe), so the id is
// read from it here and baked into the static HTML: a plain rebuild and
// publish picks up a new take with no code change.
// If plumesql.com is unreachable during the build, the last known id below
// is used and a warning is printed.

export interface PlumeTourData {
  videoId: string
  title: string
  thumbnail: string
}

declare const data: PlumeTourData
export { data }

const TOUR_URL = 'https://plumesql.com/tour/'
const FALLBACK_ID = 'Ljjnxsff8iM'
const FALLBACK_TITLE = 'PlumeSQL: a tour for PostgreSQL professionals'

async function pickThumbnail(id: string): Promise<string> {
  // maxresdefault only exists for HD uploads and can lag a few minutes behind
  // a fresh upload; hqdefault always exists.
  const maxres = `https://i.ytimg.com/vi_webp/${id}/maxresdefault.webp`
  try {
    const res = await fetch(maxres, { method: 'HEAD', signal: AbortSignal.timeout(5000) })
    if (res.ok) return maxres
  } catch {}
  return `https://i.ytimg.com/vi/${id}/hqdefault.jpg`
}

export default defineLoader({
  async load(): Promise<PlumeTourData> {
    let videoId = FALLBACK_ID
    let title = FALLBACK_TITLE
    try {
      const res = await fetch(TOUR_URL, {
        headers: { 'User-Agent': 'npgsqlrest-docs-build' },
        signal: AbortSignal.timeout(5000)
      })
      if (!res.ok) throw new Error(`HTTP ${res.status}`)
      const html = await res.text()
      const id = html.match(/(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|embed\/))([A-Za-z0-9_-]{11})/)?.[1]
      if (!id) throw new Error('no YouTube id found in the page')
      videoId = id
      const t = html.match(/<title>([^<]+)<\/title>/i)?.[1]?.trim()
      if (t) title = t
    } catch (e) {
      console.warn(`[plumeTour] ${TOUR_URL}: ${(e as Error).message}; using last known video ${FALLBACK_ID}`)
    }
    return { videoId, title, thumbnail: await pickThumbnail(videoId) }
  }
})
