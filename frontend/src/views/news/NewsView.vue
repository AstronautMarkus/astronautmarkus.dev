<script setup lang="ts">
// /news (was main/news*.html + _news_update.html). The header and project
// write-ups render at once; the update log waits on the API behind a skeleton.
import { computed, nextTick, watch } from 'vue'
import { useRoute } from 'vue-router'
import { fetchNews } from '@/api/pages'
import LoadState from '@/components/LoadState.vue'
import { SkeletonLine, SkeletonText } from '@/components/skeleton'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { newsCopy } from '@/content/news'
import { icon } from '@/utils/assets'
import '@/styles/reader.css'
import '@/styles/pages/home.css'
import '@/styles/pages/news.css'
import NewsProjectCard from './NewsProjectCard.vue'

const route = useRoute()
const { lang } = useLang()
const copy = computed(() => newsCopy[lang.value])
const news = useApi(fetchNews, { watch: [lang] })

// Links like /news#v3-00 (from the home page) point at updates that only exist
// once the API answers, so the jump waits for them.
watch(
  () => news.data.value,
  async (data) => {
    if (!data || !route.hash) return
    await nextTick()
    document.getElementById(decodeURIComponent(route.hash.slice(1)))?.scrollIntoView()
  },
)

usePageMeta(() => ({ title: copy.value.title, description: copy.value.description }))
</script>

<template>
  <header class="news-head">
    <p class="reader-kicker">{{ copy.kicker }}</p>
    <h1 class="reader-title">{{ copy.title }}</h1>
    <p class="reader-lede">{{ copy.lede }}</p>
    <p class="reader-hero-note">{{ copy.note }}</p>
    <nav class="reader-actions news-jump" :aria-label="copy.title">
      <a href="#updates" class="reader-chip reader-chip--primary">{{ copy.updates }}</a>
      <a v-for="u in news.data.value?.updates ?? []" :key="u.id" :href="`#${u.id}`" class="reader-chip">{{
        u.version
      }}</a>
      <a href="#projects" class="reader-chip reader-chip--primary">{{ copy.projects }}</a>
      <a v-for="p in copy.items" :key="p.anchor" :href="`#${p.anchor}`" class="reader-chip">{{ p.name }}</a>
    </nav>
  </header>

  <section id="updates" class="news-section">
    <h2 class="news-section-title">{{ copy.updatesTitle }}</h2>
    <p class="news-section-note">{{ copy.updatesNote }}</p>
    <LoadState :state="news">
      <template #skeleton>
        <article v-for="n in 2" :key="n" class="news-entry" aria-hidden="true">
          <SkeletonLine title width="45%" />
          <SkeletonText :lines="2" last-width="70%" />
          <SkeletonText :lines="5" last-width="85%" />
        </article>
      </template>
      <template #default="{ data }">
        <article v-for="(u, i) in data.updates" :id="u.id" :key="u.id" class="news-entry">
          <h2 class="news-version">
            <img :src="icon(u.icon)" alt="" class="nav-icon" />
            AstronautMarkusDev {{ u.version }}
            <span v-if="i === 0" class="news-latest">{{ copy.latest }}</span>
          </h2>
          <p class="news-intro">{{ u.intro }}</p>
          <ul class="news-changes">
            <li v-for="(change, c) in u.changes" :key="c">
              <span class="alert-tag" :class="change.tagClass">{{ change.tagLabel }}</span><span>{{ change.text }}</span>
            </li>
          </ul>
        </article>
      </template>
    </LoadState>
  </section>

  <section id="projects" class="news-section">
    <h2 class="news-section-title">{{ copy.projectsTitle }}</h2>
    <p class="news-section-note">{{ copy.projectsNote }}</p>
    <NewsProjectCard
      v-for="p in copy.items"
      :key="p.anchor"
      :project="p"
      :copy="copy"
      :media="news.data.value?.media ?? null"
    />
  </section>
</template>
