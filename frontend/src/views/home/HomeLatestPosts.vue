<script setup lang="ts">
import type { Lang, PostLink } from '@/api/types'
import AppLink from '@/components/AppLink.vue'
import type { HomeCopy } from '@/content/home'
import { icon } from '@/utils/assets'
import { formatDate } from '@/utils/format'

defineProps<{ posts: PostLink[]; copy: HomeCopy; lang: Lang }>()
</script>

<template>
  <section v-if="posts.length" class="welcome-card">
    <div class="card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" />
      {{ copy.posts.header }}
    </div>
    <table class="news-table">
      <tbody>
        <tr v-for="post in posts" :key="post.slug">
          <td class="news-date">{{ formatDate(post.createdAt, lang) }}</td>
          <td>
            <AppLink :to="`/blog/${post.slug}`">{{ post.title }}</AppLink>
          </td>
        </tr>
      </tbody>
    </table>
    <div class="news-footer">
      <AppLink to="/blog/"
        >{{ copy.posts.more }} <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"
      /></AppLink>
    </div>
  </section>
</template>
