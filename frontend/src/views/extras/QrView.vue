<script setup lang="ts">
// /extras/qr-generator (was main/qr_generator*.html). The bodies are the old
// markup; useQrGenerator() (called by each body) brings it to life.
import StaticPage from '@/components/StaticPage.vue'
import '@/styles/pages/pdf_generator.css'
import '@/styles/pages/qr_generator.css'
import QrEn from './QrEn.vue'
import QrEs from './QrEs.vue'

const meta = {
  en: {
    title: 'QR Generator',
    description:
      'Make styled QR codes with logos, Wi-Fi and vCard for free. No proxied URLs, no expiry and nothing stored: everything is built in your browser.',
  },
  es: {
    title: 'Generador de QR',
    description:
      'Genera códigos QR con diseño, logo, Wi-Fi y vCard gratis. Sin URLs proxiadas, sin vencimiento y sin guardar nada: todo se crea en tu navegador.',
  },
}
</script>

<template>
  <StaticPage :bodies="{ en: QrEn, es: QrEs }" :meta="meta" card="pdfgen-card" :cdn="false" />
</template>
