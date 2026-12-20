<script setup lang="ts">
// Placeholder for a blog post or portfolio project: kicker, title, lede, meta line, cover and paragraphs,
// inside .article so it keeps the reading measure.
import { SkeletonLine, SkeletonText } from '@/components/skeleton'
</script>

<template>
  <article class="article" aria-hidden="true">
    <header class="article-head">
      <SkeletonLine width="25%" />
      <SkeletonLine title width="85%" />
      <SkeletonLine title width="55%" />
      <SkeletonText :lines="2" last-width="70%" />
      <SkeletonLine width="45%" />
    </header>
    <span class="skeleton article-cover" style="aspect-ratio: 16 / 9"></span>
    <div class="prose">
      <SkeletonText :lines="4" />
      <SkeletonLine title width="40%" />
      <SkeletonText :lines="5" last-width="40%" />
      <SkeletonText :lines="3" last-width="75%" />
    </div>
  </article>
</template>
