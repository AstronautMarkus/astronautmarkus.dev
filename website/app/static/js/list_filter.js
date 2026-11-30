/* list_filter.js — instant search and technology filter for main/portfolio_list*.html.
   The page works without it: the tech chips are plain ?tech= links and the server
   already hid the cards that don't match. This only skips the reload and adds search. */
(function () {
    'use strict';

    var list = document.querySelector('[data-filter-list]');
    if (!list) return;

    var items = Array.prototype.slice.call(list.children);
    var chips = Array.prototype.slice.call(document.querySelectorAll('[data-filter-tech]'));
    var searchWrap = document.querySelector('[data-filter-search]');
    var search = searchWrap.querySelector('input');
    var count = document.querySelector('[data-filter-count]');
    var empty = document.querySelector('[data-filter-empty]');
    var tech = list.dataset.active || '';

    function apply() {
        var q = search.value.trim().toLowerCase();
        var shown = 0;
        items.forEach(function (li) {
            var ok = (!tech || li.dataset.tech.indexOf('|' + tech + '|') !== -1)
                && (!q || li.dataset.search.indexOf(q) !== -1);
            li.hidden = !ok;
            if (ok) shown++;
        });
        chips.forEach(function (chip) {
            if (chip.dataset.filterTech === tech) chip.setAttribute('aria-current', 'page');
            else chip.removeAttribute('aria-current');
        });
        count.textContent = (shown === 1 ? count.dataset.one : count.dataset.many).replace('{n}', shown);
        empty.hidden = shown > 0;
    }

    chips.forEach(function (chip) {
        chip.addEventListener('click', function (e) {
            if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button) return; // new tab/window
            e.preventDefault();
            tech = chip.dataset.filterTech;
            history.replaceState(null, '', chip.href); // keeps the filter on reload and when shared
            apply();
        });
    });
    search.addEventListener('input', apply);
    searchWrap.hidden = false;
}());
