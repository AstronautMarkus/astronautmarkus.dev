<script setup lang="ts">
// A hand-written page with an English and a Spanish body (the old xxx.html /
// xxx_es.html pair). Bodies that show CDN images wait for the CDN base from
// /api/v1/site; on a first visit that is a skeleton for a moment, after that
// it is instant. Extra attributes go to the body.
import { computed, type Component } from 'vue'
import type { Lang } from '@/api/types'
import { SkeletonLine, SkeletonText } from '@/components/skeleton'
import { useCdn } from '@/composables/useCdn'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { useSite } from '@/composables/useSite'

defineOptions({ inheritAttrs: false })

const props = withDefaults(
  defineProps<{
    bodies: Record<Lang, Component>
    meta: Record<Lang, { title: string; description: string }>
    /** the page's card class, for the skeleton */
    card: string
    cdn?: boolean
  }>(),
  { cdn: true },
)

const { lang } = useLang()
const { ready } = useCdn()
const site = useSite()
const body = computed(() => props.bodies[lang.value])
const show = computed(() => !props.cdn || ready.value)

usePageMeta(() => props.meta[lang.value])
</script>

<template>
  <component :is="body" v-if="show" v-bind="$attrs" />
  <template v-else-if="site.showSkeleton.value">
    <section v-for="n in 2" :key="n" :class="card" aria-hidden="true">
      <div :class="`${card}-header`"><SkeletonLine width="30%" /></div>
      <div :class="`${card}-body`" style="display: block">
        <SkeletonText :lines="n === 1 ? 6 : 4" last-width="60%" />
      </div>
    </section>
  </template>
</template>
