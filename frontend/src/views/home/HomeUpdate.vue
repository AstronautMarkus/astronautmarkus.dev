<script setup lang="ts">
// The newest site update; the rest live on /news.
import type { SiteUpdate } from '@/api/types'
import AppLink from '@/components/AppLink.vue'
import { fill, type HomeCopy } from '@/content/home'
import { icon } from '@/utils/assets'

defineProps<{ update: SiteUpdate; copy: HomeCopy }>()
</script>

<template>
  <section class="welcome-card alert-card">
    <div class="card-header alert-header">
      <img :src="icon(update.icon)" alt="" class="nav-icon" />
      {{ fill(copy.update.header, { version: update.version }) }}
    </div>
    <div class="alert-stripe"></div>
    <div class="alert-body">
      <div class="alert-intro">{{ update.intro }}</div>
      <ul class="alert-list">
        <li v-for="(change, i) in update.changes" :key="i">
          <span class="alert-tag" :class="change.tagClass">{{ change.tagLabel }}</span> {{ change.text }}
        </li>
      </ul>
      <AppLink v-if="update.moreCount" :to="`/news#${update.id}`" class="alert-more">{{
        fill(copy.update.more, { count: update.moreCount })
      }}</AppLink>
    </div>
    <div class="alert-footer">
      <AppLink to="/news#updates"
        >{{ copy.update.all }} <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"
      /></AppLink>
    </div>
  </section>
</template>
