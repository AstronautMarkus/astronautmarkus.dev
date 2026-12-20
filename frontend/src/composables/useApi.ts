import { onScopeDispose, ref, shallowRef, watch, type Ref, type WatchSource } from 'vue'
import { ApiError } from '@/api/client'

// How long a request may take before the skeleton shows. Fast answers then
// swap straight to content instead of flashing a skeleton for a frame.
const SKELETON_DELAY_MS = 150

export interface UseApiOptions {
  /** Refetch when any of these change (route params, filters, language...). */
  watch?: WatchSource[]
  /** Start fetching right away. Default true. */
  immediate?: boolean
}

export interface UseApi<T> {
  data: Ref<T | null>
  error: Ref<ApiError | Error | null>
  /** True while a request is in flight. */
  loading: Ref<boolean>
  /** True only once a request has been running for SKELETON_DELAY_MS. */
  showSkeleton: Ref<boolean>
  refresh: () => Promise<void>
}

export function useApi<T>(
  fetcher: (signal: AbortSignal) => Promise<T>,
  options: UseApiOptions = {},
): UseApi<T> {
  const data = shallowRef<T | null>(null)
  const error = shallowRef<ApiError | Error | null>(null)
  const loading = ref(false)
  const showSkeleton = ref(false)

  let controller: AbortController | null = null
  let skeletonTimer: ReturnType<typeof setTimeout> | undefined

  async function refresh(): Promise<void> {
    controller?.abort()
    const current = new AbortController()
    controller = current

    loading.value = true
    error.value = null
    clearTimeout(skeletonTimer)
    skeletonTimer = setTimeout(() => {
      if (controller === current) showSkeleton.value = true
    }, SKELETON_DELAY_MS)

    try {
      data.value = await fetcher(current.signal)
    } catch (err) {
      if (current.signal.aborted) return
      error.value = err instanceof Error ? err : new Error(String(err))
    } finally {
      if (controller === current) {
        clearTimeout(skeletonTimer)
        loading.value = false
        showSkeleton.value = false
      }
    }
  }

  if (options.watch?.length) watch(options.watch, () => void refresh())
  if (options.immediate !== false) void refresh()

  onScopeDispose(() => {
    controller?.abort()
    clearTimeout(skeletonTimer)
  })

  return { data, error, loading, showSkeleton, refresh }
}
