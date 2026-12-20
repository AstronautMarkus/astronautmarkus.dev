"""Shared bits of the API's form endpoints (guestbook, contact)."""
from flask import request

from .errors import api_error


def json_body() -> dict | None:
    """The request's JSON object, or None. Requiring JSON (not form posts) is
    what keeps other sites from submitting these forms: a cross-origin JSON
    POST needs a CORS preflight this API never grants."""
    if not request.is_json:
        return None
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else None


def text(data: dict, key: str) -> str:
    value = data.get(key)
    return value if isinstance(value, str) else ''


def invalid(field_errors: list[str]):
    return api_error('Some fields are missing or invalid.', 422, fields=field_errors)


def not_json():
    return api_error('Send the form as a JSON object (Content-Type: application/json).', 415)
