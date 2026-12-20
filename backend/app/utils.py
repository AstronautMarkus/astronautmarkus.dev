import re
from pathlib import Path

from markupsafe import Markup
from datetime import date, datetime, timezone

from flask import current_app, url_for

try:
    from zoneinfo import ZoneInfo
    SITE_TZ = ZoneInfo('America/Santiago')
except Exception:  # tzdata missing on slim images: UTC only shifts the day change by hours
    SITE_TZ = timezone.utc


# Static assets live in the frontend: Vite serves frontend/public at the site root in
# development, Flask serves this folder as /static in production (Vue, admin, login).
STATIC_DIR = Path(__file__).resolve().parents[2] / 'frontend' / 'public' / 'static'


def today() -> date:
    """Today's date in the site's own time zone (Chile)."""
    return datetime.now(SITE_TZ).date()


def cdn_url(filename: str, external: bool = False) -> str:
    """URL of a static/ file: from CDN_URL (same relative path) when set, else /static."""
    base = current_app.config.get('CDN_URL')
    if base:
        return f'{base}/{filename}'
    return url_for('static', filename=filename, _external=external)


# S3-backed files are served via temporary presigned URLs, cached
# server-side for almost as long as they remain valid so every visitor
# reuses the same link instead of hitting S3 on every page view.
PRESIGNED_URL_TTL = 60 * 60 * 24  # 1 day
PRESIGNED_URL_CACHE_TTL = PRESIGNED_URL_TTL - 60 * 10


def storage_url(path: str | None) -> str:
    """Browser URL of a stored file: a cached presigned S3 link, or the /media proxy."""
    if not path:
        return ''
    if current_app.config.get('STORAGE_DRIVER', 'local').lower() == 's3':
        from app.storage import storage
        from app.storage.url_cache import get_or_set
        return get_or_set(
            f'presigned:{path}',
            PRESIGNED_URL_CACHE_TTL,
            lambda: storage.presigned_url(path, expires_in=PRESIGNED_URL_TTL),
        )
    return url_for('serve_media', file_path=path)


# ── Markdown renderer ─────────────────────────────────────────────────────────

def _esc(s: str) -> str:
    """HTML-escape a plain string."""
    return (
        s.replace('&', '&amp;')
         .replace('<', '&lt;')
         .replace('>', '&gt;')
         .replace('"', '&quot;')
    )


def _inline_markup(t: str) -> str:
    """Apply inline patterns to already-HTML-escaped text."""
    # Images: ![alt](url) — tagged modal-image so the global lightbox
    # (js/image-modal.js) picks them up; it falls back to alt as the title.
    t = re.sub(
        r'!\[([^\]]*)\]\(([^)\s]+)\)',
        lambda m: f'<img src="{m.group(2)}" alt="{m.group(1)}" class="modal-image" style="max-width:100%;height:auto">',
        t,
    )
    # Links: [text](url)
    t = re.sub(
        r'\[([^\]]+)\]\(([^)\s]+)\)',
        lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener noreferrer">{m.group(1)}</a>',
        t,
    )
    # Bold ** and __
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'__(.+?)__',     r'<strong>\1</strong>', t)
    # Italic * and _ (word-boundary guard for _)
    t = re.sub(r'\*(.+?)\*',            r'<em>\1</em>', t)
    t = re.sub(r'(?<!\w)_(.+?)_(?!\w)', r'<em>\1</em>', t)
    # Strikethrough
    t = re.sub(r'~~(.+?)~~', r'<del>\1</del>', t)
    return t


def _inline(text: str) -> str:
    """Process a line of markdown inline elements into HTML."""
    result = []
    last = 0
    for m in re.finditer(r'`([^`\n]+)`', text):
        raw = text[last:m.start()]
        if raw:
            result.append(_inline_markup(_esc(raw)))
        result.append(f'<code>{_esc(m.group(1))}</code>')
        last = m.end()
    tail = text[last:]
    if tail:
        result.append(_inline_markup(_esc(tail)))
    return ''.join(result)


def _split_table_row(line: str) -> list[str]:
    """Split a GFM table row on unescaped '|' into trimmed cell strings."""
    s = line.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|') and not s.endswith('\\|'):
        s = s[:-1]
    cells: list[str] = []
    cur: list[str] = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == '\\' and i + 1 < len(s) and s[i + 1] == '|':
            cur.append('|')
            i += 2
            continue
        if c == '|':
            cells.append(''.join(cur).strip())
            cur = []
            i += 1
            continue
        cur.append(c)
        i += 1
    cells.append(''.join(cur).strip())
    return cells


def _table_alignments(sep_line: str) -> list[str] | None:
    """Parse a '|---|:---:|---:|' separator row into alignments, or None if invalid."""
    cells = _split_table_row(sep_line)
    if not cells:
        return None
    aligns: list[str] = []
    for cell in cells:
        c = cell.strip()
        if not re.match(r'^:?-{1,}:?$', c):
            return None
        left, right = c.startswith(':'), c.endswith(':')
        aligns.append('center' if left and right else 'right' if right else 'left' if left else '')
    return aligns


def render_markdown(md: str) -> Markup:
    """Convert a markdown string to safe HTML (markupsafe.Markup)."""
    if not md:
        return Markup('')

    lines = md.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # ── Raw HTML block (<div>, <iframe>, <figure>, etc.) ─────
        # If a block starts with an HTML tag, pass it through unescaped
        # until a blank line is found (standard CommonMark behaviour).
        html_block = re.match(r'^<([a-zA-Z][a-zA-Z0-9\-]*)[\s>/]', stripped)
        if html_block or stripped == '</div>' or stripped.startswith('</'):
            raw: list[str] = []
            while i < n and lines[i].strip():
                raw.append(lines[i])
                i += 1
            out.append('\n'.join(raw))
            continue

        # ── Fenced code block (``` or ~~~) ───────────────────────
        fence = re.match(r'^(`{3,}|~{3,})([\w\-]*)', line)
        if fence:
            delim = fence.group(1)
            lang  = fence.group(2).strip()
            close = re.compile(r'^[' + re.escape(delim[0]) + r']{' + str(len(delim)) + r',}\s*$')
            code_lines: list[str] = []
            i += 1
            while i < n and not close.match(lines[i]):
                code_lines.append(_esc(lines[i]))
                i += 1
            i += 1  # skip closing fence
            lang_attr = f' class="language-{_esc(lang)}"' if lang else ''
            out.append(f'<pre><code{lang_attr}>' + '\n'.join(code_lines) + '</code></pre>')
            continue

        # ── Blank line ────────────────────────────────────────────
        if not stripped:
            i += 1
            continue

        # ── ATX heading ──────────────────────────────────────────
        h = re.match(r'^(#{1,6})\s+(.*)', line)
        if h:
            lvl = len(h.group(1))
            out.append(f'<h{lvl}>{_inline(h.group(2).strip())}</h{lvl}>')
            i += 1
            continue

        # ── Horizontal rule ──────────────────────────────────────
        if re.match(r'^(\*{3,}|-{3,}|_{3,})\s*$', stripped):
            out.append('<hr>')
            i += 1
            continue

        # ── Blockquote ───────────────────────────────────────────
        if stripped.startswith('>'):
            bq: list[str] = []
            while i < n and lines[i].strip().startswith('>'):
                bq.append(re.sub(r'^>\s?', '', lines[i]))
                i += 1
            out.append(f'<blockquote>{render_markdown(chr(10).join(bq))}</blockquote>')
            continue

        # ── Unordered list ───────────────────────────────────────
        if re.match(r'^[\*\-\+]\s', stripped):
            items: list[str] = []
            while i < n and re.match(r'^[\*\-\+]\s', lines[i].strip()):
                items.append(f'<li>{_inline(lines[i].strip()[2:].strip())}</li>')
                i += 1
            out.append('<ul>\n' + '\n'.join(items) + '\n</ul>')
            continue

        # ── Ordered list ─────────────────────────────────────────
        if re.match(r'^\d+\.\s', stripped):
            items = []
            while i < n and re.match(r'^\d+\.\s', lines[i].strip()):
                text = re.sub(r'^\d+\.\s+', '', lines[i].strip())
                items.append(f'<li>{_inline(text)}</li>')
                i += 1
            out.append('<ol>\n' + '\n'.join(items) + '\n</ol>')
            continue

        # ── Table (GFM) ──────────────────────────────────────────
        if '|' in stripped and i + 1 < n:
            aligns = _table_alignments(lines[i + 1].strip())
            if aligns is not None:
                header_cells = _split_table_row(line)
                i += 2
                body_rows: list[list[str]] = []
                while i < n and lines[i].strip() and '|' in lines[i]:
                    body_rows.append(_split_table_row(lines[i]))
                    i += 1

                def _style(idx: int) -> str:
                    if idx < len(aligns) and aligns[idx]:
                        return f' style="text-align:{aligns[idx]}"'
                    return ''

                thead = '<tr>' + ''.join(
                    f'<th{_style(idx)}>{_inline(c)}</th>' for idx, c in enumerate(header_cells)
                ) + '</tr>'
                tbody_rows = []
                for row in body_rows:
                    cells_html = []
                    for idx in range(len(header_cells)):
                        c = row[idx] if idx < len(row) else ''
                        cells_html.append(f'<td{_style(idx)}>{_inline(c)}</td>')
                    tbody_rows.append('<tr>' + ''.join(cells_html) + '</tr>')
                out.append(
                    '<table>\n<thead>\n' + thead + '\n</thead>\n<tbody>\n'
                    + '\n'.join(tbody_rows) + '\n</tbody>\n</table>'
                )
                continue

        # ── Paragraph ────────────────────────────────────────────
        para: list[str] = []
        while i < n:
            l = lines[i]
            s = l.strip()
            if not s:
                break
            if (re.match(r'^#{1,6}\s', s)
                    or re.match(r'^`{3,}|^~{3,}', s)
                    or re.match(r'^[\*\-\+]\s', s)
                    or re.match(r'^\d+\.\s', s)
                    or re.match(r'^(\*{3,}|-{3,}|_{3,})\s*$', s)
                    or s.startswith('>')
                    or ('|' in s and i + 1 < n and _table_alignments(lines[i + 1].strip()) is not None)):
                break
            para.append(_inline(l))
            i += 1
        if para:
            out.append('<p>' + ' '.join(para) + '</p>')
        continue

    return Markup('\n'.join(out))


# ── Image shorthand expander ──────────────────────────────────────────────────

# Code (fenced blocks, inline spans) is matched only so it is skipped: an @ there
# is text like `ssh admin@10.20.20.1`, not a photo. Fences mirror render_markdown.
_MEDIA_SHORTHAND = re.compile(
    r'^(`{3,}).*?(?:^\1`*[ \t]*$|\Z)'
    r'|^(~{3,}).*?(?:^\2~*[ \t]*$|\Z)'
    r'|`[^`\n]+`'
    r'|(!\[[^\]]*\]\()@([\w][\w.\-]*\.\w+)(?=\))',
    re.MULTILINE | re.DOTALL,
)


def expand_media_shorthand(text: str, base_path: str) -> str:
    """
    Replace ``@filename.ext`` shorthands in markdown images with full /media/ URLs.

    The raw markdown is stored as-is with the @ prefix. At serve time this
    function rewrites them so the browser sees real URLs. Only the target of a
    markdown image is touched; an @ anywhere else (text, links, inline code,
    code blocks) is left as written.

    Pattern matched:  ![alt](@<filename>.<extension>)
    Expands to:       ![alt](/media/<base_path>/<filename>.<extension>)

    Example in the .md file (base_path='blog/posts/how-dns-works/images'):
        ![DNS Flow diagram](@dns-flow.png)
        ![Server setup](@server-setup.jpg)

    Becomes at render time:
        ![DNS Flow diagram](/media/blog/posts/how-dns-works/images/dns-flow.png)
        ![Server setup](/media/blog/posts/how-dns-works/images/server-setup.jpg)
    """
    def _replace(m: re.Match) -> str:
        if m.group(3) is None:  # code block or inline code
            return m.group(0)
        return m.group(3) + url_for('serve_media', file_path=f'{base_path}/{m.group(4)}')

    return _MEDIA_SHORTHAND.sub(_replace, text)


# ── Redirect targets ──────────────────────────────────────────────────────────

def safe_redirect_target(target: str | None, fallback: str = '/') -> str:
    """
    Return `target` if it is a path on this site, otherwise `fallback`.

    A plain startswith('/') check is not enough: browsers read '//evil.com'
    and '/\\evil.com' as another host, which turns ?next= into an open redirect.
    """
    if not target or not target.startswith('/') or target.startswith(('//', '/\\')):
        return fallback
    return target


# ── Slugs ────────────────────────────────────────────────────────────────────

def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text)
    text = re.sub(r'-{2,}', '-', text)
    text = re.sub(r'^-+|-+$', '', text)
    return text or 'post'


def unique_slug(model, base: str, exclude_id: int | None = None) -> str:
    slug = base
    i = 2
    while True:
        q = model.query.filter_by(slug=slug)
        if exclude_id:
            q = q.filter(model.id != exclude_id)
        if not q.first():
            return slug
        slug = f'{base}-{i}'
        i += 1
