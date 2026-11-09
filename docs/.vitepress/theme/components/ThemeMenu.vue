<script setup lang="ts">
// The menu of colors itself is outside of Vue (public/themes/theme.js). This puts it
// in the header, tells VitePress whether the colors are dark, and asks for the
// diagrams to be drawn again.
import { onBeforeUnmount, onMounted } from 'vue'
import { useData } from 'vitepress'

const props = defineProps<{ redraw: () => void }>()
const { isDark } = useData()

const colors = () => (window as any).plumeTheme
const now = () => JSON.stringify(colors()?.kept()?.on ? colors().kept().set : '')
let drawn = ''

function follow() {
  if (!colors()) return
  const dark = colors().look() === 'dark', changed = now() !== drawn
  drawn = now()
  // From dark to light or back, the diagrams are drawn again without being asked
  // (theme/index.ts); asking too would draw them twice at once.
  if (isDark.value !== dark) isDark.value = dark
  else if (changed) props.redraw()
}

onMounted(() => {
  drawn = now()
  addEventListener('plume-theme', follow)
  customElements.whenDefined('theme-menu').then(follow)
})
onBeforeUnmount(() => removeEventListener('plume-theme', follow))
</script>

<template>
  <component :is="'theme-menu'" />
</template>
