<script setup lang="ts">
// The latest approved guestbook entries; invites the first signature while there are none.
import type { GuestbookEntry, Lang } from '@/api/types'
import AppLink from '@/components/AppLink.vue'
import type { HomeCopy } from '@/content/home'
import { icon } from '@/utils/assets'
import { formatDate, isoDay } from '@/utils/format'

defineProps<{ entries: GuestbookEntry[]; copy: HomeCopy; lang: Lang }>()
</script>

<template>
  <section class="welcome-card home-guestbook">
    <div class="card-header">
      <img :src="icon('book_open.svg')" alt="" class="nav-icon" />
      {{ copy.guestbook.header }}
    </div>
    <ul v-if="entries.length" class="gb-latest">
      <li v-for="(e, i) in entries" :key="i">
        <div class="gb-latest-head">
          <strong>{{ e.name }}</strong>
          <time :datetime="isoDay(e.createdAt)">{{ formatDate(e.createdAt, lang) }}</time>
        </div>
        <p>{{ e.message }}</p>
      </li>
    </ul>
    <p v-else class="gb-latest-empty">{{ copy.guestbook.empty }}</p>
    <div class="news-footer">
      <AppLink to="/guestbook"
        >{{ copy.guestbook.sign }} <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"
      /></AppLink>
    </div>
  </section>
</template>
