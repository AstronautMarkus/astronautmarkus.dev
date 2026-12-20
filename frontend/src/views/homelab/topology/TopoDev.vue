<script setup lang="ts">
import { computed } from 'vue'
import type { DevProps } from './geometry'

const props = defineProps<DevProps>()

const labels = computed(() => {
  const { x, y, w, h, lines, pos, ly } = props
  const n = lines.length
  return lines.map((text, i) => {
    if (pos === 'below') return { text, x, y: (ly || y + h / 2 + 13) + i * 12, anchor: 'middle' }
    if (pos === 'above') return { text, x, y: y - h / 2 - 8 - (n - 1 - i) * 12, anchor: 'middle' }
    const ty = y + 4 - (n - 1) * 6 + i * 12
    return pos === 'left'
      ? { text, x: x - w / 2 - 8, y: ty, anchor: 'end' }
      : { text, x: x + w / 2 + 8, y: ty, anchor: 'start' }
  })
})
</script>

<template>
  <g class="dev">
    <use :href="`#ico-${icon}`" :x="x - w / 2" :y="y - h / 2" :width="w" :height="h" />
    <template v-if="icon === 'ap'">
      <path class="wave" :d="`M${x - 6},${y - h / 2 + 9}a8,8 0 0 1 12,0`" />
      <path class="wave w2" :d="`M${x - 9.5},${y - h / 2 + 5}a13,13 0 0 1 19,0`" />
    </template>
    <template v-else-if="icon === 'ceilap'">
      <path class="wave" :d="`M${x - 6},${y + h / 2 + 3}a8,8 0 0 0 12,0`" />
      <path class="wave w2" :d="`M${x - 9.5},${y + h / 2 + 6}a13,13 0 0 0 19,0`" />
    </template>
    <text
      v-for="(label, i) in labels"
      :key="i"
      :x="label.x"
      :y="label.y"
      :text-anchor="label.anchor"
      :class="i === 0 ? 'n' : undefined"
      >{{ label.text }}</text
    >
  </g>
</template>
