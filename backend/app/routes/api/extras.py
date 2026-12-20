"""The workshop calendar, the embeddable widgets list and the dummy PDF."""
import calendar as pycal
from datetime import datetime
from io import BytesIO

from flask import abort, jsonify, request, send_file, url_for

from app.i18n import get_current_language
from app.models.models import PortfolioProject
from app.routes.extras.pdf_generator import generate_pdf
from app.routes.main.workshop import HOLIDAYS, pinup
from app.utils import today
from . import api_bp
from .serializers import pinup_entry


@api_bp.get('/calendar')
def workshop_calendar():
    """?m=1-12 (default: this month, Chile time). Weeks start on Monday; 0 is an empty cell."""
    lang = get_current_language()
    now = today()
    month = request.args.get('m', now.month, type=int)
    if not 1 <= month <= 12:
        abort(404, description='Month must be 1-12.')
    return jsonify({
        'year': now.year,
        'month': month,
        'weeks': pycal.Calendar(firstweekday=0).monthdayscalendar(now.year, month),
        'holidays': sorted(d for m, d in HOLIDAYS if m == month),
        'todayDay': now.day if month == now.month else None,
        'months': [pinup_entry(pinup(m), lang) for m in range(1, 13)],
    })


@api_bp.get('/widgets')
def widgets():
    """The live SVG cards with absolute URLs, ready for the copy-paste snippets."""
    def card(label, img, link):
        return {'label': label, 'img': img, 'link': link}

    home = url_for('main.home', _external=True)
    blog = url_for('main.blog_list', _external=True)
    projects = PortfolioProject.query.order_by(PortfolioProject.created_at.desc()).all()
    return jsonify({
        'cards': [
            card('AstronautMarkus.Dev Stats', url_for('utils.card_stats', _external=True), home),
            card('Latest from the blog', url_for('utils.card_latest_post', _external=True), blog),
            card('Latest blog posts', url_for('utils.card_posts', _external=True), blog),
            card('Guest Book', url_for('utils.card_guestbook', _external=True), url_for('main.guestbook', _external=True)),
        ],
        'projects': [
            card(p.title, url_for('utils.card_project', project_id=p.id, _external=True),
                 url_for('main.portfolio_detail', slug=p.slug, _external=True))
            for p in projects
        ],
        'counter': card('Visitor counter', url_for('utils.visitor_counter', _external=True), home),
    })


@api_bp.post('/pdf')
def dummy_pdf():
    """A plain form post (mode=light|heavy) that answers with the PDF as a download,
    like /extras/pdf-generator. It changes nothing, so it needs no JSON guard."""
    mode = request.form.get('mode', 'light')
    if mode not in ('light', 'heavy'):
        mode = 'light'
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    return send_file(
        BytesIO(generate_pdf(mode, get_current_language())),
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'dummy_{mode}_{ts}.pdf',
    )
