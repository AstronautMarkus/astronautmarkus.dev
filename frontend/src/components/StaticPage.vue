<script setup lang="ts">
// A hand-written page with an English and a Spanish body (the old xxx.html /
// xxx_es.html pair). Extra attributes go to the body.
import { computed, type Component } from 'vue'
import type { Lang } from '@/api/types'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'

defineOptions({ inheritAttrs: false })

const props = defineProps<{
  bodies: Record<Lang, Component>
  meta: Record<Lang, { title: string; description: string }>
}>()

const { lang } = useLang()
const body = computed(() => props.bodies[lang.value])

usePageMeta(() => props.meta[lang.value])
</script>

<template>
  <component :is="body" v-bind="$attrs" />
</template>
