import { computed } from 'vue'
import { setLang as saveLang } from '@/api/site'
import type { Lang } from '@/api/types'
import { i18n } from '@/i18n'

// The active language. Flask reads the same `lang` cookie, so API calls made
// after a switch come back in the new language; views refetch by watching `lang`.
const locale = i18n.global.locale

export function useLang() {
  const lang = computed<Lang>(() => locale.value as Lang)

  async function setLang(next: Lang): Promise<void> {
    if (next === locale.value) return
    await saveLang(next)
    locale.value = next
    document.documentElement.lang = next
  }

  return { lang, setLang }
}
