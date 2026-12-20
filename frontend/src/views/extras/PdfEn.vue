<script setup lang="ts">
import { ref } from 'vue'
// Converted from the old Jinja page (main/pdf_generator.html); English copy of the page.
import { icon } from '@/utils/assets'

// a plain form post: the API answers with the PDF as a download, in the site's language
const mode = ref<'light' | 'heavy'>('light')
</script>

<template>
  <section class="pdfgen-card">
    <div class="pdfgen-card-header">
      <img :src="icon('page_white_acrobat.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> PDF Generator
    </div>
    <div class="pdfgen-card-body">
      <p class="pdfgen-intro">
        Generate a dummy PDF document for testing, integration, or demonstration purposes.
        Choose between a lightweight single-page report or a full corporate multi-page document.
      </p>
    </div>
  </section>

  <form method="POST" action="/api/v1/pdf" id="pdf-gen-form">

    <div class="pdfgen-mode-grid">

      <label class="pdfgen-mode-card" id="pdfgen-card-light" :class="{ selected: mode === 'light' }">
        <input v-model="mode" type="radio" name="mode" value="light">
        <div class="pdfgen-mode-title">
          <img :src="icon('note.svg')" class="icon" alt="">
          Light
        </div>
        <div class="pdfgen-mode-desc">
          Single-page document. Minimal corporate header, three short sections,
          and a confidential stamp. Fast to generate, easy on the eyes.
        </div>
        <div class="pdfgen-mode-tags">
          <span class="pdfgen-tag">1 page</span> <span class="pdfgen-tag">Text only</span> <span class="pdfgen-tag">~3.5 KB</span>
        </div>
      </label>

      <label class="pdfgen-mode-card" id="pdfgen-card-heavy" :class="{ selected: mode === 'heavy' }">
        <input v-model="mode" type="radio" name="mode" value="heavy">
        <div class="pdfgen-mode-title">
          <img :src="icon('briefcase.svg')" class="icon" alt="">
          Heavy
        </div>
        <div class="pdfgen-mode-desc">
          Full corporate report. Navy cover page with the Tux mascot,
          table of contents, executive summary, financial tables, tech specs,
          and a legal notice. The real deal.
        </div>
        <div class="pdfgen-mode-tags">
          <span class="pdfgen-tag">6 pages</span> <span class="pdfgen-tag">Tables + image</span> <span class="pdfgen-tag">~670 KB</span>
        </div>
      </label>

    </div>

    <div class="pdfgen-submit-row">
      <button type="submit" class="pdfgen-btn">
        <img :src="icon('download_for_linux.svg')" class="icon" alt="">
        Generate &amp; Download PDF
      </button>
      <p class="pdfgen-note">
        The document is generated server-side and downloaded immediately.
        Language matches your current site language selection.
      </p>
    </div>

  </form>

  <section class="pdfgen-card">
    <div class="pdfgen-card-header">
      <img :src="icon('wrench.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> About This Tool
    </div>
    <div class="pdfgen-card-body">
      <ul class="pdfgen-tech-list">
        <li><img :src="icon('page_white_acrobat.svg')" class="icon" alt=""><strong>Library:</strong> ReportLab (Python)</li>
        <li><img :src="icon('application_view_list.svg')" class="icon" alt=""><strong>Format:</strong> A4, PDF 1.4</li>
        <li><img :src="icon('information.svg')" class="icon" alt=""><strong>Content:</strong> Entirely fictional — no real data</li>
        <li><img :src="icon('flag_usa.png')" class="icon" alt=""><strong>Languages:</strong> English / Español (follows site language)</li>
        <li><img :src="icon('linux.svg')" class="icon" alt=""><strong>Mascot:</strong> Tux the Linux Penguin</li>
      </ul>
    </div>
  </section>
</template>
