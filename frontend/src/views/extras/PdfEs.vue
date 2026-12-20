<script setup lang="ts">
import { ref } from 'vue'
// Converted from the old Jinja page (main/pdf_generator_es.html); Spanish copy of the page.
import { icon } from '@/utils/assets'

// a plain form post: the API answers with the PDF as a download, in the site's language
const mode = ref<'light' | 'heavy'>('light')
</script>

<template>
  <section class="pdfgen-card">
    <div class="pdfgen-card-header">
      <img :src="icon('page_white_acrobat.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Generador de PDF
    </div>
    <div class="pdfgen-card-body">
      <p class="pdfgen-intro">
        Genera un documento PDF de relleno para pruebas, integración o demostración.
        Elige entre un informe ligero de una página o un completo documento corporativo de varias hojas.
      </p>
    </div>
  </section>

  <form method="POST" action="/api/v1/pdf" id="pdf-gen-form">

    <div class="pdfgen-mode-grid">

      <label class="pdfgen-mode-card" id="pdfgen-card-light" :class="{ selected: mode === 'light' }">
        <input v-model="mode" type="radio" name="mode" value="light">
        <div class="pdfgen-mode-title">
          <img :src="icon('note.svg')" class="icon" alt="">
          Ligero
        </div>
        <div class="pdfgen-mode-desc">
          Documento de una sola página. Encabezado corporativo mínimo, tres secciones cortas
          y sello de confidencialidad. Rápido de generar, sin complicaciones.
        </div>
        <div class="pdfgen-mode-tags">
          <span class="pdfgen-tag">1 página</span> <span class="pdfgen-tag">Solo texto</span> <span class="pdfgen-tag">~3.5 KB</span>
        </div>
      </label>

      <label class="pdfgen-mode-card" id="pdfgen-card-heavy" :class="{ selected: mode === 'heavy' }">
        <input v-model="mode" type="radio" name="mode" value="heavy">
        <div class="pdfgen-mode-title">
          <img :src="icon('briefcase.svg')" class="icon" alt="">
          Pesado
        </div>
        <div class="pdfgen-mode-desc">
          Informe corporativo completo. Portada azul marino con el Tux mascota,
          tabla de contenidos, resumen ejecutivo, tablas financieras,
          especificaciones técnicas y aviso legal. El paquete completo.
        </div>
        <div class="pdfgen-mode-tags">
          <span class="pdfgen-tag">6 páginas</span> <span class="pdfgen-tag">Tablas + imagen</span> <span class="pdfgen-tag">~670 KB</span>
        </div>
      </label>

    </div>

    <div class="pdfgen-submit-row">
      <button type="submit" class="pdfgen-btn">
        <img :src="icon('download_for_linux.svg')" class="icon" alt="">
        Generar y Descargar PDF
      </button>
      <p class="pdfgen-note">
        El documento se genera en el servidor y se descarga inmediatamente.
        El idioma sigue la selección de idioma actual del sitio.
      </p>
    </div>

  </form>

  <section class="pdfgen-card">
    <div class="pdfgen-card-header">
      <img :src="icon('wrench.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Sobre Esta Herramienta
    </div>
    <div class="pdfgen-card-body">
      <ul class="pdfgen-tech-list">
        <li><img :src="icon('page_white_acrobat.svg')" class="icon" alt=""><strong>Librería:</strong> ReportLab (Python)</li>
        <li><img :src="icon('application_view_list.svg')" class="icon" alt=""><strong>Formato:</strong> A4, PDF 1.4</li>
        <li><img :src="icon('information.svg')" class="icon" alt=""><strong>Contenido:</strong> Completamente ficticio — sin datos reales</li>
        <li><img :src="icon('flag_chile.png')" class="icon" alt=""><strong>Idiomas:</strong> Español / English (sigue el idioma del sitio)</li>
        <li><img :src="icon('linux.svg')" class="icon" alt=""><strong>Mascota:</strong> Tux el Pingüino de Linux</li>
      </ul>
    </div>
  </section>
</template>
