from flask import abort, redirect, url_for

from app import db
from app.i18n import get_current_language
from app.models.models import PORTFOLIO_CATEGORIES, PortfolioProject
from app.routes.main import main_bp
from app.spa import media_url, page
from app.storage import storage
from app.tech_stack import get_tags
from app.utils import expand_media_shorthand, render_markdown


def portfolio_list_data(lang: str) -> dict:
    """Every project plus the type and technology filter chips, for /api/v1/portfolio."""
    projects = (
        PortfolioProject.query
        .order_by(PortfolioProject.featured.desc(), PortfolioProject.created_at.desc())
        .all()
    )

    tags_by_project = {p.id: get_tags(p.tech_list, lang) for p in projects}
    counts = {}
    for tags in tags_by_project.values():
        for tag in tags:
            entry = counts.setdefault(tag['key'].lower(), {**tag, 'count': 0})
            entry['count'] += 1
    tech_filters = sorted(counts.values(), key=lambda tag: (-tag['count'], tag['name'].lower()))

    # Only types that have projects get a chip, in PORTFOLIO_CATEGORIES order.
    category_counts = {}
    for p in projects:
        category_counts[p.category] = category_counts.get(p.category, 0) + 1
    category_filters = [(c, category_counts[c]) for c in PORTFOLIO_CATEGORIES if c in category_counts]

    return dict(
        projects=projects,
        tags_by_project=tags_by_project,
        tech_filters=tech_filters,
        tech_counts=counts,
        category_filters=category_filters,
        category_counts=category_counts,
    )


@main_bp.get('/portfolio/')
def portfolio_list():
    return page(
        ('Portfolio', 'Portafolio'),
        ('Software, infrastructure and networking projects built by AstronautMarkus.dev.',
         'Proyectos de software, infraestructura y redes construidos por AstronautMarkus.dev.'),
        ('portfolio, projects, web development, python, flask, react, infrastructure, networking, servers',
         'portafolio, proyectos, desarrollo web, python, flask, react, infraestructura, redes, servidores'),
    )


@main_bp.get('/portfolio/<slug>')
def portfolio_detail(slug):
    project, moved = find_project(slug)
    if project is None:
        abort(404)
    if moved:
        # Old /portfolio/<id> links (shared, indexed) move permanently to the slug URL.
        return redirect(url_for('main.portfolio_detail', slug=project.slug), 301)

    use_es = get_current_language() == 'es' and project.has_es
    title = (project.title_es if use_es and project.title_es else None) or project.title
    description = (project.description_es if use_es and project.description_es else None) or project.description
    return page(
        title,
        description or title,
        f'{"portafolio" if use_es else "portfolio"}, {title}, AstronautMarkus.dev',
        og_type='article',
        image=media_url(project.image_path),
    )


def find_project(slug: str):
    """(project, moved): by slug, or by numeric id for old /portfolio/<id> links (moved=True)."""
    project = PortfolioProject.query.filter_by(slug=slug).first()
    if project is not None:
        return project, False
    project = db.session.get(PortfolioProject, int(slug)) if slug.isdecimal() else None
    return project, project is not None


def portfolio_content_html(project, lang: str):
    """The project's write-up in `lang` (Spanish when it has one), rendered from Markdown."""
    use_es = lang == 'es' and project.has_es
    md_path = (project.markdown_path_es or project.markdown_path) if use_es else project.markdown_path
    if not md_path or not storage.exists(md_path):
        return None
    raw = storage.get(md_path)
    if not raw:
        return None
    text = expand_media_shorthand(raw.decode('utf-8'), f'portfolio/extras/{project.id}')
    return render_markdown(text)
