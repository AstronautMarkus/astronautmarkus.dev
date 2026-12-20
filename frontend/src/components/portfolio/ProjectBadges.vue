<script setup lang="ts">
// Featured / type / status / role badges (was the `badges` macro in
// _portfolio_macros.html). Software is the default type, so only the others get one.
import type { PortfolioProject } from '@/api/types'

defineProps<{ project: PortfolioProject; featuredLabel: string }>()
</script>

<template>
  <div
    v-if="project.featured || project.status || project.role || !project.isSoftware"
    class="portfolio-badges"
  >
    <span v-if="project.featured" class="portfolio-badge featured">★ {{ featuredLabel }}</span>
    <span v-if="!project.isSoftware" class="portfolio-badge" :class="`category-${project.category}`">{{
      project.categoryLabel
    }}</span>
    <span v-if="project.status" class="portfolio-badge" :class="`status-${project.status}`">{{
      project.statusLabel
    }}</span>
    <span v-if="project.role" class="portfolio-badge">{{ project.roleLabel }}</span>
  </div>
</template>
