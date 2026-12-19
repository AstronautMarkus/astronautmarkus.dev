<script setup lang="ts">
// A box for images, thumbnails, avatars (circle) or embeds. Give it the same
// size as what it stands in for, so nothing jumps when the content arrives.
withDefaults(
  defineProps<{ width?: string; height?: string; aspectRatio?: string; circle?: boolean }>(),
  { width: '100%', height: undefined, aspectRatio: undefined, circle: false },
)
</script>

<template>
  <span
    class="skeleton"
    :class="{ 'skeleton--circle': circle }"
    :style="{ width, height, aspectRatio }"
    aria-hidden="true"
  />
</template>
