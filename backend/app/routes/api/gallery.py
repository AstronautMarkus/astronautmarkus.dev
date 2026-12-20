"""Gallery photos for the Vue frontend (was main/gallery_list*.html)."""
from flask import jsonify

from app.i18n import get_current_language
from app.models.models import GalleryPhoto
from app.utils import storage_url
from . import api_bp
from .serializers import pick


@api_bp.get('/gallery')
def gallery():
    lang = get_current_language()
    photos = GalleryPhoto.query.order_by(GalleryPhoto.created_at.desc()).all()
    return jsonify({
        'photos': [
            {
                'slug': p.slug,
                'title': pick(lang, p.title, p.title_es, p.has_es),
                'description': pick(lang, p.description, p.description_es, p.has_es),
                'imageUrl': storage_url(p.image_path),
            }
            for p in photos
        ],
    })
