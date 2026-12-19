<script setup lang="ts">
// The newest portfolio projects as a grid of covers. Hidden while there are none.
import type { ProjectCard } from '@/api/types'
import AppLink from '@/components/AppLink.vue'
import type { HomeCopy } from '@/content/home'
import { icon } from '@/utils/assets'

defineProps<{ projects: ProjectCard[]; copy: HomeCopy }>()
</script>

<template>
  <section v-if="projects.length" class="welcome-card">
    <div class="card-header">
      <img :src="icon('briefcase.svg')" alt="" class="nav-icon" />
      {{ copy.projects.header }}
    </div>
    <div class="latest-projects">
      <AppLink v-for="p in projects" :key="p.slug" :to="`/portfolio/${p.slug}`" class="latest-project">
        <img v-if="p.imageUrl" :src="p.imageUrl" alt="" class="latest-project-cover" loading="lazy" />
        <span v-else class="latest-project-cover latest-project-cover--empty" aria-hidden="true">
          <img :src="icon('briefcase.svg')" alt="" />
        </span>
        <span class="latest-project-title">{{ p.title }}</span>
        <span class="latest-project-meta">
          <span v-if="p.status" class="latest-project-status" :class="`status-${p.status}`">{{ p.statusLabel }}</span>
          <span v-for="tech in p.tech.slice(0, 3)" :key="tech" class="latest-project-tech">{{ tech }}</span>
        </span>
      </AppLink>
    </div>
    <div class="news-footer">
      <AppLink to="/portfolio/"
        >{{ copy.projects.more }} <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"
      /></AppLink>
    </div>
  </section>
</template>
