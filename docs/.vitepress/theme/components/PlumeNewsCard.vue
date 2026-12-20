<script setup lang="ts">
import { ref } from 'vue'
import { data as release } from '../data/plumeRelease.data'

// PlumeSQL news card with the latest release's video: on the home page
// (HomeNews) and at the end of doc pages where the aside card (PlumeAside) is
// not visible.
// Shows the thumbnail first and loads the YouTube player only on click, so
// pages do not pull in YouTube's scripts and cookies for every visitor.
// The release, its video and what it brings are read at build time
// (plumeRelease.data.ts), so a new release needs only a republish.
const playing = ref(false)
</script>

<template>
  <div class="plume-card">
    <div class="home-news home-news-video">
      <div class="home-news-player">
        <iframe
          v-if="playing"
          :src="`https://www.youtube-nocookie.com/embed/${release.videoId}?autoplay=1&mute=1&rel=0`"
          :title="release.title"
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
          referrerpolicy="strict-origin-when-cross-origin"
          allowfullscreen
        ></iframe>
        <button
          v-else
          type="button"
          class="home-news-play"
          :aria-label="`Play video: ${release.title}`"
          @click="playing = true"
        >
          <img :src="release.thumbnail" alt="" width="1280" height="720" loading="lazy" decoding="async" />
          <span class="home-news-play-icon" aria-hidden="true">
            <svg viewBox="0 0 68 48" width="68" height="48">
              <rect width="68" height="48" rx="12" />
              <path d="M27 14v20l18-10z" />
            </svg>
          </span>
        </button>
      </div>
      <div class="home-news-body">
        <p>
          <span class="home-news-badge">News</span>
          <a class="home-news-repo" :href="release.notesUrl" target="_blank" rel="noopener"><strong>PlumeSQL {{ release.version }}</strong></a>
          is out. {{ release.summary }}
        </p>
        <p>
          <a class="home-news-repo" href="https://github.com/hercstack/plumesql" target="_blank" rel="noopener">PlumeSQL</a>
          is the development environment for PostgreSQL professionals and AI agents: free, no account,
          for macOS, Windows and Linux. NpgsqlRest integration is coming soon.
        </p>
        <p class="home-news-links">
          <a class="home-news-link" :href="release.notesUrl" target="_blank" rel="noopener">What's new&nbsp;→</a>
          <a class="home-news-link" href="https://plumesql.com/tour" target="_blank" rel="noopener">The full tour&nbsp;→</a>
          <a class="home-news-link" href="https://github.com/hercstack/plumesql/releases/latest" target="_blank" rel="noopener">Download the beta&nbsp;→</a>
        </p>
      </div>
    </div>
  </div>
</template>
