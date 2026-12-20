from app.routes.main import main_bp
from app.spa import page


@main_bp.get('/gallery/')
def gallery_list():
    return page(
        ('Gallery', 'Galería'),
        ('Photos and images shared by AstronautMarkus.dev.', 'Fotografías e imágenes compartidas por AstronautMarkus.dev.'),
        ('gallery, photos, images', 'galería, fotos, imágenes'),
    )
