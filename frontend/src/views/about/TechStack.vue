<script setup lang="ts">
// The About page's tech stack (app/tech_stack.py, localized and colored by the
// API). Each group's bar is its size relative to the largest group.
import { computed } from 'vue'
import type { TechGroup } from '@/api/types'
import { SkeletonLine } from '@/components/skeleton'

const props = defineProps<{ groups: TechGroup[] | null }>()

const COLORS = ['green', 'yellow', 'orange', 'red', 'purple', 'blue']
const maxTags = computed(() => Math.max(1, ...(props.groups ?? []).map((g) => g.tags.length)))
const barStyle = (i: number, count: number) => ({
  '--c': `var(--rainbow-${COLORS[i % COLORS.length]})`,
  '--v': `${Math.round((count * 1000) / maxTags.value) / 10}%`,
})
</script>

<template>
  <div class="about-card-body stack-grid">
    <template v-if="groups">
      <div v-for="(group, i) in groups" :key="group.title">
        <div class="stack-group-title">
          {{ group.title }} <span class="stack-count">{{ group.tags.length }}</span>
        </div>
        <div class="stack-bar" :style="barStyle(i, group.tags.length)"></div>
        <div class="tag-list">
          <span
            v-for="(tag, n) in group.tags"
            :key="tag.name"
            class="tag"
            :style="{ '--tag-bg': tag.bg, '--tag-fg': tag.fg, '--n': n }"
            >{{ tag.name }}</span
          >
        </div>
      </div>
    </template>
    <template v-else>
      <div v-for="n in 6" :key="n" aria-hidden="true">
        <SkeletonLine width="55%" />
        <div class="tag-list">
          <span v-for="t in 5" :key="t" class="skeleton tag" :style="{ width: `${40 + ((n * t * 13) % 40)}px` }"></span>
        </div>
      </div>
    </template>
  </div>
</template>
