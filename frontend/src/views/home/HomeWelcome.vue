<script setup lang="ts">
// Bio + avatar, and the SDLC as a classic click-wheel music player: each stage
// is a "track", its caption the lyrics. The player is a photo of the device
// with a live screen set into its window and invisible buttons laid over the
// printed wheel (MENU, previous, next, play/pause and the centre button).
// Spinning the wheel (drag in a circle, or the mouse wheel over it) steps
// through the stages. Autoplays once in view unless motion is reduced.
import { computed, onBeforeUnmount, ref } from 'vue'
import type { HomeCopy } from '@/content/home'
import { prefersReducedMotion, useInViewOnce } from '@/composables/useInView'
import { icon, staticUrl } from '@/utils/assets'
import '@/styles/pages/ipod.css'

const props = defineProps<{ copy: HomeCopy }>()

const TRACK_MS = 7000
const LENGTHS = ['3:12', '4:05', '5:47', '2:58', '3:33', '6:01']
const COLORS = ['green', 'yellow', 'orange', 'red', 'purple', 'blue']
/** degrees of wheel travel per step, like the detents of the real thing */
const SPIN_STEP = 36
/** mouse-wheel delta per step */
const WHEEL_STEP = 60

const player = ref<HTMLElement | null>(null)
const index = ref(0)
const playing = ref(false)
const progress = ref(0)
/** what the screen shows: the now-playing view or the stage list */
const view = ref<'now' | 'menu'>('now')
/** highlighted row in the menu */
const cursor = ref(0)

const tracks = computed(() => props.copy.player.tracks)
const track = computed(() => tracks.value[index.value]!)
const seconds = (len: string): number => {
  const [m, s] = len.split(':').map(Number)
  return (m ?? 0) * 60 + (s ?? 0)
}
const clock = (n: number): string => `${Math.floor(n / 60)}:${String(Math.floor(n % 60)).padStart(2, '0')}`
const pad2 = (n: number): string => String(n).padStart(2, '0')
const length = computed(() => seconds(LENGTHS[index.value]!))
const elapsed = computed(() => clock(progress.value * length.value))
/** what's left, shown as -m:ss on the right like the real thing */
const remaining = computed(() => clock(length.value - Math.floor(progress.value * length.value)))
const wrap = (n: number): number => (n + tracks.value.length) % tracks.value.length

let start = 0
let done = 0
let raf = 0

function show(n: number): void {
  index.value = wrap(n)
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

// ── the wheel's buttons ────────────────────────────────────────────────
function pressMenu(): void {
  if (view.value === 'now') {
    cursor.value = index.value
    view.value = 'menu'
  } else {
    view.value = 'now'
  }
}

function step(dir: 1 | -1): void {
  if (view.value === 'menu') cursor.value = wrap(cursor.value + dir)
  else show(index.value + dir)
}

function pressCenter(): void {
  if (view.value === 'menu') pick(cursor.value)
  else play(!playing.value)
}

function pick(n: number): void {
  show(n)
  view.value = 'now'
  if (!playing.value) play(true)
}

// ── spinning the wheel ─────────────────────────────────────────────────
// A drag only becomes a spin once it has turned a full step: until then the
// pointer is not captured, so a plain press still clicks the button under it.
const wheel = ref<HTMLElement | null>(null)
let lastAngle: number | null = null
let turned = 0
let spun = false

function angleOf(e: PointerEvent): number {
  const r = wheel.value!.getBoundingClientRect()
  return (Math.atan2(e.clientY - (r.top + r.height / 2), e.clientX - (r.left + r.width / 2)) * 180) / Math.PI
}

function spinStart(e: PointerEvent): void {
  if (e.button !== 0) return
  lastAngle = angleOf(e)
  turned = 0
  spun = false
}

function spinMove(e: PointerEvent): void {
  if (lastAngle === null) return
  const a = angleOf(e)
  let d = a - lastAngle
  if (d > 180) d -= 360
  if (d < -180) d += 360
  lastAngle = a
  turned += d
  while (Math.abs(turned) >= SPIN_STEP) {
    const dir = turned > 0 ? 1 : -1
    step(dir)
    turned -= dir * SPIN_STEP
    if (!spun) {
      spun = true
      try {
        wheel.value?.setPointerCapture(e.pointerId)
      } catch {
        // the pointer is already gone: nothing to hold on to
      }
    }
  }
}

function spinEnd(): void {
  lastAngle = null
}

/** a button on the wheel ignores the release that ends a spin */
function onWheelButton(action: () => void): void {
  if (spun) {
    spun = false
    return
  }
  action()
}

let wheelDelta = 0
function onMouseWheel(e: WheelEvent): void {
  e.preventDefault()
  wheelDelta += e.deltaY
  while (Math.abs(wheelDelta) >= WHEEL_STEP) {
    const dir = wheelDelta > 0 ? 1 : -1
    step(dir)
    wheelDelta -= dir * WHEEL_STEP
  }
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
        class="ipod"
        :class="{ 'is-playing': playing }"
        :style="{ '--c': `var(--rainbow-${COLORS[index]})` }"
        role="group"
        :aria-label="copy.player.label"
      >
        <img :src="staticUrl('images/home/ipod.webp')" alt="" class="ipod-body" width="500" height="432" />

        <div class="ipod-screen" aria-live="polite">
          <div class="ipod-status">
            <span class="ipod-status-play" aria-hidden="true"></span>
            <span class="ipod-status-title">{{
              view === 'menu' ? copy.player.library : playing ? copy.player.playing : copy.player.paused
            }}</span>
            <span class="ipod-battery" aria-hidden="true"></span>
          </div>

          <div v-if="view === 'now'" class="ipod-now">
            <div class="ipod-track">
              <div class="ipod-art" aria-hidden="true">
                <span class="ipod-art-no">{{ pad2(index + 1) }}</span>
                <span class="ipod-viz"><i v-for="n in 7" :key="n" :style="{ '--d': `${((n * 37) % 11) / 10}s` }"></i></span>
              </div>
              <div class="ipod-meta">
                <div class="ipod-title">{{ track.stage }}</div>
                <div class="ipod-artist">AstronautMarkus</div>
                <div class="ipod-album">SDLC · {{ pad2(index + 1) }}/{{ pad2(tracks.length) }}</div>
              </div>
            </div>
            <p class="ipod-desc">{{ track.desc }}</p>
            <div class="ipod-progress">
              <span>{{ elapsed }}</span>
              <span class="ipod-bar"><span class="ipod-fill" :style="{ transform: `scaleX(${progress})` }"></span></span>
              <span>-{{ remaining }}</span>
            </div>
          </div>

          <ol v-else class="ipod-menu">
            <li v-for="(t, i) in tracks" :key="t.stage">
              <button
                type="button"
                :class="{ 'is-cursor': i === cursor }"
                :aria-current="i === index ? 'true' : undefined"
                @click="pick(i)"
              >
                <span class="ipod-menu-no">{{ pad2(i + 1) }}</span>
                <span class="ipod-menu-name">{{ t.stage }}</span>
                <span v-if="i === index && playing" class="ipod-menu-playing" aria-hidden="true"></span>
                <span class="ipod-menu-chevron" aria-hidden="true">›</span>
              </button>
            </li>
          </ol>
        </div>

        <!-- the click wheel: invisible buttons over the printed labels -->
        <div
          ref="wheel"
          class="ipod-wheel"
          @pointerdown="spinStart"
          @pointermove="spinMove"
          @pointerup="spinEnd"
          @pointercancel="spinEnd"
          @wheel="onMouseWheel"
        >
          <button
            type="button"
            class="ipod-key ipod-key--menu"
            :aria-label="copy.player.menu"
            :aria-pressed="view === 'menu'"
            @click="onWheelButton(pressMenu)"
          ></button>
          <button
            type="button"
            class="ipod-key ipod-key--prev"
            :aria-label="copy.player.previous"
            @click="onWheelButton(() => step(-1))"
          ></button>
          <button
            type="button"
            class="ipod-key ipod-key--next"
            :aria-label="copy.player.next"
            @click="onWheelButton(() => step(1))"
          ></button>
          <button
            type="button"
            class="ipod-key ipod-key--play"
            :aria-label="copy.player.toggle"
            @click="onWheelButton(() => play(!playing))"
          ></button>
          <button
            type="button"
            class="ipod-key ipod-key--center"
            :aria-label="view === 'menu' ? copy.player.select : copy.player.toggle"
            @click="onWheelButton(pressCenter)"
          ></button>
        </div>
      </div>
    </div>
  </section>
</template>
