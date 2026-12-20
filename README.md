# astronautmarkus.dev - 2026 Branch

Personal website of Marcos Reyes (AstronautMarkus). This README documents the **2026 Branch**: the version of the site built during 2026 (first commit on 2026-02-19). If the site is rebuilt from scratch in the future, this branch stays as the record of what the 2026 version was and how it worked.

## What this version is

A personal website in a dark Frutiger Aero style (late 2000s portal look: black glass, glossy buttons, Oxylite icons): a Vue single-page app on a Flask JSON API, with a Flask/Jinja admin panel. It is bilingual (English and Spanish) and runs on a single Linux server behind a reverse proxy.

## Stack

- Python 3, Flask (JSON API, admin panel in Jinja2)
- SQLAlchemy + Flask-Migrate (Alembic), MySQL / MariaDB (PyMySQL)
- Flask-Login for admin authentication
- Flask-Mail for contact notifications and autoresponses
- Gunicorn, run as a systemd service
- Cron for hourly external data sync
- Storage driver: local disk or S3-compatible (boto3)
- Static images served from AWS CloudFront
- Cloudflare Turnstile for anti-spam
- Google Gemini for AI suggestions in the admin
- RenderCV / Typst for CV generation, ReportLab for PDF reports
- Vue 3 + TypeScript (Vite, Vue Router, vue-i18n) on the frontend

## Features

Public site:

- Home with welcome card, bio, SDLC stages, metrics card and latest posts; the visitor counter sits in the right sidebar
- About page with tech stack, system properties and OS journey
- Blog with categories, tags, slugs, view counts, code copy buttons and RSS feed
- Portfolio with project details, tech stack, status, role, featured projects and Markdown content
- Gallery with lightbox, Setup and Homelab pages
- YouTube videos page, synced from the channel RSS feed
- GitHub stats, synced via the GitHub API
- Guestbook with anti-spam measures
- Contact form with Turnstile, blocked senders and a kill switch
- MySpace-style profile page
- Beercat project page
- Extras: PDF generator, QR generator (client-side only, nothing stored or proxied), embeddable SVG widget cards
- One look: dark Frutiger Aero (black glass, glossy buttons, red, green and blue accents over a background photo), defined in `frontend/public/static/css/tokens.css` and `styles.css`
- Localized 404 / 500 pages, SEO meta tags, Open Graph, sitemap and robots.txt

Admin panel:

- Dashboard, visit tracking
- Management for blog posts and categories, portfolio projects, gallery, guestbook and CVs
- Contact inbox with bulk delete
- CV builder that generates RenderCV YAML and renders it to PDF
- AI-generated blog excerpt and tag suggestions (Gemini)
- Database backups: generate, list, download and delete
- Honeypot: decoy routes that log hits and notify the admin

## Project structure

```
backend/
  main.py              App entry point (Flask dev server / Gunicorn)
  requirements.txt
  .env.example         All configuration variables
  app/
    config/            Configuration loaded from environment
    models/            SQLAlchemy models
    routes/            Blueprints: main, admin, auth, contact, extras, kanarianlintu (honeypot), utils
    services/          AI, backups, GitHub, YouTube, RenderCV, feeds
    storage/           Local and S3 storage drivers
    middleware/        Visit tracking
    routes/api/        JSON API under /api/v1, used by the Vue app
    spa.py             Serves frontend/dist with each page's SEO tags
    templates/         Jinja2: admin, login, error, email, SVG card and SEO head templates
    scripts/           Database setup, sync, data export, user creation, tests
frontend/
  src/                 Vue 3 + TypeScript app
  public/static/       Images, icons, admin CSS/JS: served at /static (Vite in dev, Flask in production)
  dist/                Production build (npm run build), served by Flask; not in git
caddy/                 Caddy site: static files direct, the rest to Gunicorn
cron/                  Hourly sync job (YouTube, GitHub)
systemd/               Gunicorn service unit
```

## Running locally

The site is a Flask backend (`backend/`, JSON API under `/api/v1`, admin panel) and a Vue 3 + TypeScript frontend (`frontend/`).

```
python -m venv .venv                       # at the repo root
source .venv/bin/activate
pip install -r backend/requirements.txt
cp backend/.env.example backend/.env       # fill in the values
(cd backend && python app/scripts/create_db.py && python app/scripts/data/create_user.py)

python dev.py                              # Flask on :5001 + Vite on :5173 -> open http://127.0.0.1:5173
```

`dev.py` installs the frontend's npm packages on first run, prefixes each server's output, and stops both on Ctrl+C. Use `--only back` or `--only front` to run one side. Both servers listen on `0.0.0.0` by default, so other devices on the LAN can open the site (the script prints the address); Flask runs in debug mode, so pass `--host 127.0.0.1` on networks you don't trust. Vite serves `/static` itself from `frontend/public/static` (Flask's `static_folder` points there too) and proxies `/api`, `/media`, `/admin`, `/auth` and the other Flask-only paths to the backend, so everything is served from one origin in development.

## Deployment

- The app lives in `/var/www/astronautmarkus.dev` and runs with Gunicorn on `127.0.0.1:5016` through [systemd/astronautmarkus_daemon.service](systemd/astronautmarkus_daemon.service).
- Build the frontend on every deploy: `cd frontend && npm ci && npm run build`. Flask serves `frontend/dist`: every public page route answers with its `index.html`, with the page's title, description, Open Graph and canonical tags filled in for crawlers and link previews (`backend/app/spa.py`), and `/assets/` with long-lived caching. Without a build the pages answer 503 with instructions.
- External data is synced every hour by [cron/astronautmarkus_sync](cron/astronautmarkus_sync), which runs `app/scripts/sync.py`.
- Two reverse proxies sit in front of Gunicorn. [caddy/astronautmarkus.dev.caddy](caddy/astronautmarkus.dev.caddy) is the edge Caddy: it holds TLS, redirects `www`, compresses, adds the security headers and forwards everything over HTTP to Apache on port 80. [apache/astronautmarkus.dev.conf](apache/astronautmarkus.dev.conf) is the Apache site: it serves `/assets/` (from `frontend/dist`) and `/static/` itself and proxies everything else to Gunicorn. Install steps are in each file. `PROXY_HOPS` in `backend/.env` must match the number of proxies (2 for Caddy -> Apache, the default), or Flask reads the wrong visitor IP and scheme.

### CloudFront assets

Heavy page assets (images for home, about, setup, homelab, the header banner, the page background (`images/background.jpg`), the Sensual Things calendar photos (`images/sensual_stuff/01.webp` to `12.webp`) and email banners) are served from an AWS CloudFront distribution instead of the Flask server.

- The CDN mirrors the `frontend/public/static/` folder with the same relative paths, e.g. `static/images/banner.png` lives at `https://dxxxx.cloudfront.net/images/banner.png`.
- Templates use the `cdn_url('images/...')` helper ([app/utils.py](backend/app/utils.py)). When `CDN_URL` is set in `.env`, it returns the CloudFront URL; when it is empty, it falls back to the local `/static` path, so development works without the CDN.
- New assets must be uploaded to the CloudFront origin with the same path they have in `frontend/public/static/`, otherwise they will 404 in production.

## License

This project is licensed under the DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE (WTFPL), Version 2. See the [LICENSE](LICENSE) file for details.
