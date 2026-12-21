from flask import make_response, url_for

from app.i18n import get_current_language, render_localized_template
from app.routes.main import main_bp
from app.spa import DEFAULT_KEYWORDS, SITE_NAME, PageMeta, localized


@main_bp.route('/agustin')
def agustin():
    """Agustin (my cat): a page of its own, not the Vue app. A 1999 home page with its
    own layout, so the sidebar link is a full page load out of the site shell."""
    meta = PageMeta(
        title=localized(('Agustín (my cat)', 'Agustín (mi gato)')),
        description=localized((
            "The story of Agustín, AstronautMarkus's cat, with photos. Made like it's 1999.",
            'La historia de Agustín, el gato de AstronautMarkus, con fotos. Hecha como en 1999.',
        )),
        image=url_for('static', filename='images/announces/agustin.webp', _external=True),
        image_size=(500, 500),
    )
    # the variables spa/head.html expects, for the same SEO and link-preview tags as every page
    html = render_localized_template(
        'main/agustin.html',
        meta=meta,
        site_name=SITE_NAME,
        lang=get_current_language(),
        description=meta.description,
        keywords=DEFAULT_KEYWORDS,
        image=meta.image,
        image_size=meta.image_size,
    )
    # the language comes from a cookie, as in render_spa: never cache one language for everyone
    response = make_response(html)
    response.headers['Cache-Control'] = 'no-cache'
    response.vary.add('Cookie')
    return response
