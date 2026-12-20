<script setup lang="ts">
import SkeletonBlock from './SkeletonBlock.vue'
import SkeletonLine from './SkeletonLine.vue'
import SkeletonText from './SkeletonText.vue'

// Generic card: optional media on top, a title and a few lines. Views with a
// distinctive shape should build their own XxxSkeleton.vue from the primitives.
withDefaults(defineProps<{ media?: boolean; lines?: number }>(), { media: false, lines: 2 })
</script>

<template>
  <div class="skeleton skeleton--card" aria-hidden="true">
    <SkeletonBlock v-if="media" aspect-ratio="16 / 9" style="margin-bottom: 12px" />
    <SkeletonLine title width="70%" />
    <SkeletonText :lines="lines" />
  </div>
</template>
