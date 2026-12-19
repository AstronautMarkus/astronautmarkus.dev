"""Sensual Things: a workshop wall calendar where every month stars a piece of hardware.

MONTHS holds one sensual thing per month; the right sidebar shows the current
one (see pinup_of_month, used in app/__init__.py) and /calendar shows the
whole wall calendar. Photos are served from the CDN as
images/sensual_stuff/MM.webp (see cdn_url; /static/images/sensual_stuff/
when CDN_URL is unset): real photos from Wikimedia Commons, resized to
900 px and converted to WebP, each credited below as its license asks.
Swap any month for your own photo by uploading it and changing its credit.
"""
import calendar as pycal

from flask import abort, request

from app.i18n import render_localized_template
from app.routes.main import main_bp
from app.utils import today

MONTH_NAMES = (
    ('January', 'Enero'), ('February', 'Febrero'), ('March', 'Marzo'), ('April', 'Abril'),
    ('May', 'Mayo'), ('June', 'Junio'), ('July', 'Julio'), ('August', 'Agosto'),
    ('September', 'Septiembre'), ('October', 'Octubre'), ('November', 'Noviembre'), ('December', 'Diciembre'),
)

# Fixed-date Chilean public holidays (month, day); the ones that move each year are left out.
HOLIDAYS = {(1, 1), (5, 1), (5, 21), (7, 16), (8, 15), (9, 18), (9, 19), (11, 1), (12, 8), (12, 25)}

# Each text field is (English, Spanish).
MONTHS = (
    {
        'name': 'Seagate ST15230WC',
        'origin': ('Seagate, 1995', 'Seagate, 1995'),
        'stats': ('4.3 GB · Wide SCSI · 5,400 RPM', '4,3 GB · SCSI ancho · 5.400 RPM'),
        'likes': ('Spinning up loud and the smell of a datacenter', 'Girar fuerte y el olor a datacenter'),
        'dislikes': ('Anyone breaking the warranty seal', 'Que le rompan el sello de garantía'),
        'credit': ('Mister rf', 'CC BY-SA 4.0', 'https://commons.wikimedia.org/wiki/File:Seagate_ST15230WC_top_view.jpg'),
    },
    {
        'name': 'Cisco IP Phone 7960',
        'origin': ('Cisco, 2000', 'Cisco, 2000'),
        'stats': ('Monochrome screen · six lines · PoE', 'Pantalla monocromo · seis líneas · PoE'),
        'likes': ('SIP, hold music and calls by extension',
                  'SIP, la música en espera y las llamadas por anexo'),
        'dislikes': ('A factory reset without warning', 'Un reset de fábrica sin aviso'),
        'credit': ('SimonInns', 'CC BY-SA 3.0', 'https://commons.wikimedia.org/wiki/File:Cisco_7960_IP_Phone.JPG'),
    },
    {
        'name': 'IBM Model M',
        'origin': ('IBM, 1985', 'IBM, 1985'),
        'stats': ('101 keys · 2 kg of steel · buckling springs', '101 teclas · 2 kg de acero · resortes que se doblan'),
        'likes': ('Being heard from the next room', 'Sonar hasta la otra pieza'),
        'dislikes': ('Membrane keyboards and silence', 'Los teclados de membrana y el silencio'),
        'credit': ('Göran Källvik', 'CC BY 4.0',
                   'https://commons.wikimedia.org/wiki/File:IBM_Model_M_keyboard_(PS-2)_and_mouse.jpg'),
    },
    {
        'name': 'Cisco Catalyst 6509-V-E',
        'origin': ('Cisco', 'Cisco'),
        'stats': ('9 slots · 21 rack units · takes two people to lift', '9 slots · 21 unidades de rack · se levanta entre dos'),
        'likes': ('VLANs, LACP and wooden pallets', 'Las VLAN, LACP y los pallets de madera'),
        'dislikes': ('A badly tuned spanning tree', 'Un spanning tree mal configurado'),
        'credit': ('QuakeCon', 'CC BY 2.0',
                   'https://commons.wikimedia.org/wiki/File:Cisco_Catalyst_6509-V-E_Switch_on_QuakeCon.jpg'),
    },
    {
        'name': 'SGI Indigo²',
        'origin': ('Silicon Graphics, 1993', 'Silicon Graphics, 1993'),
        'stats': ('MIPS R4400 · 64 bits · purple from the factory', 'MIPS R4400 · 64 bits · morada de fábrica'),
        'likes': ('IRIX, 3D rendering and 90s movies', 'IRIX, el render 3D y las películas de los 90'),
        'dislikes': ('Being called "just a PC"', 'Que le digan que es "solo un PC"'),
        'credit': ('Morn', 'CC BY-SA 3.0',
                   'https://commons.wikimedia.org/wiki/File:SGI_Indigo2_High_Impact_workstation,_next_to_an_SGI_Espressigo.jpg'),
    },
    {
        'name': 'iPod Classic',
        'origin': ('Apple, 2007', 'Apple, 2007'),
        'stats': ('Up to 160 GB · click wheel · metal back cover', 'Hasta 160 GB · rueda táctil · tapa de metal'),
        'likes': ('Playlists from 2008 and album art in Cover Flow', 'Las playlists de 2008 y las carátulas en Cover Flow'),
        'dislikes': ('Streaming and scratches on the back cover', 'El streaming y los rayones en la tapa'),
        'credit': ('Evan-Amos', 'Public domain', 'https://commons.wikimedia.org/wiki/File:Ipod-classic-6th-gen.jpg'),
    },
    {
        'name': 'IBM ThinkPad T60',
        'origin': ('IBM / Lenovo, 2006', 'IBM / Lenovo, 2006'),
        'stats': ('14" · 4:3 · ThinkLight included', '14" · 4:3 · ThinkLight incluida'),
        'likes': ('The IBM logo, the ThinkLight and Libreboot', 'El logo de IBM, la ThinkLight y Libreboot'),
        'dislikes': ('Widescreen panels', 'Las pantallas panorámicas'),
        'credit': ('Josh Carlson', 'CC BY 2.0', 'https://commons.wikimedia.org/wiki/File:IBM_ThinkPad_T60_(1).jpg'),
    },
    {
        'name': 'Raspberry Pi 4',
        'origin': ('Raspberry Pi, 2019', 'Raspberry Pi, 2019'),
        'stats': ('85 × 56 mm · fits in your hand', '85 × 56 mm · cabe en tu mano'),
        'likes': ('Pi-hole, homemade clusters and yellow patch cables',
                  'Pi-hole, los clusters caseros y los cables de red amarillos'),
        'dislikes': ('Cheap microSD cards', 'Las microSD baratas'),
        'credit': ('RAIL P (RAIL.PHOTOGRAPHY)', 'CC0',
                   'https://commons.wikimedia.org/wiki/File:Raspberry_Pi_4_on_a_network_switch.jpg'),
    },
    {
        'name': 'Sun Ultra 5',
        'origin': ('Sun Microsystems, 1998', 'Sun Microsystems, 1998'),
        'stats': ('UltraSPARC IIi · Solaris 8 · OpenBoot', 'UltraSPARC IIi · Solaris 8 · OpenBoot'),
        'likes': ('Sun keyboards, the ok prompt and the hum of its fan',
                  'Los teclados Sun, el prompt ok y el zumbido de su ventilador'),
        'dislikes': ('Talking about Oracle', 'Que le hablen de Oracle'),
        'credit': ('Hanul from Germany', 'CC BY 2.0',
                   'https://commons.wikimedia.org/wiki/File:SUN_Ultra_5_running_Solaris_8_(6237033865).jpg'),
    },
    {
        'name': 'Nokia 3310',
        'origin': ('Nokia, 2000', 'Nokia, 2000'),
        'stats': ('133 g · a week of battery · indestructible', '133 g · una semana de batería · indestructible'),
        'likes': ('Snake II and 160-character texts', 'El Snake II y los SMS de 160 caracteres'),
        'dislikes': ('Chargers that are not its own', 'Los cargadores que no son el suyo'),
        'credit': ('Multicherry', 'CC BY-SA 4.0',
                   'https://commons.wikimedia.org/wiki/File:Nokia_3310_grey_front_(tidied_and_enhanced).jpg'),
    },
    {
        'name': 'Pravetz 8 Monitor',
        'origin': ('Pravetz, Bulgaria, 1980s', 'Pravetz, Bulgaria, años 80'),
        'stats': ('Green phosphor · 80 columns · high voltage', 'Fósforo verde · 80 columnas · alto voltaje'),
        'likes': ('Terminals, green text and the high-pitched whine', 'Las terminales, el texto verde y el pitido agudo'),
        'dislikes': ('Flat screens and blue light', 'Las pantallas planas y la luz azul'),
        'credit': ('DemieK07', 'CC BY 4.0', 'https://commons.wikimedia.org/wiki/File:Pravetz_8_Monitor_01.jpg'),
    },
    {
        'name': 'ThinkPad X220',
        'origin': ('Lenovo, 2011', 'Lenovo, 2011'),
        'stats': ('12.5" · 1.5 kg · seven rows of keys', '12,5" · 1,5 kg · siete filas de teclas'),
        'likes': ('The TrackPoint, Debian and long afternoons on a 9-cell battery',
                  'El TrackPoint, Debian y las tardes largas con batería de 9 celdas'),
        'dislikes': ('Windows Update and chiclet keyboards', 'Windows Update y los teclados chiclet'),
        'credit': ('Robert Kloosterhuis', 'CC BY 2.0', 'https://commons.wikimedia.org/wiki/File:ThinkPad_X220.jpg'),
    },
)


def pinup(month):
    """The entry for a month (1-12), with its number, names and photo path."""
    entry = dict(MONTHS[month - 1])
    entry['month'] = month
    entry['month_name'] = MONTH_NAMES[month - 1]
    entry['image'] = f'images/sensual_stuff/{month:02d}.webp'
    return entry


def pinup_of_month():
    return pinup(today().month)


@main_bp.route('/calendar')
def workshop_calendar():
    now = today()
    month = request.args.get('m', now.month, type=int)
    if not 1 <= month <= 12:
        abort(404)
    weeks = pycal.Calendar(firstweekday=0).monthdayscalendar(now.year, month)
    return render_localized_template(
        'main/workshop_calendar.html',
        year=now.year,
        current=pinup(month),
        weeks=weeks,
        holidays={d for m, d in HOLIDAYS if m == month},
        today_day=now.day if month == now.month else None,
        months=[pinup(m) for m in range(1, 13)],
    )
