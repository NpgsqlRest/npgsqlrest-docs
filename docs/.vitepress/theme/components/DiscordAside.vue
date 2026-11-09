<script setup lang="ts">
import { DISCORD_URL, DISCORD_ICON_PATH } from '../data/discord'

// Compact Discord link in the doc aside, under "On this page" and above the
// PlumeSQL card (desktop only, like PlumeAside: narrower screens get
// DiscordNews at the end of the page instead).
</script>

<template>
  <div class="discord-aside">
    <p class="discord-aside-title">
      <svg class="discord-icon" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path :d="DISCORD_ICON_PATH" /></svg>
      <a :href="DISCORD_URL" target="_blank" rel="noopener">NpgsqlRest on Discord</a>
    </p>
    <p class="discord-aside-text">Questions, ideas, what you built, and the release news.</p>
    <a class="discord-aside-link" :href="DISCORD_URL" target="_blank" rel="noopener">Join us on Discord&nbsp;→</a>
  </div>
</template>

<style scoped>
.discord-aside {
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid var(--vp-c-divider);
}

.discord-aside-title {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  margin: 0 0 0.25rem;
  font-size: 13px;
  font-weight: 700;
  line-height: 1.5;
}

.discord-aside-title a {
  color: var(--vp-c-text-1);
  text-decoration: none;
  transition: color 0.2s;
}

.discord-aside-title a:hover {
  color: var(--vp-c-accent-1);
}

.discord-aside-text {
  margin: 0 0 0.35rem;
  font-size: 12px;
  line-height: 1.5;
  color: var(--vp-c-text-2);
}

.discord-aside-link {
  font-size: 12px;
  font-weight: 600;
  color: var(--vp-c-accent-1);
  text-decoration: none;
}

.discord-aside-link:hover {
  text-decoration: underline;
}
</style>
