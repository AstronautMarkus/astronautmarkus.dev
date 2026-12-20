from flask import url_for

from app.routes.main import main_bp
from app.spa import page


@main_bp.route('/beercat')
def beercat():
    return page(
        ('BeerCat Project', 'Proyecto BeerCat'),
        ('BeerCat — Informática: IT support, software development, networking, AI and cloud services for '
         'businesses in Chile.',
         'BeerCat — Informática: soporte técnico, desarrollo de software, redes, IA y servicios en la nube para '
         'empresas en Chile.'),
        ('BeerCat, Informática BeerCat, beercat.cl, IT services, software development, Chile',
         'BeerCat, Informática BeerCat, beercat.cl, servicios TI, desarrollo de software, Chile'),
        image=url_for('static', filename='images/announces/beercat-banner.png', _external=True),
        image_size=(400, 200),
    )
