<script setup lang="ts">
// Decoration on the right of the banner: a PSP photo with a random GIF
// playing in its screen. One GIF is picked per visit.
import { staticUrl } from '@/utils/assets'

// files in public/static/images/psp/: add one there and list it here
const GIFS = [
  'cat-licking.gif',
  'frutiger-aero-frutiger-laugh.gif',
  'frutiger-aero.gif',
  'fumo-fumofumo.gif',
  'master-chief-new-year-new-me.gif',
  'reimu-tohou.gif',
  'windows-7.gif',
].map((name) => staticUrl(`images/psp/${name}`))

const gif = GIFS[Math.floor(Math.random() * GIFS.length)]
</script>

<template>
  <div class="psp" aria-hidden="true">
    <div class="psp-screen"><img :src="gif" alt="" loading="lazy" /></div>
    <img :src="staticUrl('images/home/psp.webp')" alt="" class="psp-body" width="800" height="345" loading="lazy" />
  </div>
</template>
