// Pages still rendered by Flask's Jinja templates. In development Vite proxies
// them to Flask, so the whole site works from :5173 while pages move over.
// Remove a path here (and add it to src/router) when its Vue page lands.
export const LEGACY_PAGE_PATHS = [
  '/lang',
  '/about-me',
  '/portfolio',
  '/gallery',
  '/blog',
  '/contact',
  '/news',
  '/homelab',
  '/setup',
  '/videos',
  '/guestbook',
  '/beercat',
  '/calendar',
  '/profile',
  '/widgets',
  '/extras',
]
