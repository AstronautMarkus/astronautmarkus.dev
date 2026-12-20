"""YouTube videos (synced hourly by app/scripts/sync.py) for the Vue frontend."""
from flask import current_app, jsonify

from app.models.models import YoutubeVideo
from . import api_bp
from .serializers import iso


@api_bp.get('/videos')
def videos():
    rows = YoutubeVideo.query.order_by(YoutubeVideo.published_at.desc()).all()
    return jsonify({
        'channelUrl': current_app.config['YOUTUBE_CHANNEL_URL'],
        # newest first; the page features the first one
        'videos': [
            {
                'id': v.video_id,
                'title': v.title,
                'description': v.description,
                'publishedAt': iso(v.published_at),
                'viewCount': v.view_count,
                'url': v.url,
                'thumbnailUrl': v.thumbnail_url,
            }
            for v in rows
        ],
    })
