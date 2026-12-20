import { api } from './client'
import type { GalleryPhoto, NewsData, YoutubeVideo } from './types'

export const fetchGallery = (signal?: AbortSignal) =>
  api.get<{ photos: GalleryPhoto[] }>('/gallery', undefined, signal)

export const fetchVideos = (signal?: AbortSignal) =>
  api.get<{ channelUrl: string; videos: YoutubeVideo[] }>('/videos', undefined, signal)

export const fetchNews = (signal?: AbortSignal) => api.get<NewsData>('/news', undefined, signal)
