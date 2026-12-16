from datetime import date

from flask import flash, jsonify, redirect, render_template, request, url_for
from flask_login import login_required
from werkzeug.utils import secure_filename

from app import db
from app.i18n import t
from app.models.models import (
    PORTFOLIO_CATEGORIES, PORTFOLIO_ROLES, PORTFOLIO_STATUSES, ExtraPortfolioImage, PortfolioProject,
)
from app.routes.admin import admin_bp
from app.routes.admin.blog import _upload_ok, _wants_json
from app.storage import storage
from app.tech_stack import known_tech_names
from app.utils import slugify, unique_slug

ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'webp', 'gif'}
ALLOWED_MD = {'md', 'markdown'}
MAX_IMAGE_BYTES = 5 * 1024 * 1024  # 5 MB
MAX_MD_BYTES = 2 * 1024 * 1024     # 2 MB
PER_PAGE = 50


def _allowed(filename: str) -> bool:
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def _allowed_md(filename: str) -> bool:
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_MD


def _project_files(project) -> list[str]:
    paths = [project.image_path, project.markdown_path, project.markdown_path_es]
    return [p for p in paths if p] + [img.image_path for img in project.extra_images]


def _store_image(file, dest_path: str) -> bool:
    """Validate and persist an uploaded image file. Returns True on success."""
    if not file or not file.filename:
        return False
    if not _allowed(file.filename):
        return False
    content = file.read()
    if len(content) > MAX_IMAGE_BYTES:
        return False
    storage.put(dest_path, content, content_type=file.content_type or 'image/jpeg')
    return True


def _store_md(file, dest_path: str) -> bool:
    """Validate and persist an uploaded Markdown file. Returns True on success."""
    if not file or not file.filename:
        return False
    if not _allowed_md(file.filename):
        return False
    content = file.read()
    if len(content) > MAX_MD_BYTES:
        return False
    storage.put(dest_path, content, content_type='text/markdown; charset=utf-8')
    return True


def _month(value: str):
    """'YYYY-MM' from an <input type="month"> as the first day of that month; None when blank or malformed."""
    try:
        year, month = (int(part) for part in value.strip().split('-')[:2])
        return date(year, month, 1)
    except ValueError:
        return None


def _date_errors(form) -> list[str]:
    started, finished = _month(form.get('started_on', '')), _month(form.get('finished_on', ''))
    if started and finished and finished < started:
        return [t('flash.project_dates_order')]
    return []


def _meta_fields(form) -> dict:
    """Tech stack / status / role / featured / category / client details from the project form, normalized for the model."""
    techs = []
    for name in form.get('tech_stack', '').split(','):
        name = name.strip()
        if name and name.lower() not in {tech.lower() for tech in techs}:
            techs.append(name)
    status = form.get('status', '')
    role = form.get('role', '')
    category = form.get('category', '')
    return {
        'category': category if category in PORTFOLIO_CATEGORIES else 'software',
        'client': form.get('client', '').strip()[:200] or None,
        'location': form.get('location', '').strip()[:200] or None,
        'started_on': _month(form.get('started_on', '')),
        'finished_on': _month(form.get('finished_on', '')),
        'tech_stack': ', '.join(techs) or None,
        'status': status if status in PORTFOLIO_STATUSES else None,
        'role': role if role in PORTFOLIO_ROLES else None,
        'featured': form.get('featured') == '1',
    }


def _form_context(**context):
    return render_template(
        'admin/projects/form.html',
        tech_suggestions=known_tech_names(),
        categories=PORTFOLIO_CATEGORIES,
        statuses=PORTFOLIO_STATUSES,
        roles=PORTFOLIO_ROLES,
        **context,
    )


# ── List ─────────────────────────────────────────────────────────────────────

@admin_bp.get('/projects/')
@login_required
def projects_list():
    q = request.args.get('q', '').strip()
    category = request.args.get('category', '')
    category = category if category in PORTFOLIO_CATEGORIES else ''
    page = max(request.args.get('page', 1, type=int), 1)

    query = PortfolioProject.query.order_by(PortfolioProject.created_at.desc())
    if q:
        query = query.filter(PortfolioProject.title.contains(q))
    if category:
        query = query.filter(PortfolioProject.category == category)

    pagination = query.paginate(page=page, per_page=PER_PAGE, error_out=False)
    return render_template(
        'admin/projects/list.html',
        pagination=pagination,
        projects=pagination.items,
        q=q,
        category=category,
        categories=PORTFOLIO_CATEGORIES,
    )


@admin_bp.post('/projects/bulk-delete')
@login_required
def projects_bulk_delete():
    ids = request.form.getlist('project_ids', type=int)
    if ids:
        projects = PortfolioProject.query.filter(PortfolioProject.id.in_(ids)).all()
        files = [path for project in projects for path in _project_files(project)]
        # Per-object delete (not Query.delete) so the extra_images cascade runs.
        for project in projects:
            db.session.delete(project)
        db.session.commit()
        # Files go only after the commit, so a failed delete can't leave a project without its content.
        for path in files:
            storage.delete(path)
        flash(t('flash.projects_bulk_deleted', n=len(projects)), 'success')
    else:
        flash(t('flash.no_projects_selected'), 'error')
    return redirect(url_for('admin.projects_list'))


# ── Create ────────────────────────────────────────────────────────────────────

@admin_bp.route('/projects/create', methods=['GET', 'POST'])
@login_required
def projects_create():
    def failed(errors):
        # The wizard (XHR) keeps its state and gallery queue; it only uploads photos after a clean create.
        if _wants_json():
            return jsonify({'error': ' '.join(errors)}), 400
        for msg in errors:
            flash(msg, 'error')
        return _form_context(project=None, extra_images=[])

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        if not title:
            return failed([t('flash.title_required')])

        has_es = request.form.get('has_es') == '1'

        # Reject bad files before anything is created, so a project never exists half-uploaded.
        errors = []
        if not _upload_ok(request.files.get('cover_image'), ALLOWED_EXTENSIONS, MAX_IMAGE_BYTES):
            errors.append(t('flash.cover_rejected'))
        if not _upload_ok(request.files.get('markdown_file'), ALLOWED_MD, MAX_MD_BYTES):
            errors.append(t('flash.en_md_rejected'))
        if has_es and not _upload_ok(request.files.get('markdown_file_es'), ALLOWED_MD, MAX_MD_BYTES):
            errors.append(t('flash.es_md_rejected'))
        errors += _date_errors(request.form)
        if errors:
            return failed(errors)

        title_es = request.form.get('title_es', '').strip() or None
        description_es = request.form.get('description_es', '').strip() or None
        slug_input = request.form.get('slug', '').strip()

        project = PortfolioProject(
            title=title,
            slug=unique_slug(PortfolioProject, slugify(slug_input or title)),
            description=request.form.get('description', '').strip() or None,
            project_url=request.form.get('project_url', '').strip() or None,
            github_repo_url=request.form.get('github_repo_url', '').strip() or None,
            has_es=has_es,
            title_es=title_es if has_es else None,
            description_es=description_es if has_es else None,
            **_meta_fields(request.form),
        )
        db.session.add(project)
        db.session.flush()  # get id before commit

        cover = request.files.get('cover_image')
        if cover and cover.filename:
            ext = secure_filename(cover.filename).rsplit('.', 1)[-1].lower()
            path = f"portfolio/covers/{project.id}.{ext}"
            if _store_image(cover, path):
                project.image_path = path
            else:
                flash(t('flash.cover_rejected'), 'error')

        # Markdown EN
        md_en = request.files.get('markdown_file')
        if md_en and md_en.filename:
            path_en = f'portfolio/markdown/{project.id}/content_en.md'
            if _store_md(md_en, path_en):
                project.markdown_path = path_en
            else:
                flash(t('flash.en_md_rejected'), 'error')

        # Markdown ES
        if has_es:
            md_es = request.files.get('markdown_file_es')
            if md_es and md_es.filename:
                path_es = f'portfolio/markdown/{project.id}/content_es.md'
                if _store_md(md_es, path_es):
                    project.markdown_path_es = path_es
                else:
                    flash(t('flash.es_md_rejected'), 'error')

        db.session.commit()
        flash(t('flash.project_created', title=project.title), 'success')
        edit_url = url_for('admin.projects_edit', project_id=project.id)
        if _wants_json():
            return jsonify({'redirect': edit_url, 'images_url': url_for('admin.projects_add_image', project_id=project.id)})
        return redirect(edit_url)

    return _form_context(project=None, extra_images=[])


# ── Edit ──────────────────────────────────────────────────────────────────────

@admin_bp.route('/projects/<int:project_id>/edit', methods=['GET', 'POST'])
@login_required
def projects_edit(project_id):
    project = db.session.get(PortfolioProject, project_id)
    if project is None:
        flash(t('flash.project_not_found'), 'error')
        return redirect(url_for('admin.projects_list'))

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        errors = ([] if title else [t('flash.title_required')]) + _date_errors(request.form)
        if errors:
            for msg in errors:
                flash(msg, 'error')
            return _form_context(project=project, extra_images=project.extra_images)

        has_es = request.form.get('has_es') == '1'
        title_es = request.form.get('title_es', '').strip() or None
        description_es = request.form.get('description_es', '').strip() or None

        project.title = title
        project.description = request.form.get('description', '').strip() or None
        project.project_url = request.form.get('project_url', '').strip() or None
        project.github_repo_url = request.form.get('github_repo_url', '').strip() or None
        project.has_es = has_es
        project.title_es = title_es if has_es else None
        project.description_es = description_es if has_es else None
        for field, value in _meta_fields(request.form).items():
            setattr(project, field, value)

        cover = request.files.get('cover_image')
        if cover and cover.filename:
            ext = secure_filename(cover.filename).rsplit('.', 1)[-1].lower()
            new_path = f"portfolio/covers/{project.id}.{ext}"
            if _store_image(cover, new_path):
                if project.image_path and project.image_path != new_path:
                    storage.delete(project.image_path)
                project.image_path = new_path
            else:
                flash(t('flash.cover_rejected'), 'error')

        # Markdown EN
        md_en = request.files.get('markdown_file')
        if md_en and md_en.filename:
            path_en = f'portfolio/markdown/{project.id}/content_en.md'
            if _store_md(md_en, path_en):
                project.markdown_path = path_en
            else:
                flash(t('flash.en_md_rejected'), 'error')

        # Markdown ES
        if has_es:
            md_es = request.files.get('markdown_file_es')
            if md_es and md_es.filename:
                path_es = f'portfolio/markdown/{project.id}/content_es.md'
                if _store_md(md_es, path_es):
                    project.markdown_path_es = path_es
                else:
                    flash(t('flash.es_md_rejected'), 'error')

        db.session.commit()
        flash(t('flash.project_updated'), 'success')
        return redirect(url_for('admin.projects_edit', project_id=project.id))

    return _form_context(project=project, extra_images=project.extra_images)


# ── Delete ────────────────────────────────────────────────────────────────────

@admin_bp.post('/projects/<int:project_id>/delete')
@login_required
def projects_delete(project_id):
    project = db.session.get(PortfolioProject, project_id)
    if project is None:
        flash(t('flash.project_not_found'), 'error')
        return redirect(url_for('admin.projects_list'))

    title = project.title
    files = _project_files(project)
    db.session.delete(project)
    db.session.commit()
    for path in files:
        storage.delete(path)
    flash(t('flash.project_deleted', title=title), 'success')
    return redirect(url_for('admin.projects_list'))


# ── Extra images ──────────────────────────────────────────────────────────────

@admin_bp.post('/projects/<int:project_id>/images')
@login_required
def projects_add_image(project_id):
    project = db.session.get(PortfolioProject, project_id)
    if project is None:
        return jsonify({'error': 'Project not found.'}), 404

    file = request.files.get('image')
    if not file or not file.filename:
        return jsonify({'error': 'No image selected.'}), 400

    filename = secure_filename(file.filename)
    path = f"portfolio/extras/{project_id}/{filename}"
    if _store_image(file, path):
        img = ExtraPortfolioImage(project_id=project_id, image_path=path)
        db.session.add(img)
        db.session.commit()
        return jsonify({'id': img.id, 'url': url_for('serve_media', file_path=path)})

    return jsonify({'error': 'Image rejected — invalid type or exceeds 5 MB.'}), 400


@admin_bp.post('/projects/<int:project_id>/images/<int:image_id>/delete')
@login_required
def projects_delete_image(project_id, image_id):
    img = db.session.get(ExtraPortfolioImage, image_id)
    if img and img.project_id == project_id:
        storage.delete(img.image_path)
        db.session.delete(img)
        db.session.commit()
        return jsonify({'ok': True})
    return jsonify({'error': 'Image not found.'}), 404
