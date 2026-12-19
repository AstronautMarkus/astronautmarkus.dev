import { api } from './client'
import type { Lang, SiteInfo } from './types'

export const fetchSite = (signal?: AbortSignal) => api.get<SiteInfo>('/site', undefined, signal)

export const setLang = (lang: Lang) => api.put<{ lang: Lang }>('/lang', { lang })
