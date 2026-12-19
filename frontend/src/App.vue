<script setup lang="ts">
import { computed } from 'vue'
import { useSite } from '@/composables/useSite'

// --scene-photo / --banner-art come from Flask (CDN or /static), like base.html did.
const site = useSite()
const sceneVars = computed(() => {
  const s = site.data.value
  return s
    ? { '--scene-photo': `url("${s.backgroundUrl}")`, '--banner-art': `url("${s.bannerUrl}")` }
    : {}
})
</script>

<template>
  <div class="app" :style="sceneVars">
    <RouterView />
  </div>
</template>

<style>
.app {
    min-height: 100vh;
    background: var(--desktop-bg);
}
</style>
