// /news copy (was main/news*.html). The site updates come from the API
// (UPDATES in backend/app/routes/main/news.py); the featured projects'
// write-ups are static and live here, one object per language.
import type { Lang } from '@/api/types'

export interface NewsFeature {
  icon: string
  title: string
  desc: string
}

export interface NewsLink {
  label: string
  href: string
  icon: string
  /** the second, darker button */
  secondary?: boolean
  /** a page of this site (opens in place) */
  internal?: boolean
}

export interface NewsProject {
  anchor: string
  /** short name: jump chips and screenshot titles */
  name: string
  icon: string
  ribbon: string
  /** what heads the card: the QR code itself, or a cover screenshot */
  lead: 'qr' | 'shiro' | 'payday'
  leadAlt: string
  /** trusted, hand-written HTML (only <strong>) */
  intro: string
  tags: string[]
  features: NewsFeature[]
  gallery?: 'shiro' | 'payday'
  links: NewsLink[]
}

export interface NewsCopy {
  title: string
  description: string
  kicker: string
  lede: string
  note: string
  updates: string
  projects: string
  updatesTitle: string
  updatesNote: string
  latest: string
  projectsTitle: string
  projectsNote: string
  featured: string
  screenshots: string
  screenshotAlt: (name: string, label: string) => string
  noScreenshots: string
  items: NewsProject[]
}

const QR = '/extras/qr-generator'

const en: NewsCopy = {
  title: 'News',
  description: 'Every AstronautMarkus.Dev update and featured project, in one place.',
  kicker: 'AstronautMarkus.Dev · News',
  lede: 'Every site update and featured project, in one place and in order.',
  note: 'The home page shows only the newest update; the full history lives here.',
  updates: 'Updates',
  projects: 'Projects',
  updatesTitle: 'Site updates',
  updatesNote: 'Newest first. The update log has been kept since 2026.',
  latest: 'Latest',
  projectsTitle: 'Featured projects',
  projectsNote: 'The full write-up of every project that made it to the home page.',
  featured: 'Featured Project',
  screenshots: 'Project Screenshots',
  screenshotAlt: (name, label) => `${name} — ${label} screenshot`,
  noScreenshots: 'Screenshots coming soon.',
  items: [
    {
      anchor: 'qr-generator',
      name: 'QR Generator',
      icon: 'qr.svg',
      ribbon: 'QR GENERATOR',
      lead: 'qr',
      leadAlt: 'QR code with rounded dots in a purple-to-blue gradient and red corners, linking to the QR generator',
      intro:
        'A free <strong>QR Generator</strong> with no strings attached, because I got tired of sites that "give" you a QR with their own URL inside and then charge you to keep it working. Here, what you type goes straight into the code, it\'s built entirely in your browser and the server never finds out. I made this QR with the tool: scan it and it takes you there.',
      tags: ['JavaScript', 'Client-side', 'Privacy', 'Wi-Fi', 'vCard', 'SVG', 'UTF-8'],
      features: [
        { icon: 'external.svg', title: 'Your link, as is', desc: 'No proxied URL, no redirect: the QR carries your link and never expires, even if this site disappears.' },
        { icon: 'prohibition_button.svg', title: 'Amnesiac', desc: 'Built in your browser. No account, no database, and the server never receives what you type.' },
        { icon: 'photos.svg', title: 'With style', desc: 'Six dot styles, corners, colors, gradients and your own logo.' },
        { icon: 'vcard.svg', title: 'Wi-Fi, contacts and more', desc: 'Wi-Fi, vCard, email, SMS and phone, as PNG up to 4096 px or print-ready SVG.' },
      ],
      links: [
        { label: 'Make My QR', href: QR, icon: 'rocket.svg', internal: true },
        { label: 'Why Is It Free?', href: `${QR}#why`, icon: 'warning.svg', secondary: true, internal: true },
      ],
    },
    {
      anchor: 'shiro-lq',
      name: 'Shiro LQ',
      icon: 'medal_award_gold.svg',
      ribbon: 'SHIRO LQ',
      lead: 'shiro',
      leadAlt: 'Shiro LQ home page: dark blue header, the latest video and the YouTube channel card',
      intro:
        "<strong>Shiro LQ</strong> is the home of my GTA San Andreas Loquendo channel: a website where you'll find the videos, plus the mods, skins, maps and objects I use to make them. It's built with Blazor on .NET, pulls the channel's latest uploads on its own, keeps a video library shared with allied channels, and has a downloads section split by category. Made to be viewed at 1024 × 768, like it's 2008.",
      tags: ['C#', '.NET', 'Blazor', 'YouTube', 'GTA:SA', 'Loquendo'],
      features: [
        { icon: 'newspaper.svg', title: 'Latest Video, Front and Center', desc: 'The home page shows the newest upload, with a breaking-news ticker linking to it.' },
        { icon: 'application_view_list.svg', title: 'Video Library', desc: 'Every video from the channel and its allies in one place, filterable by channel.' },
        { icon: 'toolbox.svg', title: 'Downloads Arsenal', desc: 'Mods, skins, maps, objects and more: everything you see in the videos, by category.' },
        { icon: 'share.svg', title: 'Channel Alliance', desc: 'Cards for allied channels with live subscriber and video counts.' },
      ],
      gallery: 'shiro',
      links: [
        { label: 'View Website', href: 'https://shiro.astronautmarkus.dev', icon: 'rocket.svg' },
        { label: 'YouTube Channel', href: 'https://www.youtube.com/@shirolq', icon: 'external.svg', secondary: true },
      ],
    },
    {
      anchor: 'payday-bank',
      name: 'PAYDAY BANK',
      icon: 'ecommerce_server.svg',
      ribbon: 'PAYDAY BANK',
      lead: 'payday',
      leadAlt: 'PAYDAY BANK cover: a COBOL banking core behind a modern Flask web app',
      intro:
        '<strong>PAYDAY BANK</strong> is a fictional bank where a compiled COBOL program owns every balance, customer, card and business rule, and a Flask app puts a modern web interface on top of it, with no database in between. Flask passes each operation to the core on the command line and reads back a single line. In November I redesigned the whole interface with Metro UI and gave a screen to every operation the core already knew how to do.',
      tags: ['Python', 'Flask', 'GnuCOBOL', 'Metro UI', 'Docker', 'Security'],
      features: [
        { icon: 'cobol.webp', title: 'COBOL Banking Core', desc: '21 GnuCOBOL operations over indexed files, with packed-decimal balances and no database.' },
        { icon: 'tick_circle_frame.svg', title: 'The Rules Live in the Core', desc: 'COBOL checks ownership, status and balance of every account; scrypt passwords and CSRF on every form.' },
        { icon: 'chart_line.svg', title: 'Accounts and Statements', desc: 'Checking and savings accounts you can freeze or close, with a statement of every movement.' },
        { icon: 'arrow_refresh.svg', title: 'Transfers', desc: "Between your own accounts or to other customers, never revealing the recipient's balance." },
        { icon: 'shop_network.svg', title: 'Cards and Payments', desc: 'Debit or credit cards with a per-purchase limit, a CVV shown only once and a simulated checkout.' },
        { icon: 'layer.svg', title: 'New Interface, Same Core', desc: 'A full Metro UI redesign: 57 files changed and a single line of COBOL logic.' },
      ],
      gallery: 'payday',
      links: [
        { label: 'View Website', href: 'https://payday-bank.astronautmarkus.dev', icon: 'rocket.svg' },
        { label: 'View Repository', href: 'https://github.com/astronautmarkus/payday-bank', icon: 'open_source.svg', secondary: true },
      ],
    },
  ],
}

const es: NewsCopy = {
  title: 'Novedades',
  description: 'Todas las actualizaciones y proyectos destacados de AstronautMarkus.Dev, en un solo lugar.',
  kicker: 'AstronautMarkus.Dev · Novedades',
  lede: 'Todas las actualizaciones del sitio y los proyectos destacados, en un solo lugar y en orden.',
  note: 'El inicio muestra solo la actualización más reciente; la historia completa está aquí.',
  updates: 'Actualizaciones',
  projects: 'Proyectos',
  updatesTitle: 'Actualizaciones del sitio',
  updatesNote: 'La más reciente primero. El registro se lleva desde 2026.',
  latest: 'Última',
  projectsTitle: 'Proyectos destacados',
  projectsNote: 'La ficha completa de cada proyecto que pasó por el inicio.',
  featured: 'Proyecto Destacado',
  screenshots: 'Capturas del Proyecto',
  screenshotAlt: (name, label) => `${name} — ${label} (captura)`,
  noScreenshots: 'Capturas próximamente.',
  items: [
    {
      anchor: 'qr-generator',
      name: 'Generador de QR',
      icon: 'qr.svg',
      ribbon: 'GENERADOR DE QR',
      lead: 'qr',
      leadAlt: 'Código QR con puntos redondeados en degradado morado a azul y esquinas rojas, que lleva al generador de QR',
      intro:
        '<strong>Generador de QR</strong> gratis y sin trampas, porque me cansé de las páginas que te "regalan" un QR con su propia URL adentro y después te cobran para que siga funcionando. Aquí lo que escribes va directo dentro del código, se genera entero en tu navegador y el servidor ni se entera. Este QR lo hice con la herramienta: escanéalo y te lleva a ella.',
      tags: ['JavaScript', 'Client-side', 'Privacidad', 'Wi-Fi', 'vCard', 'SVG', 'UTF-8'],
      features: [
        { icon: 'external.svg', title: 'Tu enlace, tal cual', desc: 'Sin URL proxiada ni redirección: el QR lleva tu enlace y nunca vence, aunque este sitio desaparezca.' },
        { icon: 'prohibition_button.svg', title: 'Amnésico', desc: 'Se genera en tu navegador. Sin cuenta, sin base de datos, y el servidor nunca recibe lo que escribes.' },
        { icon: 'photos.svg', title: 'Con diseño', desc: 'Seis estilos de puntos, esquinas, colores, degradados y tu propio logo.' },
        { icon: 'vcard.svg', title: 'Wi-Fi, contactos y más', desc: 'Wi-Fi, vCard, email, SMS y teléfono, en PNG de hasta 4096 px o SVG para imprenta.' },
      ],
      links: [
        { label: 'Generar mi QR', href: QR, icon: 'rocket.svg', internal: true },
        { label: '¿Por qué es gratis?', href: `${QR}#why`, icon: 'warning.svg', secondary: true, internal: true },
      ],
    },
    {
      anchor: 'shiro-lq',
      name: 'Shiro LQ',
      icon: 'medal_award_gold.svg',
      ribbon: 'SHIRO LQ',
      lead: 'shiro',
      leadAlt: 'Inicio de Shiro LQ: cabecera azul oscuro, el último video y la tarjeta del canal de YouTube',
      intro:
        '<strong>Shiro LQ</strong> es la casa de mi canal de GTA San Andreas Loquendo: un sitio donde están los videos y los mods, skins, mapas y objetos que uso para hacerlos. Está hecho con Blazor sobre .NET, trae solo los últimos videos del canal, arma una videoteca compartida con los canales aliados y tiene una sección de descargas por categoría. Hecho para verse a 1024 × 768, como si fuera 2008.',
      tags: ['C#', '.NET', 'Blazor', 'YouTube', 'GTA:SA', 'Loquendo'],
      features: [
        { icon: 'newspaper.svg', title: 'El último video, al frente', desc: 'El inicio muestra el video más reciente, con una cinta de "última hora" que lleva a él.' },
        { icon: 'application_view_list.svg', title: 'Videoteca', desc: 'Todos los videos del canal y sus aliados en un solo lugar, filtrables por canal.' },
        { icon: 'toolbox.svg', title: 'Arsenal de descargas', desc: 'Mods, skins, mapas, objetos y más: todo lo que ves en los videos, por categoría.' },
        { icon: 'share.svg', title: 'Alianza de canales', desc: 'Tarjetas de los canales aliados con suscriptores y videos al día.' },
      ],
      gallery: 'shiro',
      links: [
        { label: 'Ver Sitio Web', href: 'https://shiro.astronautmarkus.dev', icon: 'rocket.svg' },
        { label: 'Canal de YouTube', href: 'https://www.youtube.com/@shirolq', icon: 'external.svg', secondary: true },
      ],
    },
    {
      anchor: 'payday-bank',
      name: 'PAYDAY BANK',
      icon: 'ecommerce_server.svg',
      ribbon: 'PAYDAY BANK',
      lead: 'payday',
      leadAlt: 'Portada de PAYDAY BANK: un núcleo bancario en COBOL detrás de una app web moderna en Flask',
      intro:
        '<strong>PAYDAY BANK</strong> es un banco ficticio donde un programa COBOL compilado es dueño de todos los saldos, clientes, tarjetas y reglas de negocio, y una app en Flask le pone encima una interfaz web moderna, sin base de datos de por medio. Flask le pasa cada operación al núcleo por línea de comandos y lee una sola línea de respuesta. En noviembre rediseñé toda la interfaz con Metro UI y le di pantalla a cada operación que el núcleo ya sabía hacer.',
      tags: ['Python', 'Flask', 'GnuCOBOL', 'Metro UI', 'Docker', 'Seguridad'],
      features: [
        { icon: 'cobol.webp', title: 'Núcleo bancario en COBOL', desc: '21 operaciones en GnuCOBOL sobre archivos indexados, con saldos en decimal empaquetado y sin base de datos.' },
        { icon: 'tick_circle_frame.svg', title: 'Las reglas viven en el núcleo', desc: 'COBOL verifica propiedad, estado y saldo de cada cuenta; contraseñas con scrypt y CSRF en cada formulario.' },
        { icon: 'chart_line.svg', title: 'Cuentas y cartolas', desc: 'Cuentas corrientes y de ahorro que se congelan o cierran, con la cartola de cada movimiento.' },
        { icon: 'arrow_refresh.svg', title: 'Transferencias', desc: 'Entre cuentas propias o a otros clientes, sin revelar nunca el saldo del destinatario.' },
        { icon: 'shop_network.svg', title: 'Tarjetas y pagos', desc: 'Débito o crédito con límite por compra, un CVV que se muestra una sola vez y un checkout simulado.' },
        { icon: 'layer.svg', title: 'Interfaz nueva, mismo núcleo', desc: 'Rediseño completo con Metro UI: 57 archivos cambiados y una sola línea de lógica COBOL.' },
      ],
      gallery: 'payday',
      links: [
        { label: 'Ver Sitio Web', href: 'https://payday-bank.astronautmarkus.dev', icon: 'rocket.svg' },
        { label: 'Ver Repositorio', href: 'https://github.com/astronautmarkus/payday-bank', icon: 'open_source.svg', secondary: true },
      ],
    },
  ],
}

export const newsCopy: Record<Lang, NewsCopy> = { en, es }
