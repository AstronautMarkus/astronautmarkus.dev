"""Guest book: approved entries (paged) and signing it. The anti-spam rules
(honeypot, timing trap) are the Jinja form's, in sign_guestbook()."""
import time

from flask import jsonify, request

from app.routes.main.guestbook import approved_entries, sign_guestbook
from . import api_bp
from .forms import invalid, json_body, not_json, text
from .serializers import guestbook_entry, pagination


@api_bp.get('/guestbook')
def guestbook_list():
    page = approved_entries(request.args.get('page', 1, type=int))
    return jsonify({
        'entries': [guestbook_entry(e) for e in page.items],
        'pagination': pagination(page),
        # when the form was shown, for the timing trap; sent back on submit
        'formTs': time.time(),
    })


@api_bp.post('/guestbook')
def guestbook_sign():
    """JSON {name, message, companySite (honeypot), formTs}. 201 once stored (and
    for bots, which are told the same); 422 with `fields` when invalid."""
    data = json_body()
    if data is None:
        return not_json()
    outcome, field_errors, _ = sign_guestbook(
        text(data, 'name'), text(data, 'message'), text(data, 'companySite'), data.get('formTs'), request.remote_addr,
    )
    if outcome == 'invalid':
        return invalid(field_errors)
    return jsonify({'ok': True}), 201
