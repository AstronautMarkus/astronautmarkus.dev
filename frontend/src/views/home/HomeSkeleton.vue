<script setup lang="ts">
// Placeholders for the home sections that wait on /api/v1/home, laid out with
// the real cards' classes so the page doesn't jump when the data lands.
import { SkeletonBlock, SkeletonLine, SkeletonText } from '@/components/skeleton'
</script>

<template>
  <div aria-hidden="true">
    <!-- latest blogs -->
    <section class="welcome-card">
      <div class="card-header"><SkeletonLine width="120px" /></div>
      <div class="latest-projects">
        <div v-for="n in 4" :key="n" class="latest-project">
          <SkeletonBlock aspect-ratio="16 / 10" />
          <SkeletonLine width="75%" />
          <SkeletonLine width="50%" />
        </div>
      </div>
    </section>

    <!-- rap sheet -->
    <section class="welcome-card alert-card stats-card">
      <div class="card-header alert-header"><SkeletonLine width="120px" /></div>
      <div class="alert-stripe"></div>
      <div class="stats-body">
        <div class="stats-grid">
          <div v-for="n in 9" :key="n" class="stat">
            <SkeletonLine title width="55%" />
            <SkeletonLine width="80%" />
            <SkeletonLine width="65%" />
          </div>
        </div>
      </div>
      <div class="alert-footer"><SkeletonLine width="180px" /></div>
    </section>

    <!-- latest projects -->
    <section class="welcome-card">
      <div class="card-header"><SkeletonLine width="140px" /></div>
      <div class="latest-projects">
        <div v-for="n in 4" :key="n" class="latest-project">
          <SkeletonBlock aspect-ratio="16 / 9" />
          <SkeletonLine width="75%" />
          <SkeletonLine width="50%" />
        </div>
      </div>
    </section>

    <!-- featured -->
    <section class="welcome-card">
      <div class="card-header"><SkeletonLine width="150px" /></div>
      <ul class="featured-list">
        <li v-for="n in 3" :key="n" class="featured-item">
          <SkeletonBlock width="32px" height="32px" />
          <div class="featured-text">
            <SkeletonLine width="35%" />
            <SkeletonText :lines="2" last-width="70%" />
          </div>
        </li>
      </ul>
    </section>

    <!-- latest posts + guestbook -->
    <div class="home-duo">
      <section v-for="n in 2" :key="n" class="welcome-card">
        <div class="card-header"><SkeletonLine width="160px" /></div>
        <div style="padding: 10px 12px">
          <SkeletonText :lines="4" last-width="80%" />
        </div>
      </section>
    </div>

    <!-- latest update -->
    <section class="welcome-card alert-card">
      <div class="card-header alert-header"><SkeletonLine width="220px" /></div>
      <div class="alert-stripe"></div>
      <div class="alert-body">
        <SkeletonText :lines="2" />
        <SkeletonText :lines="5" last-width="90%" />
      </div>
    </section>
  </div>
</template>
