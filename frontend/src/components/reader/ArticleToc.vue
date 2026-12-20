<script setup lang="ts">
// Table of contents for an article (blog post, portfolio project). On wide
// screens it moves to the top of the right sidebar and stays open; on phones it sits above
// the text, folded, and folds again after a pick so the jump lands right.
import { ref } from 'vue'
import type { TocEntry } from '@/composables/useArticle'
import { useWideLayout } from '@/composables/useArticle'

defineProps<{ toc: TocEntry[]; activeIndex: number; label: string }>()

const wide = useWideLayout()
const open = ref(false)

function onToggle(event: Event): void {
  open.value = (event.target as HTMLDetailsElement).open
}
function onPick(): void {
  if (!wide.value) open.value = false
}
</script>

<template>
  <Teleport v-if="toc.length" to=".sidebar-right" defer :disabled="!wide">
    <nav class="article-toc" :aria-label="label">
      <details class="panel-box" :open="wide || open" @toggle="onToggle">
        <summary class="panel-header">{{ label }}</summary>
        <ol id="toc-list" @click="onPick">
          <li v-for="(entry, i) in toc" :key="entry.id" :data-depth="entry.depth">
            <a :href="`#${entry.id}`" :class="{ 'is-active': i === activeIndex }">{{ entry.text }}</a>
          </li>
        </ol>
      </details>
    </nav>
  </Teleport>
</template>
