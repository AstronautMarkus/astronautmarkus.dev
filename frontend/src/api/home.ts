import { api } from './client'
import type { HomeData } from './types'

export const fetchHome = (signal?: AbortSignal) => api.get<HomeData>('/home', undefined, signal)
