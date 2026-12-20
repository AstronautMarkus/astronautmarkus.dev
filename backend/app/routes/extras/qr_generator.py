from app.routes.extras import extras_bp
from app.spa import page


# The QR is built in the browser, so its content never reaches the server.
@extras_bp.route('/extras/qr-generator')
def qr_generator():
    return page(
        ('QR Generator', 'Generador de QR'),
        ('Make styled QR codes with logos, Wi-Fi and vCard for free. No proxied URLs, no expiry and nothing '
         'stored: everything is built in your browser.',
         'Genera códigos QR con diseño, logo, Wi-Fi y vCard gratis. Sin URLs proxiadas, sin vencimiento y sin '
         'guardar nada: todo se crea en tu navegador.'),
        ('QR generator, free QR code, Wi-Fi QR, vCard QR, QR with logo, QR that never expires, AstronautMarkus',
         'generador QR, QR gratis, QR Wi-Fi, QR vCard, QR con logo, QR sin vencimiento, AstronautMarkus'),
    )
