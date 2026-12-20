<script setup lang="ts">
// One line of text. `width` takes any CSS length; vary it so a paragraph looks real.
withDefaults(defineProps<{ width?: string; title?: boolean }>(), { width: '100%', title: false })
</script>

<template>
  <span
    class="skeleton"
    :class="title ? 'skeleton--title' : 'skeleton--line'"
    :style="{ width }"
    aria-hidden="true"
  />
</template>
