"""Contact form: its settings and sending it. Validation, anti-spam (honeypot,
timing trap, bans, rate limit), Turnstile, storage and mail are the Jinja
form's, in submit_contact()."""
import time

from flask import current_app, jsonify, request

from app.i18n import get_current_language
from app.routes.contact.contact import contact_enabled, submit_contact
from . import api_bp
from .errors import api_error
from .forms import invalid, json_body, not_json, text


@api_bp.get('/contact')
def contact_form():
    return jsonify({
        'enabled': contact_enabled(),
        'turnstileSiteKey': current_app.config.get('TURNSTILE_SITE_KEY', '') or None,
        'formTs': time.time(),
    })


@api_bp.post('/contact')
def contact_send():
    """JSON {name, email, subject, message, companySite (honeypot), formTs, turnstileToken}.
    200 once sent (and for bots/banned senders, told the same); 422 with `fields`;
    400 `turnstile` when the security check fails; 503 when the form is off."""
    data = json_body()
    if data is None:
        return not_json()
    fields = {key: text(data, key) for key in ('name', 'email', 'subject', 'message')}
    outcome, field_errors, _ = submit_contact(
        fields, text(data, 'companySite'), data.get('formTs'), text(data, 'turnstileToken'),
        request.remote_addr, get_current_language(),
    )
    if outcome == 'invalid':
        return invalid(field_errors)
    if outcome == 'turnstile':
        return api_error('Security check failed.', 400, reason='turnstile')
    if outcome == 'disabled':
        return api_error('The contact form is temporarily disabled.', 503)
    return jsonify({'ok': True})
