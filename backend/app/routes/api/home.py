"""The home page's data. Copy that only the home shows (bio, SDLC, stat labels,
88x31 buttons) lives in the frontend; this sends what comes from the database,
the hourly GitHub sync and the update/featured lists shared with /news."""
from flask import jsonify

from app.i18n import get_current_language
from app.routes.main.index import home_data
from . import api_bp
from .serializers import guestbook_entry, pair, post_link, project_card

UPDATE_CHANGES_SHOWN = 5
GUESTBOOK_EXCERPT = 140


def _update(update: dict, tags: dict, lang: str) -> dict:
    changes = update['changes']
    return {
        'id': update['id'],
        'version': update['version'],
        'icon': update['icon'],
        'intro': pair(lang, update['intro']),
        'changes': [
            {
                'tag': tag,
                'tagClass': tags[tag][0],
                'tagLabel': tags[tag][2 if lang == 'es' else 1],
                'text': es if lang == 'es' else en,
            }
            for tag, en, es in changes[:UPDATE_CHANGES_SHOWN]
        ],
        'moreCount': max(len(changes) - UPDATE_CHANGES_SHOWN, 0),
    }


def _featured(item: dict, lang: str) -> dict:
    return {
        'anchor': item['anchor'],
        'name': pair(lang, item['name']),
        'icon': item['icon'],
        'desc': pair(lang, item['desc']),
        'url': item['url'],  # None means the internal QR generator
        'tags': list(item['tags']),
    }


def _github(snapshot) -> dict | None:
    if not snapshot:
        return None
    data = snapshot.data
    return {
        'contributions': data['contributions'],
        'publicRepos': data['public_repos'],
        'weeks': data['weeks'],  # [[isoDate, count, level 0-4], ...] per week, Sunday first
        'syncedAt': snapshot.synced_at.isoformat() if snapshot.synced_at else None,
    }


@api_bp.get('/home')
def home():
    lang = get_current_language()
    d = home_data()
    return jsonify({
        'projects': [project_card(p, lang) for p in d['projects']],
        'latestPosts': [post_link(p, lang) for p in d['latest_posts']],
        'guestbook': [guestbook_entry(e, GUESTBOOK_EXCERPT) for e in d['guestbook_entries']],
        'counters': {
            'yearsCoding': d['years_coding'],
            'coffeeCups': d['coffee_cups'],
            'monsterCans': d['monster_cans'],
        },
        'github': _github(d['github']),
        'update': _update(d['updates'][0], d['tags'], lang),
        'featured': [_featured(f, lang) for f in d['featured']],
    })
