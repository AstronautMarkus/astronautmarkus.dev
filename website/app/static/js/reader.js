/* Blog post and portfolio project pages (main/blog_post*.html,
   main/portfolio_detail*.html): reading progress bar, table of contents
   and copy buttons on code blocks.
   On desktop the article scrolls inside .main-content (the window's content
   pane) and the table of contents moves to the top of the sidebar; on phones
   the browser window scrolls and the TOC stays folded above the text. TOC
   links are plain #anchors, which scroll whichever of the two holds them. */
(function () {
    var article = document.querySelector('.article');
    if (!article) return;
    var prose = article.querySelector('.prose');

    /* ── Table of contents ── */
    var toc = document.getElementById('toc');
    var tocList = document.getElementById('toc-list');
    var details = toc.querySelector('details');
    var wide = window.matchMedia('(min-width: 769px)'); /* styles.css: the window layout */
    var pane = document.querySelector('.main-content');
    var sidebar = document.querySelector('.sidebar');
    var tocHome = toc.parentNode;
    var tocNext = toc.nextSibling;
    var headings = Array.prototype.slice.call(prose.querySelectorAll('h1, h2, h3'));
    var links = [];

    var usedIds = {};
    function slugify(text) {
        var base = text.toLowerCase()
            .replace(/[^\w\s\-áéíóúüñàèìòùâêîôûäëïöü]/g, '')
            .trim()
            .replace(/[\s_]+/g, '-')
            .replace(/-+/g, '-') || 'heading';
        var id = base;
        var n = 1;
        while (usedIds[id] || document.getElementById(id)) { id = base + '-' + (++n); }
        usedIds[id] = true;
        return id;
    }

    if (headings.length) {
        var minLevel = Math.min.apply(null, headings.map(function (h) { return +h.tagName.charAt(1); }));
        headings.forEach(function (h) {
            if (!h.id) h.id = slugify(h.textContent.trim());
            var li = document.createElement('li');
            li.setAttribute('data-depth', +h.tagName.charAt(1) - minLevel);
            var a = document.createElement('a');
            a.href = '#' + h.id;
            a.textContent = h.textContent.trim();
            li.appendChild(a);
            tocList.appendChild(li);
            links.push(a);
        });
        toc.hidden = false;

        /* sidebar on desktop, back above the text on phones */
        var placeToc = function () {
            if (wide.matches && sidebar) {
                sidebar.insertBefore(toc, sidebar.firstChild);
            } else {
                tocHome.insertBefore(toc, tocNext);
            }
            details.open = wide.matches;
        };
        placeToc();
        if (wide.addEventListener) wide.addEventListener('change', placeToc);

        /* inline (narrow) TOC sits above the text: fold it before the browser
           jumps, so the jump lands on the heading and not a panel-height off */
        tocList.addEventListener('click', function (e) {
            if (e.target.closest('a') && !wide.matches) details.open = false;
        });
    }

    /* ── Progress bar + active TOC entry ── */
    var progress = document.getElementById('read-progress');
    var ticking = false;

    /* the pane scrolls only while it is a scroll box (desktop) */
    function paneScrolls() {
        return pane && pane.scrollHeight > pane.clientHeight && getComputedStyle(pane).overflowY !== 'visible';
    }

    function update() {
        ticking = false;
        var scrolled, max, top;
        if (paneScrolls()) {
            scrolled = pane.scrollTop;
            max = pane.scrollHeight - pane.clientHeight;
            top = pane.getBoundingClientRect().top;
        } else {
            scrolled = window.scrollY;
            max = document.documentElement.scrollHeight - window.innerHeight;
            top = 0;
        }
        if (progress) progress.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, scrolled / max) : 0) + ')';

        var active = -1;
        for (var i = 0; i < headings.length; i++) {
            if (headings[i].getBoundingClientRect().top - top <= 96) active = i;
        }
        links.forEach(function (a, i) { a.classList.toggle('is-active', i === active); });
    }

    function onScroll() {
        if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }

    window.addEventListener('scroll', onScroll, { passive: true });
    if (pane) pane.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', update);
    update();

    /* ── Copy buttons on code blocks ── */
    var copyLabel = article.getAttribute('data-copy');
    var copiedLabel = article.getAttribute('data-copied');

    function fallbackCopy(text) {
        var ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand('copy'); } catch (e) {}
        document.body.removeChild(ta);
    }

    prose.querySelectorAll('pre').forEach(function (pre) {
        var code = pre.querySelector('code');
        if (!code) return;

        var wrap = document.createElement('div');
        wrap.className = 'code-block-wrap';
        pre.parentNode.insertBefore(wrap, pre);
        wrap.appendChild(pre);

        var btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'code-copy-btn';
        btn.textContent = copyLabel;
        wrap.appendChild(btn);

        btn.addEventListener('click', function () {
            var text = code.textContent;
            var done = function () {
                btn.textContent = copiedLabel;
                btn.classList.add('copied');
                setTimeout(function () {
                    btn.textContent = copyLabel;
                    btn.classList.remove('copied');
                }, 1500);
            };
            if (navigator.clipboard && window.isSecureContext) {
                navigator.clipboard.writeText(text).then(done, function () {
                    fallbackCopy(text);
                    done();
                });
            } else {
                fallbackCopy(text);
                done();
            }
        });
    });
})();
