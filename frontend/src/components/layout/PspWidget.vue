<script setup lang="ts">
// Decoration on the right of the banner: a PSP photo with a random GIF
// playing in its screen. Every few seconds a burst of static changes channel.
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { prefersReducedMotion } from '@/composables/useInView'
import { staticUrl } from '@/utils/assets'

// files in public/static/images/psp/: add one there and list it here
const GIFS = [
  'cat-licking.webp',
  'frutiger-aero-frutiger-laugh.webp',
  'frutiger-aero.webp',
  'fumo-fumofumo.webp',
  'master-chief-new-year-new-me.webp',
  'reimu-tohou.webp',
  'windows-7.webp',
].map((name) => staticUrl(`images/psp/${name}`))

const CHANNEL_MS = 8000
const STATIC_MS = 500

const pick = (skip?: string): string => {
  const pool = GIFS.filter((g) => g !== skip)
  const from = pool.length ? pool : GIFS
  return from[Math.floor(Math.random() * from.length)]
}

const root = ref<HTMLElement | null>(null)
const gif = ref(pick())
const tuning = ref(false)
let timer: number | undefined

const changeChannel = async (): Promise<void> => {
  // hidden under 1100px or in a background tab: don't download GIFs nobody sees
  if (tuning.value || document.hidden || !root.value?.offsetParent) return
  tuning.value = true
  const next = pick(gif.value)
  const img = new Image()
  img.src = next
  // the static lasts half a second, or until the next GIF has loaded
  await Promise.all([new Promise((r) => setTimeout(r, STATIC_MS)), img.decode().catch(() => {})])
  gif.value = next
  tuning.value = false
}

onMounted(() => {
  if (!prefersReducedMotion()) timer = window.setInterval(changeChannel, CHANNEL_MS)
})
onBeforeUnmount(() => clearInterval(timer))
</script>

<template>
  <div ref="root" class="psp" aria-hidden="true">
    <div class="psp-screen">
      <img :src="gif" alt="" loading="lazy" />
      <div v-show="tuning" class="psp-static"></div>
    </div>
    <img :src="staticUrl('images/home/psp.webp')" alt="" class="psp-body" width="800" height="345" loading="lazy" />
  </div>
</template>
