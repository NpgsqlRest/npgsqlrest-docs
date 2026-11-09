<script setup lang="ts">
import { ref } from 'vue'
import { data as tour } from '../data/plumeTour.data'

// PlumeSQL news card with the tour video: on the home page (HomeNews) and at
// the end of doc pages where the aside card (PlumeAside) is not visible.
// Shows the thumbnail first and loads the YouTube player only on click, so
// pages do not pull in YouTube's scripts and cookies for every visitor.
// The video id and the PlumeSQL version are read from plumesql.com at build
// time (plumeTour.data.ts), so a new upload or release needs only a republish.
const playing = ref(false)
</script>

<template>
  <div class="plume-card">
    <div class="home-news home-news-video">
      <div class="home-news-player">
        <iframe
          v-if="playing"
          :src="`https://www.youtube-nocookie.com/embed/${tour.videoId}?autoplay=1&rel=0`"
          :title="tour.title"
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
          referrerpolicy="strict-origin-when-cross-origin"
          allowfullscreen
        ></iframe>
        <button
          v-else
          type="button"
          class="home-news-play"
          :aria-label="`Play video: ${tour.title}`"
          @click="playing = true"
        >
          <img :src="tour.thumbnail" alt="" width="1280" height="720" loading="lazy" decoding="async" />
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
          <a class="home-news-repo" href="https://plumesql.com/" target="_blank" rel="noopener"><strong>PlumeSQL {{ tour.version }}</strong></a>
          beta is out, with a new website: our IDE for PostgreSQL, and only PostgreSQL, that turns SQL into tools
          and works with your AI tool. Free, no account. macOS, Windows and Linux.
        </p>
        <p>
          Watch the full tour here, or
          <a class="home-news-link" href="https://plumesql.com/#videos" target="_blank" rel="noopener">PlumeSQL in 90 seconds&nbsp;→</a>
        </p>
        <p>NpgsqlRest integration is coming soon.</p>
        <p>
          <a class="home-news-link" href="https://plumesql.com/#download" target="_blank" rel="noopener">Download the beta&nbsp;→</a>
          &ensp;<a class="home-news-link" href="https://plumesql.com/releases/" target="_blank" rel="noopener">What's new&nbsp;→</a>
        </p>
      </div>
    </div>
  </div>
</template>
