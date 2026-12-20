"""Portfolio list and project pages for the Vue frontend.

The list sends every project at once and the page filters in the browser
(as list_filter.js did); queries and tags come from app/routes/main/portfolio.py.
"""
from flask import abort, jsonify

from app.i18n import get_current_language, t
from app.routes.main.portfolio import find_project, portfolio_content_html, portfolio_list_data
from app.tech_stack import get_tags
from app.utils import storage_url
from . import api_bp
from .serializers import iso, pick


def _tag(tag: dict) -> dict:
    return {'key': tag['key'], 'name': tag['name'], 'bg': tag['bg'], 'fg': tag['fg']}


def _project(p, lang: str, tags: list[dict]) -> dict:
    return {
        'slug': p.slug,
        'title': pick(lang, p.title, p.title_es, p.has_es),
        'description': pick(lang, p.description, p.description_es, p.has_es),
        'category': p.category,
        'categoryLabel': t(f'portfolio.category.{p.category}'),
        'isSoftware': p.is_software,
        'featured': p.featured,
        'status': p.status,
        'statusLabel': t(f'portfolio.status.{p.status}') if p.status else None,
        'role': p.role,
        'roleLabel': t(f'portfolio.role.{p.role}') if p.role else None,
        'client': p.client,
        'location': p.location,
        'startedOn': iso(p.started_on),
        'finishedOn': iso(p.finished_on),
        'tags': [_tag(tag) for tag in tags],
        'imageUrl': storage_url(p.image_path) or None,
        'projectUrl': p.project_url,
        'githubRepoUrl': p.github_repo_url,
        'createdAt': iso(p.created_at),
    }


@api_bp.get('/portfolio')
def portfolio_list():
    lang = get_current_language()
    d = portfolio_list_data(lang)
    return jsonify({
        'projects': [_project(p, lang, d['tags_by_project'][p.id]) for p in d['projects']],
        'techFilters': [{**_tag(tag), 'count': tag['count']} for tag in d['tech_filters']],
        'categoryFilters': [
            {'key': key, 'label': t(f'portfolio.category.{key}'), 'count': count}
            for key, count in d['category_filters']
        ],
    })


@api_bp.get('/portfolio/<slug>')
def portfolio_project(slug):
    # Old numeric links resolve too; the answer's slug tells the page its canonical URL.
    project, _moved = find_project(slug)
    if project is None:
        abort(404, description='Project not found.')

    lang = get_current_language()
    content_html = portfolio_content_html(project, lang)
    return jsonify({
        **_project(project, lang, get_tags(project.tech_list, lang)),
        'contentHtml': str(content_html) if content_html else None,
        'hasEs': project.has_es,
        'images': [storage_url(img.image_path) for img in project.extra_images],
    })
