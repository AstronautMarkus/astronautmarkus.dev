<script setup lang="ts">
// /videos/ (was main/videos*.html): the newest upload featured, the rest in a grid.
import { computed } from 'vue'
import { fetchVideos } from '@/api/pages'
import type { YoutubeVideo } from '@/api/types'
import EmptyState from '@/components/EmptyState.vue'
import LoadState from '@/components/LoadState.vue'
import { SkeletonLine, SkeletonText } from '@/components/skeleton'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { icon } from '@/utils/assets'
import { formatDate, formatNumber } from '@/utils/format'
import '@/styles/pages/home.css'
import '@/styles/pages/videos.css'

const COPY = {
  en: {
    description: 'Latest videos from the AstronautMarkusDev YouTube channel.',
    intro: 'Projects, setups, and experiments from my YouTube channel. Updated automatically.',
    visit: 'Visit channel',
    latest: 'Latest video',
    badge: 'New',
    more: 'More videos',
    views: 'views',
    empty: 'No videos yet. Check back soon.',
  },
  es: {
    description: 'Últimos videos del canal de YouTube AstronautMarkusDev.',
    intro: 'Proyectos, setups y experimentos de mi canal de YouTube. Se actualiza automáticamente.',
    visit: 'Visitar canal',
    latest: 'Último video',
    badge: 'Nuevo',
    more: 'Más videos',
    views: 'vistas',
    empty: 'Aún no hay videos. Vuelve pronto.',
  },
}
const CHANNEL_URL = 'https://www.youtube.com/@astronautmarkusdev'

const { lang } = useLang()
const copy = computed(() => COPY[lang.value])
const videos = useApi(fetchVideos, { watch: [lang] })

const meta = (v: YoutubeVideo): string =>
  `${formatDate(v.publishedAt, lang.value)} · ${formatNumber(v.viewCount, lang.value)} ${copy.value.views}`

usePageMeta(() => ({ title: 'Videos', description: copy.value.description }))
</script>

<template>
  <section class="welcome-card">
    <div class="card-header videos-banner-title">
      <img :src="icon('rocket.svg')" class="icon" alt="" />
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> Videos
    </div>
    <div class="card-body videos-banner-body">
      <div class="videos-banner-intro">{{ copy.intro }}</div>
      <a class="videos-btn" :href="videos.data.value?.channelUrl ?? CHANNEL_URL" target="_blank" rel="noopener">
        <img :src="icon('external.svg')" alt="" class="nav-icon" /> {{ copy.visit }}
      </a>
    </div>
  </section>

  <LoadState :state="videos">
    <template #skeleton>
      <div aria-hidden="true">
        <section class="welcome-card">
          <div class="card-header"><SkeletonLine width="110px" /></div>
          <div class="video-featured">
            <span class="skeleton video-thumb" style="aspect-ratio: 16 / 9; background: var(--mac-grey-1)"></span>
            <span class="video-featured-info">
              <SkeletonLine width="50px" />
              <SkeletonLine title width="80%" />
              <SkeletonLine width="45%" />
              <SkeletonText :lines="3" />
            </span>
          </div>
        </section>
        <section class="welcome-card">
          <div class="card-header"><SkeletonLine width="100px" /></div>
          <div class="video-grid">
            <div v-for="n in 6" :key="n" class="video-card">
              <span class="skeleton video-thumb" style="aspect-ratio: 16 / 9; background: var(--mac-grey-1)"></span>
              <SkeletonLine width="85%" />
              <SkeletonLine width="55%" />
            </div>
          </div>
        </section>
      </div>
    </template>
    <template #default="{ data }">
      <template v-if="data.videos.length">
        <section class="welcome-card">
          <div class="card-header">
            <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> {{ copy.latest }}
          </div>
          <a class="video-featured" :href="data.videos[0]!.url" target="_blank" rel="noopener">
            <span class="video-thumb">
              <img :src="data.videos[0]!.thumbnailUrl" :alt="data.videos[0]!.title" />
              <span class="video-play"></span>
            </span>
            <span class="video-featured-info">
              <span class="video-badge">{{ copy.badge }}</span>
              <span class="video-title">{{ data.videos[0]!.title }}</span>
              <span class="video-meta">{{ meta(data.videos[0]!) }}</span>
              <span v-if="data.videos[0]!.description" class="video-featured-desc">{{
                data.videos[0]!.description
              }}</span>
            </span>
          </a>
        </section>

        <section v-if="data.videos.length > 1" class="welcome-card">
          <div class="card-header">
            <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> {{ copy.more }}
          </div>
          <div class="video-grid">
            <a
              v-for="video in data.videos.slice(1)"
              :key="video.id"
              class="video-card"
              :href="video.url"
              target="_blank"
              rel="noopener"
            >
              <span class="video-thumb">
                <img :src="video.thumbnailUrl" alt="" loading="lazy" />
                <span class="video-play"></span>
              </span>
              <span class="video-title">{{ video.title }}</span>
              <span class="video-meta">{{ meta(video) }}</span>
            </a>
          </div>
        </section>
      </template>
      <section v-else class="welcome-card">
        <EmptyState icon="rocket.svg" :title="copy.empty" />
      </section>
    </template>
  </LoadState>
</template>
