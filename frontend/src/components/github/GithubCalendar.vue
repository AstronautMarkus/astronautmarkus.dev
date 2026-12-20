<script setup lang="ts">
// GitHub contribution chart. Weeks are columns, Sunday on top; the first week
// is usually partial, so its first day starts lower. Looks: styles/pages/github.css.
import { computed } from 'vue'
import type { GithubSnapshot, Lang } from '@/api/types'
import { fill } from '@/content/home'
import { formatDate, monthShort } from '@/utils/format'

const props = defineProps<{
  github: GithubSnapshot
  lang: Lang
  labels: { calendarLabel: string; less: string; more: string }
}>()

const weeks = computed(() => props.github.weeks)

// A month label over the first week whose first day starts a new month.
const months = computed(() =>
  weeks.value.flatMap((week, i) => {
    const first = week[0]?.[0]
    const prev = weeks.value[i - 1]?.[0]?.[0]
    if (i === 0 || !first || !prev || first.slice(5, 7) === prev.slice(5, 7)) return []
    return [{ column: i + 1, label: monthShort(first, props.lang) }]
  }),
)
</script>

<template>
  <figure class="gh-cal" :style="{ '--weeks': weeks.length }">
    <div class="gh-months" aria-hidden="true">
      <span v-for="m in months" :key="m.column" :style="{ gridColumn: m.column }">{{ m.label }}</span>
    </div>
    <div class="gh-days" role="img" :aria-label="fill(labels.calendarLabel, { count: github.contributions })">
      <template v-for="(week, w) in weeks" :key="w">
        <i
          v-for="([day, count, level], d) in week"
          :key="day"
          :data-l="level"
          :title="`${count} · ${formatDate(day, lang)}`"
          :style="w === 0 && d === 0 ? { gridRowStart: 8 - week.length } : undefined"
        ></i>
      </template>
    </div>
    <figcaption class="gh-legend">
      <span>{{ labels.less }}</span>
      <i v-for="level in 5" :key="level" :data-l="level - 1"></i>
      <span>{{ labels.more }}</span>
    </figcaption>
  </figure>
</template>
