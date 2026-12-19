import { fetchSite } from '@/api/site'
import { useApi, type UseApi } from './useApi'
import { useLang } from './useLang'
import type { SiteInfo } from '@/api/types'

// Layout data (banner, pinup, CV link...) fetched once and shared by every
// component; refetched when the language changes.
let site: UseApi<SiteInfo> | null = null

export function useSite(): UseApi<SiteInfo> {
  if (!site) {
    const { lang } = useLang()
    site = useApi(fetchSite, { watch: [lang] })
  }
  return site
}
