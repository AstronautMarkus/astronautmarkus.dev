<script setup lang="ts">
// /homelab (was main/homelab*.html): static copy, the topology diagram and
// photos from the CDN.
import StaticPage from '@/components/StaticPage.vue'
import '@/styles/pages/homelab.css'
import HomelabEn from './HomelabEn.vue'
import HomelabEs from './HomelabEs.vue'

const meta = {
  en: {
    title: 'Homelab',
    description:
      "A tour of AstronautMarkus's real homelab — two ISPs, a FortiGate 60D splitting the lab into DMZ and IoT zones, a Caddy reverse-proxy chain, and the dream build it might grow into.",
  },
  es: {
    title: 'Homelab',
    description:
      'Un recorrido por el homelab real de AstronautMarkus — dos ISP, un FortiGate 60D que separa el lab en zonas DMZ e IoT, una cadena de reverse proxy con Caddy, y el dream build en el que podría convertirse.',
  },
}
</script>

<template>
  <StaticPage :bodies="{ en: HomelabEn, es: HomelabEs }" :meta="meta" card="homelab-card" />
</template>
