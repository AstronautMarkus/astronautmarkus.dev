from app.routes.main import main_bp
from app.spa import page


@main_bp.get('/videos/')
def videos_list():
    return page(
        'Videos',
        ('Latest videos from the AstronautMarkusDev YouTube channel.',
         'Últimos videos del canal de YouTube AstronautMarkusDev.'),
        ('videos, youtube, homelab, projects', 'videos, youtube, homelab, proyectos'),
    )
