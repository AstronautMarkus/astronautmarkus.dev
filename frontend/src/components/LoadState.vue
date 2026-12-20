<script setup lang="ts" generic="T">
// Wraps a view's three states: skeleton while loading, an error with retry,
// then the content. Usage:
//   <LoadState :state="home">
//     <template #skeleton><HomeSkeleton /></template>
//     <template #default="{ data }">...</template>
//   </LoadState>
import { useI18n } from 'vue-i18n'
import type { UseApi } from '@/composables/useApi'

const props = defineProps<{ state: UseApi<T> }>()
defineSlots<{
  default(props: { data: T }): unknown
  skeleton(): unknown
  error?(props: { error: Error; retry: () => Promise<void> }): unknown
}>()

const { t } = useI18n()
</script>

<template>
  <!-- no wrapper element: page CSS has direct-child rules (e.g. .main-content--reader > .page-view > .article) -->
  <slot v-if="props.state.error.value" name="error" :error="props.state.error.value" :retry="props.state.refresh">
    <div class="load-error" role="alert">
      <p>{{ t('common.loadError') }}</p>
      <button type="button" @click="props.state.refresh()">{{ t('common.retry') }}</button>
    </div>
  </slot>
  <slot v-else-if="props.state.data.value !== null" :data="props.state.data.value as T" />
  <slot v-else-if="props.state.showSkeleton.value" name="skeleton" />
</template>
