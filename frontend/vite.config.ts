import { fileURLToPath, URL } from 'node:url'
import vue from '@vitejs/plugin-vue'
import { defineConfig, loadEnv } from 'vite'

// Everything the Flask backend still serves goes through the dev proxy, so the
// browser sees one origin: no CORS, and Flask-Login's session cookie just works.
// /static is not here: it lives in public/static, which Vite serves itself
// (and Flask reads from the same folder for the Jinja pages and admin).
const BACKEND_PATHS = [
  '/api',
  '/lang',
  '/media',
  '/card',
  '/visitor-counter',
  '/blog/rss.xml',
  '/sitemap.xml',
  '/robots.txt',
  '/cv',
  '/auth',
  '/admin',
  '/agustin',
]

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), '')
  const backend = env.BACKEND_URL || 'http://127.0.0.1:5001'

  return {
    plugins: [vue()],
    resolve: {
      alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) },
    },
    build: {
      // public/ only holds static/, which Flask serves itself in production
      // (backend/app/utils.py STATIC_DIR): dist/ is just index.html and assets/.
      copyPublicDir: false,
    },
    server: {
      port: Number(env.FRONTEND_PORT || 5173),
      strictPort: true,
      proxy: Object.fromEntries(
        BACKEND_PATHS.map((path) => [
          path,
          { target: backend, changeOrigin: false },
        ]),
      ),
    },
  }
})
