<script setup lang="ts">
// One featured project's full write-up on /news. Screenshots and covers come
// from the API (files under static/images/home/) and skeleton until it answers.
import { computed } from 'vue'
import type { NewsData } from '@/api/types'
import AppLink from '@/components/AppLink.vue'
import type { NewsCopy, NewsProject } from '@/content/news'
import { icon } from '@/utils/assets'

const props = defineProps<{ project: NewsProject; copy: NewsCopy; media: NewsData['media'] | null }>()

const cover = computed(() => {
  const lead = props.project.lead
  if (lead === 'qr') return props.media?.qrCode ?? null
  return props.media?.[lead].cover ?? null
})
const screenshots = computed(() => (props.project.gallery ? props.media?.[props.project.gallery].screenshots : null))
</script>

<template>
  <section :id="project.anchor" class="welcome-card payday-card news-project">
    <div class="card-header payday-header">
      <img :src="icon(project.icon)" alt="" class="nav-icon" />
      {{ copy.featured }}
      <span class="payday-ribbon">{{ project.ribbon }}</span>
    </div>
    <div class="payday-stripe"></div>
    <div class="payday-body">
      <!-- the QR card leads with the code itself, beside the intro -->
      <div v-if="project.lead === 'qr'" class="qrfeat-lead">
        <AppLink to="/extras/qr-generator" class="qrfeat-code">
          <img v-if="cover" :src="cover" width="140" height="140" :alt="project.leadAlt" />
          <span v-else class="skeleton" style="width: 140px; height: 140px"></span>
        </AppLink>
        <div class="payday-lead">
          <!-- trusted, hand-written copy from src/content/news.ts -->
          <p class="payday-intro" v-html="project.intro"></p>
          <div class="payday-tags">
            <span v-for="tag in project.tags" :key="tag" class="payday-tag">{{ tag }}</span>
          </div>
        </div>
      </div>
      <template v-else>
        <img
          v-if="cover"
          :src="cover"
          class="payday-cover modal-image"
          :data-modal-group="`${project.lead}-cover`"
          :data-title="project.name"
          :alt="project.leadAlt"
        />
        <span v-else class="skeleton payday-cover" style="aspect-ratio: 16 / 9"></span>
        <div class="payday-lead">
          <p class="payday-intro" v-html="project.intro"></p>
          <div class="payday-tags">
            <span v-for="tag in project.tags" :key="tag" class="payday-tag">{{ tag }}</span>
          </div>
        </div>
      </template>

      <div class="payday-features">
        <div v-for="f in project.features" :key="f.title" class="payday-feature">
          <img :src="icon(f.icon)" alt="" class="payday-feature-icon" />
          <div>
            <div class="payday-feature-title">{{ f.title }}</div>
            <div class="payday-feature-desc">{{ f.desc }}</div>
          </div>
        </div>
      </div>

      <div v-if="project.gallery" class="payday-gallery-wrap">
        <div class="payday-gallery-title">
          <img :src="icon('photos.svg')" alt="" class="nav-icon" /> {{ copy.screenshots }}
        </div>
        <div v-if="!screenshots" class="payday-gallery-grid" aria-hidden="true">
          <span v-for="n in 6" :key="n" class="skeleton payday-gallery-item"></span>
        </div>
        <div v-else-if="screenshots.length" class="payday-gallery-grid">
          <button
            v-for="shot in screenshots"
            :key="shot.url"
            type="button"
            class="payday-gallery-item modal-image"
            :data-modal-group="project.gallery"
            :data-full="shot.url"
            :data-title="`${project.name} — ${shot.label}`"
          >
            <img :src="shot.url" class="payday-gallery-thumb" :alt="copy.screenshotAlt(project.name, shot.label)" loading="lazy" />
          </button>
        </div>
        <div v-else class="payday-gallery-empty">{{ copy.noScreenshots }}</div>
      </div>

      <div class="payday-links">
        <template v-for="link in project.links" :key="link.href">
          <AppLink v-if="link.internal" :to="link.href" class="payday-link-btn" :class="{ source: link.secondary }">
            <img :src="icon(link.icon)" alt="" />
            {{ link.label }}
          </AppLink>
          <a
            v-else
            :href="link.href"
            target="_blank"
            rel="noopener noreferrer"
            class="payday-link-btn"
            :class="{ source: link.secondary }"
          >
            <img :src="icon(link.icon)" alt="" />
            {{ link.label }}
          </a>
        </template>
      </div>
    </div>
  </section>
</template>
