<script setup lang="ts">
// Client · location · Mar 2025 – Jun 2025 (or "– present" while ongoing).
import { computed } from 'vue'
import type { Lang, PortfolioProject } from '@/api/types'
import { formatMonthYear, isoMonth } from '@/utils/format'

const props = defineProps<{
  project: PortfolioProject
  lang: Lang
  labels: { client: string; location: string; present: string }
}>()

const start = computed(() => props.project.startedOn)
const end = computed(() =>
  props.project.finishedOn && props.project.finishedOn !== props.project.startedOn ? props.project.finishedOn : null,
)
</script>

<template>
  <p
    v-if="project.client || project.location || project.startedOn || project.finishedOn"
    class="reader-meta portfolio-facts"
  >
    <span v-if="project.client"
      ><span class="portfolio-fact-label">{{ labels.client }}:</span> {{ project.client }}</span
    >
    <span v-if="project.location"
      ><span class="portfolio-fact-label">{{ labels.location }}:</span> {{ project.location }}</span
    >
    <span v-if="start || end"
      ><time v-if="start" :datetime="isoMonth(start)">{{ formatMonthYear(start, lang) }}</time
      ><template v-if="start && end"> – </template
      ><time v-if="end" :datetime="isoMonth(end)">{{ formatMonthYear(end, lang) }}</time
      ><template v-if="start && !project.finishedOn"> – {{ labels.present }}</template></span
    >
  </p>
</template>
