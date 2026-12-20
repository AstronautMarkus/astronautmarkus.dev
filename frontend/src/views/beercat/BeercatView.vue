<script setup lang="ts">
// /beercat (was main/beercat*.html): one body for both languages, text in copy.ts.
import StaticPage from '@/components/StaticPage.vue'
import '@/styles/pages/home.css'
import '@/styles/pages/beercat.css'
import BeercatBody from './BeercatBody.vue'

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
  <StaticPage :bodies="{ en: BeercatBody, es: BeercatBody }" :meta="meta" card="welcome-card" :cdn="false" />
</template>
