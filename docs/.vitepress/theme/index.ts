import DefaultTheme from 'vitepress/theme'
import './custom.css'
import { h, nextTick, watch } from 'vue'
import { useData, useRoute } from 'vitepress'
import type { Theme } from 'vitepress'
import { createMermaidRenderer } from 'vitepress-mermaid-renderer'
import Chatbot from './components/Chatbot.vue'
import BlogSidebar from './components/BlogSidebar.vue'
import BlogNav from './components/BlogNav.vue'
import GiscusComments from './components/GiscusComments.vue'
import CommentsOutlineLink from './components/CommentsOutlineLink.vue'
import SponsorFooter from './components/SponsorFooter.vue'
import HeroTerminal from './components/HeroTerminal.vue'
import HomeNews from './components/HomeNews.vue'
import SqlFileShowcase from './components/SqlFileShowcase.vue'
import FunctionShowcase from './components/FunctionShowcase.vue'
import SlideDeck from './components/SlideDeck.vue'
import GitHubStars from './components/GitHubStars.vue'
import BenchChart from './components/BenchChart.vue'
import BenchFilter from './components/BenchFilter.vue'
import BenchExplorer from './components/BenchExplorer.vue'
import BenchCompare from './components/BenchCompare.vue'
import BenchDuel from './components/BenchDuel.vue'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    // Register global components that can be used in markdown
    app.component('BlogNav', BlogNav)
    app.component('SqlFileShowcase', SqlFileShowcase)
    app.component('FunctionShowcase', FunctionShowcase)
    app.component('SlideDeck', SlideDeck)
    app.component('BenchChart', BenchChart)
    app.component('BenchFilter', BenchFilter)
    app.component('BenchExplorer', BenchExplorer)
    app.component('BenchCompare', BenchCompare)
    app.component('BenchDuel', BenchDuel)
  },
  Layout() {
    const { frontmatter, isDark } = useData()
    const route = useRoute()
    const isBlogPage = route.path.startsWith('/blog/')
    const isDocPage = /^\/(annotations|changelog|config|examples|guide|reference|blog)\//.test(route.path)

    const initMermaid = () => {
      createMermaidRenderer({
        theme: isDark.value ? 'dark' : 'default',
      })
    }

    // Initial mermaid setup
    nextTick(() => initMermaid())

    // On theme change, re-render mermaid charts
    watch(
      () => isDark.value,
      () => {
        initMermaid()
      }
    )

    return h(DefaultTheme.Layout, null, {
      'nav-bar-content-after': () => h(GitHubStars),
      'home-hero-image': () => frontmatter.value.layout === 'home' ? h(HeroTerminal) : null,
      'home-features-before': () => frontmatter.value.layout === 'home' ? h(HomeNews) : null,
      'layout-bottom': () => frontmatter.value.layout === 'home' ? h(Chatbot) : null,
      'aside-outline-after': () => isBlogPage
        ? [h(CommentsOutlineLink), h(BlogSidebar)]
        : isDocPage ? h(CommentsOutlineLink) : null,
      'doc-after': () => isDocPage ? [h(GiscusComments), h(SponsorFooter)] : null
    })
  }
}