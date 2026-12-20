<script setup lang="ts">
// /blog/<slug> (was main/blog_post*.html + reader.js). The Markdown arrives
// rendered from Flask; useArticle builds the table of contents, progress bar
// and copy buttons on top of it (shown by ArticleToc and ReadProgress).
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'
import { ApiError } from '@/api/client'
import { fetchBlogPost } from '@/api/blog'
import LoadState from '@/components/LoadState.vue'
import { useApi } from '@/composables/useApi'
import ArticleSkeleton from '@/components/reader/ArticleSkeleton.vue'
import ArticleToc from '@/components/reader/ArticleToc.vue'
import ReadProgress from '@/components/reader/ReadProgress.vue'
import { useArticle } from '@/composables/useArticle'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { blogCopy } from '@/content/blog'
import NotFoundView from '@/views/NotFoundView.vue'
import '@/styles/reader.css'
import { formatDateLong, isoDay } from '@/utils/format'

const route = useRoute()
const { lang, setLang } = useLang()
const copy = computed(() => blogCopy[lang.value].post)
const slug = computed(() => String(route.params.slug))

const post = useApi((signal) => fetchBlogPost(slug.value, signal), { watch: [slug, lang] })
const notFound = computed(() => post.error.value instanceof ApiError && post.error.value.status === 404)

const prose = ref<HTMLElement | null>(null)
const { toc, activeIndex, progress } = useArticle(
  prose,
  () => post.data.value?.contentHtml,
  computed(() => ({ copy: copy.value.copy, copied: copy.value.copied })),
)

const minutes = computed(() => Math.ceil((post.data.value?.words ?? 0) / 220))
const pageUrl = computed(() => `${location.origin}${route.path}`)
const share = computed(() => {
  const url = encodeURIComponent(pageUrl.value)
  const text = encodeURIComponent(post.data.value?.title ?? '')
  return [
    { label: 'X', href: `https://twitter.com/intent/tweet?url=${url}&text=${text}` },
    { label: 'LinkedIn', href: `https://www.linkedin.com/sharing/share-offsite/?url=${url}` },
    { label: 'Facebook', href: `https://www.facebook.com/sharer/sharer.php?u=${url}` },
  ]
})

usePageMeta(() => ({
  title: post.data.value?.title ?? 'Blog',
  description: post.data.value?.description || post.data.value?.title,
}))
</script>

<template>
  <NotFoundView v-if="notFound" kind="post" />
  <LoadState v-else :state="post">
    <template #skeleton><ArticleSkeleton /></template>
    <template #default="{ data }">
      <ReadProgress :value="progress" />

      <article class="article">
        <header class="article-head">
          <p class="reader-kicker">
            <RouterLink to="/blog/">Blog</RouterLink>
            <template v-if="data.category">
              / <RouterLink :to="`/blog/category/${data.category.slug}`">{{ data.category.name }}</RouterLink>
            </template>
          </p>
          <h1 class="reader-title">{{ data.title }}</h1>
          <p v-if="data.description" class="reader-lede">{{ data.description }}</p>
          <p class="reader-meta">
            <time :datetime="isoDay(data.createdAt)">{{ formatDateLong(data.createdAt, lang) }}</time>
            <span v-if="data.words">{{ copy.minRead(minutes) }}</span>
            <span>{{ copy.views(data.viewCount) }}</span>
            <a
              v-if="data.hasEs"
              :href="`/lang/${copy.otherLang.lang}?next=${encodeURIComponent(route.path)}`"
              :lang="copy.otherLang.lang"
              @click.prevent="setLang(copy.otherLang.lang)"
              >{{ copy.otherLang.label }}</a
            >
          </p>
        </header>

        <img
          v-if="data.coverUrl"
          :src="data.coverUrl"
          class="article-cover modal-image"
          data-modal-group="post-images"
          :alt="data.title"
        />

        <ArticleToc :toc="toc" :active-index="activeIndex" :label="copy.contents" />

        <!-- trusted HTML: rendered and escaped by Flask's render_markdown -->
        <div v-if="data.contentHtml" ref="prose" class="prose" v-html="data.contentHtml"></div>
        <div v-else class="prose">
          <p class="reader-empty">{{ copy.noContent }}</p>
        </div>

        <section v-if="data.images.length" class="article-gallery">
          <h2 class="reader-section-title">{{ copy.images }}</h2>
          <div class="article-gallery-grid">
            <img
              v-for="(src, i) in data.images"
              :key="src"
              :src="src"
              :alt="copy.image(i + 1)"
              class="modal-image"
              data-modal-group="post-images"
              loading="lazy"
            />
          </div>
        </section>

        <div class="article-foot">
          <div class="article-share">
            <span class="reader-section-title">{{ copy.share }}</span>
            <a
              v-for="s in share"
              :key="s.label"
              :href="s.href"
              class="reader-chip"
              target="_blank"
              rel="noopener noreferrer"
              >{{ s.label }}</a
            >
          </div>
          <RouterLink to="/blog/" class="reader-chip">{{ copy.allPosts }}</RouterLink>
        </div>
      </article>
    </template>
  </LoadState>
</template>
