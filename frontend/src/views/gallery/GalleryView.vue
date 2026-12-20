<script setup lang="ts">
// /gallery/ (was main/gallery_list*.html). Each tile opens the shared image viewer.
import { computed } from 'vue'
import { fetchGallery } from '@/api/pages'
import EmptyState from '@/components/EmptyState.vue'
import LoadState from '@/components/LoadState.vue'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { icon } from '@/utils/assets'
import '@/styles/pages/home.css'
import '@/styles/pages/gallery.css'

const COPY = {
  en: {
    title: 'Gallery',
    description: 'Photos and images shared by AstronautMarkus.dev.',
    intro: "Photos, screenshots, and moments I've collected along the way.",
    photos: 'Photos',
    empty: 'No photos yet. Check back soon.',
  },
  es: {
    title: 'Galería',
    description: 'Fotografías e imágenes compartidas por AstronautMarkus.dev.',
    intro: 'Fotos, capturas y momentos que he ido guardando por aquí.',
    photos: 'Fotos',
    empty: 'No hay fotos todavía. Vuelve pronto.',
  },
}

const { lang } = useLang()
const copy = computed(() => COPY[lang.value])
const gallery = useApi(fetchGallery, { watch: [lang] })

usePageMeta(() => ({ title: copy.value.title, description: copy.value.description }))
</script>

<template>
  <section class="welcome-card">
    <div class="card-header gallery-banner-title">
      <img :src="icon('photos.svg')" class="icon" alt="" />
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> {{ copy.title }}
    </div>
    <div class="card-body">
      <div class="gallery-banner-intro">{{ copy.intro }}</div>
    </div>
  </section>

  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> {{ copy.photos }}
    </div>

    <LoadState :state="gallery">
      <template #skeleton>
        <div class="gallery-grid" aria-hidden="true">
          <!-- the tile's own light backdrop sits behind photos; the placeholder covers it -->
          <div v-for="n in 9" :key="n" class="gallery-item" style="cursor: default">
            <span class="skeleton" style="position: absolute; inset: 0; border: 0; border-radius: 0"></span>
          </div>
        </div>
      </template>
      <template #default="{ data }">
        <div v-if="data.photos.length" class="gallery-grid">
          <button
            v-for="photo in data.photos"
            :key="photo.slug"
            type="button"
            class="gallery-item modal-image"
            data-modal-group="gallery"
            :data-full="photo.imageUrl"
            :data-title="photo.title"
            :data-desc="photo.description ?? ''"
          >
            <img :src="photo.imageUrl" class="gallery-item-thumb" :alt="photo.title" loading="lazy" />
            <span class="gallery-item-overlay">
              <span class="gallery-item-title">{{ photo.title }}</span>
            </span>
          </button>
        </div>
        <EmptyState v-else icon="photos.svg" :title="copy.empty" />
      </template>
    </LoadState>
  </section>
</template>
