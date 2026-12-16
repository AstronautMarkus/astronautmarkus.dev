/* list_filter.js — instant search plus type and technology filters for main/portfolio_list*.html.
   The page works without it: the chips are plain ?category= / ?tech= links and the server
   already hid the cards that don't match. This only skips the reload and adds search. */
(function () {
    'use strict';

    var list = document.querySelector('[data-filter-list]');
    if (!list) return;

    var items = Array.prototype.slice.call(list.children);
    var techChips = Array.prototype.slice.call(document.querySelectorAll('[data-filter-tech]'));
    var categoryChips = Array.prototype.slice.call(document.querySelectorAll('[data-filter-category]'));
    var searchWrap = document.querySelector('[data-filter-search]');
    var search = searchWrap.querySelector('input');
    var count = document.querySelector('[data-filter-count]');
    var empty = document.querySelector('[data-filter-empty]');
    var tech = list.dataset.active || '';
    var category = list.dataset.activeCategory || '';

    function urlFor(cat, tch) {
        var url = new URL(window.location.href);
        if (cat) url.searchParams.set('category', cat);
        else url.searchParams.delete('category');
        if (tch) url.searchParams.set('tech', tch);
        else url.searchParams.delete('tech');
        return url;
    }

    // Marks the active chip and points each href at the combined filter, so a chip
    // opened in a new tab (or shared) keeps the other filter too.
    function mark(chips, attr, value, hrefOf) {
        chips.forEach(function (chip) {
            if (chip.dataset[attr] === value) chip.setAttribute('aria-current', 'page');
            else chip.removeAttribute('aria-current');
            chip.href = hrefOf(chip.dataset[attr]);
        });
    }

    function apply() {
        var q = search.value.trim().toLowerCase();
        var shown = 0;
        items.forEach(function (li) {
            var ok = (!category || li.dataset.category === category)
                && (!tech || li.dataset.tech.indexOf('|' + tech + '|') !== -1)
                && (!q || li.dataset.search.indexOf(q) !== -1);
            li.hidden = !ok;
            if (ok) shown++;
        });
        mark(techChips, 'filterTech', tech, function (v) { return urlFor(category, v); });
        mark(categoryChips, 'filterCategory', category, function (v) { return urlFor(v, tech); });
        count.textContent = (shown === 1 ? count.dataset.one : count.dataset.many).replace('{n}', shown);
        empty.hidden = shown > 0;
    }

    // Keeps the filters on reload and when the address bar is shared.
    function syncUrl() {
        history.replaceState(null, '', urlFor(category, tech));
    }

    function bind(chips, onPick) {
        chips.forEach(function (chip) {
            chip.addEventListener('click', function (e) {
                if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button) return; // new tab/window
                e.preventDefault();
                onPick(chip);
                syncUrl();
                apply();
            });
        });
    }

    bind(techChips, function (chip) { tech = chip.dataset.filterTech; });
    bind(categoryChips, function (chip) { category = chip.dataset.filterCategory; });
    search.addEventListener('input', apply);
    searchWrap.hidden = false;
}());
