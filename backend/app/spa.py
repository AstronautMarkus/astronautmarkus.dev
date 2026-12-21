"""The Vue app (frontend/dist), served by Flask in production.

Every public page route (app/routes/main, contact, extras) answers with the
same built index.html; Vue Router then draws the page. What crawlers and link
previews read without running JavaScript is filled in here: the <!--seo-->
block of index.html gets the page's title, description, Open Graph and
canonical tags (templates/spa/head.html), and <html lang> the visitor's
language. Vue keeps the title and description right on later, client-side
navigation (frontend/src/composables/usePageMeta.ts).

Unknown paths get the same page with a 404 status and Vue shows its not-found
view (see the 404 handler in app/__init__.py).

In development Vite serves the pages (python dev.py, port 5173). Flask's own
port answers them only after `npm run build`, which is how to preview the
production setup locally.
"""
import re
from dataclasses import dataclass
from pathlib import Path

from flask import Blueprint, current_app, render_template, send_from_directory, url_for

from app.i18n import get_current_language

FRONTEND_DIST = Path(__file__).resolve().parents[2] / 'frontend' / 'dist'
INDEX_HTML = FRONTEND_DIST / 'index.html'

_SEO_BLOCK = re.compile(r'<!--seo-->.*?<!--/seo-->', re.S)
_HTML_LANG = re.compile(r'<html lang="[^"]*"')

SITE_NAME = 'AstronautMarkus.Dev'

spa_bp = Blueprint('spa', __name__)


@dataclass
class PageMeta:
    title: str
    description: str | None = None
    keywords: str | None = None
    og_type: str = 'website'
    # Absolute URL; the site's default og.jpg when None.
    image: str | None = None
    image_size: tuple[int, int] | None = None
    robots: str = 'index, follow'


DEFAULT_DESCRIPTION = (
    'Personal portfolio and blog of AstronautMarkus: projects, technical articles, and development experiments.',
    'Portafolio y blog personal de AstronautMarkus: proyectos, artículos técnicos y experimentos de desarrollo.',
)
DEFAULT_KEYWORDS = 'AstronautMarkus, developer, desarrollador, portfolio, blog, python, flask'


def localized(pair: tuple[str, str]) -> str:
    """The English or Spanish half of an (en, es) pair, for the visitor's language."""
    return pair[1] if get_current_language() == 'es' else pair[0]


# ── index.html, cached until the build changes ────────────────────
_index_cache: tuple[float, str] | None = None


def _index_html() -> str | None:
    global _index_cache
    try:
        mtime = INDEX_HTML.stat().st_mtime
    except FileNotFoundError:
        return None
    if _index_cache is None or _index_cache[0] != mtime:
        _index_cache = (mtime, INDEX_HTML.read_text(encoding='utf-8'))
    return _index_cache[1]


def media_url(file_path: str | None) -> str | None:
    """Absolute /media/ URL of a stored file, for og:image. Not storage_url(): S3 presigned
    URLs expire, and link previews (Slack, WhatsApp, Facebook...) keep the URL they saw."""
    if not file_path:
        return None
    return url_for('serve_media', file_path=file_path, _external=True)


def render_spa(meta: PageMeta, status: int = 200):
    from app import BACKGROUND_IMAGE, BANNER_IMAGE
    from app.utils import static_url

    html = _index_html()
    if html is None:
        return render_template('spa/not_built.html'), 503

    lang = get_current_language()
    head = render_template(
        'spa/head.html',
        meta=meta,
        site_name=SITE_NAME,
        lang=lang,
        description=meta.description or localized(DEFAULT_DESCRIPTION),
        keywords=meta.keywords or DEFAULT_KEYWORDS,
        image=meta.image or url_for('static', filename='images/og.jpg', _external=True),
        image_size=meta.image_size if meta.image else (512, 512),
        banner_url=static_url(f'images/{BANNER_IMAGE}'),
        background_url=static_url(f'images/{BACKGROUND_IMAGE}'),
    )
    # A function as the replacement: the head is inserted as is, backslashes included.
    html = _SEO_BLOCK.sub(lambda _: head, html, count=1)
    html = _HTML_LANG.sub(f'<html lang="{lang}"', html, count=1)

    response = current_app.response_class(html, status=status, mimetype='text/html')
    # The page depends on the language cookie and the data of the moment: never cached.
    response.headers['Cache-Control'] = 'no-cache'
    response.vary.add('Cookie')
    return response


def page(title, description=None, keywords=None, **kwargs):
    """render_spa() for a page whose texts are (en, es) pairs (or plain strings)."""
    def pick(value):
        return localized(value) if isinstance(value, tuple) else value

    return render_spa(PageMeta(
        title=pick(title),
        description=pick(description),
        keywords=pick(keywords),
        **kwargs,
    ))


def not_found():
    return render_spa(PageMeta(
        title=localized(('Page not found', 'Página no encontrada')),  # as Vue's notFound.title
        description=localized(('Page not found — AstronautMarkus.dev', 'Página no encontrada — AstronautMarkus.dev')),
        robots='noindex, follow',
    ), status=404)


# ── Build output ──────────────────────────────────────────────────
# Vite names every file under assets/ by its content hash, so it can be cached forever.
@spa_bp.get('/assets/<path:filename>')
def asset(filename):
    response = send_from_directory(FRONTEND_DIST / 'assets', filename, max_age=60 * 60 * 24 * 365)
    response.cache_control.immutable = True
    return response
