"""Draws this site's own 88x31 button, frontend/public/static/images/buttons/astronautmarkus.png.
The other buttons on the home page come from the 88x31.nl archive.

Usage (from backend/): python app/scripts/make_buttons.py ../frontend/public/static/images/buttons ../frontend/public/static/images/tux.png
Needs Pillow and the Verdana fonts (ttf-mscorefonts)."""
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
TUX = sys.argv[2]
B = '/usr/share/fonts/truetype/msttcorefonts/Verdana_Bold.ttf'
R = '/usr/share/fonts/truetype/msttcorefonts/Verdana.ttf'
W, H = 88, 31

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def gloss(img, box, top, bottom):
    """Vertical gradient with a brighter top half, like Aero buttons."""
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img)
    h = y1 - y0
    for y in range(h):
        t = y / max(h - 1, 1)
        c = lerp(top, bottom, t)
        if y < h // 2:
            c = lerp(c, (255, 255, 255), 0.22 * (1 - y / (h / 2)))
        d.line([(x0, y0 + y), (x1 - 1, y0 + y)], fill=c)

def text(d, xy, s, size, fill, bold=True, anchor='mm'):
    f = ImageFont.truetype(B if bold else R, size)
    d.text(xy, s, font=f, fill=fill, anchor=anchor)

def frame(img, light=(230, 230, 230), dark=(40, 40, 40)):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=(0, 0, 0))
    d.line([(1, 1), (W - 2, 1)], fill=light)
    d.line([(1, 1), (1, H - 2)], fill=light)
    d.line([(1, H - 2), (W - 2, H - 2)], fill=dark)
    d.line([(W - 2, 1), (W - 2, H - 2)], fill=dark)

# this site's own button: Tux on the left, the name on dark blue glass
img = Image.new('RGB', (W, H))
gloss(img, (0, 0, W, H), (24, 70, 140), (6, 14, 40))
tux = Image.open(TUX).convert('RGBA')
tux.thumbnail((25, 25), Image.LANCZOS)
img.paste(tux, (4, (H - tux.height) // 2), tux)
d = ImageDraw.Draw(img)
d.fontmode = '1'
text(d, (58, 10), 'ASTRONAUT', 8, (255, 255, 255))
text(d, (58, 21), 'MARKUS.DEV', 8, (120, 220, 120))
frame(img, light=(120, 170, 230), dark=(0, 0, 0))
img.save(f'{OUT}/astronautmarkus.png', optimize=True)

print('ok')
