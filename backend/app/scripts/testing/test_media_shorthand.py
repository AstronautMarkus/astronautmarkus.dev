import os
import sys

project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, project_root)

from flask import Flask

from app.utils import expand_media_shorthand

BASE = 'blog/posts/demo/images'
URL = f'/media/{BASE}'
FENCE = '`' * 3

CASES = [
    ('image', '![Rack](@IMG_9051.jpg)', f'![Rack]({URL}/IMG_9051.jpg)'),
    ('two images, one line', '![a](@a.png) y ![b](@b.webp)', f'![a]({URL}/a.png) y ![b]({URL}/b.webp)'),
    ('inline code (the bug)', '- `ssh admin@10.20.20.1`', None),
    ('plain text', 'ssh admin@10.20.20.1 o escribe a hola@example.com', None),
    ('link, not image', '[descarga](@manual.pdf)', None),
    ('image syntax in inline code', 'Usa `![alt](@foto.jpg)` en tu post', None),
    ('image syntax in ``` block',
     f'{FENCE}md\n![alt](@foto.jpg)\n{FENCE}\n![real](@real.jpg)',
     f'{FENCE}md\n![alt](@foto.jpg)\n{FENCE}\n![real]({URL}/real.jpg)'),
    ('image syntax in ~~~ block', '~~~\n![alt](@foto.jpg)\n~~~', None),
    ('unclosed fence runs to the end', f'{FENCE}\n![alt](@foto.jpg)', None),
]


def test_media_shorthand():
    app = Flask(__name__)
    app.add_url_rule('/media/<path:file_path>', 'serve_media', lambda file_path: '')
    with app.test_request_context():
        for name, md, expected in CASES:
            got = expand_media_shorthand(md, BASE)
            want = md if expected is None else expected
            assert got == want, f'{name}:\n  got:  {got!r}\n  want: {want!r}'
            print(f'[OK]   {name}')


if __name__ == '__main__':
    test_media_shorthand()
