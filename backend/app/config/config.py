import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(dotenv_path=BASE_DIR / '.env')


def clean_env(value, default=''):
    if value is None:
        return default

    cleaned = str(value).strip()
    if len(cleaned) >= 2 and cleaned[0] == cleaned[-1] and cleaned[0] in {'"', "'", '`'}:
        cleaned = cleaned[1:-1].strip()

    return cleaned


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'mysecretkey')
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '3306')
    DB_USER = os.getenv('DB_USER', 'user')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'password')
    DB_NAME = os.getenv('DB_NAME', 'flask_api_db')
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Reverse proxies in front of gunicorn: 1 = Caddy only, 2 = Caddy -> Apache, 0 = none (dev).
    PROXY_HOPS = int(clean_env(os.getenv('PROXY_HOPS'), '2'))
    MAIL_SERVER = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = int(os.getenv('MAIL_PORT', 587))
    MAIL_TIMEOUT = float(os.getenv('MAIL_TIMEOUT', 10))
    # port 465 → implicit SSL; port 587 → STARTTLS; anything else → neither
    MAIL_USE_SSL = MAIL_PORT == 465
    MAIL_USE_TLS = MAIL_PORT == 587
    MAIL_USERNAME = clean_env(os.getenv('MAIL_USERNAME'), '')
    MAIL_PASSWORD = clean_env(os.getenv('MAIL_PASSWORD'), '')
    MAIL_DEFAULT_SENDER = MAIL_USERNAME

    # ── Storage ──────────────────────────────────────────────────
    # 'local' or 's3'
    STORAGE_DRIVER = os.getenv('STORAGE_DRIVER', 'local')
    STORAGE_LOCAL_ROOT = str(BASE_DIR / 'storage')

    # S3 / S3-compatible (MinIO, Cloudflare R2, DigitalOcean Spaces, …)
    STORAGE_S3_BUCKET = os.getenv('STORAGE_S3_BUCKET', '')
    STORAGE_S3_REGION = os.getenv('STORAGE_S3_REGION', 'us-east-1')
    STORAGE_S3_ACCESS_KEY = clean_env(os.getenv('STORAGE_S3_ACCESS_KEY'), '')
    STORAGE_S3_SECRET_KEY = clean_env(os.getenv('STORAGE_S3_SECRET_KEY'), '')
    # Optional: custom endpoint for S3-compatible services
    STORAGE_S3_ENDPOINT = clean_env(os.getenv('STORAGE_S3_ENDPOINT'), '')
    # Optional: override public base URL (e.g. a CDN in front of the bucket)
    STORAGE_S3_PUBLIC_URL = clean_env(os.getenv('STORAGE_S3_PUBLIC_URL'), '')

    # ── CDN (CloudFront) for static assets ───────────────────────
    # Bucket mirrors static/: static/images/banner.png -> <CDN_URL>/images/banner.png.
    # Empty = serve from /static as usual.
    CDN_URL = clean_env(os.getenv('CDN_URL'), '').rstrip('/')
    # a bare host would be read by the browser as a path on this site
    if CDN_URL and '://' not in CDN_URL:
        CDN_URL = f'https://{CDN_URL}'

    # ── Cloudflare Turnstile ─────────────────────────────────────
    TURNSTILE_SITE_KEY = os.getenv('TURNSTILE_SITE_KEY', '')
    TURNSTILE_SECRET_KEY = clean_env(os.getenv('TURNSTILE_SECRET_KEY'), '')

    # ── Contact form kill switch ──────────────────────────────────
    # Set to 'false' to temporarily disable the contact form (no DB writes, no emails).
    CONTACT_FORM_ENABLED = clean_env(os.getenv('CONTACT_FORM_ENABLED'), 'true').lower() not in (
        '0', 'false', 'no', 'off',
    )

    # ── AI content suggestions (Gemini) ─────────────────────────────
    # Used by the admin "Generate with AI" button (blog excerpt + tags for now).
    GEMINI_API_KEY = clean_env(os.getenv('GEMINI_API_KEY'), '')
    GEMINI_MODEL = clean_env(os.getenv('GEMINI_MODEL'), 'gemini-3.6-flash')
    # Set to 'false' to hide the AI button even if a key is configured.
    AI_FEATURES_ENABLED = clean_env(os.getenv('AI_FEATURES_ENABLED'), 'true').lower() not in (
        '0', 'false', 'no', 'off',
    )

    # ── YouTube videos ────────────────────────────────────────────────
    # Synced from the channel's public RSS feed (no API key needed) by
    # `python app/scripts/sync.py`, run hourly by cron/astronautmarkus_sync.
    YOUTUBE_CHANNEL_ID = clean_env(os.getenv('YOUTUBE_CHANNEL_ID'), 'UC6yLEBuobzgJ6rupuqCVCRQ')
    YOUTUBE_CHANNEL_URL = clean_env(
        os.getenv('YOUTUBE_CHANNEL_URL'), 'https://www.youtube.com/@astronautmarkusdev',
    )

    # ── GitHub stats ──────────────────────────────────────────────────
    # Pulled by the same `python app/scripts/sync.py` (GraphQL API). The token is a
    # fine-grained PAT with no permissions: it only reads public data. No token = GitHub sync fails, site still works.
    GITHUB_USERNAME = clean_env(os.getenv('GITHUB_USERNAME'), 'AstronautMarkus')
    GITHUB_TOKEN = clean_env(os.getenv('GITHUB_TOKEN'), '')
