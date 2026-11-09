<script setup lang="ts">
// The wall behind the hero of the front page: SQL files, and the JSON they answer
// with, open in PlumeSQL. The pictures are made by tools/hero_shots.mjs.
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useData } from 'vitepress'

const { isDark } = useData()
const ROWS = 6, STRIPS = 3

const strips = ref<string[]>([])
const on = ref(false)
const still = ref(false)
const box = ref<HTMLElement>()
let watcher: IntersectionObserver | undefined, timer: ReturnType<typeof setTimeout> | undefined

// Only the pictures for the look that is on are asked for, and shown when all are here.
async function hang() {
  const look = isDark.value ? 'dark' : 'light'
  const urls = Array.from({ length: STRIPS }, (_, i) => `/hero/${look}-${i + 1}.webp`)
  try {
    await Promise.all(urls.map(src => { const img = new Image(); img.src = src; return img.decode() }))
  } catch { return }
  if (look !== (isDark.value ? 'dark' : 'light')) return
  strips.value = urls
  on.value = true
}

// After the page has loaded, so that opening it does not wait for this.
function start() {
  timer = setTimeout(() => {
    hang()
    watch(isDark, hang)
    if (!box.value) return
    watcher = new IntersectionObserver(e => { still.value = !e[e.length - 1].isIntersecting })
    watcher.observe(box.value)
  }, 400)
}
onMounted(() => {
  if ((navigator as any).connection?.saveData) return
  if (document.readyState === 'complete') start()
  else addEventListener('load', start, { once: true })
})
onBeforeUnmount(() => { clearTimeout(timer); watcher?.disconnect(); removeEventListener('load', start) })
</script>

<template>
  <div ref="box" class="hero-back" :class="{ on, still }" aria-hidden="true">
    <div v-if="strips.length" class="plane">
      <i v-for="n in ROWS" :key="n" :style="{ backgroundImage: `url(${strips[(n - 1) % STRIPS]})` }" />
    </div>
  </div>
</template>

<style scoped>
.hero-back {
  --strip: 1960px; /* five windows, 502 by 280 each, at 78% */
  position: absolute; z-index: -1; inset: calc(-1 * var(--vp-nav-height)) 0 auto; height: 960px; overflow: hidden;
  pointer-events: none; opacity: 0; transition: opacity 1.6s ease;
  -webkit-mask-image: linear-gradient(#000 50%, transparent); mask-image: linear-gradient(#000 50%, transparent);
}
.hero-back.on { opacity: 0.55; }
:global(.dark .hero-back.on) { opacity: 0.5; }
/* Calm behind the words, and under the menu */
.hero-back::after {
  content: ''; position: absolute; inset: 0;
  background:
    linear-gradient(var(--vp-c-bg) 40px, transparent 110px),
    radial-gradient(ellipse 560px 330px at calc(50% - 310px) 310px, var(--vp-c-bg) 55%, transparent 100%);
}
.plane { position: absolute; left: -25%; width: 150%; top: -150px; transform: perspective(1400px) rotateX(24deg) rotateZ(-9deg); }
.plane i { display: block; height: 219px; margin-bottom: 18px; width: calc(100% + var(--strip)); background: 0 0 / var(--strip) 219px repeat-x; animation: wall 170s linear infinite; will-change: transform; }
.plane i:nth-child(2) { animation-duration: 210s; animation-direction: reverse; background-position-x: -620px; }
.plane i:nth-child(3) { animation-duration: 150s; background-position-x: -1130px; }
.plane i:nth-child(4) { animation-duration: 190s; animation-direction: reverse; background-position-x: -1390px; }
.plane i:nth-child(5) { animation-duration: 230s; background-position-x: -270px; }
.plane i:nth-child(6) { animation-duration: 160s; animation-direction: reverse; background-position-x: -870px; }
.still .plane i { animation-play-state: paused; }
@keyframes wall { to { transform: translateX(calc(-1 * var(--strip))); } }

@media (max-width: 959px) {
  .hero-back { --strip: 1500px; }
  .plane i { height: 168px; background-size: var(--strip) 168px; }
  .hero-back::after { background: linear-gradient(var(--vp-c-bg) 40px, transparent 100px), radial-gradient(ellipse 110% 300px at 50% 530px, var(--vp-c-bg) 60%, transparent 100%); }
}
@media (prefers-reduced-motion: reduce) { .plane i { animation: none; } }
</style>
