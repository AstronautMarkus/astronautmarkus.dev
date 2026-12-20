"""Blog list, category pages and posts for the Vue frontend.

Queries, search, view counting and Markdown rendering are the ones the Jinja
pages use (app/routes/main/blog.py), so both sides show the same thing.
"""
import re

from flask import abort, jsonify, request
from markupsafe import Markup

from app.i18n import get_current_language
from app.models.models import BlogCategory, BlogPost, BlogTag
from app.routes.main.blog import (
    PER_PAGE,
    _blog_stats,
    _localized_fields,
    _register_post_view,
    _render_post_content,
    _search,
)
from app.utils import storage_url
from . import api_bp
from .serializers import iso, pick

SEARCH_MAX = 100
_WORD = re.compile(r'\w+')  # what Jinja's `wordcount` counts


def _category(cat, lang: str) -> dict | None:
    if not cat:
        return None
    return {'id': cat.id, 'slug': cat.slug, 'name': pick(lang, cat.name, cat.name_es, cat.has_es)}


def _post_summary(post, lang: str) -> dict:
    title, description, _ = _localized_fields(post, lang)
    return {
        'slug': post.slug,
        'title': title,
        'description': description,
        'createdAt': iso(post.created_at),
        'category': _category(post.category, lang),
        'coverUrl': storage_url(post.cover_image_path) or None,
    }


def _pagination(p) -> dict:
    return {
        'page': p.page,
        'pages': p.pages,
        'total': p.total,
        'perPage': p.per_page,
        # page numbers with None for the "…" gaps, like the Jinja pager
        'pageList': list(p.iter_pages(left_edge=1, right_edge=1, left_current=2, right_current=2)),
    }


@api_bp.get('/blog')
def blog_list():
    """?page, ?q, and either ?category=<slug> (category page) or ?cat=<id> / ?tag=<id> (filters)."""
    lang = get_current_language()
    page = request.args.get('page', 1, type=int)
    term = request.args.get('q', '').strip()[:SEARCH_MAX]
    category_slug = request.args.get('category', '').strip()
    cat_id = request.args.get('cat', None, type=int)
    tag_id = request.args.get('tag', None, type=int)

    category = None
    if category_slug:
        category = BlogCategory.query.filter_by(slug=category_slug).first_or_404()
        cat_id = category.id

    q = _search(BlogPost.query.filter_by(published=True), term)
    if cat_id:
        q = q.filter_by(category_id=cat_id)
    if tag_id:
        q = q.filter(BlogPost.tags.any(BlogTag.id == tag_id))

    pagination = q.order_by(BlogPost.created_at.desc()).paginate(page=page, per_page=PER_PAGE, error_out=False)
    stats = _blog_stats()

    return jsonify({
        'posts': [_post_summary(p, lang) for p in pagination.items],
        'pagination': _pagination(pagination),
        'categories': [_category(c, lang) for c in BlogCategory.query.order_by(BlogCategory.name).all()],
        'category': _category(category, lang),
        'currentCat': cat_id,
        'currentTag': tag_id,
        'search': term,
        'stats': {'totalPosts': stats['total_posts'], 'latestPostAt': iso(stats['latest_post_at'])},
    })


@api_bp.get('/blog/<slug>')
def blog_post(slug):
    post = BlogPost.query.filter_by(slug=slug, published=True).first()
    if not post:
        abort(404, description='Post not found.')

    _register_post_view(post)

    lang = get_current_language()
    title, description, md_path = _localized_fields(post, lang)
    content_html = _render_post_content(post, md_path, lang)
    words = len(_WORD.findall(Markup(content_html).striptags())) if content_html else 0

    return jsonify({
        **_post_summary(post, lang),
        'title': title,
        'description': description,
        'contentHtml': str(content_html) if content_html else None,
        'words': words,
        'viewCount': post.view_count,
        'hasEs': post.has_es,
        'images': [storage_url(img.image_path) for img in post.images],
    })
