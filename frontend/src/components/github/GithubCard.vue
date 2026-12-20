<script setup lang="ts">
// About-me GitHub card (was _github_card.html): the hourly sync's numbers,
// contribution calendar, language split and pinned repos. Looks: github.css.
import { computed } from 'vue'
import type { GithubProfile } from '@/api/types'
import { useLang } from '@/composables/useLang'
import { useSite } from '@/composables/useSite'
import { icon } from '@/utils/assets'
import { formatDate } from '@/utils/format'
import GithubCalendar from './GithubCalendar.vue'

const props = defineProps<{ github: GithubProfile }>()

const { lang } = useLang()
const site = useSite()
const es = computed(() => lang.value === 'es')
const username = computed(() => site.data.value?.githubUsername ?? '')

// Jinja: '{:,}'.format(n) with '.' as the Spanish separator, at any size
const grouped = (n: number) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, es.value ? '.' : ',')

const numbers = computed(() => [
  [props.github.contributions, es.value ? 'contribuciones el último año' : 'contributions last year'],
  [props.github.commits, 'commits'],
  [props.github.pullRequests, 'pull requests'],
  [props.github.currentStreak, es.value ? 'racha actual (días)' : 'current streak (days)'],
  [props.github.longestStreak, es.value ? 'racha más larga (días)' : 'longest streak (days)'],
] as const)

const calendarLabels = computed(() =>
  es.value
    ? { calendarLabel: '{count} contribuciones en GitHub el último año', less: 'Menos', more: 'Más' }
    : { calendarLabel: '{count} GitHub contributions in the last year', less: 'Less', more: 'More' },
)

// dtfmt('%d %b %Y'): "18 Dec 2026" / "18 dic 2026"
const synced = computed(() => {
  if (!props.github.syncedAt) return '—'
  const [month, day, year] = formatDate(props.github.syncedAt, lang.value).replace(',', '').split(' ')
  return es.value ? formatDate(props.github.syncedAt, 'es') : `${day} ${month} ${year}`
})
const dot = (color: string | null) => ({ '--c': color || 'var(--mac-grey-4)' })
</script>

<template>
  <section class="about-card gh-card">
    <div class="about-card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" />
      {{ es ? 'Actividad en GitHub' : 'GitHub Activity' }}
    </div>
    <div class="about-card-body">
      <div class="gh-numbers">
        <div v-for="[value, label] in numbers" :key="label" class="gh-number">
          <strong>{{ grouped(value) }}</strong>
          <span>{{ label }}</span>
        </div>
      </div>

      <GithubCalendar :github="github" :lang="lang" :labels="calendarLabels" />

      <template v-if="github.languages.length">
        <div class="gh-section-title">
          {{ es ? 'Lenguajes en mis repos públicos' : 'Languages across my public repos' }}
        </div>
        <!-- the bar's leftover width is everything outside the top languages -->
        <div class="gh-lang-bar">
          <span
            v-for="l in github.languages"
            :key="l.name"
            :style="{ width: `${l.pct}%`, ...dot(l.color) }"
            :title="`${l.name} ${l.pct}%`"
          ></span>
        </div>
        <ul class="gh-lang-list">
          <li v-for="l in github.languages" :key="l.name" :style="dot(l.color)">
            {{ l.name }} <small>{{ l.pct }}%</small>
          </li>
        </ul>
      </template>

      <template v-if="github.pinned.length">
        <div class="gh-section-title">{{ es ? 'Repos destacados' : 'Pinned repos' }}</div>
        <div class="gh-repos">
          <a v-for="repo in github.pinned" :key="repo.url" class="gh-repo" :href="repo.url" target="_blank" rel="noopener noreferrer">
            <strong>{{ repo.name }}</strong>
            <span v-if="repo.description" class="gh-repo-desc">{{ repo.description }}</span>
            <span class="gh-repo-meta">
              <span v-if="repo.language"><span class="gh-dot" :style="dot(repo.color)"></span>{{ repo.language }}</span>
              <span v-if="repo.stars">★ {{ repo.stars }}</span>
            </span>
          </a>
        </div>
      </template>

      <div class="gh-footer">
        <a :href="`https://github.com/${username}`" target="_blank" rel="noopener noreferrer">github.com/{{ username }}</a>
        · {{ es ? 'actualizado el' : 'updated' }} {{ synced }}
      </div>
    </div>
  </section>
</template>
