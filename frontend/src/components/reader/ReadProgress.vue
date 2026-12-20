<script setup lang="ts">
// Reading progress along the top edge of the window (0..1).
defineProps<{ value: number }>()
</script>

<template>
  <Teleport to="body">
    <div class="read-progress" aria-hidden="true" :style="{ transform: `scaleX(${value})` }"></div>
  </Teleport>
</template>
