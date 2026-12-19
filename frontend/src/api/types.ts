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

export interface ProjectCard {
  slug: string
  title: string
  imageUrl: string | null
  status: string | null
  statusLabel: string | null
  tech: string[]
}

export interface PostLink {
  slug: string
  title: string
  createdAt: string
}

export interface GuestbookEntry {
  name: string
  message: string
  createdAt: string
}

/** [isoDate, count, level 0-4] */
export type ContributionDay = [string, number, number]

export interface GithubSnapshot {
  contributions: number
  publicRepos: number
  weeks: ContributionDay[][]
  syncedAt: string | null
}

export interface SiteUpdate {
  id: string
  version: string
  icon: string
  intro: string
  changes: { tag: string; tagClass: string; tagLabel: string; text: string }[]
  moreCount: number
}

export interface FeaturedProject {
  anchor: string
  name: string
  icon: string
  desc: string
  url: string | null
  tags: string[]
}

export interface HomeData {
  projects: ProjectCard[]
  latestPosts: PostLink[]
  guestbook: GuestbookEntry[]
  counters: { yearsCoding: number; coffeeCups: number; monsterCans: number }
  github: GithubSnapshot | null
  update: SiteUpdate
  featured: FeaturedProject[]
}
