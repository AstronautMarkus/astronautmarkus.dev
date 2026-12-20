from app.routes.main import main_bp
from app.spa import page


@main_bp.route('/widgets')
def widgets():
    return page(
        'Widgets',
        ('Live SVG cards with AstronautMarkus.Dev data to drop into a GitHub README or any web page.',
         'Tarjetas SVG en vivo con datos de AstronautMarkus.Dev para pegar en un README de GitHub o cualquier web.'),
    )
