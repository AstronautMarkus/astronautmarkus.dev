"""Site-wide data the layout needs on every page (the old Jinja context processor)."""
from datetime import datetime

from flask import current_app, jsonify, make_response, request, url_for
from flask_login import current_user

from app.i18n import LANG_COOKIE_NAME, SUPPORTED_LANGUAGES, get_current_language
from app.utils import cdn_url
from . import api_bp
from .errors import api_error

LANG_COOKIE_MAX_AGE = 60 * 60 * 24 * 365


def _pinup(lang: str) -> dict:
    from app.routes.main.workshop import pinup_of_month

    i = 1 if lang == 'es' else 0
    p = pinup_of_month()
    author, license_, source = p['credit']
    return {
        'month': p['month'],
        'monthName': p['month_name'][i],
        'name': p['name'],
        'origin': p['origin'][i],
        'stats': p['stats'][i],
        'likes': p['likes'][i],
        'dislikes': p['dislikes'][i],
        'image': cdn_url(p['image']),
        'credit': {'author': author, 'license': license_, 'url': source},
    }


def _cv_url(lang: str) -> str | None:
    from app.models.models import CvFile

    exists = CvFile.query.filter_by(language=lang).first() is not None
    return url_for('main.cv') if exists else None


@api_bp.get('/health')
def health():
    return jsonify({'ok': True})


@api_bp.get('/site')
def site():
    from app import BACKGROUND_IMAGE, BANNER_IMAGE

    lang = get_current_language()
    return jsonify({
        'lang': lang,
        'languages': list(SUPPORTED_LANGUAGES),
        'year': datetime.now().year,
        # base of cdn_url(): the CDN when set, else Flask's /static (same relative paths)
        'cdnUrl': current_app.config.get('CDN_URL') or url_for('static', filename='').rstrip('/'),
        'bannerUrl': cdn_url(f'images/{BANNER_IMAGE}'),
        'backgroundUrl': cdn_url(f'images/{BACKGROUND_IMAGE}'),
        'visitorCounterUrl': url_for('utils.visitor_counter'),
        'cvUrl': _cv_url(lang),
        'githubUsername': current_app.config.get('GITHUB_USERNAME'),
        'pinup': _pinup(lang),
        'user': {'authenticated': bool(current_user.is_authenticated)},
    })


@api_bp.put('/lang')
def set_lang():
    """Switch language: same cookie /lang/<code> sets, without the redirect."""
    data = request.get_json(silent=True) or {}
    lang = str(data.get('lang', '')).lower()
    if lang not in SUPPORTED_LANGUAGES:
        return api_error(f'Unsupported language; use one of {", ".join(SUPPORTED_LANGUAGES)}.', 400)

    response = make_response(jsonify({'lang': lang}))
    response.set_cookie(LANG_COOKIE_NAME, lang, max_age=LANG_COOKIE_MAX_AGE, samesite='Lax')
    return response

