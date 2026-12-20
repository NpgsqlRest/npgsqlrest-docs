<script setup lang="ts">
import { nextTick, onBeforeUnmount, ref } from 'vue'
import { data as release } from '../data/plumeRelease.data'

// Compact PlumeSQL card in the doc aside, under "On this page" (desktop only:
// VitePress shows the aside from 1280px; narrower screens get PlumeNewsCard at
// the end of the page instead). The aside is only 224px wide, too small to
// watch in, so the thumbnail opens the video in a full-screen overlay.
const open = ref(false)
const closeButton = ref<HTMLButtonElement | null>(null)
let opener: HTMLElement | null = null

function onKey(e: KeyboardEvent) {
  if (e.key === 'Escape') close()
}

async function show(e: MouseEvent) {
  opener = e.currentTarget as HTMLElement
  open.value = true
  document.documentElement.style.overflow = 'hidden'
  document.addEventListener('keydown', onKey)
  await nextTick()
  closeButton.value?.focus()
}

function close() {
  if (!open.value) return
  open.value = false
  document.documentElement.style.overflow = ''
  document.removeEventListener('keydown', onKey)
  opener?.focus()
}

onBeforeUnmount(close)
</script>

<template>
  <div class="plume-aside">
    <button
      type="button"
      class="plume-aside-thumb"
      :aria-label="`Play video: ${release.title}`"
      @click="show"
    >
      <img :src="release.thumbnail" alt="" width="1280" height="720" loading="lazy" decoding="async" />
      <span class="plume-aside-play" aria-hidden="true">
        <svg viewBox="0 0 68 48" width="44" height="31">
          <rect width="68" height="48" rx="12" />
          <path d="M27 14v20l18-10z" />
        </svg>
      </span>
    </button>
    <p class="plume-aside-title">
      <span class="plume-aside-badge">New</span>
      <a :href="release.notesUrl" target="_blank" rel="noopener">PlumeSQL {{ release.version }}</a>
    </p>
    <p class="plume-aside-text">
      The development environment for PostgreSQL professionals and AI agents. Free, no account.
      macOS, Windows and Linux. NpgsqlRest integration is coming soon.
    </p>
    <p class="plume-aside-links">
      <a class="plume-aside-link" :href="release.notesUrl" target="_blank" rel="noopener">What's new&nbsp;→</a>
      <a class="plume-aside-link" href="https://github.com/hercstack/plumesql/releases/latest" target="_blank" rel="noopener">Download&nbsp;→</a>
    </p>

    <Teleport v-if="open" to="body">
      <div class="plume-lightbox" role="dialog" aria-modal="true" :aria-label="release.title" @click.self="close">
        <div class="plume-lightbox-inner">
          <button ref="closeButton" type="button" class="plume-lightbox-close" aria-label="Close video" @click="close">
            <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
              <path d="M6 6l12 12M18 6L6 18" />
            </svg>
          </button>
          <div class="plume-lightbox-player">
            <iframe
              :src="`https://www.youtube-nocookie.com/embed/${release.videoId}?autoplay=1&mute=1&rel=0`"
              :title="release.title"
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
              referrerpolicy="strict-origin-when-cross-origin"
              allowfullscreen
            ></iframe>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<style scoped>
.plume-aside {
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid var(--vp-c-divider);
}

.plume-aside-thumb {
  position: relative;
  display: block;
  width: 100%;
  aspect-ratio: 16 / 9;
  padding: 0;
  border: 0;
  border-radius: 8px;
  overflow: hidden;
  background: #0a0914;
  cursor: pointer;
}

.plume-aside-thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.plume-aside-thumb:hover img {
  transform: scale(1.04);
}

.plume-aside-thumb:focus-visible {
  outline: 2px solid var(--vp-c-accent-1);
  outline-offset: 2px;
}

.plume-aside-play {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  filter: drop-shadow(0 3px 8px rgba(0, 0, 0, 0.45));
  transition: transform 0.2s ease;
}

.plume-aside-play svg {
  display: block;
}

.plume-aside-play rect {
  fill: #0d7377;
  opacity: 0.92;
}

.plume-aside-play path {
  fill: #fff;
}

.plume-aside-thumb:hover .plume-aside-play {
  transform: translate(-50%, -50%) scale(1.1);
}

.plume-aside-thumb:hover .plume-aside-play rect {
  fill: #14919b;
  opacity: 1;
}

.plume-aside-title {
  margin: 0.6rem 0 0.25rem;
  font-size: 13px;
  font-weight: 700;
  line-height: 1.5;
}

.plume-aside-title a {
  color: var(--vp-c-text-1);
  text-decoration: none;
  transition: color 0.2s;
}

.plume-aside-title a:hover {
  color: var(--vp-c-accent-1);
}

.plume-aside-badge {
  display: inline-block;
  vertical-align: 0.1em;
  margin-right: 0.35rem;
  padding: 0 0.4rem;
  border-radius: 999px;
  background: linear-gradient(135deg, #0d7377 0%, #14919b 100%);
  color: #fff;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  line-height: 1.6;
}

.dark .plume-aside-badge {
  background: linear-gradient(135deg, #7be8e0 0%, #5dd9d1 100%);
  color: #0a0914;
}

.plume-aside-text {
  margin: 0 0 0.35rem;
  font-size: 12px;
  line-height: 1.5;
  color: var(--vp-c-text-2);
}

.plume-aside-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.25rem 0.9rem;
  margin: 0;
}

.plume-aside-link {
  font-size: 12px;
  font-weight: 600;
  color: var(--vp-c-accent-1);
  text-decoration: none;
}

.plume-aside-link:hover {
  text-decoration: underline;
}

.plume-lightbox {
  position: fixed;
  inset: 0;
  z-index: 200;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1.5rem;
  background: rgba(5, 5, 12, 0.85);
  backdrop-filter: blur(4px);
}

.plume-lightbox-inner {
  position: relative;
  width: min(1100px, 100%, (100vh - 7rem) * 16 / 9);
}

.plume-lightbox-player {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 10px;
  overflow: hidden;
  background: #000;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6);
}

.plume-lightbox-player iframe {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  border: 0;
}

.plume-lightbox-close {
  position: absolute;
  top: -2.75rem;
  right: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 2.25rem;
  height: 2.25rem;
  border: 0;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.12);
  cursor: pointer;
  transition: background 0.2s;
}

.plume-lightbox-close:hover {
  background: rgba(255, 255, 255, 0.24);
}

.plume-lightbox-close:focus-visible {
  outline: 2px solid #5dd9d1;
  outline-offset: 2px;
}

.plume-lightbox-close path {
  stroke: #fff;
  stroke-width: 2;
  stroke-linecap: round;
}
</style>
