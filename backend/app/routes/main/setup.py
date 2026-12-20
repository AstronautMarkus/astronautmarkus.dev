from app.routes.main import main_bp
from app.spa import page


@main_bp.route('/setup')
def setup():
    return page(
        'Setup',
        ("The desk, not the rack — AstronautMarkus's daily-driver computers, monitor, and peripherals.",
         'El escritorio, no el rack — los equipos, monitor y periféricos que uso a diario, por AstronautMarkus.'),
        ('AstronautMarkus, setup, battlestation, Mac Mini M1, HP OMEN, mechanical keyboard, Logitech G502, '
         'Sony MDR-7506',
         'AstronautMarkus, setup, battlestation, Mac Mini M1, HP OMEN, teclado mecánico, Logitech G502, '
         'Sony MDR-7506'),
    )
