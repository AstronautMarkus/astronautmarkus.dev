// Blog copy (was main/blog_list*.html and main/blog_post*.html).
import type { Lang } from '@/api/types'

export interface BlogCopy {
  list: {
    metaDescription: string
    kicker: string
    title: string
    lede: string
    note: string
    rss: string
    statPosts: string
    statCategories: string
    statLatest: string
    searchPlaceholder: string
    searchButton: string
    results: (n: number, term: string) => string
    clear: string
    categories: string
    allPosts: string
    pagination: string
    newer: string
    older: string
    noMatch: (term: string) => string
    empty: string
  }
  post: {
    minRead: (n: number) => string
    views: (n: number) => string
    /** link to the other language, shown when the post has a Spanish version */
    otherLang: { label: string; lang: Lang }
    contents: string
    noContent: string
    images: string
    image: (n: number) => string
    share: string
    allPosts: string
    copy: string
    copied: string
  }
}

const en: BlogCopy = {
  list: {
    metaDescription: 'Development notes, system deep-dives, and the occasional rant — AstronautMarkus.dev',
    kicker: 'AstronautMarkus.Dev · Blog',
    title: "Markus's Blog",
    lede: 'Development notes, system deep-dives, and the occasional rant.',
    note: 'Write-ups on the things I build and the systems behind them. Search every post below, browse by category, or follow along through the RSS feed.',
    rss: 'Subscribe via RSS',
    statPosts: 'Posts',
    statCategories: 'Categories',
    statLatest: 'Latest post',
    searchPlaceholder: 'Search posts…',
    searchButton: 'Search',
    results: (n, term) => `${n} result${n === 1 ? '' : 's'} for “${term}”`,
    clear: 'Clear',
    categories: 'Categories',
    allPosts: 'All posts',
    pagination: 'Pagination',
    newer: '← Newer',
    older: 'Older →',
    noMatch: (term) => `No posts match “${term}”.`,
    empty: 'No posts yet. Check back soon.',
  },
  post: {
    minRead: (n) => `${n} min read`,
    views: (n) => `${n} views`,
    otherLang: { label: 'Leer en español', lang: 'es' },
    contents: 'Contents',
    noContent: 'No content available for this post yet.',
    images: 'Post images',
    image: (n) => `Image ${n}`,
    share: 'Share',
    allPosts: '← All posts',
    copy: 'Copy',
    copied: 'Copied!',
  },
}

const es: BlogCopy = {
  list: {
    metaDescription: 'Notas de desarrollo, análisis profundos de sistemas y alguna que otra queja — AstronautMarkus.dev',
    kicker: 'AstronautMarkus.Dev · Blog',
    title: 'Blog de Markus',
    lede: 'Notas de desarrollo, análisis profundos de sistemas y alguna que otra queja.',
    note: 'Reseñas sobre lo que construyo y los sistemas que hay detrás. Busca en todas las publicaciones, navega por categoría o síguelas por RSS.',
    rss: 'Suscribirse por RSS',
    statPosts: 'Publicaciones',
    statCategories: 'Categorías',
    statLatest: 'Última publicación',
    searchPlaceholder: 'Buscar publicaciones…',
    searchButton: 'Buscar',
    results: (n, term) => `${n} resultado${n === 1 ? '' : 's'} para “${term}”`,
    clear: 'Limpiar',
    categories: 'Categorías',
    allPosts: 'Todas',
    pagination: 'Paginación',
    newer: '← Más recientes',
    older: 'Anteriores →',
    noMatch: (term) => `Ninguna publicación coincide con “${term}”.`,
    empty: 'No hay publicaciones todavía. Vuelve pronto.',
  },
  post: {
    minRead: (n) => `${n} min de lectura`,
    views: (n) => `${n} visitas`,
    otherLang: { label: 'Read in English', lang: 'en' },
    contents: 'Contenido',
    noContent: 'No hay contenido disponible para este post aún.',
    images: 'Imágenes del post',
    image: (n) => `Imagen ${n}`,
    share: 'Compartir',
    allPosts: '← Todas las publicaciones',
    copy: 'Copiar',
    copied: '¡Copiado!',
  },
}

export const blogCopy: Record<Lang, BlogCopy> = { en, es }
