from io import BytesIO

from flask import abort, send_file

from app.i18n import get_current_language
from app.models.models import CvFile
from app.routes.main import main_bp
from app.storage import storage

# ASCII, no spaces or accents: ATS parsers and upload forms keep it intact. _EN/_ES is appended.
CV_FILENAME = 'Marcos_Reyes_Martinez_CV'


@main_bp.get('/cv')
def cv():
    """Latest CV in the visitor's language. /es/cv and /en/cv pick the language (see redirect_lang_prefix)."""
    lang = get_current_language()
    latest = CvFile.query.filter_by(language=lang).order_by(CvFile.uploaded_at.desc()).first()
    if latest is None or not storage.exists(latest.file_path):
        abort(404)
    # Inline, so it opens in the browser's viewer; its Save button still uses download_name.
    return send_file(
        BytesIO(storage.get(latest.file_path)),
        mimetype='application/pdf',
        as_attachment=False,
        download_name=f'{CV_FILENAME}_{lang.upper()}.pdf',
    )
