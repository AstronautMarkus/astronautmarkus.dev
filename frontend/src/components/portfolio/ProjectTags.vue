<script setup lang="ts">
// Technology tags in their brand colors (tech_stack.py).
import type { TechTag } from '@/api/types'

defineProps<{ tags: TechTag[] }>()
</script>

<template>
  <div v-if="tags.length" class="portfolio-tags">
    <span
      v-for="tag in tags"
      :key="tag.key"
      class="portfolio-tag"
      :style="{ '--tag-bg': tag.bg, '--tag-fg': tag.fg }"
      >{{ tag.name }}</span
    >
  </div>
</template>
