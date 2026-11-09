<script setup lang="ts">
import DiscordNews from './DiscordNews.vue'
import PlumeNewsCard from './PlumeNewsCard.vue'
</script>

<template>
  <p class="home-news home-news-stacked">
    <span class="home-news-badge">News</span>
    <a class="home-news-repo" href="/guide/changelog/v4.0.0"><strong>NpgsqlRest 4.0</strong></a> is here:
    now on .NET 11, with 20 to 30% less CPU per request, 18 to 30% less memory and large responses twice as fast.
    <a class="home-news-link" href="/blog/benchmarks-2026-11/">The benchmark: 31 services&nbsp;→</a>
    <a class="home-news-link" href="/guide/changelog/v4.0.0">What's new&nbsp;→</a>
  </p>
  <DiscordNews />
  <PlumeNewsCard />
</template>
