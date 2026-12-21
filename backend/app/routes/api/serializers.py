"""Model -> JSON helpers for the API. Text comes out in the request's language
(Spanish when the row has it, English otherwise); dates as ISO 8601."""
from datetime import date, datetime

from app.i18n import t
from app.utils import storage_url


def iso(value: date | datetime | None) -> str | None:
    return value.isoformat() if value else None


def pick(lang: str, en: str | None, es: str | None, has_es: bool = True) -> str | None:
    """The Spanish text when asked for and present, else the English one."""
    return es if lang == 'es' and has_es and es else en


def pair(lang: str, values: tuple[str, str]) -> str:
    """An (English, Spanish) tuple, as the hand-written content in routes/ keeps them."""
    return values[1] if lang == 'es' else values[0]


def truncate(text: str, length: int, end: str = '…', leeway: int = 5) -> str:
    """Jinja's `truncate(length, killwords=True, end)`, so the API cuts text the way the templates did."""
    if len(text) <= length + leeway:
        return text
    return text[: length - len(end)] + end


def project_card(p, lang: str) -> dict:
    return {
        'slug': p.slug,
        'title': pick(lang, p.title, p.title_es, p.has_es),
        'imageUrl': storage_url(p.image_path) or None,
        'status': p.status,
        'statusLabel': t(f'portfolio.status.{p.status}') if p.status else None,
        'tech': p.tech_list,
    }


def post_link(post, lang: str) -> dict:
    return {
        'slug': post.slug,
        'title': pick(lang, post.title, post.title_es, post.has_es),
        'createdAt': iso(post.created_at),
    }


def guestbook_entry(entry, max_length: int | None = None) -> dict:
    message = entry.message if max_length is None else truncate(entry.message, max_length)
    return {'name': entry.name, 'message': message, 'createdAt': iso(entry.created_at)}


def github_snapshot(snapshot, full: bool = False) -> dict | None:
    """The hourly GitHub sync: the calendar for the home page; `full` adds the
    numbers, languages and pinned repos the About page shows."""
    if not snapshot:
        return None
    data = snapshot.data
    out = {
        'contributions': data['contributions'],
        'publicRepos': data['public_repos'],
        'weeks': data['weeks'],  # [[isoDate, count, level 0-4], ...] per week, Sunday first
        'syncedAt': snapshot.synced_at.isoformat() if snapshot.synced_at else None,
    }
    if full:
        out.update({
            'commits': data.get('commits', 0),
            'pullRequests': data.get('pull_requests', 0),
            'currentStreak': data.get('current_streak', 0),
            'longestStreak': data.get('longest_streak', 0),
            'languages': data.get('languages', []),  # [{name, color, pct}]
            'pinned': data.get('pinned', []),  # [{name, description, url, stars, language, color}]
        })
    return out


def pagination(p) -> dict:
    """A Flask-SQLAlchemy pagination, like the Jinja pagers use it."""
    return {
        'page': p.page,
        'pages': p.pages,
        'total': p.total,
        'perPage': p.per_page,
        # page numbers with None for the "…" gaps, like the Jinja pager
        'pageList': list(p.iter_pages(left_edge=1, right_edge=1, left_current=2, right_current=2)),
    }


def pinup_entry(p: dict, lang: str) -> dict:
    """A month of the workshop calendar (routes/main/workshop.py pinup()), localized."""
    from app.utils import static_url

    i = 1 if lang == 'es' else 0
    author, license_, source = p['credit']
    return {
        'month': p['month'],
        'monthName': p['month_name'][i],
        'name': p['name'],
        'origin': p['origin'][i],
        'stats': p['stats'][i],
        'likes': p['likes'][i],
        'dislikes': p['dislikes'][i],
        'image': static_url(p['image']),
        'credit': {'author': author, 'license': license_, 'url': source},
    }
