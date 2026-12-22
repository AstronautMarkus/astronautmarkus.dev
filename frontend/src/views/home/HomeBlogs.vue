<script setup lang="ts">
// The newest blog posts as a grid of covers, styled like the latest projects.
// Hidden while there are none.
import type { Lang, PostSummary } from '@/api/types'
import AppLink from '@/components/AppLink.vue'
import type { HomeCopy } from '@/content/home'
import { icon } from '@/utils/assets'
import { formatDate } from '@/utils/format'

defineProps<{ posts: PostSummary[]; copy: HomeCopy; lang: Lang }>()
</script>

<template>
  <section v-if="posts.length" class="welcome-card">
    <div class="card-header">
      <img :src="icon('pencil.svg')" alt="" class="nav-icon" />
      {{ copy.blogs.header }}
    </div>
    <div class="latest-projects">
      <AppLink v-for="p in posts" :key="p.slug" :to="`/blog/${p.slug}`" class="latest-project">
        <img v-if="p.coverUrl" :src="p.coverUrl" alt="" class="latest-project-cover" loading="lazy" />
        <span v-else class="latest-project-cover latest-project-cover--empty" aria-hidden="true">
          <img :src="icon('pencil.svg')" alt="" />
        </span>
        <span class="latest-project-title">{{ p.title }}</span>
        <span class="latest-project-meta">
          <span v-if="p.category" class="latest-project-status">{{ p.category.name }}</span>
          <span class="latest-project-tech">{{ formatDate(p.createdAt, lang) }}</span>
        </span>
      </AppLink>
    </div>
    <div class="news-footer">
      <AppLink to="/blog/"
        >{{ copy.blogs.more }} <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"
      /></AppLink>
    </div>
  </section>
</template>
