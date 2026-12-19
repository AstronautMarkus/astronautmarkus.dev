// Response shapes of the Flask API. Keep in sync with backend/app/routes/api/.

export type Lang = 'en' | 'es'

export interface Pinup {
  month: number
  monthName: string
  name: string
  origin: string
  stats: string
  likes: string
  dislikes: string
  image: string
  credit: { author: string; license: string; url: string }
}

export interface SiteInfo {
  lang: Lang
  languages: Lang[]
  year: number
  bannerUrl: string
  backgroundUrl: string
  visitorCounterUrl: string
  cvUrl: string | null
  pinup: Pinup
  user: { authenticated: boolean }
}
