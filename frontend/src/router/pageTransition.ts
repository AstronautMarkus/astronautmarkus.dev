import { ref } from 'vue'
import type { Router } from 'vue-router'
import { prefersReducedMotion } from '@/composables/useInView'

// Glue between the page <Transition> in DefaultLayout and the router:
// the scroll to the top waits until the old page has faded out (otherwise
// the page jumps while it is still visible), and a thin bar shows while a
// slow navigation (a lazy chunk on a bad connection) is still resolving.

/** the longest the leave transition can take, so a missed event never blocks scrolling */
const LEAVE_TIMEOUT_MS = 400
/** navigations quicker than this never show the bar */
const PROGRESS_DELAY_MS = 120

let leaveWaiters: (() => void)[] = []

/** Called by the layout's <Transition @after-leave>. */
export function pageLeft(): void {
  const waiters = leaveWaiters
  leaveWaiters = []
  waiters.forEach((resolve) => resolve())
}

/** Resolves once the outgoing page is gone (or right away when nothing animates). */
export function waitForPageLeave(): Promise<void> {
  if (prefersReducedMotion()) return Promise.resolve()
  return new Promise((resolve) => {
    leaveWaiters.push(resolve)
    setTimeout(resolve, LEAVE_TIMEOUT_MS)
  })
}

/** 0 hidden, between 0 and 1 loading, 1 finishing */
export const navProgress = ref(0)

export function trackNavigation(router: Router): void {
  let timer: ReturnType<typeof setTimeout> | undefined
  let trickle: ReturnType<typeof setInterval> | undefined

  const stop = (): void => {
    clearTimeout(timer)
    clearInterval(trickle)
    if (navProgress.value > 0) {
      navProgress.value = 1
      setTimeout(() => (navProgress.value = 0), 250)
    }
  }

  router.beforeEach((to, from) => {
    if (to.path === from.path) return
    clearTimeout(timer)
    clearInterval(trickle)
    timer = setTimeout(() => {
      navProgress.value = 0.15
      // creep towards 90% while waiting, never reaching it
      trickle = setInterval(() => {
        navProgress.value += (0.9 - navProgress.value) * 0.15
      }, 200)
    }, PROGRESS_DELAY_MS)
  })
  router.afterEach(stop)
  router.onError(stop)
}
