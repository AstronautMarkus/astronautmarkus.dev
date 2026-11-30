from app.routes.extras import extras_bp
from app.i18n import render_localized_template


# GET only on purpose: the QR is built in the browser, so its content never reaches the server.
@extras_bp.route('/extras/qr-generator')
def qr_generator():
    return render_localized_template('main/qr_generator.html')
