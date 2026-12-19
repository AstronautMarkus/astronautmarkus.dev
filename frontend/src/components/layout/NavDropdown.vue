<script setup lang="ts">
// The "Extras" menu in the main nav (was static/js/nav-dropdown.js).
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'

defineProps<{ label: string; icon: string }>()

const open = ref(false)
const root = ref<HTMLElement | null>(null)
const route = useRoute()

function onDocumentClick(event: MouseEvent): void {
  if (root.value && !root.value.contains(event.target as Node)) open.value = false
}
function onKeydown(event: KeyboardEvent): void {
  if (event.key === 'Escape') open.value = false
}

watch(() => route.fullPath, () => (open.value = false))
onMounted(() => {
  document.addEventListener('click', onDocumentClick)
  document.addEventListener('keydown', onKeydown)
})
onBeforeUnmount(() => {
  document.removeEventListener('click', onDocumentClick)
  document.removeEventListener('keydown', onKeydown)
})
</script>

<template>
  <div ref="root" class="nav-dropdown" :class="{ open }">
    <a href="#" class="nav-dropdown-toggle" :aria-expanded="open" @click.prevent="open = !open">
      <img :src="icon" alt="" class="nav-icon" />{{ label }} <span class="nav-caret">&#9662;</span>
    </a>
    <div class="nav-dropdown-menu">
      <slot />
    </div>
  </div>
</template>
