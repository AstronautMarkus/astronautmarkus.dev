<script setup lang="ts">
// The "rap sheet". Hand-kept values live here; years, coffee and Monster come
// from the API, and the GitHub tiles and chart from the hourly sync snapshot
// (hidden until the first sync). Numbers count up once the card is in view.
import { computed, onBeforeUnmount, ref } from 'vue'
import type { HomeData, Lang } from '@/api/types'
import type { HomeCopy, StatCopy } from '@/content/home'
import { prefersReducedMotion, useInViewOnce } from '@/composables/useInView'
import { icon } from '@/utils/assets'
import { formatNumber } from '@/utils/format'
import GithubCalendar from '@/components/github/GithubCalendar.vue'

const props = defineProps<{ data: HomeData; copy: HomeCopy; lang: Lang }>()

interface Stat extends StatCopy {
  value: number
  decimals: number
  suffix: string
}

const COLORS = ['green', 'yellow', 'orange', 'red', 'purple', 'blue']
const COUNT_MS = 1600

const stats = computed<Stat[]>(() => {
  const s = props.copy.stats
  const c = props.data.counters
  const stat = (value: number, copy: StatCopy, suffix = '', decimals = 0): Stat => ({
    value,
    decimals,
    suffix,
    ...copy,
  })
  const github = props.data.github
    ? [stat(props.data.github.contributions, s.ghContributions), stat(props.data.github.publicRepos, s.ghRepos)]
    : []
  return [
    stat(8, s.projects),
    stat(537, s.users, '+'),
    stat(c.yearsCoding, s.years),
    ...github,
    stat(6, s.servers),
    stat(99.98, s.uptime, '%', 2),
    stat(c.coffeeCups, s.coffee),
    stat(c.monsterCans, s.monster),
    stat(23, s.sleep, '%'),
    stat(4, s.windows, '%'),
  ]
})

const card = ref<HTMLElement | null>(null)
const inView = ref(false)
// 0..1 along the ease-out count-up; starts at 1 so the real numbers show without JS motion
const eased = ref(1)
let raf = 0

useInViewOnce(card, () => {
  inView.value = true
  if (prefersReducedMotion()) return
  const t0 = performance.now()
  eased.value = 0
  const tick = (now: number) => {
    const p = Math.min((now - t0) / COUNT_MS, 1)
    eased.value = 1 - (1 - p) ** 3 // ease-out cubic
    if (p < 1) raf = requestAnimationFrame(tick)
  }
  raf = requestAnimationFrame(tick)
})
onBeforeUnmount(() => cancelAnimationFrame(raf))
</script>

<template>
  <section ref="card" class="welcome-card alert-card stats-card" :class="{ 'in-view': inView }">
    <div class="card-header alert-header">
      <img :src="icon('chart_line.svg')" alt="" class="nav-icon" />
      {{ copy.stats.header }}
    </div>
    <div class="alert-stripe"></div>
    <div class="stats-body">
      <div class="stats-grid">
        <div
          v-for="(s, i) in stats"
          :key="s.label"
          class="stat"
          :style="{ '--c': `var(--rainbow-${COLORS[i % COLORS.length]})` }"
        >
          <div class="stat-value">
            <span>{{ formatNumber(s.value * eased, lang, s.decimals) }}</span>{{ s.suffix }}
          </div>
          <div class="stat-label">{{ s.label }}</div>
          <div class="stat-note">{{ s.note }}</div>
        </div>
      </div>
      <GithubCalendar v-if="data.github" :github="data.github" :lang="lang" :labels="copy.stats" />
    </div>
    <div class="alert-footer">{{ copy.stats.footer }}</div>
  </section>
</template>
