<script setup lang="ts">
// Placeholder for the portfolio list: stats, filter chips and a lead card plus
// a grid, using the real classes so nothing moves when projects arrive.
import { SkeletonLine, SkeletonText } from '@/components/skeleton'
</script>

<template>
  <div aria-hidden="true">
    <div class="reader-toolbar">
      <SkeletonLine width="90px" />
    </div>
    <nav class="reader-chips">
      <span v-for="n in 6" :key="n" class="skeleton reader-chip" :style="{ width: `${50 + ((n * 23) % 40)}px` }"
        >&nbsp;</span
      >
    </nav>
    <ol class="reader-list">
      <li v-for="n in 5" :key="n" class="reader-item" :class="{ 'reader-item--lead': n === 1 }">
        <div class="reader-item-body">
          <span class="skeleton reader-item-cover"></span>
          <div class="reader-item-text">
            <SkeletonLine width="35%" />
            <SkeletonLine title width="70%" />
            <SkeletonText :lines="2" />
            <SkeletonLine width="55%" />
          </div>
        </div>
      </li>
    </ol>
  </div>
</template>
