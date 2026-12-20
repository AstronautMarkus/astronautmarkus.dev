<script setup lang="ts">
// Bio + avatar, and the SDLC as a 2007 media player: each stage is a "track",
// its caption the lyrics. Autoplays once in view unless motion is reduced.
import { computed, onBeforeUnmount, ref } from 'vue'
import type { HomeCopy } from '@/content/home'
import { prefersReducedMotion, useInViewOnce } from '@/composables/useInView'
import { icon } from '@/utils/assets'

const props = defineProps<{ copy: HomeCopy }>()

const TRACK_MS = 7000
const LENGTHS = ['3:12', '4:05', '5:47', '2:58', '3:33', '6:01']
const COLORS = ['green', 'yellow', 'orange', 'red', 'purple', 'blue']

const player = ref<HTMLElement | null>(null)
const index = ref(0)
const playing = ref(false)
const progress = ref(0)

const tracks = computed(() => props.copy.player.tracks)
const track = computed(() => tracks.value[index.value]!)
const seconds = (len: string): number => {
  const [m, s] = len.split(':').map(Number)
  return (m ?? 0) * 60 + (s ?? 0)
}
const clock = (n: number): string => `${Math.floor(n / 60)}:${String(Math.floor(n % 60)).padStart(2, '0')}`
const pad2 = (n: number): string => String(n).padStart(2, '0')
const elapsed = computed(() => clock(progress.value * seconds(LENGTHS[index.value]!)))

let start = 0
let done = 0
let raf = 0

function show(n: number): void {
  index.value = (n + tracks.value.length) % tracks.value.length
  done = 0
  start = performance.now()
  progress.value = 0
}

function tick(now: number): void {
  const f = Math.min((done + now - start) / TRACK_MS, 1)
  progress.value = f
  if (f >= 1) show(index.value + 1)
  raf = requestAnimationFrame(tick)
}

function play(on: boolean): void {
  playing.value = on
  cancelAnimationFrame(raf)
  if (on) {
    start = performance.now()
    raf = requestAnimationFrame(tick)
  } else {
    done += performance.now() - start
  }
}

function pick(n: number): void {
  show(n)
  if (!playing.value) play(true)
}

useInViewOnce(
  player,
  () => {
    if (!prefersReducedMotion()) play(true)
  },
  0.4,
)
onBeforeUnmount(() => cancelAnimationFrame(raf))
</script>

<template>
  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" />
      {{ copy.welcome.header }}
    </div>
    <div class="welcome-body">
      <div class="welcome-text">
        <a class="feature-image" href="https://github.com/astronautmarkus" target="_blank" aria-label="GitHub"></a>
        <div class="card-text">
          <p v-for="(paragraph, i) in copy.welcome.bio" :key="i">{{ paragraph }}</p>
        </div>
      </div>

      <div
        ref="player"
        class="player"
        :class="{ 'is-playing': playing }"
        :style="{ '--c': `var(--rainbow-${COLORS[index]})` }"
        :aria-label="copy.player.label"
      >
        <div class="player-lcd">
          <div class="player-lcd-top">
            <span class="player-state">{{ playing ? copy.player.playing : copy.player.paused }}</span>
            <span>{{ pad2(index + 1) }}/{{ pad2(tracks.length) }}</span>
          </div>
          <div class="player-title">{{ track.stage }}</div>
          <div class="player-artist">AstronautMarkus · SDLC (Full Cycle Edition)</div>
          <p class="player-desc">{{ track.desc }}</p>
          <div class="player-viz" aria-hidden="true">
            <i v-for="n in 18" :key="n" :style="{ '--d': `${((n * 37) % 11) / 10}s` }"></i>
          </div>
          <div class="player-progress">
            <span>{{ elapsed }}</span>
            <span class="player-bar"><span class="player-fill" :style="{ width: `${progress * 100}%` }"></span></span>
            <span>{{ LENGTHS[index] }}</span>
          </div>
        </div>
        <div class="player-controls">
          <button type="button" class="player-btn" :aria-label="copy.player.previous" @click="show(index - 1)">
            <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 3h2v10H3zM14 3v10L6 8z" /></svg>
          </button>
          <button
            type="button"
            class="player-btn player-btn--play"
            :aria-label="copy.player.toggle"
            @click="play(!playing)"
          >
            <svg class="icon-play" viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 2.5v11l9-5.5z" /></svg>
            <svg class="icon-pause" viewBox="0 0 16 16" aria-hidden="true">
              <path d="M3.5 2.5h3.2v11H3.5zM9.3 2.5h3.2v11H9.3z" />
            </svg>
          </button>
          <button type="button" class="player-btn" :aria-label="copy.player.next" @click="show(index + 1)">
            <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M11 3h2v10h-2zM2 3v10l8-5z" /></svg>
          </button>
          <span class="player-volume" aria-hidden="true"><span class="player-volume-knob"></span></span>
        </div>
        <ol class="player-list">
          <li v-for="(t, i) in tracks" :key="t.stage" :style="{ '--c': `var(--rainbow-${COLORS[i]})` }">
            <button type="button" :aria-current="i === index ? 'true' : undefined" @click="pick(i)">
              <span class="player-list-no">{{ pad2(i + 1) }}</span>
              <span class="player-list-name">{{ t.stage }}</span>
              <span class="player-list-len">{{ LENGTHS[i] }}</span>
            </button>
          </li>
        </ol>
      </div>
    </div>
  </section>
</template>
