<script setup lang="ts">
// /portfolio/ (was main/portfolio_list*.html + list_filter.js). Every project
// arrives at once and filters run in the browser: type and technology live in
// the URL (?category= / ?tech=) so a filtered view can be shared; the search
// box is instant and stays local, as before.
import { computed, ref } from 'vue'
import { useRoute, useRouter, type LocationQueryRaw } from 'vue-router'
import { fetchPortfolio } from '@/api/portfolio'
import type { PortfolioProject } from '@/api/types'
import AppLink from '@/components/AppLink.vue'
import EmptyState from '@/components/EmptyState.vue'
import LoadState from '@/components/LoadState.vue'
import ProjectBadges from '@/components/portfolio/ProjectBadges.vue'
import ProjectFacts from '@/components/portfolio/ProjectFacts.vue'
import ProjectTags from '@/components/portfolio/ProjectTags.vue'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { useSite } from '@/composables/useSite'
import { portfolioCopy } from '@/content/portfolio'
import { icon } from '@/utils/assets'
import { truncate } from '@/utils/format'
import '@/styles/reader.css'
import PortfolioListSkeleton from './PortfolioListSkeleton.vue'

const route = useRoute()
const router = useRouter()
const site = useSite()
const { lang } = useLang()
const copy = computed(() => portfolioCopy[lang.value])
const list = useApi(fetchPortfolio, { watch: [lang] })

const param = (v: unknown): string => String((Array.isArray(v) ? v[0] : v) ?? '').trim().toLowerCase()

// An unknown ?tech= or ?category= is ignored, as on the server.
const activeTech = computed(() => {
  const tech = param(route.query.tech)
  return list.data.value?.techFilters.some((t) => t.key.toLowerCase() === tech) ? tech : ''
})
const activeCategory = computed(() => {
  const category = param(route.query.category)
  return list.data.value?.categoryFilters.some((c) => c.key === category) ? category : ''
})
const search = ref('')

const searchText = (p: PortfolioProject): string =>
  [p.title, p.description ?? '', p.client ?? '', p.location ?? '', p.tags.map((t) => t.name).join(' ')]
    .join(' ')
    .toLowerCase()

const visible = computed(() => {
  const q = search.value.trim().toLowerCase()
  return (list.data.value?.projects ?? []).filter(
    (p) =>
      (!activeCategory.value || p.category === activeCategory.value) &&
      (!activeTech.value || p.tags.some((t) => t.key.toLowerCase() === activeTech.value)) &&
      (!q || searchText(p).includes(q)),
  )
})

const inProduction = computed(() => list.data.value?.projects.filter((p) => p.status === 'production').length ?? 0)

/** Link for a chip: keeps the other filter, like list_filter.js did. */
function filterTo(next: { category?: string; tech?: string }): { path: string; query: LocationQueryRaw } {
  const category = next.category ?? activeCategory.value
  const tech = next.tech ?? activeTech.value
  return { path: route.path, query: { category: category || undefined, tech: tech || undefined } }
}

/** Filters swap in place: replace, not push, so Back leaves the page instead of undoing chips. */
function pick(event: MouseEvent, next: { category?: string; tech?: string }): void {
  if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button) return // new tab/window
  event.preventDefault()
  void router.replace(filterTo(next))
}

const isLead = (p: PortfolioProject, i: number): boolean => i === 0 && p.featured

usePageMeta(() => ({ title: copy.value.list.title, description: copy.value.list.metaDescription }))
</script>

<template>
  <header class="reader-hero">
    <div class="reader-hero-text">
      <p class="reader-kicker">{{ copy.list.kicker }}</p>
      <h1 class="reader-title">{{ copy.list.heading }}</h1>
      <p class="reader-lede">{{ copy.list.lede }}</p>
      <p class="reader-hero-note">{{ copy.list.note }}</p>
      <div class="reader-actions">
        <a v-if="site.data.value?.cvUrl" :href="site.data.value.cvUrl" class="reader-chip reader-chip--primary"
          ><img :src="icon('page_white_acrobat.svg')" alt="" class="nav-icon" />{{ copy.list.cv }}</a
        >
        <a
          :href="`https://github.com/${site.data.value?.githubUsername ?? 'AstronautMarkus'}`"
          class="reader-chip"
          target="_blank"
          rel="noopener noreferrer"
          ><img :src="icon('open_source.svg')" alt="" class="nav-icon" />GitHub</a
        >
        <AppLink to="/contact" class="reader-chip"
          ><img :src="icon('email.svg')" alt="" class="nav-icon" />{{ copy.list.contact }}</AppLink
        >
      </div>
    </div>
    <dl v-if="list.data.value?.projects.length" class="reader-stats">
      <div>
        <dt>{{ copy.list.statProjects }}</dt>
        <dd>{{ list.data.value.projects.length }}</dd>
      </div>
      <div>
        <dt>{{ copy.list.statTech }}</dt>
        <dd>{{ list.data.value.techFilters.length }}</dd>
      </div>
      <div>
        <dt>{{ copy.list.statProduction }}</dt>
        <dd>{{ inProduction }}</dd>
      </div>
    </dl>
  </header>

  <LoadState :state="list">
    <template #skeleton><PortfolioListSkeleton /></template>
    <template #default="{ data }">
      <template v-if="data.projects.length">
        <div class="reader-toolbar">
          <div class="reader-search" role="search">
            <input
              v-model="search"
              type="search"
              :placeholder="copy.list.searchPlaceholder"
              :aria-label="copy.list.searchLabel"
              autocomplete="off"
            />
          </div>
          <p class="reader-meta reader-count" aria-live="polite">{{ copy.list.count(visible.length) }}</p>
        </div>

        <nav v-if="data.categoryFilters.length > 1" class="reader-chips reader-chips--types" :aria-label="copy.list.typeFilter">
          <RouterLink
            :to="filterTo({ category: '' })"
            class="reader-chip"
            :aria-current="!activeCategory ? 'page' : undefined"
            @click="pick($event, { category: '' })"
            >{{ copy.list.all }}</RouterLink
          >
          <RouterLink
            v-for="c in data.categoryFilters"
            :key="c.key"
            :to="filterTo({ category: c.key })"
            class="reader-chip"
            :aria-current="activeCategory === c.key ? 'page' : undefined"
            @click="pick($event, { category: c.key })"
            >{{ c.label }} <span class="reader-chip-count">{{ c.count }}</span></RouterLink
          >
        </nav>

        <nav v-if="data.techFilters.length" class="reader-chips" :aria-label="copy.list.techFilter">
          <RouterLink
            :to="filterTo({ tech: '' })"
            class="reader-chip"
            :aria-current="!activeTech ? 'page' : undefined"
            @click="pick($event, { tech: '' })"
            >{{ copy.list.all }}</RouterLink
          >
          <RouterLink
            v-for="tag in data.techFilters"
            :key="tag.key"
            :to="filterTo({ tech: tag.key.toLowerCase() })"
            class="reader-chip"
            :aria-current="activeTech === tag.key.toLowerCase() ? 'page' : undefined"
            @click="pick($event, { tech: tag.key.toLowerCase() })"
            >{{ tag.name }} <span class="reader-chip-count">{{ tag.count }}</span></RouterLink
          >
        </nav>

        <!-- every card stays rendered and the filtered-out ones are hidden, as before -->
        <ol class="reader-list">
          <li
            v-for="(project, i) in data.projects"
            v-show="visible.includes(project)"
            :key="project.slug"
            class="reader-item"
            :class="{ 'reader-item--lead': isLead(project, i) }"
          >
            <div class="reader-item-body">
              <img
                v-if="project.imageUrl"
                :src="project.imageUrl"
                class="reader-item-cover"
                alt=""
                :loading="isLead(project, i) ? undefined : 'lazy'"
              />
              <span v-else class="reader-item-cover reader-item-cover--empty" aria-hidden="true"></span>
              <div class="reader-item-text">
                <ProjectBadges :project="project" :featured-label="copy.featured" />
                <h2 class="reader-item-title">
                  <RouterLink :to="`/portfolio/${project.slug}`">{{ project.title }}</RouterLink>
                </h2>
                <p v-if="project.description" class="reader-item-excerpt">
                  {{ truncate(project.description, isLead(project, i) ? 260 : 140) }}
                </p>
                <ProjectFacts :project="project" :lang="lang" :labels="copy" />
                <ProjectTags :tags="project.tags" />
                <div v-if="project.projectUrl || project.githubRepoUrl" class="reader-actions">
                  <a
                    v-if="project.projectUrl"
                    :href="project.projectUrl"
                    class="reader-chip reader-chip--primary"
                    target="_blank"
                    rel="noopener noreferrer"
                    ><img :src="icon('rocket.svg')" alt="" class="nav-icon" />{{ copy.list.visit }}</a
                  >
                  <a
                    v-if="project.githubRepoUrl"
                    :href="project.githubRepoUrl"
                    class="reader-chip"
                    target="_blank"
                    rel="noopener noreferrer"
                    ><img :src="icon('open_source.svg')" alt="" class="nav-icon" />{{ copy.list.source }}</a
                  >
                </div>
              </div>
            </div>
          </li>
        </ol>
        <EmptyState v-show="!visible.length" icon="briefcase.svg" :title="copy.list.noMatch" />
      </template>
      <EmptyState v-else icon="briefcase.svg" :title="copy.list.empty" />
    </template>
  </LoadState>
</template>
