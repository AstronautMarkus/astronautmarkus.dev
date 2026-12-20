"""Uniform JSON errors for the API: {"error": <message>, "code": <status>}."""
from flask import jsonify, request
from werkzeug.exceptions import HTTPException

API_PREFIX = '/api/'


def is_api_request() -> bool:
    return request.path.startswith(API_PREFIX)


def api_error(message: str, status: int, **extra):
    return jsonify({'error': message, 'code': status, **extra}), status


def http_exception_response(exc: HTTPException):
    return api_error(exc.description or exc.name, exc.code or 500)
