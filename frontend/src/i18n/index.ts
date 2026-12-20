import { createI18n } from 'vue-i18n'
import type { Lang } from '@/api/types'
import en from './locales/en'
import es from './locales/es'

export const SUPPORTED_LANGS: readonly Lang[] = ['en', 'es']
const DEFAULT_LANG: Lang = 'en'

function isLang(value: unknown): value is Lang {
  return SUPPORTED_LANGS.includes(value as Lang)
}

/** Same rule as Flask's detect_language: the `lang` cookie, else the browser's languages. */
export function detectLang(): Lang {
  const cookie = document.cookie.match(/(?:^|;\s*)lang=([^;]+)/)?.[1]
  if (isLang(cookie)) return cookie
  for (const tag of navigator.languages) {
    const base = tag.slice(0, 2).toLowerCase()
    if (isLang(base)) return base
  }
  return DEFAULT_LANG
}

export const i18n = createI18n({
  legacy: false,
  locale: detectLang(),
  fallbackLocale: DEFAULT_LANG,
  messages: { en, es },
})
