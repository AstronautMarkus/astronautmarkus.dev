<script setup lang="ts">
// Global lightbox (was static/js/image-modal.js). Any element with the
// `modal-image` class opens it, including images inside v-html content such
// as rendered Markdown, because clicks are caught at the document level.
//   data-full        full-size URL (else the <img>'s own src, or an <img> inside it)
//   data-title       caption title (else the <img>'s alt)
//   data-desc        caption description
//   data-modal-group browse set for prev/next (default "default")
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { icon } from '@/utils/assets'

interface Slide {
  full: string
  title: string
  desc: string
}

const slides = ref<Slide[]>([])
const current = ref(0)
const isOpen = ref(false)
const slide = computed(() => slides.value[current.value])

function slideFor(el: Element): Slide {
  const img = el instanceof HTMLImageElement ? el : el.querySelector('img')
  return {
    full: el.getAttribute('data-full') || img?.currentSrc || img?.src || '',
    title: el.getAttribute('data-title') || img?.alt || '',
    desc: el.getAttribute('data-desc') || '',
  }
}

function show(index: number): void {
  const n = slides.value.length
  current.value = ((index % n) + n) % n
}

function openFrom(trigger: Element): void {
  const group = trigger.getAttribute('data-modal-group') || 'default'
  const members = [...document.querySelectorAll('.modal-image')].filter(
    (el) => (el.getAttribute('data-modal-group') || 'default') === group,
  )
  slides.value = members.map(slideFor)
  show(Math.max(members.indexOf(trigger), 0))
  isOpen.value = true
  document.body.style.overflow = 'hidden'
}

function close(): void {
  isOpen.value = false
  document.body.style.overflow = ''
}

function onClick(event: MouseEvent): void {
  const trigger = (event.target as Element | null)?.closest?.('.modal-image')
  if (!trigger) return
  event.preventDefault()
  openFrom(trigger)
}

function onKeydown(event: KeyboardEvent): void {
  if (isOpen.value) {
    if (event.key === 'Escape') close()
    else if (event.key === 'ArrowLeft') show(current.value - 1)
    else if (event.key === 'ArrowRight') show(current.value + 1)
    return
  }
  const target = event.target as Element | null
  if ((event.key === 'Enter' || event.key === ' ') && target?.classList?.contains('modal-image')) {
    event.preventDefault()
    openFrom(target)
  }
}

// Triggers are reachable by keyboard, as the old script made them.
const observer = new MutationObserver(() => {
  document.querySelectorAll('.modal-image:not([tabindex])').forEach((el) => el.setAttribute('tabindex', '0'))
})

onMounted(() => {
  document.addEventListener('click', onClick)
  document.addEventListener('keydown', onKeydown)
  observer.observe(document.body, { childList: true, subtree: true })
})
onBeforeUnmount(() => {
  document.removeEventListener('click', onClick)
  document.removeEventListener('keydown', onKeydown)
  observer.disconnect()
  close()
})
</script>

<template>
  <div class="image-modal-overlay" :class="{ open: isOpen }" @click.self="close">
    <div class="image-modal" role="dialog" aria-modal="true" :aria-label="$t('layout.imageViewer')">
      <div class="image-modal-header">
        <span class="image-modal-counter">{{ slides.length ? `${current + 1} / ${slides.length}` : '' }}</span>
        <button type="button" class="image-modal-close" :aria-label="$t('common.close')" @click="close">
          <img :src="icon('cross.svg')" alt="" class="nav-icon" />
        </button>
      </div>
      <div class="image-modal-body">
        <button
          v-show="slides.length > 1"
          type="button"
          class="image-modal-nav prev"
          :aria-label="$t('common.previous')"
          @click="show(current - 1)"
        >
          <img :src="icon('resultset_previous.svg')" alt="" class="nav-icon" />
        </button>
        <img v-if="isOpen && slide" :src="slide.full" :alt="slide.title" class="image-modal-img" />
        <button
          v-show="slides.length > 1"
          type="button"
          class="image-modal-nav next"
          :aria-label="$t('common.next')"
          @click="show(current + 1)"
        >
          <img :src="icon('resultset_next.svg')" alt="" class="nav-icon" />
        </button>
      </div>
      <div v-show="slide && (slide.title || slide.desc)" class="image-modal-caption">
        <div class="image-modal-title">{{ slide?.title }}</div>
        <div v-show="slide?.desc" class="image-modal-desc">{{ slide?.desc }}</div>
      </div>
    </div>
  </div>
</template>
