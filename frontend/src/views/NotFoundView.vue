<script setup lang="ts">
// The 404 window: the catch-all route, and also what the blog post, blog
// category and portfolio project views show when the API answers 404
// (`kind` tailors the copy and the main way out).
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRoute, useRouter } from 'vue-router'
import { usePageMeta } from '@/composables/usePageMeta'
import { icon, staticUrl } from '@/utils/assets'
import '@/styles/pages/not_found.css'

const props = withDefaults(defineProps<{ kind?: 'page' | 'post' | 'project' | 'category' }>(), { kind: 'page' })

const { t } = useI18n()
const route = useRoute()
const router = useRouter()

const title = computed(() => (props.kind === 'page' ? t('notFound.title') : t(`notFound.${props.kind}.title`)))
const body = computed(() => (props.kind === 'page' ? t('notFound.body') : t(`notFound.${props.kind}.body`)))

// the way out that fits what was missing: the list it came from
const listLink = computed(() => {
  if (props.kind === 'post' || props.kind === 'category') return { to: '/blog/', label: t(`notFound.${props.kind}.action`) }
  if (props.kind === 'project') return { to: '/portfolio/', label: t('notFound.project.action') }
  return null
})

const triedPath = computed(() => {
  try {
    return decodeURI(route.fullPath)
  } catch {
    return route.fullPath
  }
})

// only offer "go back" when the previous entry is a page of this site
const canGoBack = typeof history !== 'undefined' && Boolean((history.state as { back?: string } | null)?.back)

const suggestions = [
  { to: '/about-me', icon: 'vcard.svg', label: 'nav.about' },
  { to: '/portfolio/', icon: 'briefcase.svg', label: 'nav.portfolio' },
  { to: '/blog/', icon: 'newspaper.svg', label: 'nav.blog' },
  { to: '/gallery/', icon: 'photos.svg', label: 'nav.gallery' },
  { to: '/guestbook', icon: 'book_open.svg', label: 'nav.guestbook' },
  { to: '/contact', icon: 'email.svg', label: 'nav.contact' },
] as const

usePageMeta(() => ({ title: title.value }))
</script>

<template>
  <section class="nf" aria-labelledby="nf-title">
    <div class="nf-titlebar">
      <img :src="icon('computer_error.svg')" alt="" class="nav-icon" />
      <span>Error 404</span>
      <span class="nf-lights" aria-hidden="true"><i></i><i></i><i></i></span>
    </div>

    <div class="nf-sky">
      <div class="nf-hero" aria-hidden="true">
        <img :src="staticUrl('images/tux-240.webp')" alt="" class="nf-tux" width="120" height="120" />
        <span class="nf-code">404</span>
      </div>

      <h1 id="nf-title" class="nf-title">{{ title }}</h1>
      <p class="nf-lead">{{ body }}</p>
      <p v-if="kind === 'page'" class="nf-reasons">{{ t('notFound.reasons') }}</p>

      <p class="nf-path">
        {{ t('notFound.tried') }}: <code>{{ triedPath }}</code>
      </p>

      <div class="nf-actions">
        <RouterLink to="/" class="aero-btn aero-btn--green"
          ><img :src="icon('house.svg')" alt="" class="nav-icon" />{{ t('notFound.home') }}</RouterLink
        >
        <RouterLink v-if="listLink" :to="listLink.to" class="aero-btn aero-btn--blue"
          ><img :src="icon('newspaper.svg')" alt="" class="nav-icon" />{{ listLink.label }}</RouterLink
        >
        <button v-if="canGoBack" type="button" class="aero-btn" @click="router.back()">
          &larr; {{ t('notFound.goBack') }}
        </button>
      </div>
    </div>

    <nav class="nf-suggest" :aria-label="t('notFound.suggest')">
      <p class="nf-suggest-title">{{ t('notFound.suggest') }}</p>
      <ul>
        <li v-for="s in suggestions" :key="s.to">
          <RouterLink :to="s.to"><img :src="icon(s.icon)" alt="" class="nav-icon" />{{ t(s.label) }}</RouterLink>
        </li>
      </ul>
    </nav>
  </section>
</template>
