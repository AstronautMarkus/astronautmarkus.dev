<script setup lang="ts">
// Numbered pager for reader lists (blog, later portfolio). Keeps the page's
// other query parameters (search, filters) and only changes `page`.
import type { LocationQueryRaw } from 'vue-router'
import { useRoute } from 'vue-router'
import type { Pagination } from '@/api/types'

const props = defineProps<{ pagination: Pagination; label: string; newer: string; older: string }>()
const route = useRoute()

const to = (page: number): { path: string; query: LocationQueryRaw } => ({
  path: route.path,
  query: { ...route.query, page: page === 1 ? undefined : String(page) },
})
</script>

<template>
  <nav v-if="props.pagination.pages > 1" class="reader-pager" :aria-label="label">
    <RouterLink v-if="pagination.page > 1" :to="to(pagination.page - 1)" class="reader-chip" rel="prev">{{
      newer
    }}</RouterLink>
    <template v-for="(p, i) in pagination.pageList" :key="i">
      <RouterLink
        v-if="p"
        :to="to(p)"
        class="reader-chip"
        :aria-current="p === pagination.page ? 'page' : undefined"
        >{{ p }}</RouterLink
      >
      <span v-else class="reader-chip is-disabled">&hellip;</span>
    </template>
    <RouterLink v-if="pagination.page < pagination.pages" :to="to(pagination.page + 1)" class="reader-chip" rel="next">{{
      older
    }}</RouterLink>
  </nav>
</template>
