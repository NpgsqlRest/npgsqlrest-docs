import { defineLoader } from 'vitepress'

// Build-time lookup of the latest PlumeSQL release for the PlumeSQL news cards.
// The version comes from https://plumesql.com/version.json (what the site's
// download links read), and the release's video and the sentence that says
// what is in it from the release's notes in the public repository
// (changelog/free-v<version>/README.md): the notes open with the video line
// `[![...](media/overview.jpg)](https://youtu.be/<id>)` and a paragraph about
// it. So a new release needs only a rebuild and publish, no code change.
// If either is unreachable during the build, the last known release below is
// used and a warning is printed.

export interface PlumeReleaseData {
  version: string
  videoId: string
  title: string
  summary: string
  thumbnail: string
  notesUrl: string
}

declare const data: PlumeReleaseData
export { data }

const VERSION_URL = 'https://plumesql.com/version.json'
const NOTES_RAW = (v: string) => `https://raw.githubusercontent.com/hercstack/plumesql/main/changelog/free-v${v}/README.md`
const NOTES_URL = (v: string) => `https://github.com/hercstack/plumesql/blob/main/changelog/free-v${v}/README.md`

const FALLBACK = {
  version: '0.36.0',
  videoId: 'kdgfxSzOQ6Q',
  summary:
    "Thirteen minutes of what is new: the options of psql (PostgreSQL's command-line client) without memorizing them, " +
    "advice from extensions while you write, PostgreSQL's documentation and that of your database's extensions inside " +
    'PlumeSQL, an AI tool reading the same documentation, and a highlighter.'
}

async function pickThumbnail(id: string): Promise<string> {
  // maxresdefault only exists for HD uploads; hqdefault always exists.
  const maxres = `https://i.ytimg.com/vi_webp/${id}/maxresdefault.webp`
  try {
    const res = await fetch(maxres, { method: 'HEAD', signal: AbortSignal.timeout(5000) })
    if (res.ok) return maxres
  } catch {}
  return `https://i.ytimg.com/vi/${id}/hqdefault.jpg`
}

async function get(url: string): Promise<string> {
  const res = await fetch(url, { headers: { 'User-Agent': 'npgsqlrest-docs-build' }, signal: AbortSignal.timeout(5000) })
  if (!res.ok) throw new Error(`${url}: HTTP ${res.status}`)
  return res.text()
}

// Markdown's inline marks read as plain text: links keep their words, bold,
// italics and code their text.
function plain(md: string): string {
  return md
    .replace(/!\[[^\]]*\]\([^)]*\)/g, '')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[*_`]/g, '')
    .replace(/\s+/g, ' ')
    .trim()
}

export default defineLoader({
  async load(): Promise<PlumeReleaseData> {
    let { version, videoId, summary } = FALLBACK
    try {
      const v = JSON.parse(await get(VERSION_URL)).version
      if (typeof v !== 'string' || !/^\d+\.\d+\.\d+$/.test(v)) throw new Error('no version in version.json')
      const notes = await get(NOTES_RAW(v))
      const lines = notes.split('\n')
      const at = lines.findIndex((l) => /^\[!\[[^\]]*\]\([^)]*\)\]\(https:\/\/(?:youtu\.be\/|www\.youtube\.com\/watch\?v=)[A-Za-z0-9_-]{11}\)\s*$/.test(l.trim()))
      if (at < 0) throw new Error(`the notes of ${v} open with no video`)
      const id = lines[at].match(/(?:youtu\.be\/|watch\?v=)([A-Za-z0-9_-]{11})/)![1]
      const para: string[] = []
      for (const l of lines.slice(at + 1)) {
        if (!l.trim()) {
          if (para.length) break
          continue
        }
        if (l.startsWith('#')) break
        para.push(l)
      }
      if (!para.length) throw new Error(`the notes of ${v} say nothing about their video`)
      version = v
      videoId = id
      summary = plain(para.join(' '))
    } catch (e) {
      console.warn(`[plumeRelease] ${(e as Error).message}; using the last known release ${FALLBACK.version}`)
    }
    return {
      version,
      videoId,
      title: `PlumeSQL ${version}: what's new`,
      summary,
      thumbnail: await pickThumbnail(videoId),
      notesUrl: NOTES_URL(version)
    }
  }
})
