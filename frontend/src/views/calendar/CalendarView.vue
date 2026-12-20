<script setup lang="ts">
// /calendar?m= (was main/workshop_calendar.html): the workshop wall calendar,
// one piece of hardware a month. Months, grid and photos come from /api/v1/calendar.
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { fetchCalendar } from '@/api/pages'
import LoadState from '@/components/LoadState.vue'
import { SkeletonLine, SkeletonText } from '@/components/skeleton'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { icon } from '@/utils/assets'
import '@/styles/pages/home.css'
import '@/styles/pages/calendar.css'

const route = useRoute()
const { lang } = useLang()
const en = computed(() => lang.value === 'en')
const t = (english: string, spanish: string) => (en.value ? english : spanish)

const month = computed(() => {
  const m = Number(route.query.m)
  return Number.isInteger(m) && m >= 1 && m <= 12 ? m : null
})
const cal = useApi((signal) => fetchCalendar(month.value, signal), { watch: [month, lang] })
const current = computed(() => (cal.data.value ? cal.data.value.months[cal.data.value.month - 1]! : null))
const prev = computed(() => (current.value ? (current.value.month === 1 ? 12 : current.value.month - 1) : 1))
const next = computed(() => (current.value ? (current.value.month === 12 ? 1 : current.value.month + 1) : 1))
const weekdays = computed(() => (en.value ? ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'] : ['Lu', 'Ma', 'Mi', 'Ju', 'Vi', 'Sá', 'Do']))

function dayClass(day: number, column: number): string {
  if (!day || !cal.data.value) return ''
  const red = column === 6 || cal.data.value.holidays.includes(day)
  const today = day === cal.data.value.todayDay
  return [red ? 'is-red' : '', today ? 'is-today' : ''].join(' ').trim()
}
const monthLink = (m: number) => ({ path: '/calendar', query: { m: String(m) } })

usePageMeta(() => ({
  title: `${t('Sensual Things', 'Cosas Sensuales')}${current.value ? ` · ${current.value.monthName}` : ''}`,
  description: t(
    'A workshop wall calendar of sensual things: one piece of hardware a month.',
    'Un calendario de taller con cosas sensuales: una pieza de hardware por mes.',
  ),
}))
</script>

<template>
  <LoadState :state="cal">
    <template #skeleton>
      <section class="welcome-card" aria-hidden="true">
        <div class="card-header"><SkeletonLine width="40%" /></div>
        <div class="wallcal-wrap">
          <article class="wallcal">
            <div class="wallcal-rings"></div>
            <span class="skeleton wallcal-photo" style="display: block; aspect-ratio: 4 / 3"></span>
            <div class="wallcal-bottom">
              <SkeletonText :lines="4" />
              <SkeletonText :lines="6" />
            </div>
          </article>
        </div>
      </section>
    </template>
    <template #default="{ data }">
      <section v-if="current" class="welcome-card">
        <div class="card-header">
          <img :src="icon('calendar.svg')" alt="" class="nav-icon" />
          {{ t(`Sensual Things · ${data.year} Calendar`, `Cosas Sensuales · Calendario ${data.year}`) }}
        </div>

        <div class="wallcal-wrap">
          <article class="wallcal" :aria-label="`${current.monthName} ${data.year}`">
            <div class="wallcal-rings" aria-hidden="true"></div>

            <figure class="wallcal-photo">
              <img
                :src="current.image"
                :alt="current.name"
                class="modal-image"
                data-modal-group="pinup"
                :data-title="current.name"
              />
              <figcaption class="wallcal-banner">
                <span class="wallcal-kicker">{{ t(`Sensual thing of ${current.monthName}`, `Cosa sensual de ${current.monthName}`) }}</span>
                <span class="wallcal-name">{{ current.name }}</span>
              </figcaption>
            </figure>

            <div class="wallcal-bottom">
              <dl class="wallcal-sheet">
                <dt>{{ t('From', 'Origen') }}</dt>
                <dd>{{ current.origin }}</dd>
                <dt>{{ t('Measurements', 'Medidas') }}</dt>
                <dd>{{ current.stats }}</dd>
                <dt>{{ t('Turn-ons', 'Le gusta') }}</dt>
                <dd>{{ current.likes }}</dd>
                <dt>{{ t('Turn-offs', 'No soporta') }}</dt>
                <dd>{{ current.dislikes }}</dd>
              </dl>

              <table class="wallcal-grid">
                <caption>{{ current.monthName }} {{ data.year }}</caption>
                <thead>
                  <tr>
                    <th v-for="d in weekdays" :key="d">{{ d }}</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="(week, w) in data.weeks" :key="w">
                    <td v-for="(day, i) in week" :key="i" :class="dayClass(day, i)">{{ day || '' }}</td>
                  </tr>
                </tbody>
              </table>
            </div>

            <footer class="wallcal-sponsor">
              <strong>{{ t('AstronautMarkus Workshop', 'Taller AstronautMarkus') }}</strong>
              <span>{{ t('Spare parts & repairs · Phone 600-ROOT', 'Repuestos y servicio técnico · Fono 600-ROOT') }}</span>
            </footer>
            <p class="wallcal-credit">
              {{ t('Photo', 'Foto') }}:
              <a :href="current.credit.url" target="_blank" rel="noopener noreferrer">{{ current.credit.author }}</a>,
              {{ current.credit.license }}, Wikimedia Commons
            </p>
          </article>

          <nav class="wallcal-nav">
            <RouterLink :to="monthLink(prev)" class="wallcal-btn">&larr; {{ data.months[prev - 1]!.monthName }}</RouterLink>
            <RouterLink :to="monthLink(next)" class="wallcal-btn">{{ data.months[next - 1]!.monthName }} &rarr;</RouterLink>
          </nav>
        </div>
      </section>

      <section class="welcome-card">
        <div class="card-header">
          <img :src="icon('photos.svg')" alt="" class="nav-icon" />
          {{ t('The whole year', 'Todo el año') }}
        </div>
        <div class="wallcal-months">
          <RouterLink
            v-for="m in data.months"
            :key="m.month"
            :to="monthLink(m.month)"
            class="wallcal-thumb"
            :aria-current="m.month === data.month ? 'page' : undefined"
          >
            <img :src="m.image" alt="" loading="lazy" />
            <span class="wallcal-thumb-month">{{ m.monthName }}</span>
            <span class="wallcal-thumb-name">{{ m.name }}</span>
          </RouterLink>
        </div>
        <div class="wallcal-credits">
          <p>
            {{
              t(
                'Real photos from Wikimedia Commons, resized and converted to WebP. Thanks to their authors:',
                'Fotos reales de Wikimedia Commons, achicadas y convertidas a WebP. Gracias a sus autores:',
              )
            }}
          </p>
          <ul>
            <li v-for="m in data.months" :key="m.month">
              {{ m.monthName }}: <a :href="m.credit.url" target="_blank" rel="noopener noreferrer">{{ m.name }}</a>,
              {{ m.credit.author }} ({{ m.credit.license }})
            </li>
          </ul>
        </div>
      </section>
    </template>
  </LoadState>
</template>
