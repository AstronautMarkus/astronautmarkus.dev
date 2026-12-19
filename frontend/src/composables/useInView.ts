import { onBeforeUnmount, onMounted, type Ref } from 'vue'

export const prefersReducedMotion = (): boolean =>
  typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches

/** Run `callback` once, the first time `target` scrolls into view. */
export function useInViewOnce(target: Ref<Element | null>, callback: () => void, threshold = 0.3): void {
  let observer: IntersectionObserver | null = null

  onMounted(() => {
    if (!target.value) return
    observer = new IntersectionObserver(
      (entries) => {
        if (entries[0]?.isIntersecting) {
          observer?.disconnect()
          callback()
        }
      },
      { threshold },
    )
    observer.observe(target.value)
  })
  onBeforeUnmount(() => observer?.disconnect())
}
