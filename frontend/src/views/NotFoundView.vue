<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import { usePageMeta } from '@/composables/usePageMeta'
import { icon } from '@/utils/assets'

const { t } = useI18n()
usePageMeta(() => ({ title: t('notFound.title') }))
</script>

<template>
  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('warning.svg')" alt="" class="nav-icon" />
      404 · {{ $t('notFound.title') }}
    </div>
    <div class="card-text" style="padding: 12px">
      <p>{{ $t('notFound.body') }}</p>
      <p>
        <RouterLink to="/">{{ $t('notFound.back') }}</RouterLink>
      </p>
    </div>
  </section>
</template>
