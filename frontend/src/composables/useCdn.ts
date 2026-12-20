import { computed, type ComputedRef } from 'vue'
import { useSite } from './useSite'

// Files Jinja linked with cdn_url(): same relative path under the CDN (or
// Flask's /static when there is none). The base comes from /api/v1/site, so
// pages that show such images wait for `ready` before rendering them.
export function useCdn(): { ready: ComputedRef<boolean>; cdn: (path: string) => string } {
  const site = useSite()
  const base = computed(() => site.data.value?.cdnUrl ?? null)
  return {
    // if /site fails, fall back to /static rather than never rendering
    ready: computed(() => base.value !== null || site.error.value !== null),
    cdn: (path) => `${base.value ?? '/static'}/${path.replace(/^\/+/, '')}`,
  }
}
