<script setup lang="ts">
// /blog/ and /blog/category/<slug> (was main/blog_list*.html). Search, filters
// (?cat, ?tag) and page live in the URL, so every state can be linked and the
// back button works. The hero and toolbar stay put; only the list skeletons.
import { computed, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ApiError } from '@/api/client'
import { fetchBlogList } from '@/api/blog'
import EmptyState from '@/components/EmptyState.vue'
import LoadState from '@/components/LoadState.vue'
import ReaderPager from '@/components/reader/ReaderPager.vue'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { blogCopy } from '@/content/blog'
import NotFoundView from '@/views/NotFoundView.vue'
import '@/styles/reader.css'
import { icon } from '@/utils/assets'
import { formatDate, formatDateLong, isoDay, truncate } from '@/utils/format'
import BlogListSkeleton from './BlogListSkeleton.vue'

const route = useRoute()
const router = useRouter()
const { lang } = useLang()
const copy = computed(() => blogCopy[lang.value].list)

const num = (v: unknown): number | undefined => {
  const n = Number(Array.isArray(v) ? v[0] : v)
  return Number.isInteger(n) && n > 0 ? n : undefined
}
const str = (v: unknown): string => String((Array.isArray(v) ? v[0] : v) ?? '').trim()

const query = computed(() => ({
  page: num(route.query.page),
  q: str(route.query.q) || undefined,
  cat: num(route.query.cat),
  tag: num(route.query.tag),
  category: typeof route.params.slug === 'string' ? route.params.slug : undefined,
}))

const list = useApi((signal) => fetchBlogList(query.value, signal), {
  watch: [query, lang],
})
const notFound = computed(() => list.error.value instanceof ApiError && list.error.value.status === 404)

// The hero, stats and chips come from the last answer, so they don't blink
// while a new page or filter loads.
const data = computed(() => list.data.value)
const reloading = computed(() => list.loading.value && list.showSkeleton.value)

const search = ref(str(route.query.q))
watch(
  () => route.query.q,
  (q) => (search.value = str(q)),
)

function submitSearch(): void {
  const q = search.value.trim().slice(0, 100)
  void router.push({ path: route.path, query: q ? { q } : {} })
}

const rssUrl = computed(() => (lang.value === 'en' ? '/blog/rss.xml' : `/blog/rss.xml?lang=${lang.value}`))

usePageMeta(() => ({
  title: data.value?.category ? `Blog · ${data.value.category.name}` : 'Blog',
  description: copy.value.metaDescription,
}))
</script>

<template>
  <NotFoundView v-if="notFound" kind="category" />
  <template v-else>
    <header class="reader-hero">
      <div class="reader-hero-text">
        <p class="reader-kicker">
          <RouterLink v-if="data?.category" to="/blog/">Blog</RouterLink>
          <template v-else>{{ copy.kicker }}</template>
        </p>
        <h1 class="reader-title">{{ data?.category?.name ?? copy.title }}</h1>
        <p class="reader-lede">{{ copy.lede }}</p>
        <p class="reader-hero-note">{{ copy.note }}</p>
        <div class="reader-actions">
          <a :href="rssUrl" class="reader-chip reader-chip--primary" type="application/rss+xml"
            ><img :src="icon('rss.svg')" alt="" class="nav-icon" />{{ copy.rss }}</a
          >
        </div>
      </div>
      <dl v-if="data?.stats.totalPosts" class="reader-stats">
        <div>
          <dt>{{ copy.statPosts }}</dt>
          <dd>{{ data.stats.totalPosts }}</dd>
        </div>
        <div>
          <dt>{{ copy.statCategories }}</dt>
          <dd>{{ data.categories.length }}</dd>
        </div>
        <div v-if="data.stats.latestPostAt">
          <dt>{{ copy.statLatest }}</dt>
          <dd class="reader-stat-small">
            <time :datetime="isoDay(data.stats.latestPostAt)">{{ formatDate(data.stats.latestPostAt, lang) }}</time>
          </dd>
        </div>
      </dl>
    </header>

    <div class="reader-toolbar">
      <form class="reader-search" role="search" @submit.prevent="submitSearch">
        <input v-model="search" type="search" name="q" :placeholder="copy.searchPlaceholder" :aria-label="copy.searchPlaceholder" />
        <button type="submit">{{ copy.searchButton }}</button>
      </form>
      <p v-if="data?.search" class="reader-meta reader-count">
        <span>{{ copy.results(data.pagination.total, data.search) }}</span>
        <RouterLink :to="route.path">{{ copy.clear }}</RouterLink>
      </p>
    </div>

    <nav v-if="data?.categories.length" class="reader-chips" :aria-label="copy.categories">
      <RouterLink to="/blog/" class="reader-chip" :aria-current="!data.currentCat ? 'page' : undefined">{{
        copy.allPosts
      }}</RouterLink>
      <RouterLink
        v-for="cat in data.categories"
        :key="cat.id"
        :to="`/blog/category/${cat.slug}`"
        class="reader-chip"
        :aria-current="data.currentCat === cat.id ? 'page' : undefined"
        >{{ cat.name }}</RouterLink
      >
    </nav>

    <BlogListSkeleton v-if="reloading" :lead="!query.page || query.page === 1" />
    <LoadState v-else :state="list">
      <template #skeleton><BlogListSkeleton :lead="!query.page || query.page === 1" /></template>
      <template #default="{ data: page }">
        <template v-if="page.posts.length">
          <ol class="reader-list">
            <li
              v-for="(post, i) in page.posts"
              :key="post.slug"
              class="reader-item"
              :class="{ 'reader-item--lead': i === 0 && page.pagination.page === 1 }"
            >
              <RouterLink :to="`/blog/${post.slug}`" class="reader-item-body">
                <img
                  v-if="post.coverUrl"
                  :src="post.coverUrl"
                  class="reader-item-cover"
                  alt=""
                  :loading="i === 0 && page.pagination.page === 1 ? undefined : 'lazy'"
                />
                <span v-else class="reader-item-cover reader-item-cover--empty" aria-hidden="true"></span>
                <div class="reader-item-text">
                  <p class="reader-meta">
                    <time :datetime="isoDay(post.createdAt)">{{ formatDateLong(post.createdAt, lang) }}</time>
                    <span v-if="post.category">{{ post.category.name }}</span>
                  </p>
                  <h2 class="reader-item-title">{{ post.title }}</h2>
                  <p v-if="post.description" class="reader-item-excerpt">
                    {{ truncate(post.description, i === 0 && page.pagination.page === 1 ? 260 : 140) }}
                  </p>
                </div>
              </RouterLink>
            </li>
          </ol>
          <ReaderPager :pagination="page.pagination" :label="copy.pagination" :newer="copy.newer" :older="copy.older" />
        </template>
        <EmptyState v-else icon="newspaper.svg" :title="page.search ? copy.noMatch(page.search) : copy.empty" />
      </template>
    </LoadState>
  </template>
</template>
