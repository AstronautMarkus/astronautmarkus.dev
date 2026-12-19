from flask import Blueprint

main_bp = Blueprint('main', __name__)

from app.routes.main import index, about, blog, portfolio, profile, gallery, homelab, setup, beercat, guestbook, widgets, videos, cv, news, workshop  # noqa: E402, F401
