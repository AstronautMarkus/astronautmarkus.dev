"""News page: every site update and the featured projects, in one place.

UPDATES and FEATURED are the single source for both the news page and the
home page (which shows only the newest update and the featured list).
Add a new update at the top of UPDATES.
"""
from app.i18n import render_localized_template
from app.routes.main import main_bp

# tag -> (css class in home.css, English label, Spanish label)
TAGS = {
    'new': ('new', 'NEW', 'NUEVO'),
    'improved': ('improved', 'IMPROVED', 'MEJORADO'),
    'fixed': ('fixed', 'FIXED', 'CORREGIDO'),
    'patched': ('fixed', 'PATCHED', 'PARCHEADO'),
    'removed': ('removed', 'REMOVED', 'ELIMINADO'),
    'security': ('security', 'SECURITY', 'SEGURIDAD'),
}

# Newest first. Each change is (tag, English text, Spanish text).
UPDATES = (
    {
        'id': 'v3-00',
        'version': '3.00',
        'icon': 'update.svg',
        'intro': (
            'The whole site went dark. Every theme is gone and one look stays: Frutiger Aero after midnight. Changelog below:',
            'Todo el sitio se fue a negro. Se fueron todos los temas y queda un solo look: Frutiger Aero de medianoche. Registro de cambios abajo:',
        ),
        'changes': (
            ('new', 'A dark Frutiger Aero look: black glass, glossy buttons and red, green and blue accents over a photo backdrop.',
                    'Un look Frutiger Aero oscuro: vidrio negro, botones brillantes y acentos rojos, verdes y azules sobre una foto de fondo.'),
            ('new', 'Oxylite icons everywhere, in SVG, so they stay sharp at any size. Apple and Tux now wear their official logos.',
                    'Íconos Oxylite en todo el sitio, en SVG, para que se vean nítidos a cualquier tamaño. Apple y Tux ahora llevan sus logos oficiales.'),
            ('new', 'This News page: every update and featured project in one readable place.',
                    'Esta página de Novedades: todas las actualizaciones y proyectos destacados en un solo lugar, fácil de leer.'),
            ('new', 'Sensual Things: a workshop wall calendar with one piece of hardware a month, and this month\'s one in the sidebar.',
                    'Cosas Sensuales: un calendario de taller con una pieza de hardware por mes, y la del mes en la barra lateral.'),
            ('new', 'A new motto in the top bar. You accept everything that will happen from now on.',
                    'Un lema nuevo en la barra superior. Aceptas todo lo que pase a partir de ahora.'),
            ('improved', 'The home page got some attitude: a new bio, the development cycle as a 2007 media player, a rap sheet instead of a system monitor, and the latest projects, guestbook signatures and 88x31 buttons.',
                         'El inicio agarró actitud: bio nueva, el ciclo de desarrollo como un reproductor de 2007, un prontuario en vez del monitor del sistema, y los últimos proyectos, firmas del libro de visitas y botones 88x31.'),
            ('improved', 'Both sidebars now follow you as you scroll.',
                         'Las dos barras laterales ahora te siguen al hacer scroll.'),
            ('improved', 'A slimmer footer. The visitor counter and the Spotify playlist moved to the left sidebar.',
                         'Un pie de página más delgado. El contador de visitas y la playlist de Spotify se mudaron a la barra izquierda.'),
            ('improved', 'The reading progress bar on blog posts now runs along the very top of the window.',
                         'La barra de progreso de lectura de los posts ahora va pegada al borde superior de la ventana.'),
            ('removed', 'The theme switcher, every theme and the theme calendar. One site, one look.',
                        'El selector de temas, todos los temas y el calendario de temas. Un sitio, un look.'),
            ('removed', 'Proyectadas.',
                        'Las Proyectadas.'),
            ('fixed', 'A broken image in the system properties on About Me.',
                      'Una imagen rota en las propiedades del sistema de Sobre Mí.'),
            ('security', 'Fewer moving parts: no theme cookie and no theme route left to poke at.',
                         'Menos piezas móviles: ya no hay cookie de tema ni ruta de temas que tocar.'),
        ),
    },
    {
        'id': 'v2-70',
        'version': '2.70',
        'icon': 'arrow_refresh.svg',
        'intro': (
            'A third personality just jacked into the net. Wake up, samurai:',
            'Una tercera personalidad se conectó a la red. Wake up, samurai:',
        ),
        'changes': (
            ('new', 'The Cyberpunk theme: dark mode, red and cyan neon, clipped corners, scanlines and its own banner.',
                    'El tema Cyberpunk: modo oscuro, neón rojo y cian, esquinas cortadas, scanlines y su propio banner.'),
            ('improved', 'Zero HTML changes: the whole theme is a single CSS file. The design tokens kept their promise.',
                         'Cero cambios en el HTML: el tema entero es un solo archivo CSS. Los tokens de diseño cumplieron su promesa.'),
        ),
    },
    {
        'id': 'v2-67',
        'version': '2.67',
        'icon': 'arrow_refresh.svg',
        'intro': (
            'The site now has two personalities. Pick one from the top bar; the changelog is below:',
            'El sitio ahora tiene dos personalidades. Elige una desde la barra superior; el registro de cambios está abajo:',
        ),
        'changes': (
            ('new', 'A theme switcher in the top bar: flip between Rainbow and Aqua. Your choice is remembered.',
                    'Un selector de temas en la barra superior: cambia entre Rainbow y Aqua. Tu elección queda recordada.'),
            ('new', 'The Aqua theme: gel buttons, traffic-light window controls, pinstripes and a brand-new banner.',
                    'El tema Aqua: botones de gel, semáforos en las ventanas, rayas finas y un banner completamente nuevo.'),
            ('new', 'Theme-aware icons. Aqua mode swaps in the glossy Crystal Clear set by Everaldo Coelho.',
                    'Íconos según el tema. El modo Aqua usa el set brillante Crystal Clear de Everaldo Coelho.'),
            ('improved', 'Every stylesheet rebuilt on design tokens. A new skin is now one CSS file, not a rewrite.',
                         'Todas las hojas de estilo reconstruidas sobre tokens de diseño. Una nueva piel ahora es un solo archivo CSS, no una reescritura.'),
            ('removed', 'The 404 bomb. It lasted exactly one version.',
                        'La bomba del 404. Duró exactamente una versión.'),
            ('fixed', 'An Aqua apple that kept escaping its own button.',
                      'Una manzana Aqua que se escapaba de su propio botón.'),
            ('security', 'The theme switcher only accepts known themes and only sends you back to this site.',
                         'El selector de temas solo acepta temas conocidos y solo te devuelve a este sitio.'),
        ),
    },
    {
        'id': 'v2-5',
        'version': '2.5',
        'icon': 'update.svg',
        'intro': (
            'The whole site just got a fresh coat of beige paint. Changelog below, for the record:',
            'Todo el sitio recibió una mano de pintura beige. Registro de cambios abajo, porque la historia importa:',
        ),
        'changes': (
            ('security', 'Eradicated the last pixel of Windows 98 blue. Contained. Incinerated.',
                         'Erradicado el último píxel del azul de Windows 98. Contenido. Incinerado.'),
            ('new', 'The six-color rainbow stripe, back on duty on every title bar.',
                    'La franja arcoíris de seis colores, de vuelta en servicio en cada barra de título.'),
            ('removed', 'Every soft, blurry drop-shadow on the site. This is a flat-shadow household now.',
                        'Todas las sombras suaves y difuminadas del sitio. Esta casa ahora es de sombras planas.'),
            ('improved', '404 pages now ship with an actual bomb icon. Very on-brand for "catastrophic failure."',
                         'Las páginas 404 ahora traen un ícono de bomba de verdad. Muy acorde a "fallo catastrófico."'),
            ('fixed', 'A border-image bug quietly repainting sidebar accents into "confused rainbow" instead of "on purpose rainbow."',
                      'Un bug de border-image que repintaba los acentos del sidebar en "arcoíris confundido" en vez de "arcoíris a propósito."'),
            ('new', 'Buttons that look like they might eject a floppy disk if you click them wrong.',
                    'Botones que parecen a punto de expulsar un disquete si les haces clic mal.'),
        ),
    },
    {
        'id': 'v2-0',
        'version': '2.0',
        'icon': 'warning.svg',
        'intro': (
            'The site just went through a full 2.0 pass under the hood. Changelog below, for the record:',
            'El sitio acaba de pasar por una actualización completa 2.0. Registro de cambios, para que quede constancia:',
        ),
        'changes': (
            ('security', 'Deleted hackers.', 'Hackers eliminados.'),
            ('fixed', "Y2K bug. 26 years late, but it's done.", 'Bug del Y2K. 26 años tarde, pero listo.'),
            ('removed', 'Comic Sans from the entire codebase.', 'Comic Sans de todo el código fuente.'),
            ('improved', 'Coffee-to-code compile ratio, up 200%.', 'Ratio café-código en la compilación, +200%.'),
            ('new', 'This very announcement box. Very meta.', 'Este mismo aviso. Muy meta.'),
            ('patched', 'Mainframe hardened against dial-up gremlins.', 'Mainframe blindado contra duendes del dial-up.'),
        ),
    },
)

# Featured projects, in the order the news page shows them. 'anchor' is the
# id of the project's full write-up on the news page.
FEATURED = (
    {
        'anchor': 'qr-generator',
        'name': ('QR Generator', 'Generador de QR'),
        'icon': 'qr.svg',
        'desc': (
            'Free QR codes built in your browser, with your link inside as is. No account, no expiry.',
            'Códigos QR gratis, hechos en tu navegador y con tu enlace adentro tal cual. Sin cuenta y sin vencimiento.',
        ),
        'url': None,  # internal: extras.qr_generator
        'tags': ('JavaScript', 'Client-side', 'SVG'),
    },
    {
        'anchor': 'shiro-lq',
        'name': ('Shiro LQ', 'Shiro LQ'),
        'icon': 'medal_award_gold.svg',
        'desc': (
            'The home of my GTA San Andreas Loquendo channel: videos, mods and a shared video library. Built with Blazor.',
            'La casa de mi canal de GTA San Andreas Loquendo: videos, mods y una videoteca compartida. Hecho con Blazor.',
        ),
        'url': 'https://shiro.astronautmarkus.dev',
        'tags': ('C#', '.NET', 'Blazor'),
    },
    {
        'anchor': 'payday-bank',
        'name': ('PAYDAY BANK', 'PAYDAY BANK'),
        'icon': 'ecommerce_server.svg',
        'desc': (
            'A fictional bank run by a compiled COBOL core, with a Flask web app on top and no database in between.',
            'Un banco ficticio que corre sobre un núcleo COBOL compilado, con una app web en Flask encima y sin base de datos.',
        ),
        'url': 'https://payday-bank.astronautmarkus.dev',
        'tags': ('Python', 'Flask', 'GnuCOBOL'),
    },
)

PAYDAY_SCREENSHOTS_DIR = 'images/home/payday-bank'
# Served from the CDN (see cdn_url), so they're listed here instead of read from static/
PAYDAY_SCREENSHOTS = (
    'payday-bank-01-dashboard.webp',
    'payday-bank-02-landing.webp',
    'payday-bank-03-architecture.webp',
    'payday-bank-04-accounts.webp',
    'payday-bank-05-statement.webp',
    'payday-bank-06-transfers.webp',
    'payday-bank-07-cards.webp',
    'payday-bank-08-card-payment.webp',
    'payday-bank-09-login.webp',
    'payday-bank-10-sign-up.webp',
)
SHIRO_SCREENSHOTS_DIR = 'images/home/shiro-lq'
# (CDN filename, English label, Spanish label), in gallery order
SHIRO_SCREENSHOTS = (
    ('index.png', 'Home', 'Inicio'),
    ('videos.png', 'Videos', 'Videos'),
    ('list_videos.png', 'Video Library', 'Videoteca'),
    ('end_videos.png', 'Video Library (cont.)', 'Videoteca (cont.)'),
    ('mods.png', 'Mods', 'Mods'),
    ('allies.png', 'Channel Alliance', 'Alianza de canales'),
)


@main_bp.route('/news')
def news():
    return render_localized_template(
        'main/news.html',
        updates=UPDATES,
        tags=TAGS,
        featured=FEATURED,
        payday_screenshots=PAYDAY_SCREENSHOTS,
        payday_screenshots_dir=PAYDAY_SCREENSHOTS_DIR,
        shiro_screenshots=SHIRO_SCREENSHOTS,
        shiro_screenshots_dir=SHIRO_SCREENSHOTS_DIR,
    )
