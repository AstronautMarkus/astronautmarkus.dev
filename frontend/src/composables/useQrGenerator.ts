import { onBeforeUnmount, onMounted } from 'vue'
import { staticUrl } from '@/utils/assets'
import { BUILDERS, type QrFields, type QrType } from '@/utils/qrPayload'

// The QR generator's behaviour (was static/js/qr_generator.js), wired to the
// page's own markup (#qr-app and friends in QrEn/QrEs.vue) when it mounts.
// Everything runs in the visitor's browser: nothing is sent, stored or proxied.
// The page has no <form> on purpose, so not even an accidental Enter can
// submit the content anywhere.

interface QrCodeStyling {
  append(el: HTMLElement): void
  download(options: { name: string; extension: string }): void
}
type QrCodeStylingCtor = new (options: Record<string, unknown>) => QrCodeStyling

declare global {
  interface Window {
    QRCodeStyling?: QrCodeStylingCtor
  }
}

// qr-code-styling (MIT), vendored and served from this site: no third-party CDN.
const LIB_URL = staticUrl('js/vendor/qr-code-styling.min.js')
let loading: Promise<QrCodeStylingCtor> | null = null

function loadLibrary(): Promise<QrCodeStylingCtor> {
  if (window.QRCodeStyling) return Promise.resolve(window.QRCodeStyling)
  loading ??= new Promise((resolve, reject) => {
    const script = document.createElement('script')
    script.src = LIB_URL
    script.onload = () => (window.QRCodeStyling ? resolve(window.QRCodeStyling) : reject(new Error('QR library missing')))
    script.onerror = () => {
      loading = null
      reject(new Error('QR library did not load'))
    }
    document.head.append(script)
  })
  return loading
}

function fieldValues(fieldset: HTMLFieldSetElement): QrFields {
  const f: QrFields = {}
  for (const el of Array.from(fieldset.elements) as HTMLInputElement[]) {
    if (el.name) f[el.name] = el.type === 'checkbox' ? el.checked : el.value
  }
  return f
}

// The library's default encoder keeps only the low byte of each char; hand it UTF-8 bytes so ñ and emoji survive.
const utf8 = (s: string) => String.fromCharCode(...new TextEncoder().encode(s))

function luminance(hex: string): number {
  const [r, g, b] = [1, 3, 5].map((i) => {
    const x = parseInt(hex.substring(i, i + 2), 16) / 255
    return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4)
  }) as [number, number, number]
  return 0.2126 * r + 0.7152 * g + 0.0722 * b
}

// Scanners need dark modules on a light background with decent contrast.
function lowContrast(v: QrFields): boolean {
  if (v.transparent) return false
  const bg = luminance(String(v.bgColor))
  const inks = [v.dotColor, v.cornerColor, ...(v.gradient ? [v.dotColor2] : [])].map(String)
  return inks.some((c) => (bg + 0.05) / (luminance(c) + 0.05) < 3)
}

export function useQrGenerator(): void {
  let alive = true
  onBeforeUnmount(() => (alive = false))

  onMounted(async () => {
    const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T
    const app = $<HTMLElement>('qr-app')
    const preview = $<HTMLElement>('qr-preview')
    const payloadBox = $<HTMLElement>('qr-payload')
    const status = $<HTMLElement>('qr-status')
    const warning = $<HTMLElement>('qr-contrast-warning')
    const design = $<HTMLFieldSetElement>('qr-design')
    const logoInput = $<HTMLInputElement>('qr-logo')
    const logoRemove = $<HTMLButtonElement>('qr-logo-remove')
    const sizeSelect = $<HTMLSelectElement>('qr-size')
    const downloads = Array.from(app.ownerDocument.querySelectorAll<HTMLButtonElement>('[data-qr-download]'))
    let logo: string | null = null // data: URL read with FileReader; the file never leaves this tab
    let payload = ''

    let QRCodeStyling: QrCodeStylingCtor
    try {
      QRCodeStyling = await loadLibrary()
    } catch {
      status.textContent = status.dataset.empty ?? ''
      return
    }
    if (!alive) return

    const currentType = () => (app.querySelector<HTMLInputElement>('input[name="qrtype"]:checked')?.value ?? 'text') as QrType

    function options(v: QrFields, size: number): Record<string, unknown> {
      const k = size / 300 // margins are picked against the 300px preview
      return {
        type: 'svg',
        width: size,
        height: size,
        data: utf8(payload),
        image: logo || undefined,
        margin: Math.round(Number(v.margin) * k),
        qrOptions: { errorCorrectionLevel: v.ecl },
        dotsOptions: {
          type: v.dotType,
          color: v.dotColor,
          gradient: v.gradient
            ? {
                type: 'linear',
                rotation: Math.PI / 4,
                colorStops: [
                  { offset: 0, color: v.dotColor },
                  { offset: 1, color: v.dotColor2 },
                ],
              }
            : undefined,
        },
        cornersSquareOptions: { type: v.cornerType, color: v.cornerColor },
        cornersDotOptions: { type: v.cornerDotType, color: v.cornerColor },
        backgroundOptions: { color: v.transparent ? 'transparent' : v.bgColor },
        imageOptions: { hideBackgroundDots: v.hideDots, imageSize: Number(v.logoSize), margin: Math.round(4 * k) },
      }
    }

    function render(): void {
      const type = currentType()
      app.querySelectorAll<HTMLFieldSetElement>('[data-qr-type]').forEach((fs) => {
        fs.hidden = fs.dataset.qrType !== type
      })
      payload = BUILDERS[type](fieldValues($<HTMLFieldSetElement>(`qr-type-${type}`)))
      const v = fieldValues(design)
      let ok = false
      payloadBox.textContent = payload
      preview.textContent = ''
      status.textContent = ''
      if (!payload) {
        status.textContent = status.dataset.empty ?? ''
      } else {
        try {
          new QRCodeStyling(options(v, 300)).append(preview)
          ok = true
        } catch {
          status.textContent = status.dataset.tooLong ?? ''
        }
      }
      downloads.forEach((b) => (b.disabled = !ok))
      warning.hidden = !ok || !lowContrast(v)
    }

    app.addEventListener('input', (e) => {
      if (e.target !== logoInput) render()
    })

    logoInput.addEventListener('change', () => {
      const file = logoInput.files?.[0]
      if (!file) return
      const reader = new FileReader()
      reader.onload = () => {
        logo = typeof reader.result === 'string' ? reader.result : null
        ;(design.elements.namedItem('ecl') as HTMLSelectElement).value = 'H' // a logo covers modules; max error correction keeps it scannable
        logoRemove.hidden = false
        render()
      }
      reader.readAsDataURL(file)
    })

    logoRemove.addEventListener('click', () => {
      logo = null
      logoInput.value = ''
      logoRemove.hidden = true
      render()
    })

    downloads.forEach((btn) =>
      btn.addEventListener('click', () => {
        new QRCodeStyling(options(fieldValues(design), Number(sizeSelect.value))).download({
          name: `qr-${currentType()}`,
          extension: btn.dataset.qrDownload ?? 'png',
        })
      }),
    )

    render()
  })
}
