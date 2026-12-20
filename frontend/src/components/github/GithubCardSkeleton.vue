<script setup lang="ts">
// Placeholder for GithubCard while /about loads: the five numbers and the calendar.
import { SkeletonBlock, SkeletonLine } from '@/components/skeleton'
import { useLang } from '@/composables/useLang'
import { icon } from '@/utils/assets'

const { lang } = useLang()
</script>

<template>
  <section class="about-card gh-card" aria-hidden="true">
    <div class="about-card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" />
      {{ lang === 'es' ? 'Actividad en GitHub' : 'GitHub Activity' }}
    </div>
    <div class="about-card-body">
      <div class="gh-numbers">
        <div v-for="n in 5" :key="n" class="gh-number">
          <SkeletonLine title width="50%" />
          <SkeletonLine width="80%" />
        </div>
      </div>
      <SkeletonBlock height="110px" />
    </div>
  </section>
</template>
