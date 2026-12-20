// Checks the text each QR type encodes, in both copies of the builders: the Vue
// app's frontend/src/utils/qrPayload.ts and the Jinja page's static qr_generator.js.
// Run (from backend/, after `npm install` in frontend/): node app/scripts/testing/test_qr_payloads.js
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const FRONTEND = path.resolve(__dirname, '../../../../frontend');

// Both files are loaded as plain scripts with a CommonJS `module`: the frontend
// package is "type": "module", and this Node has no TypeScript support, so the
// .ts file goes through the TypeScript compiler the frontend already installs.
function load(source) {
    const module = { exports: {} };
    vm.runInNewContext(source, { module, exports: module.exports, TextEncoder, encodeURIComponent });
    return module.exports;
}

function fromTypeScript(file) {
    const ts = require(path.join(FRONTEND, 'node_modules/typescript'));
    const out = ts.transpileModule(fs.readFileSync(file, 'utf8'), {
        compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020 },
    });
    return load(out.outputText);
}

const copies = {
    'qrPayload.ts': fromTypeScript(path.join(FRONTEND, 'src/utils/qrPayload.ts')).BUILDERS,
    'qr_generator.js': load(fs.readFileSync(path.join(FRONTEND, 'public/static/js/qr_generator.js'), 'utf8')).BUILDERS,
};

for (const [name, BUILDERS] of Object.entries(copies)) {

    assert.strictEqual(
        BUILDERS.wifi({ ssid: 'Casa;Pepe', password: 'a"b\\c:d,', encryption: 'WPA', hiddenNet: true }),
        'WIFI:T:WPA;S:Casa\\;Pepe;P:a\\"b\\\\c\\:d\\,;H:true;;'
    );
    assert.strictEqual(
        BUILDERS.wifi({ ssid: 'Libre', password: 'ignored', encryption: 'nopass', hiddenNet: false }),
        'WIFI:T:nopass;S:Libre;;'
    );
    assert.strictEqual(BUILDERS.wifi({ ssid: '', password: 'x', encryption: 'WPA' }), '');

    assert.strictEqual(
        BUILDERS.vcard({ first: 'Marcos', last: 'Reyes', org: 'Acme, Inc.', title: '', phone: '+56 9 1234 5678',
            email: 'a@b.cl', url: 'https://x.cl', address: 'Calle 1; Depto 2' }),
        ['BEGIN:VCARD', 'VERSION:3.0', 'N:Reyes;Marcos;;;', 'FN:Marcos Reyes', 'ORG:Acme\\, Inc.',
            'TEL;TYPE=CELL:+56 9 1234 5678', 'EMAIL:a@b.cl', 'URL:https://x.cl', 'ADR:;;Calle 1\\; Depto 2;;;;',
            'END:VCARD'].join('\r\n')
    );
    assert.strictEqual(BUILDERS.vcard({ first: '', last: '', org: '', phone: '' }), '');

    assert.strictEqual(
        BUILDERS.email({ to: ' yo@x.cl ', subject: 'Hola & chao', body: '' }),
        'mailto:yo@x.cl?subject=Hola%20%26%20chao'
    );
    assert.strictEqual(BUILDERS.sms({ phone: '+56 9 1234-5678', message: 'hora: 10' }), 'SMSTO:+56912345678:hora: 10');
    assert.strictEqual(BUILDERS.tel({ phone: '(+56) 9 1234 5678' }), 'tel:+56912345678');
    assert.strictEqual(BUILDERS.text({ text: 'https://www.google.com' }), 'https://www.google.com');

    console.log(`${name}: ok`);
}
