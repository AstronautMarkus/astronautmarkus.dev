<script setup lang="ts">
// "Nothing here yet" for lists: an icon, a line, an optional hint and an
// optional action (slot), e.g. <EmptyState icon="photos.svg" :title="copy.empty" />
import { icon as iconUrl } from '@/utils/assets'

defineProps<{ icon: string; title: string; hint?: string }>()
</script>

<template>
  <div class="empty-state">
    <img :src="iconUrl(icon)" alt="" class="empty-state-icon" />
    <p class="empty-state-title">{{ title }}</p>
    <p v-if="hint" class="empty-state-hint">{{ hint }}</p>
    <slot />
  </div>
</template>
