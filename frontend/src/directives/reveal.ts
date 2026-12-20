import type { Directive } from 'vue'
import { prefersReducedMotion } from '@/composables/useInView'

// v-reveal: Jinja's [data-reveal] + static/js/reveal.js. The element starts in
// its hidden/empty state (.reveal, styled per page) and gets .in-view once it
// scrolls into view; with reduced motion nothing is armed, so it just shows.
const observed = new WeakMap<Element, IntersectionObserver>()

export const vReveal: Directive<HTMLElement> = {
  mounted(el) {
    if (prefersReducedMotion()) return
    el.classList.add('reveal')
    const observer = new IntersectionObserver(
      (entries) => {
        if (!entries.some((e) => e.isIntersecting)) return
        el.classList.add('in-view')
        observer.disconnect()
      },
      { threshold: 0.2 },
    )
    observer.observe(el)
    observed.set(el, observer)
  },
  unmounted(el) {
    observed.get(el)?.disconnect()
    observed.delete(el)
  },
}

declare module 'vue' {
  interface GlobalDirectives {
    vReveal: typeof vReveal
  }
}
