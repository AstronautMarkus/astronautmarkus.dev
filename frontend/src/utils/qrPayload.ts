// The exact text each QR content type encodes (ported from static/js/qr_generator.js;
// checked by backend/app/scripts/testing/test_qr_payloads.js). Pure functions: the
// QR page builds everything in the browser and sends nothing anywhere.

export type QrType = 'text' | 'wifi' | 'vcard' | 'email' | 'sms' | 'tel'

/** A fieldset's values by input name; checkboxes are booleans. */
export type QrFields = Record<string, string | boolean>

const str = (f: QrFields, key: string): string => {
  const v = f[key]
  return typeof v === 'string' ? v : ''
}
const escWifi = (s: string) => s.replace(/([\\;,:"])/g, '\\$1')
const escVcard = (s: string) => s.replace(/([\\,;])/g, '\\$1').replace(/\r?\n/g, '\\n')
const digits = (s: string) => s.replace(/[^\d+]/g, '')

export const BUILDERS: Record<QrType, (f: QrFields) => string> = {
  text: (f) => str(f, 'text'),
  wifi: (f) => {
    if (!str(f, 'ssid')) return ''
    const encryption = str(f, 'encryption')
    let out = `WIFI:T:${encryption};S:${escWifi(str(f, 'ssid'))};`
    if (encryption !== 'nopass') out += `P:${escWifi(str(f, 'password'))};`
    if (f.hiddenNet === true) out += 'H:true;'
    return `${out};`
  },
  vcard: (f) => {
    if (!Object.keys(f).some((k) => f[k])) return ''
    const [first, last, org, title] = ['first', 'last', 'org', 'title'].map((k) => str(f, k))
    const lines = [
      'BEGIN:VCARD',
      'VERSION:3.0',
      `N:${escVcard(last)};${escVcard(first)};;;`,
      `FN:${escVcard([first, last].filter(Boolean).join(' ') || org)}`,
    ]
    if (org) lines.push(`ORG:${escVcard(org)}`)
    if (title) lines.push(`TITLE:${escVcard(title)}`)
    if (str(f, 'phone')) lines.push(`TEL;TYPE=CELL:${str(f, 'phone')}`)
    if (str(f, 'email')) lines.push(`EMAIL:${str(f, 'email')}`)
    if (str(f, 'url')) lines.push(`URL:${str(f, 'url')}`)
    if (str(f, 'address')) lines.push(`ADR:;;${escVcard(str(f, 'address'))};;;;`)
    lines.push('END:VCARD')
    return lines.join('\r\n')
  },
  email: (f) => {
    if (!str(f, 'to')) return ''
    const q: string[] = []
    if (str(f, 'subject')) q.push(`subject=${encodeURIComponent(str(f, 'subject'))}`)
    if (str(f, 'body')) q.push(`body=${encodeURIComponent(str(f, 'body'))}`)
    return `mailto:${str(f, 'to').trim()}${q.length ? `?${q.join('&')}` : ''}`
  },
  sms: (f) => (str(f, 'phone') ? `SMSTO:${digits(str(f, 'phone'))}:${str(f, 'message')}` : ''),
  tel: (f) => (str(f, 'phone') ? `tel:${digits(str(f, 'phone'))}` : ''),
}
