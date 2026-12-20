import { api } from './client'
import type { BlogList, BlogPost } from './types'

export interface BlogListQuery {
  page?: number
  q?: string
  /** category slug, for /blog/category/<slug> */
  category?: string
  cat?: number
  tag?: number
}

export const fetchBlogList = (query: BlogListQuery, signal?: AbortSignal) =>
  api.get<BlogList>('/blog', { ...query }, signal)

export const fetchBlogPost = (slug: string, signal?: AbortSignal) =>
  api.get<BlogPost>(`/blog/${encodeURIComponent(slug)}`, undefined, signal)
