import { api } from './client'
import type { PortfolioList, PortfolioProjectDetail } from './types'

export const fetchPortfolio = (signal?: AbortSignal) => api.get<PortfolioList>('/portfolio', undefined, signal)

/** `slug` may be an old numeric id; the answer's slug is the canonical one. */
export const fetchProject = (slug: string, signal?: AbortSignal) =>
  api.get<PortfolioProjectDetail>(`/portfolio/${encodeURIComponent(slug)}`, undefined, signal)
