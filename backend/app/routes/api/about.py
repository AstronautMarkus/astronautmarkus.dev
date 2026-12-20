"""About me: the prose lives in the frontend; this sends the tech stack (localized,
with computed tag colors), the GitHub snapshot and the years-coding counter."""
from flask import jsonify

from app import db
from app.i18n import get_current_language
from app.models.models import SyncedSnapshot
from app.routes.main.index import CODING_SINCE
from app.tech_stack import get_tech_stack
from app.utils import today
from . import api_bp
from .serializers import github_snapshot


@api_bp.get('/about')
def about():
    lang = get_current_language()
    return jsonify({
        'techStack': [
            {'title': group['title'], 'tags': [{'name': t['name'], 'bg': t['bg'], 'fg': t['fg']} for t in group['tags']]}
            for group in get_tech_stack(lang)
        ],
        'github': github_snapshot(db.session.get(SyncedSnapshot, 'github'), full=True),
        'yearsCoding': today().year - CODING_SINCE,
    })
