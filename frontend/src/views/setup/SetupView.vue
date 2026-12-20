<script setup lang="ts">
// /setup (was main/setup*.html): static copy, photos from the CDN.
import StaticPage from '@/components/StaticPage.vue'
import '@/styles/pages/setup.css'
import SetupEn from './SetupEn.vue'
import SetupEs from './SetupEs.vue'

const meta = {
  en: {
    title: 'Setup',
    description: "The desk, not the rack — AstronautMarkus's daily-driver computers, monitor, and peripherals.",
  },
  es: {
    title: 'Setup',
    description: 'El escritorio, no el rack — los equipos, monitor y periféricos que uso a diario, por AstronautMarkus.',
  },
}
</script>

<template>
  <StaticPage :bodies="{ en: SetupEn, es: SetupEs }" :meta="meta" card="setup-card" />
</template>
