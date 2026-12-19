import { createRouter, createWebHistory } from 'vue-router'

// Routes are added here as pages move over from Jinja. Production keeps them in
// step with Flask's catch-all (backend), which only hands migrated paths to the SPA.
export const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'home', component: () => import('@/views/HomeView.vue') },
    { path: '/:pathMatch(.*)*', name: 'not-found', component: () => import('@/views/NotFoundView.vue') },
  ],
  scrollBehavior: (_to, _from, saved) => saved ?? { top: 0 },
})
