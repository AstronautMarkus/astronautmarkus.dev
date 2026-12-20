from app.routes.main import main_bp
from app.spa import page


@main_bp.route('/homelab')
def homelab():
    return page(
        'Homelab',
        ("A tour of AstronautMarkus's real homelab — two ISPs, a FortiGate 60D splitting the lab into DMZ and IoT "
         'zones, a Caddy reverse-proxy chain, and the dream build it might grow into.',
         'Un recorrido por el homelab real de AstronautMarkus — dos ISP, un FortiGate 60D que separa el lab en zonas '
         'DMZ e IoT, una cadena de reverse proxy con Caddy, y el dream build en el que podría convertirse.'),
        'AstronautMarkus, homelab, FortiGate 60D, dual WAN, TP-Link, Enterasys, FreePBX, ProLiant DL360, '
        'Caddy reverse proxy, self-hosted',
    )
