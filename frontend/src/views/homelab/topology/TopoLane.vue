<script setup lang="ts">
import type { LaneProps } from './geometry'

defineProps<LaneProps>()
</script>

<template>
  <rect :x="x" :y="y" :width="w" :height="h" rx="6" fill="#FFFFFF" :stroke="stroke" />
  <path
    :d="`M${x},${y + head}V${y + 6}a6,6 0 0 1 6,-6H${x + w - 6}a6,6 0 0 1 6,6V${y + head}Z`"
    :fill="fill"
    :stroke="stroke"
  />
</template>
