import { defineLoader } from 'vitepress'

// Build-time lookup of the current PlumeSQL tour video for the home page news.
// The video is re-uploaded from time to time and each upload gets a new
// YouTube id; https://plumesql.com/tour/ always points at the current one
// (a meta-refresh page to https://youtu.be/<id>). That page can't be framed
// as a player (YouTube only allows /embed/<id> in an iframe), so the id is
// read from it here and baked into the static HTML: a plain rebuild and
// publish picks up a new take with no code change.
// The current PlumeSQL version is read from the plumesql.com home page the
// same way (a new one comes about every week).
// If plumesql.com is unreachable during the build, the last known values below
// are used and a warning is printed.

export interface PlumeTourData {
  videoId: string
  title: string
  thumbnail: string
  version: string
}

declare const data: PlumeTourData
export { data }

const TOUR_URL = 'https://plumesql.com/tour/'
const FALLBACK_ID = 'APcXE2wdrpU'
const FALLBACK_TITLE = 'PlumeSQL: a tour for PostgreSQL professionals'
const HOME_URL = 'https://plumesql.com/'
const FALLBACK_VERSION = '0.37.0'

async function fetchPage(url: string): Promise<string> {
  const res = await fetch(url, {
    headers: { 'User-Agent': 'npgsqlrest-docs-build' },
    signal: AbortSignal.timeout(5000)
  })
  if (!res.ok) throw new Error(`HTTP ${res.status}`)
  return res.text()
}

async function fetchVersion(): Promise<string> {
  try {
    const version = (await fetchPage(HOME_URL)).match(/data-latest-version[^>]*>\s*(\d+(?:\.\d+)+)/)?.[1]
    if (!version) throw new Error('no version found in the page')
    return version
  } catch (e) {
    console.warn(`[plumeTour] ${HOME_URL}: ${(e as Error).message}; using last known version ${FALLBACK_VERSION}`)
    return FALLBACK_VERSION
  }
}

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
      const html = await fetchPage(TOUR_URL)
      const id = html.match(/(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|embed\/))([A-Za-z0-9_-]{11})/)?.[1]
      if (!id) throw new Error('no YouTube id found in the page')
      videoId = id
      const t = html.match(/<title>([^<]+)<\/title>/i)?.[1]?.trim()
      if (t) title = t
    } catch (e) {
      console.warn(`[plumeTour] ${TOUR_URL}: ${(e as Error).message}; using last known video ${FALLBACK_ID}`)
    }
    const [thumbnail, version] = await Promise.all([pickThumbnail(videoId), fetchVersion()])
    return { videoId, title, thumbnail, version }
  }
})
