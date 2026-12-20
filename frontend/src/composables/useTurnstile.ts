import { onBeforeUnmount, ref, watch, type Ref } from 'vue'

// Cloudflare Turnstile, rendered explicitly: the Jinja page let the script scan
// for .cf-turnstile on load, which never happens again in a SPA. The script is
// loaded once, on the first page that needs it.

interface TurnstileApi {
  render(el: HTMLElement, options: Record<string, unknown>): string
  reset(id: string): void
  remove(id: string): void
}

declare global {
  interface Window {
    turnstile?: TurnstileApi
  }
}

const SCRIPT_URL = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit'
let loading: Promise<TurnstileApi> | null = null

function loadTurnstile(): Promise<TurnstileApi> {
  if (window.turnstile) return Promise.resolve(window.turnstile)
  loading ??= new Promise((resolve, reject) => {
    const script = document.createElement('script')
    script.src = SCRIPT_URL
    script.async = true
    script.onload = () => (window.turnstile ? resolve(window.turnstile) : reject(new Error('Turnstile did not load')))
    script.onerror = () => {
      loading = null
      reject(new Error('Turnstile did not load'))
    }
    document.head.append(script)
  })
  return loading
}

/** Renders the widget into `el` once `siteKey` is known; `token` is what to send. */
export function useTurnstile(el: Ref<HTMLElement | null>, siteKey: Ref<string | null>) {
  const token = ref('')
  let widgetId: string | null = null
  let api: TurnstileApi | null = null

  watch(
    [el, siteKey],
    async ([target, key]) => {
      if (!target || !key || widgetId) return
      try {
        api = await loadTurnstile()
      } catch {
        return // the server then answers "security check failed", as with a blocked script on the Jinja page
      }
      if (el.value !== target || widgetId) return
      widgetId = api.render(target, {
        sitekey: key,
        callback: (t: string) => (token.value = t),
        'expired-callback': () => (token.value = ''),
        'error-callback': () => (token.value = ''),
      })
    },
    { immediate: true, flush: 'post' },
  )

  /** Tokens are single-use: get a fresh one after every submit. */
  function reset(): void {
    token.value = ''
    if (api && widgetId) api.reset(widgetId)
  }

  onBeforeUnmount(() => {
    if (api && widgetId) api.remove(widgetId)
    widgetId = null
  })

  return { token, reset }
}
