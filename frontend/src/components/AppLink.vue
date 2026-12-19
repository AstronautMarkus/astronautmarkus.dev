<script setup lang="ts">
// A link that stays inside the SPA when the target page has moved to Vue, and
// does a full page load otherwise (Jinja pages, Flask files). So links work
// unchanged while pages migrate one by one.
import { computed } from 'vue'
import { useRouter } from 'vue-router'

const props = defineProps<{ to: string }>()
const router = useRouter()

const isSpa = computed(() => {
  if (!props.to.startsWith('/') || props.to.startsWith('//')) return false
  const match = router.resolve(props.to).matched
  return match.length > 0 && match[match.length - 1]?.name !== 'not-found'
})
</script>

<template>
  <RouterLink v-if="isSpa" :to="to"><slot /></RouterLink>
  <a v-else :href="to"><slot /></a>
</template>
