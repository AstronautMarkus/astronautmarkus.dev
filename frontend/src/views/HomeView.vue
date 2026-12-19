<script setup lang="ts">
// Phase 0 check page: proves the API, the proxy, i18n and skeletons are wired.
// Replaced by the real home when the layout moves over.
import LoadState from '@/components/LoadState.vue'
import { SkeletonBlock, SkeletonLine, SkeletonText } from '@/components/skeleton'
import { useLang } from '@/composables/useLang'
import { useSite } from '@/composables/useSite'

const site = useSite()
const { lang, setLang } = useLang()
</script>

<template>
  <main class="phase0">
    <h1>astronautmarkus.dev · Vue</h1>
    <button type="button" @click="setLang(lang === 'en' ? 'es' : 'en')">
      {{ $t('lang.switchTo') }}
    </button>

    <LoadState :state="site">
      <template #skeleton>
        <div class="pinup">
          <SkeletonBlock width="180px" aspect-ratio="3 / 4" />
          <div class="pinup-text">
            <SkeletonLine title width="50%" />
            <SkeletonText :lines="4" />
          </div>
        </div>
      </template>

      <template #default="{ data }">
        <div class="pinup">
          <img :src="data.pinup.image" :alt="data.pinup.name" width="180" />
          <div class="pinup-text">
            <h2>{{ data.pinup.monthName }} · {{ data.pinup.name }}</h2>
            <p>{{ data.pinup.origin }} — {{ data.pinup.stats }}</p>
            <p>♥ {{ data.pinup.likes }}</p>
            <p>✗ {{ data.pinup.dislikes }}</p>
            <img :src="data.visitorCounterUrl" alt="visitor counter" />
          </div>
        </div>
      </template>
    </LoadState>
  </main>
</template>

<style scoped>
.phase0 {
    max-width: 760px;
    margin: 0 auto;
    padding: 32px 16px;
}

.pinup {
    display: flex;
    gap: 16px;
    margin-top: 16px;
    padding: 16px;
    border: var(--frame);
    border-radius: var(--radius-card);
    background: var(--aero-glass);
}

.pinup-text { flex: 1; }
.pinup img:first-child { border-radius: var(--radius-tag); }
</style>
