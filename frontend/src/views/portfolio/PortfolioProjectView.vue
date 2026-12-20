<script setup lang="ts">
// /portfolio/<slug> (was main/portfolio_detail*.html + reader.js). Old numeric
// links (/portfolio/12) still work: the API finds the project by id and the
// address bar is corrected to its slug.
import { computed, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ApiError } from '@/api/client'
import { fetchProject } from '@/api/portfolio'
import LoadState from '@/components/LoadState.vue'
import ProjectBadges from '@/components/portfolio/ProjectBadges.vue'
import ProjectFacts from '@/components/portfolio/ProjectFacts.vue'
import ProjectTags from '@/components/portfolio/ProjectTags.vue'
import ArticleSkeleton from '@/components/reader/ArticleSkeleton.vue'
import ArticleToc from '@/components/reader/ArticleToc.vue'
import ReadProgress from '@/components/reader/ReadProgress.vue'
import { useApi } from '@/composables/useApi'
import { useArticle } from '@/composables/useArticle'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { portfolioCopy } from '@/content/portfolio'
import NotFoundView from '@/views/NotFoundView.vue'
import { icon } from '@/utils/assets'
import { formatDateLong, isoDay } from '@/utils/format'
import '@/styles/reader.css'

const route = useRoute()
const router = useRouter()
const { lang, setLang } = useLang()
const copy = computed(() => portfolioCopy[lang.value])
const slug = computed(() => String(route.params.slug))

// What to fetch. Swapping an old id for the slug in the address bar is the
// same project, so that change alone doesn't fetch it again.
const requested = ref(slug.value)
const project = useApi((signal) => fetchProject(requested.value, signal), { watch: [requested, lang] })
watch(slug, (next) => {
  if (next !== project.data.value?.slug) requested.value = next
})
const notFound = computed(() => project.error.value instanceof ApiError && project.error.value.status === 404)

watch(
  () => project.data.value?.slug,
  (canonical) => {
    if (canonical && canonical !== slug.value) void router.replace({ path: `/portfolio/${canonical}`, hash: route.hash })
  },
)

const prose = ref<HTMLElement | null>(null)
const { toc, activeIndex, progress } = useArticle(
  prose,
  () => project.data.value?.contentHtml,
  computed(() => ({ copy: copy.value.project.copy, copied: copy.value.project.copied })),
)

usePageMeta(() => ({
  title: project.data.value?.title ?? copy.value.list.title,
  description: project.data.value?.description || project.data.value?.title,
}))
</script>

<template>
  <NotFoundView v-if="notFound" kind="project" />
  <LoadState v-else :state="project">
    <template #skeleton><ArticleSkeleton /></template>
    <template #default="{ data }">
      <ReadProgress :value="progress" />

      <article class="article">
        <header class="article-head">
          <p class="reader-kicker">
            <RouterLink to="/portfolio/">{{ copy.project.kicker }}</RouterLink>
          </p>
          <h1 class="reader-title">{{ data.title }}</h1>
          <p v-if="data.description" class="reader-lede">{{ data.description }}</p>
          <ProjectBadges :project="data" :featured-label="copy.featured" />
          <ProjectFacts :project="data" :lang="lang" :labels="copy" />
          <ProjectTags :tags="data.tags" />
          <div v-if="data.projectUrl || data.githubRepoUrl" class="reader-actions">
            <a
              v-if="data.projectUrl"
              :href="data.projectUrl"
              class="reader-chip reader-chip--primary"
              target="_blank"
              rel="noopener noreferrer"
              ><img :src="icon('rocket.svg')" alt="" class="nav-icon" />{{ copy.project.visit }}</a
            >
            <a
              v-if="data.githubRepoUrl"
              :href="data.githubRepoUrl"
              class="reader-chip"
              target="_blank"
              rel="noopener noreferrer"
              ><img :src="icon('open_source.svg')" alt="" class="nav-icon" />{{ copy.project.source }}</a
            >
          </div>
          <p class="reader-meta">
            <time :datetime="isoDay(data.createdAt)">{{ formatDateLong(data.createdAt, lang) }}</time>
            <a
              v-if="data.hasEs"
              :href="`/lang/${copy.project.otherLang.lang}?next=${encodeURIComponent(route.path)}`"
              :lang="copy.project.otherLang.lang"
              @click.prevent="setLang(copy.project.otherLang.lang)"
              >{{ copy.project.otherLang.label }}</a
            >
          </p>
        </header>

        <img
          v-if="data.imageUrl"
          :src="data.imageUrl"
          class="article-cover modal-image"
          data-modal-group="portfolio-images"
          :alt="data.title"
        />

        <ArticleToc :toc="toc" :active-index="activeIndex" :label="copy.project.contents" />

        <!-- trusted HTML: rendered and escaped by Flask's render_markdown -->
        <div ref="prose" class="prose" v-html="data.contentHtml ?? ''"></div>

        <section v-if="data.images.length" class="article-gallery">
          <h2 class="reader-section-title">{{ copy.project.gallery(data.isSoftware) }}</h2>
          <div class="article-gallery-grid">
            <img
              v-for="(src, i) in data.images"
              :key="src"
              :src="src"
              :alt="copy.project.image(data.isSoftware, i + 1)"
              class="modal-image"
              data-modal-group="portfolio-images"
              loading="lazy"
            />
          </div>
        </section>

        <div class="article-foot">
          <RouterLink to="/portfolio/" class="reader-chip">{{ copy.project.allProjects }}</RouterLink>
        </div>
      </article>
    </template>
  </LoadState>
</template>
