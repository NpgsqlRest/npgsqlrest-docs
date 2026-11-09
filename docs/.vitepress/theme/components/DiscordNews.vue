<script setup lang="ts">
import { DISCORD_URL, DISCORD_ICON_PATH } from '../data/discord'

// NpgsqlRest's Discord server in the news strip: on the home page above the
// PlumeSQL card (HomeNews), and at the end of doc pages above its copy there,
// where the aside (with DiscordAside) is not visible. One slim line, read like
// the aside's: Discord's mark leads instead of a third News badge.
</script>

<template>
  <p class="home-news home-news-stacked discord-news">
    <a class="discord-news-title" :href="DISCORD_URL" target="_blank" rel="noopener">
      <svg class="discord-icon" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path :d="DISCORD_ICON_PATH" /></svg>
      <strong>NpgsqlRest on Discord</strong>
    </a>
    <span class="discord-news-text">Questions, ideas, what you built, and the release news.</span>
    <a class="home-news-link" :href="DISCORD_URL" target="_blank" rel="noopener">Join us on Discord&nbsp;→</a>
  </p>
</template>
