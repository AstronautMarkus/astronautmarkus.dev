<script setup lang="ts">
// This month's page of the workshop calendar, in the right sidebar.
import AppLink from '@/components/AppLink.vue'
import { SkeletonBlock, SkeletonLine } from '@/components/skeleton'
import { useSite } from '@/composables/useSite'

const site = useSite()
</script>

<template>
  <AppLink
    v-if="site.data.value"
    :to="`/calendar?m=${site.data.value.pinup.month}`"
    class="pinup-mini"
    :title="$t('layout.pinup.title')"
  >
    <span class="pinup-mini-rings" aria-hidden="true"></span>
    <img :src="site.data.value.pinup.image" :alt="site.data.value.pinup.name" loading="lazy" />
    <span class="pinup-mini-caption">
      <span class="pinup-mini-kicker">{{
        $t('layout.pinup.kicker', { month: site.data.value.pinup.monthName })
      }}</span>
      <span class="pinup-mini-name">{{ site.data.value.pinup.name }}</span>
    </span>
    <span class="pinup-mini-sponsor">{{ $t('layout.pinup.sponsor') }}</span>
  </AppLink>
  <div v-else class="pinup-mini" aria-hidden="true">
    <SkeletonBlock aspect-ratio="3 / 4" />
    <SkeletonLine width="70%" />
    <SkeletonLine width="50%" />
  </div>
</template>
