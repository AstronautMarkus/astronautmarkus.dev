<script setup lang="ts">
import { watchEffect } from 'vue'
import { useSite } from '@/composables/useSite'

// tokens.css builds the page backdrop and banner from these two variables;
// spa/head.html sets them in a <style> on :root, so they go on <html> here too.
const site = useSite()
watchEffect(() => {
  const s = site.data.value
  if (!s) return
  const root = document.documentElement.style
  root.setProperty('--scene-photo', `url("${s.backgroundUrl}")`)
  root.setProperty('--banner-art', `url("${s.bannerUrl}")`)
})
</script>

<template>
  <RouterView />
</template>
