<script setup lang="ts">
// /extras/pdf-generator (was main/pdf_generator*.html): the form posts to
// /api/v1/pdf, which answers with the PDF as a download.
import StaticPage from '@/components/StaticPage.vue'
import '@/styles/pages/pdf_generator.css'
import PdfEn from './PdfEn.vue'
import PdfEs from './PdfEs.vue'

const meta = {
  en: {
    title: 'PDF Generator',
    description:
      'Generate a dummy PDF document — lightweight or heavy corporate report — for testing and demonstration purposes.',
  },
  es: {
    title: 'Generador de PDF',
    description:
      'Genera un documento PDF de relleno — informe ligero o corporativo completo — para pruebas y demostración.',
  },
}
</script>

<template>
  <StaticPage :bodies="{ en: PdfEn, es: PdfEs }" :meta="meta" card="pdfgen-card" :cdn="false" />
</template>
