from app.routes.main import main_bp
from app.spa import page


@main_bp.route('/about-me')
def about_me():
    return page(
        ('About me', 'Sobre Mí'),
        ('Full-cycle software developer with experience in web, mobile, and desktop development — tech stack, '
         'career timeline, and background of AstronautMarkus.',
         'Desarrollador de software full-cycle con experiencia en desarrollo web, móvil y de escritorio — stack '
         'tecnológico, cronología profesional y trayectoria de AstronautMarkus.'),
        ('AstronautMarkus, about me, tech stack, developer, python, flask, react, linux',
         'AstronautMarkus, sobre mí, stack tecnológico, desarrollador, python, flask, react, linux'),
    )
