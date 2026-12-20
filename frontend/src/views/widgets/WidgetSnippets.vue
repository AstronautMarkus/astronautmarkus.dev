<script setup lang="ts">
// A card's preview and its copy-paste embed code (the `snippets` macro of
// widgets.html). The snippets carry absolute URLs: they get pasted elsewhere.
import { ref } from 'vue'
import type { WidgetCard } from '@/api/types'
import { useLang } from '@/composables/useLang'
import { copyText } from '@/utils/clipboard'

const props = defineProps<{ card: WidgetCard }>()
const { lang } = useLang()

const escapeHtml = (s: string) =>
  s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&#34;').replace(/'/g, '&#39;')

const snippets = [
  ['Markdown', `[![${props.card.label}](${props.card.img})](${props.card.link})`],
  ['HTML', `<a href="${props.card.link}"><img src="${props.card.img}" alt="${escapeHtml(props.card.label)}"></a>`],
] as const

const copied = ref<string | null>(null)
async function copy(kind: string, text: string): Promise<void> {
  await copyText(text)
  copied.value = kind
  setTimeout(() => {
    if (copied.value === kind) copied.value = null
  }, 1500)
}
</script>

<template>
  <div class="widget-body">
    <a :href="card.link" class="widget-preview"><img :src="card.img" :alt="card.label" loading="lazy" /></a>
    <template v-for="[kind, snippet] in snippets" :key="kind">
      <div class="widget-snippet-label">{{ kind }}</div>
      <div class="code-block-wrap">
        <pre class="widget-snippet"><code>{{ snippet }}</code></pre>
        <button type="button" class="code-copy-btn" :class="{ copied: copied === kind }" @click="copy(kind, snippet)">
          {{
            copied === kind ? (lang === 'es' ? '¡Copiado!' : 'Copied!') : lang === 'es' ? 'Copiar' : 'Copy'
          }}
        </button>
      </div>
    </template>
  </div>
</template>
