<script setup lang="ts">
// "System Properties" card (was _about_system.html): joke specs and resource
// meters that fill on scroll. Meter values are percentages; colors follow the
// rainbow in order.
import { computed } from 'vue'
import { SkeletonLine } from '@/components/skeleton'
import { useLang } from '@/composables/useLang'
import { icon } from '@/utils/assets'

defineProps<{ yearsCoding: number | null }>()

const { lang } = useLang()
const es = computed(() => lang.value === 'es')
const COLORS = ['green', 'yellow', 'orange', 'red', 'purple', 'blue']

const specs = computed(() =>
  es.value
    ? [
        ['Sistema', 'AstronautMarkus.Dev 2.0'],
        ['Registrado a', 'Markus'],
        ['Procesador', 'A café, 4-5 tazas al día'],
        ['Uptime', ' años programando'],
        ['Kernel', 'Darwin de día, Linux de corazón'],
        ['Ubicación', 'Chile'],
      ]
    : [
        ['System', 'AstronautMarkus.Dev 2.0'],
        ['Registered to', 'Markus'],
        ['Processor', 'Coffee-powered, 4-5 cups a day'],
        ['Uptime', ' years writing code'],
        ['Kernel', 'Darwin by day, Linux at heart'],
        ['Location', 'Chile'],
      ],
)
const meters = computed((): [string, number][] =>
  es.value
    ? [['Café en la sangre', 87], ['Curiosidad', 100], ['Sueño', 23], ['Paciencia con Windows', 4]]
    : [['Coffee in bloodstream', 87], ['Curiosity', 100], ['Sleep', 23], ['Patience for Windows', 4]],
)
</script>

<template>
  <section class="about-card" v-reveal>
    <div class="about-card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" />
      {{ es ? 'Propiedades del sistema' : 'System Properties' }}
    </div>
    <div class="about-card-body sys-body">
      <img :src="icon('linux.svg')" alt="" class="sys-logo" />
      <dl class="sys-specs">
        <template v-for="[label, value] in specs" :key="label">
          <dt>{{ label }}</dt>
          <!-- Uptime is the only live value: the years come from the API -->
          <dd v-if="label !== 'Uptime'">{{ value }}</dd>
          <dd v-else-if="yearsCoding !== null">{{ yearsCoding }}{{ value }}</dd>
          <dd v-else><SkeletonLine width="70%" /></dd>
        </template>
      </dl>
      <div class="sys-meters">
        <div class="stack-group-title">{{ es ? 'Recursos' : 'Resources' }}</div>
        <div
          v-for="([label, value], i) in meters"
          :key="label"
          class="sys-meter"
          :style="{ '--c': `var(--rainbow-${COLORS[i % COLORS.length]})`, '--v': `${value}%` }"
        >
          <span>{{ label }}</span>
          <span
            class="sys-meter-bar"
            role="meter"
            :aria-label="label"
            :aria-valuenow="value"
            aria-valuemin="0"
            aria-valuemax="100"
          ></span>
          <span class="sys-meter-value">{{ value }}%</span>
        </div>
      </div>
    </div>
  </section>
</template>
