<script setup lang="ts">
// The home page (was templates/main/home.html + _home_*.html). The welcome card
// and the 88x31 buttons are static and render at once; everything in between
// waits on /api/v1/home behind a skeleton.
import { computed } from 'vue'
import { fetchHome } from '@/api/home'
import LoadState from '@/components/LoadState.vue'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { homeCopy } from '@/content/home'
import '@/styles/pages/home.css'
import '@/styles/pages/github.css'
import HomeBlogs from './HomeBlogs.vue'
import HomeButtons from './HomeButtons.vue'
import HomeFeatured from './HomeFeatured.vue'
import HomeGuestbook from './HomeGuestbook.vue'
import HomeLatestPosts from './HomeLatestPosts.vue'
import HomeProjects from './HomeProjects.vue'
import HomeSkeleton from './HomeSkeleton.vue'
import HomeStats from './HomeStats.vue'
import HomeUpdate from './HomeUpdate.vue'
import HomeWelcome from './HomeWelcome.vue'

const { lang } = useLang()
const copy = computed(() => homeCopy[lang.value])
const home = useApi(fetchHome, { watch: [lang] })

usePageMeta(() => copy.value.meta)
</script>

<template>
  <HomeWelcome :copy="copy" />

  <LoadState :state="home">
    <template #skeleton><HomeSkeleton /></template>
    <template #default="{ data }">
      <HomeBlogs :posts="data.latestBlogs" :copy="copy" :lang="lang" />
      <HomeStats :data="data" :copy="copy" :lang="lang" />
      <HomeProjects :projects="data.projects" :copy="copy" />
      <HomeFeatured :featured="data.featured" :copy="copy" />
      <div class="home-duo">
        <HomeLatestPosts :posts="data.latestPosts" :copy="copy" :lang="lang" />
        <HomeGuestbook :entries="data.guestbook" :copy="copy" :lang="lang" />
      </div>
      <HomeUpdate :update="data.update" :copy="copy" />
    </template>
  </LoadState>

  <HomeButtons :copy="copy" />
</template>
