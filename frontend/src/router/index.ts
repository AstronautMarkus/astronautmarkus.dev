import { createRouter, createWebHistory } from 'vue-router'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import { trackNavigation, waitForPageLeave } from './pageTransition'

// Every public page. Flask still serves the admin, auth and file routes (see
// BACKEND_PATHS in vite.config.ts). `section` marks the main-nav button as current.
declare module 'vue-router' {
  interface RouteMeta {
    section?: 'home' | 'about' | 'portfolio' | 'gallery' | 'blog' | 'contact'
    /** reading pages (blog, portfolio): roomier pane and reader.css */
    reader?: boolean
  }
}

export const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      component: DefaultLayout,
      children: [
        {
          path: '',
          name: 'home',
          component: () => import('@/views/home/HomeView.vue'),
          meta: { section: 'home' },
        },
        {
          path: 'blog/',
          name: 'blog',
          component: () => import('@/views/blog/BlogListView.vue'),
          meta: { section: 'blog', reader: true },
        },
        {
          path: 'blog/category/:slug',
          name: 'blog-category',
          component: () => import('@/views/blog/BlogListView.vue'),
          meta: { section: 'blog', reader: true },
        },
        {
          path: 'blog/:slug',
          name: 'blog-post',
          component: () => import('@/views/blog/BlogPostView.vue'),
          meta: { section: 'blog', reader: true },
        },
        {
          path: 'portfolio/',
          name: 'portfolio',
          component: () => import('@/views/portfolio/PortfolioListView.vue'),
          meta: { section: 'portfolio', reader: true },
        },
        {
          path: 'portfolio/:slug',
          name: 'portfolio-project',
          component: () => import('@/views/portfolio/PortfolioProjectView.vue'),
          meta: { section: 'portfolio', reader: true },
        },
        {
          path: 'gallery/',
          name: 'gallery',
          component: () => import('@/views/gallery/GalleryView.vue'),
          meta: { section: 'gallery' },
        },
        {
          path: 'videos/',
          name: 'videos',
          component: () => import('@/views/videos/VideosView.vue'),
        },
        {
          path: 'news',
          name: 'news',
          component: () => import('@/views/news/NewsView.vue'),
          meta: { reader: true },
        },
        {
          path: 'about-me',
          name: 'about',
          component: () => import('@/views/about/AboutView.vue'),
          meta: { section: 'about' },
        },
        {
          path: 'setup',
          name: 'setup',
          component: () => import('@/views/setup/SetupView.vue'),
        },
        {
          path: 'homelab',
          name: 'homelab',
          component: () => import('@/views/homelab/HomelabView.vue'),
        },
        {
          path: 'beercat',
          name: 'beercat',
          component: () => import('@/views/beercat/BeercatView.vue'),
        },
        {
          path: 'guestbook',
          name: 'guestbook',
          component: () => import('@/views/guestbook/GuestbookView.vue'),
        },
        {
          path: 'contact',
          name: 'contact',
          component: () => import('@/views/contact/ContactView.vue'),
          meta: { section: 'contact' },
        },
        {
          path: 'calendar',
          name: 'calendar',
          component: () => import('@/views/calendar/CalendarView.vue'),
        },
        {
          path: 'widgets',
          name: 'widgets',
          component: () => import('@/views/widgets/WidgetsView.vue'),
        },
        {
          path: 'extras/qr-generator',
          name: 'qr-generator',
          component: () => import('@/views/extras/QrView.vue'),
        },
        {
          path: 'extras/pdf-generator',
          name: 'pdf-generator',
          component: () => import('@/views/extras/PdfView.vue'),
        },
        {
          path: ':pathMatch(.*)*',
          name: 'not-found',
          component: () => import('@/views/NotFoundView.vue'),
        },
      ],
    },
  ],
  // a new page scrolls once the old one has faded out (see pageTransition.ts);
  // same-page moves (hash, query) scroll right away
  async scrollBehavior(to, from, saved) {
    if (from.matched.length && to.path !== from.path) await waitForPageLeave()
    return saved ?? (to.hash ? { el: to.hash } : { top: 0 })
  },
})

trackNavigation(router)
