"""JSON API consumed by the Vue frontend (frontend/).

Everything here lives under /api/v1 and answers in JSON, errors included
(see register_api_error_handlers). Language comes from the same `lang`
cookie the Jinja site uses, so g.current_lang is already set by the time
a view runs.
"""
from flask import Blueprint

api_bp = Blueprint('api', __name__, url_prefix='/api/v1')

from . import about, blog, contact, errors, extras, gallery, guestbook, home, news, portfolio, site, videos  # noqa: E402,F401
