<script setup lang="ts">
// /beercat (was main/beercat*.html): static copy; its images are local static files.
import StaticPage from '@/components/StaticPage.vue'
import '@/styles/pages/home.css'
import '@/styles/pages/beercat.css'
import BeercatEn from './BeercatEn.vue'
import BeercatEs from './BeercatEs.vue'

const meta = {
  en: {
    title: 'BeerCat Project',
    description:
      'BeerCat — Informática: IT support, software development, networking, AI and cloud services for businesses in Chile.',
  },
  es: {
    title: 'Proyecto BeerCat',
    description:
      'BeerCat — Informática: soporte técnico, desarrollo de software, redes, IA y servicios en la nube para empresas en Chile.',
  },
}
</script>

<template>
  <StaticPage :bodies="{ en: BeercatEn, es: BeercatEs }" :meta="meta" card="welcome-card" :cdn="false" />
</template>
