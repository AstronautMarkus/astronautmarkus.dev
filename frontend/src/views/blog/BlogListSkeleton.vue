<script setup lang="ts">
// Placeholder for the post list: a lead card and a grid of smaller ones, in the
// real list's classes so the layout holds when posts arrive.
import { SkeletonLine, SkeletonText } from '@/components/skeleton'

// `lead`: page 1 opens with the wide card, like the real list.
withDefaults(defineProps<{ lead?: boolean }>(), { lead: true })
</script>

<template>
  <ol class="reader-list" aria-hidden="true">
    <li v-for="n in 7" :key="n" class="reader-item" :class="{ 'reader-item--lead': lead && n === 1 }">
      <div class="reader-item-body">
        <!-- the cover's size comes from reader.css (16:9, half width on the lead card) -->
        <span class="skeleton reader-item-cover"></span>
        <div class="reader-item-text">
          <SkeletonLine width="40%" />
          <SkeletonLine title :width="lead && n === 1 ? '75%' : '85%'" />
          <SkeletonText :lines="lead && n === 1 ? 3 : 2" />
        </div>
      </div>
    </li>
  </ol>
</template>
