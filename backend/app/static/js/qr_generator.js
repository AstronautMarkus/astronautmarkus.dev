// QR generator. Everything runs here, in the visitor's browser: nothing is sent, stored or proxied.
// The page has no <form> on purpose, so not even an accidental Enter can submit the content anywhere.
(function () {
    'use strict';

    function escWifi(s) { return s.replace(/([\\;,:"])/g, '\\$1'); }
    function escVcard(s) { return s.replace(/([\\,;])/g, '\\$1').replace(/\r?\n/g, '\\n'); }
    function digits(s) { return s.replace(/[^\d+]/g, ''); }

    // Each builder turns one content type's fields into the exact text stored in the QR.
    var BUILDERS = {
        text: function (f) { return f.text; },
        wifi: function (f) {
            if (!f.ssid) return '';
            var out = 'WIFI:T:' + f.encryption + ';S:' + escWifi(f.ssid) + ';';
            if (f.encryption !== 'nopass') out += 'P:' + escWifi(f.password) + ';';
            if (f.hiddenNet) out += 'H:true;';
            return out + ';';
        },
        vcard: function (f) {
            if (!Object.keys(f).some(function (k) { return f[k]; })) return '';
            var lines = [
                'BEGIN:VCARD', 'VERSION:3.0',
                'N:' + escVcard(f.last) + ';' + escVcard(f.first) + ';;;',
                'FN:' + escVcard([f.first, f.last].filter(Boolean).join(' ') || f.org)
            ];
            if (f.org) lines.push('ORG:' + escVcard(f.org));
            if (f.title) lines.push('TITLE:' + escVcard(f.title));
            if (f.phone) lines.push('TEL;TYPE=CELL:' + f.phone);
            if (f.email) lines.push('EMAIL:' + f.email);
            if (f.url) lines.push('URL:' + f.url);
            if (f.address) lines.push('ADR:;;' + escVcard(f.address) + ';;;;');
            lines.push('END:VCARD');
            return lines.join('\r\n');
        },
        email: function (f) {
            if (!f.to) return '';
            var q = [];
            if (f.subject) q.push('subject=' + encodeURIComponent(f.subject));
            if (f.body) q.push('body=' + encodeURIComponent(f.body));
            return 'mailto:' + f.to.trim() + (q.length ? '?' + q.join('&') : '');
        },
        sms: function (f) { return f.phone ? 'SMSTO:' + digits(f.phone) + ':' + f.message : ''; },
        tel: function (f) { return f.phone ? 'tel:' + digits(f.phone) : ''; }
    };

    if (typeof module !== 'undefined') { module.exports = { BUILDERS: BUILDERS }; return; }

    var preview = document.getElementById('qr-preview');
    var payloadBox = document.getElementById('qr-payload');
    var status = document.getElementById('qr-status');
    var warning = document.getElementById('qr-contrast-warning');
    var design = document.getElementById('qr-design');
    var logoInput = document.getElementById('qr-logo');
    var logoRemove = document.getElementById('qr-logo-remove');
    var downloads = document.querySelectorAll('[data-qr-download]');
    var logo = null; // data: URL read with FileReader; the file never leaves this tab
    var payload = '';

    function currentType() { return document.querySelector('input[name="qrtype"]:checked').value; }

    function fieldValues(fieldset) {
        var f = {};
        Array.prototype.forEach.call(fieldset.elements, function (el) {
            if (el.name) f[el.name] = el.type === 'checkbox' ? el.checked : el.value;
        });
        return f;
    }

    // The library's default encoder keeps only the low byte of each char; hand it UTF-8 bytes so ñ and emoji survive.
    function utf8(s) { return String.fromCharCode.apply(null, new TextEncoder().encode(s)); }

    function options(v, size) {
        var k = size / 300; // margins are picked against the 300px preview
        return {
            type: 'svg', width: size, height: size, data: utf8(payload), image: logo || undefined,
            margin: Math.round(v.margin * k),
            qrOptions: { errorCorrectionLevel: v.ecl },
            dotsOptions: {
                type: v.dotType, color: v.dotColor,
                gradient: v.gradient ? {
                    type: 'linear', rotation: Math.PI / 4,
                    colorStops: [{ offset: 0, color: v.dotColor }, { offset: 1, color: v.dotColor2 }]
                } : undefined
            },
            cornersSquareOptions: { type: v.cornerType, color: v.cornerColor },
            cornersDotOptions: { type: v.cornerDotType, color: v.cornerColor },
            backgroundOptions: { color: v.transparent ? 'transparent' : v.bgColor },
            imageOptions: { hideBackgroundDots: v.hideDots, imageSize: +v.logoSize, margin: Math.round(4 * k) }
        };
    }

    function luminance(hex) {
        var c = [1, 3, 5].map(function (i) {
            var x = parseInt(hex.substr(i, 2), 16) / 255;
            return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4);
        });
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
    }

    // Scanners need dark modules on a light background with decent contrast.
    function lowContrast(v) {
        if (v.transparent) return false;
        var bg = luminance(v.bgColor);
        var inks = [v.dotColor, v.cornerColor].concat(v.gradient ? [v.dotColor2] : []);
        return inks.some(function (c) { return (bg + 0.05) / (luminance(c) + 0.05) < 3; });
    }

    function render() {
        var type = currentType();
        document.querySelectorAll('[data-qr-type]').forEach(function (fs) {
            fs.hidden = fs.dataset.qrType !== type;
        });
        payload = BUILDERS[type](fieldValues(document.getElementById('qr-type-' + type)));
        var v = fieldValues(design);
        var ok = false;
        payloadBox.textContent = payload;
        preview.textContent = '';
        status.textContent = '';
        if (!payload) {
            status.textContent = status.dataset.empty;
        } else {
            try {
                new QRCodeStyling(options(v, 300)).append(preview);
                ok = true;
            } catch (e) {
                status.textContent = status.dataset.tooLong;
            }
        }
        downloads.forEach(function (b) { b.disabled = !ok; });
        warning.hidden = !ok || !lowContrast(v);
    }

    document.getElementById('qr-app').addEventListener('input', function (e) {
        if (e.target !== logoInput) render();
    });

    logoInput.addEventListener('change', function () {
        var file = logoInput.files[0];
        if (!file) return;
        var reader = new FileReader();
        reader.onload = function () {
            logo = reader.result;
            design.elements.ecl.value = 'H'; // a logo covers modules; max error correction keeps it scannable
            logoRemove.hidden = false;
            render();
        };
        reader.readAsDataURL(file);
    });

    logoRemove.addEventListener('click', function () {
        logo = null;
        logoInput.value = '';
        logoRemove.hidden = true;
        render();
    });

    downloads.forEach(function (btn) {
        btn.addEventListener('click', function () {
            var size = +document.getElementById('qr-size').value;
            new QRCodeStyling(options(fieldValues(design), size))
                .download({ name: 'qr-' + currentType(), extension: btn.dataset.qrDownload });
        });
    });

    render();
})();
