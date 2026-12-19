import { createRouter, createWebHistory } from 'vue-router'
import DefaultLayout from '@/layouts/DefaultLayout.vue'

// Pages move here from Jinja one at a time; frontend/legacy-routes.ts lists the
// ones still in Flask. `section` marks the main-nav button as current.
declare module 'vue-router' {
  interface RouteMeta {
    section?: 'home' | 'about' | 'portfolio' | 'gallery' | 'blog' | 'contact'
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
          path: ':pathMatch(.*)*',
          name: 'not-found',
          component: () => import('@/views/NotFoundView.vue'),
        },
      ],
    },
  ],
  scrollBehavior: (to, _from, saved) => saved ?? (to.hash ? { el: to.hash } : { top: 0 }),
})
