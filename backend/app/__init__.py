import os

from flask import Flask, render_template, request, redirect, url_for, g, abort, send_file, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_mail import Mail
from flask_login import LoginManager
from datetime import datetime
from app.config.config import Config
from app.i18n import (
    SUPPORTED_LANGUAGES,
    LANG_COOKIE_NAME,
    DEFAULT_LANGUAGE,
    get_current_language,
    render_localized_template,
    t as translate,
)
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.routing import RequestRedirect as _WerkzeugRedirect
from werkzeug.exceptions import NotFound as _WerkzeugNotFound

from app.storage import storage
from app.utils import STATIC_DIR, safe_redirect_target, cdn_url, storage_url

# Header art (under static/images/, or CDN_URL/images/ when set)
BANNER_IMAGE = 'hello-banner.jpg'
# Page backdrop photo (under static/images/, or CDN_URL/images/ when set)
BACKGROUND_IMAGE = 'metalheart_179.jpg'

db             = SQLAlchemy()
migrate        = Migrate()
mail           = Mail()
login_manager  = LoginManager()

def create_app():
	app = Flask(__name__, static_folder=STATIC_DIR)
	app.config.from_object(Config)

	db.init_app(app)
	migrate.init_app(app, db)
	mail.init_app(app)
	storage.init_app(app)

	login_manager.init_app(app)
	login_manager.login_view = 'auth.login'
	login_manager.login_message = 'login_required'
	login_manager.login_message_category = 'info'

	@login_manager.user_loader
	def load_user(user_id):
		from app.models.models import User
		# A session or remember cookie can carry an ID this app never issued
		# (another app on the same host, e.g. any localhost port, shares its
		# cookies). Flask-Login treats None as "not logged in".
		try:
			return db.session.get(User, int(user_id))
		except (TypeError, ValueError):
			return None

	# Reverse proxies in front of gunicorn (PROXY_HOPS): 2 for Caddy (edge) ->
	# Apache2 (lab-01) (caddy/ and apache/astronautmarkus.dev.*), 1 for a single proxy.
	# Each hop appends to X-Forwarded-For; trusting fewer than there are drops
	# the visitor's real IP, trusting more lets a visitor spoof it.
	hops = app.config['PROXY_HOPS']
	if hops:
		app.wsgi_app = ProxyFix(app.wsgi_app, x_for=hops, x_proto=hops)
	from app.middleware.register_visit import init_visit_middleware
	init_visit_middleware(app)

	# ── /es/<path> and /en/<path> prefix redirect ───────────────
	@app.before_request
	def redirect_lang_prefix():
		path = request.path

		for lang in SUPPORTED_LANGUAGES:
			# exact /es or /en  →  redirect to /
			if path in (f'/{lang}', f'/{lang}/'):
				response = redirect('/')
				response.set_cookie(LANG_COOKIE_NAME, lang, max_age=60 * 60 * 24 * 365, samesite='Lax')
				return response

			# /es/<subpath> or /en/<subpath>
			prefix = f'/{lang}/'
			if path.startswith(prefix):
				# Collapse leading slashes so '/es//host' can't become a
				# protocol-relative '//host' redirect to another site.
				clean_path = '/' + path[len(f'/{lang}'):].lstrip('/')

				try:
					app.url_map.bind('').match(clean_path, method=request.method)
				except _WerkzeugNotFound:
					abort(404)
				except _WerkzeugRedirect:
					pass

				qs = request.query_string.decode()
				target = f'{clean_path}?{qs}' if qs else clean_path
				response = redirect(target)
				response.set_cookie(LANG_COOKIE_NAME, lang, max_age=60 * 60 * 24 * 365, samesite='Lax')
				return response

	# ── Language detection ────────────────────────────────────────
	@app.before_request
	def detect_language():
		lang = request.cookies.get(LANG_COOKIE_NAME)
		if lang not in SUPPORTED_LANGUAGES:
			lang = request.accept_languages.best_match(SUPPORTED_LANGUAGES) or DEFAULT_LANGUAGE
		g.current_lang = lang

	# ── Language switcher route ───────────────────────────────────
	@app.get('/lang/<lang_code>')
	def set_language(lang_code):
		lang = lang_code.lower()
		if lang not in SUPPORTED_LANGUAGES:
			lang = DEFAULT_LANGUAGE

		response = redirect(safe_redirect_target(request.args.get('next')))
		response.set_cookie(
			LANG_COOKIE_NAME,
			lang,
			max_age=60 * 60 * 24 * 365,
			samesite='Lax',
		)
		return response

	# ── Blueprints ────────────────────────────────────────────────
	from app.routes.main import main_bp
	app.register_blueprint(main_bp)

	from app.routes.auth import auth_bp
	app.register_blueprint(auth_bp)

	from app.routes.admin import admin_bp
	app.register_blueprint(admin_bp)

	from app.routes.utils import utils_bp
	app.register_blueprint(utils_bp)

	from app.routes.contact import contact_bp
	app.register_blueprint(contact_bp)

	from app.routes.extras import extras_bp
	app.register_blueprint(extras_bp)

	from app.routes.kanarianlintu import kanarianlintu_bp
	app.register_blueprint(kanarianlintu_bp)

	from app.routes.api import api_bp
	app.register_blueprint(api_bp)

	# The built Vue app: its assets, and the page every public route answers with
	from app.spa import spa_bp
	app.register_blueprint(spa_bp)

	# ── Media proxy ───────────────────────────────────────────────
	# All stored files are served through /media/<path> so the
	# real storage backend (local or S3) is never exposed to the
	# browser. Works transparently for both drivers.
	@app.get('/media/<path:file_path>')
	def serve_media(file_path):
		import mimetypes
		from io import BytesIO
		if not storage.exists(file_path):
			abort(404)
		data = storage.get(file_path)
		mime, _ = mimetypes.guess_type(file_path)
		return send_file(
			BytesIO(data),
			mimetype=mime or 'application/octet-stream',
			download_name=file_path.split('/')[-1],
			as_attachment=False,
		)

	# ── Apache icons (kanarianlintu honeypot) ──────────────────────
	# Real Apache's mod_autoindex serves its default icon set from /icons/ —
	# reproducing that exact path keeps the fake directory listings pixel-for-pixel authentic.
	@app.get('/icons/<path:filename>')
	def serve_apache_icon(filename):
		icons_dir = os.path.join(app.static_folder, 'apache_icons')
		return send_from_directory(icons_dir, filename)

	# ── Template filters ──────────────────────────────────────────
	# Month/weekday names are spelled out here instead of relying on
	# locale.setlocale(), which is process-global and not thread-safe
	# under gunicorn workers serving both languages concurrently.
	_MONTHS_ES_FULL = ('enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio',
	                    'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre')
	_MONTHS_ES_ABBR = ('ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic')
	_DAYS_ES_FULL   = ('lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo')
	_DAYS_ES_ABBR   = ('lun', 'mar', 'mié', 'jue', 'vie', 'sáb', 'dom')

	def _dtfmt(value, fmt='%b %d, %Y'):
		if isinstance(value, str):
			# treat zero/null MySQL dates as missing
			if not value or value.startswith('0000'):
				return '—'
			for pattern in ('%Y-%m-%d %H:%M:%S.%f', '%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%Y-%m-%d'):
				try:
					value = datetime.strptime(value, pattern)
					break
				except ValueError:
					continue
			else:
				return value
		if hasattr(value, 'strftime'):
			if get_current_language() == 'es':
				fmt = (fmt
				       .replace('%B', _MONTHS_ES_FULL[value.month - 1])
				       .replace('%b', _MONTHS_ES_ABBR[value.month - 1])
				       .replace('%A', _DAYS_ES_FULL[value.weekday()])
				       .replace('%a', _DAYS_ES_ABBR[value.weekday()]))
			return value.strftime(fmt)
		return str(value)

	app.jinja_env.filters['dtfmt'] = _dtfmt
	app.jinja_env.globals['t'] = translate
	app.jinja_env.globals['cdn_url'] = cdn_url

	# ── Template globals ──────────────────────────────────────────
	def _cv_url():
		from app.models.models import CvFile
		cv = (
			CvFile.query
			.filter_by(language=get_current_language())
			.order_by(CvFile.uploaded_at.desc())
			.first()
		)
		return url_for('main.cv') if cv else None

	@app.context_processor
	def inject_globals():
		from app.routes.main.workshop import pinup_of_month

		def icon(name):
			return url_for('static', filename=f'images/icons/{name}')

		return {
			'current_year': datetime.now().year,
			'current_lang': get_current_language(),
			'icon': icon,
			'banner_url': cdn_url(f'images/{BANNER_IMAGE}'),
			'background_url': cdn_url(f'images/{BACKGROUND_IMAGE}'),
			'storage_url': storage_url,
			'cv_url': _cv_url(),
			# this month's hardware pin-up, for the sidebar calendar
			'pinup': pinup_of_month(),
		}

	# ── Error handlers ────────────────────────────────────────────
	# /api/* answers errors in JSON (see app/routes/api/errors.py); the site gets its pages.
	from werkzeug.exceptions import HTTPException
	from app.routes.api.errors import api_error, http_exception_response, is_api_request

	@app.errorhandler(HTTPException)
	def http_error(e):
		return http_exception_response(e) if is_api_request() else e

	# Files that don't exist get a bare 404; any other path gets the Vue app,
	# which shows its not-found page (with a 404 status for crawlers).
	_FILE_PREFIXES = ('/static/', '/assets/', '/media/', '/card/', '/icons/')

	@app.errorhandler(404)
	def page_not_found(e):
		if is_api_request():
			return http_exception_response(e)
		if request.path.startswith(_FILE_PREFIXES):
			return e
		from app.spa import not_found
		return not_found()

	@app.errorhandler(500)
	def internal_server_error(e):
		# The failed request may have left the session mid-transaction; the 500 page queries the DB (cv_url).
		db.session.rollback()
		if is_api_request():
			return api_error('Internal server error.', 500)
		return render_localized_template('errors/500.html'), 500

	# Scanner-bait paths (/wp-admin, /.git/config, etc.) — registered last so
	# app.url_map already reflects every real route; conflicts are skipped.
	from app.routes.kanarianlintu.decoys import register_decoy_routes
	register_decoy_routes(app)

	return app
