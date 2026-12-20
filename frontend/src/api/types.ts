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
  githubUsername: string
  /** base of CDN-served static files (Flask's cdn_url()): the CDN, or /static */
  cdnUrl: string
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

export interface BlogCategory {
  id: number
  slug: string
  name: string
}

export interface PostSummary {
  slug: string
  title: string
  description: string | null
  createdAt: string
  category: BlogCategory | null
  coverUrl: string | null
}

export interface Pagination {
  page: number
  pages: number
  total: number
  perPage: number
  /** page numbers, null where the pager shows "…" */
  pageList: (number | null)[]
}

export interface BlogList {
  posts: PostSummary[]
  pagination: Pagination
  categories: BlogCategory[]
  /** set on /blog/category/<slug> pages */
  category: BlogCategory | null
  currentCat: number | null
  currentTag: number | null
  search: string
  stats: { totalPosts: number; latestPostAt: string | null }
}

export interface BlogPost extends PostSummary {
  contentHtml: string | null
  words: number
  viewCount: number
  hasEs: boolean
  images: string[]
}

export interface TechTag {
  key: string
  name: string
  bg: string
  fg: string
}

export interface PortfolioProject {
  slug: string
  title: string
  description: string | null
  category: string
  categoryLabel: string
  isSoftware: boolean
  featured: boolean
  status: string | null
  statusLabel: string | null
  role: string | null
  roleLabel: string | null
  client: string | null
  location: string | null
  /** ISO dates; only year and month matter */
  startedOn: string | null
  finishedOn: string | null
  tags: TechTag[]
  imageUrl: string | null
  projectUrl: string | null
  githubRepoUrl: string | null
  createdAt: string
}

export interface PortfolioList {
  projects: PortfolioProject[]
  techFilters: (TechTag & { count: number })[]
  categoryFilters: { key: string; label: string; count: number }[]
}

export interface PortfolioProjectDetail extends PortfolioProject {
  contentHtml: string | null
  hasEs: boolean
  images: string[]
}

export interface GalleryPhoto {
  slug: string
  title: string
  description: string | null
  imageUrl: string
}

export interface YoutubeVideo {
  id: string
  title: string
  description: string | null
  publishedAt: string
  viewCount: number
  url: string
  thumbnailUrl: string
}

export interface Screenshot {
  url: string
  label: string
}

export interface NewsData {
  updates: SiteUpdate[]
  media: {
    qrCode: string
    shiro: { cover: string; screenshots: Screenshot[] }
    payday: { cover: string; screenshots: Screenshot[] }
  }
}

export interface TechTag {
  name: string
  bg: string
  fg: string
}

export interface TechGroup {
  title: string
  tags: TechTag[]
}

export interface GithubLanguage {
  name: string
  color: string | null
  pct: number
}

export interface GithubRepo {
  name: string
  description: string | null
  url: string
  stars: number
  language: string | null
  color: string | null
}

/** The About page's fuller GitHub snapshot. */
export interface GithubProfile extends GithubSnapshot {
  commits: number
  pullRequests: number
  currentStreak: number
  longestStreak: number
  languages: GithubLanguage[]
  pinned: GithubRepo[]
}

export interface AboutData {
  techStack: TechGroup[]
  github: GithubProfile | null
  yearsCoding: number
}

export interface GuestbookPage {
  entries: GuestbookEntry[]
  pagination: Pagination
  /** server time the form was shown, sent back on submit (timing trap) */
  formTs: number
}

export interface ContactFormInfo {
  enabled: boolean
  turnstileSiteKey: string | null
  formTs: number
}


export interface CalendarData {
  year: number
  month: number
  /** Monday-first weeks; 0 is an empty cell */
  weeks: number[][]
  holidays: number[]
  todayDay: number | null
  months: Pinup[]
}

export interface WidgetCard {
  label: string
  img: string
  link: string
}

export interface WidgetsData {
  cards: WidgetCard[]
  projects: WidgetCard[]
  counter: WidgetCard
}
