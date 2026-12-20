<script setup lang="ts">
// /about-me (was main/about*.html). The prose renders at once; the tech stack,
// GitHub card and years-coding counter come from /api/v1/about.
import { fetchAbout } from '@/api/pages'
import StaticPage from '@/components/StaticPage.vue'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import '@/styles/pages/about_me.css'
import '@/styles/pages/github.css'
import AboutEn from './AboutEn.vue'
import AboutEs from './AboutEs.vue'

const { lang } = useLang()
const about = useApi(fetchAbout, { watch: [lang] })

const meta = {
  en: {
    title: 'About me',
    description:
      'Full-cycle software developer with experience in web, mobile, and desktop development — tech stack, career timeline, and background of AstronautMarkus.',
  },
  es: {
    title: 'Sobre Mí',
    description:
      'Desarrollador de software full-cycle con experiencia en desarrollo web, móvil y de escritorio — stack tecnológico, cronología profesional y trayectoria de AstronautMarkus.',
  },
}
</script>

<template>
  <StaticPage :bodies="{ en: AboutEn, es: AboutEs }" :meta="meta" card="about-card" :data="about.data.value" />
</template>
