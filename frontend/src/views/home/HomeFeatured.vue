<script setup lang="ts">
// Featured projects as a short list; the full write-ups live on /news.
import type { FeaturedProject } from '@/api/types'
import AppLink from '@/components/AppLink.vue'
import type { HomeCopy } from '@/content/home'
import { icon } from '@/utils/assets'

defineProps<{ featured: FeaturedProject[]; copy: HomeCopy }>()

const QR_GENERATOR = '/extras/qr-generator'
</script>

<template>
  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('medal_gold_blue.svg')" alt="" class="nav-icon" />
      {{ copy.featured.header }}
    </div>
    <ul class="featured-list">
      <li v-for="p in featured" :key="p.anchor" class="featured-item">
        <img :src="icon(p.icon)" alt="" class="featured-icon" />
        <div class="featured-text">
          <a v-if="p.url" :href="p.url" class="featured-name" target="_blank" rel="noopener noreferrer">{{ p.name }}</a>
          <AppLink v-else :to="QR_GENERATOR" class="featured-name">{{ p.name }}</AppLink>
          <span class="featured-tags"><span v-for="tag in p.tags" :key="tag" class="payday-tag">{{ tag }}</span></span>
          <p class="featured-desc">{{ p.desc }}</p>
        </div>
        <AppLink :to="`/news#${p.anchor}`" class="featured-more"
          >{{ copy.featured.details }} <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"
        /></AppLink>
      </li>
    </ul>
    <div class="news-footer">
      <AppLink to="/news#projects"
        >{{ copy.featured.more }} <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"
      /></AppLink>
    </div>
  </section>
</template>
