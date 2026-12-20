"""Site updates and the featured projects' media for /news.

The write-ups themselves are static copy in the frontend (src/content/news.ts);
this sends what lives in app/routes/main/news.py: every update, and the
screenshot lists, whose files are on the CDN.
"""
from flask import jsonify, url_for

from app.i18n import get_current_language
from app.routes.main.news import (
    PAYDAY_SCREENSHOTS,
    PAYDAY_SCREENSHOTS_DIR,
    SHIRO_SCREENSHOTS,
    SHIRO_SCREENSHOTS_DIR,
    TAGS,
    UPDATES,
)
from app.utils import cdn_url
from . import api_bp
from .serializers import pair


def update_json(update: dict, lang: str, limit: int | None = None) -> dict:
    """One entry of UPDATES in `lang`; with `limit`, only that many changes plus a count of the rest."""
    changes = update['changes'] if limit is None else update['changes'][:limit]
    return {
        'id': update['id'],
        'version': update['version'],
        'icon': update['icon'],
        'intro': pair(lang, update['intro']),
        'changes': [
            {
                'tag': tag,
                'tagClass': TAGS[tag][0],
                'tagLabel': TAGS[tag][2 if lang == 'es' else 1],
                'text': es if lang == 'es' else en,
            }
            for tag, en, es in changes
        ],
        'moreCount': len(update['changes']) - len(changes),
    }


def _payday_name(filename: str) -> str:
    """payday-bank-04-accounts.webp -> Accounts (the number only sets the order), as the template did."""
    stem = filename.rsplit('.', 1)[0].replace('payday-bank-', '').lstrip('0123456789-')
    return stem.replace('-', ' ').title()


@api_bp.get('/news')
def news():
    lang = get_current_language()
    return jsonify({
        'updates': [update_json(u, lang) for u in UPDATES],
        'media': {
            # a small SVG served from /static, not the CDN (see news.html)
            'qrCode': url_for('static', filename='images/home/qr-generator.svg'),
            'shiro': {
                'cover': cdn_url(f'{SHIRO_SCREENSHOTS_DIR}/index.png'),
                'screenshots': [
                    {'url': cdn_url(f'{SHIRO_SCREENSHOTS_DIR}/{shot}'), 'label': es if lang == 'es' else en}
                    for shot, en, es in SHIRO_SCREENSHOTS
                ],
            },
            'payday': {
                'cover': cdn_url(f'images/home/payday-bank-cover-{lang}.webp'),
                'screenshots': [
                    {'url': cdn_url(f'{PAYDAY_SCREENSHOTS_DIR}/{shot}'), 'label': _payday_name(shot)}
                    for shot in PAYDAY_SCREENSHOTS
                ],
            },
        },
    })
