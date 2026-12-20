<script setup lang="ts">
import SkeletonLine from './SkeletonLine.vue'

// A paragraph: full-width lines with a shorter last one.
const props = withDefaults(defineProps<{ lines?: number; lastWidth?: string }>(), {
  lines: 3,
  lastWidth: '60%',
})
</script>

<template>
  <div aria-hidden="true">
    <SkeletonLine
      v-for="n in props.lines"
      :key="n"
      :width="n === props.lines ? props.lastWidth : '100%'"
    />
  </div>
</template>
