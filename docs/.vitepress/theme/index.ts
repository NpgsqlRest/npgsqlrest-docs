import DefaultTheme from 'vitepress/theme'
import './custom.css'
import './themed.css'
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
import PlumeAside from './components/PlumeAside.vue'
import DiscordAside from './components/DiscordAside.vue'
import DiscordNews from './components/DiscordNews.vue'
import PlumeNewsCard from './components/PlumeNewsCard.vue'
import SqlFileShowcase from './components/SqlFileShowcase.vue'
import FunctionShowcase from './components/FunctionShowcase.vue'
import SlideDeck from './components/SlideDeck.vue'
import GitHubStars from './components/GitHubStars.vue'
import ThemeMenu from './components/ThemeMenu.vue'
import HeroBackground from './components/HeroBackground.vue'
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

    // A diagram in the colors of the theme that is on, if one is.
    const themedDiagrams = () => {
      const kept = typeof window === 'undefined' ? null : (window as any).plumeTheme?.kept()
      if (!kept?.on) return null
      const t = kept.set
      return {
        theme: 'base' as const,
        themeVariables: {
          darkMode: kept.base === 'dark', background: t.bg, primaryColor: t.panel, primaryTextColor: t.text, primaryBorderColor: t.accent,
          secondaryColor: t.bg, secondaryTextColor: t.text, secondaryBorderColor: t.border, tertiaryColor: t.bg, tertiaryTextColor: t.text, tertiaryBorderColor: t.border,
          lineColor: t.soft, textColor: t.text, noteBkgColor: t.panel, noteTextColor: t.text, noteBorderColor: t.warm, edgeLabelBackground: t.panel
        }
      }
    }

    const initMermaid = () => {
      createMermaidRenderer({
        // The renderer keeps what it is not told again, so the variables are always said.
        ...(themedDiagrams() ?? { theme: isDark.value ? 'dark' : 'default', themeVariables: {} }),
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
      'nav-bar-content-after': () => [h(ThemeMenu, { redraw: initMermaid }), h(GitHubStars)],
      'home-hero-before': () => frontmatter.value.layout === 'home' ? h(HeroBackground) : null,
      'home-hero-image': () => frontmatter.value.layout === 'home' ? h(HeroTerminal) : null,
      'home-features-before': () => frontmatter.value.layout === 'home' ? h(HomeNews) : null,
      'layout-bottom': () => frontmatter.value.layout === 'home' ? h(Chatbot) : null,
      'aside-outline-after': () => isBlogPage
        ? [h(CommentsOutlineLink), h(DiscordAside), h(PlumeAside), h(BlogSidebar)]
        : isDocPage ? [h(CommentsOutlineLink), h(DiscordAside), h(PlumeAside)] : null,
      // Discord and PlumeSQL news at the end of the page, in one of two places by CSS:
      // below 1280px (aside hidden) or on a page with no aside, right after the content,
      // in place of the aside; from 1280px, also in the footer, under the comments.
      // Only one of the two copies is ever visible.
      'doc-after': () => {
        if (!isDocPage) return null
        const noAside = frontmatter.value.aside === false
        return [
          h('div', {
            class: ['plume-doc-bottom', { 'plume-doc-bottom-always': noAside }]
          }, [h(DiscordNews), h(PlumeNewsCard)]),
          h(GiscusComments),
          noAside ? null : h('div', { class: 'plume-doc-footer' }, [h(DiscordNews), h(PlumeNewsCard)]),
          h(SponsorFooter)
        ]
      }
    })
  }
}