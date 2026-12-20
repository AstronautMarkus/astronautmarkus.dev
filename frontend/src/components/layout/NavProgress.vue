<script setup lang="ts">
// A glossy bar along the top of the window while a slow navigation resolves.
import { navProgress } from '@/router/pageTransition'
</script>

<template>
  <div
    class="nav-progress"
    :class="{ 'nav-progress--on': navProgress > 0, 'nav-progress--done': navProgress >= 1 }"
    :style="{ transform: `scaleX(${navProgress})` }"
    aria-hidden="true"
  ></div>
</template>
