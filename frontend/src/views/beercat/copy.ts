// Text of the /beercat page, one object per language; BeercatBody.vue lays it out.
// Taken from beercat.cl (December 2026): keep it in step when that site changes.
import type { Lang } from '@/api/types'

// BeerCat's own CDN: the logo and the "BeerCat en acción" photos live there.
const CDN = 'https://d16wegho20vi05.cloudfront.net'

export const logo = `${CDN}/logo.png`
const photo = (name: string) => `${CDN}/home/en-accion/${name}.jpg`

// The service icons are the same in both languages, in this order.
export const serviceIcons = ['wrench.svg', 'open_source.svg', 'servers.svg', 'timeline.svg', 'brain.svg', 'ecommerce_server.svg']
export const photos = ['codigo', 'servidores', 'redes', 'soporte'].map(photo)

const es = {
  hero: {
    kicker: 'Informática BeerCat · Chile',
    before: 'Tecnología que impulsa tu ',
    accent: 'empresa',
    after: ' hacia adelante',
    lead: 'Soporte técnico, desarrollo de software a medida, redes, IA y nube para empresas en Chile. Hacemos lo que necesites para que tu negocio funcione sin interrupciones.',
    primary: 'Cotizar gratis',
    secondary: 'Visitar beercat.cl',
    chips: ['Desarrollo a medida', 'Soporte técnico', 'Cotización gratis'],
  },
  stats: [
    { value: '< 2 h', label: 'respuesta de soporte' },
    { value: '24/7', label: 'soporte remoto de urgencias' },
    { value: '< 24 h', label: 'cotización por escrito' },
    { value: 'Todo Chile', label: 'remoto, y presencial en la RM' },
  ],
  about: {
    title: '¿Qué es BeerCat?',
    paragraphs: [
      'BeerCat (Informática BeerCat) es mi propia empresa de servicios TI, con base en Chile. Nació en 2025 bajo el nombre de Reyes&Friends, desarrollando software a medida para clientes locales, y en 2026 se transformó en Informática BeerCat, ofreciendo el mismo nivel de servicio a empresas de cualquier tamaño, sin complicaciones.',
      'Ningún cliente recibe una solución genérica: cada proyecto se cotiza por escrito y se construye en torno a lo que la empresa realmente necesita.',
    ],
  },
  services: {
    title: 'Servicios',
    items: [
      {
        title: 'Soporte Técnico',
        desc: 'Atención remota y presencial para equipos, periféricos y sistemas operativos.',
        points: ['Diagnóstico y reparación de PCs', 'Soporte remoto 24/7', 'Mantenimiento preventivo mensual'],
      },
      {
        title: 'Desarrollo Web y Software',
        desc: 'Sitios y aplicaciones a medida para automatizar procesos y digitalizar tu empresa.',
        points: ['Sitios corporativos y e-commerce', 'Sistemas internos', 'Integraciones con Transbank y MercadoPago'],
      },
      {
        title: 'Redes y Conectividad',
        desc: 'Diseño, instalación y administración de la red de tu empresa, segura y estable.',
        points: ['Redes LAN y WiFi', 'Switches, routers y firewalls', 'VPN y acceso remoto seguro'],
      },
      {
        title: 'Migración de Software',
        desc: 'Tu software de escritorio convertido en una solución web moderna, con hosting incluido.',
        points: ['De escritorio a web', 'Adaptación de software legacy', 'Integración con tus bases de datos'],
      },
      {
        title: 'Inteligencia Artificial',
        desc: 'Capas de IA para automatizar tareas, analizar datos y ganar eficiencia.',
        points: ['Automatización de procesos', 'Análisis predictivo', 'Chatbots y asistentes virtuales'],
      },
      {
        title: 'Servicios en la Nube',
        desc: 'Migración y gestión de infraestructura en la nube, flexible y segura.',
        points: ['Amazon Web Services (AWS)', 'Migración a la nube', 'Optimización de recursos cloud'],
      },
    ],
  },
  action: {
    title: 'BeerCat en acción',
    lead: 'Detrás de cada servicio hay un equipo (y varios gatos) cuidando que la tecnología de tu empresa funcione.',
    items: [
      { kicker: 'Desarrollo a medida', title: 'Código escrito a la medida de tu negocio', alt: 'Gato BeerCat programando en su notebook junto a una cerveza' },
      { kicker: 'Servidores y nube', title: 'Tus servidores no duermen. Nuestro gato sí.', alt: 'Gato BeerCat durmiendo sobre un rack de servidores' },
      { kicker: 'Redes y conectividad', title: 'Redes ordenadas: el único ovillo es el del gato', alt: 'Gato BeerCat jugando con un ovillo junto a un switch de red' },
      { kicker: 'Soporte técnico', title: '¿Algo falló? Un gato ya está en eso', alt: 'Gato BeerCat con audífonos atendiendo soporte técnico' },
    ],
  },
  process: {
    title: 'Cómo trabajamos',
    steps: [
      { title: 'Conversamos', desc: 'Nos cuentas qué necesitas. Primero entendemos tu negocio, después proponemos.' },
      { title: 'Cotizamos', desc: 'Cotización clara y por escrito en menos de 24 horas, sin costo.' },
      { title: 'Construimos', desc: 'Desarrollo por etapas, con avances que puedes revisar en todo momento.' },
      { title: 'Acompañamos', desc: 'Soporte, mantenimiento y hosting después de la entrega.' },
    ],
  },
  why: {
    title: '¿Por qué BeerCat?',
    items: [
      { label: 'Nunca lo mismo dos veces', text: 'Cada proyecto es único y tiene su propia solución, sin parches temporales.' },
      { label: 'Seguridad primero', text: 'Todas las soluciones incluyen capas de seguridad por defecto.' },
      { label: 'Sin letra chica', text: 'Cotización clara por escrito antes de comenzar, sin contratos complicados.' },
      { label: 'Escalable contigo', text: 'De 5 a 500 usuarios, el servicio crece junto a tu empresa.' },
    ],
    stack: 'Stack',
  },
  cta: {
    title: 'Hablemos de tu proyecto',
    text: 'Cuéntanos qué necesitas y te enviamos una cotización sin costo en menos de 24 horas.',
    primary: 'Solicitar cotización',
  },
}

const en: typeof es = {
  hero: {
    kicker: 'Informática BeerCat · Chile',
    before: 'Technology that drives your ',
    accent: 'business',
    after: ' forward',
    lead: 'IT support, custom software, networking, AI and cloud for businesses in Chile. Whatever you need to keep your business running without interruptions.',
    primary: 'Get a free quote',
    secondary: 'Visit beercat.cl',
    chips: ['Custom development', 'IT support', 'Free quote'],
  },
  stats: [
    { value: '< 2 h', label: 'support response' },
    { value: '24/7', label: 'remote emergency support' },
    { value: '< 24 h', label: 'written quote' },
    { value: 'All Chile', label: 'remote, on-site in Santiago' },
  ],
  about: {
    title: 'What is BeerCat?',
    paragraphs: [
      'BeerCat (Informática BeerCat) is my own IT services company, based in Chile. It started in 2025 as Reyes&Friends, building custom software for local clients, and in 2026 became Informática BeerCat, offering the same quality of service to businesses of any size, without the complications.',
      'No two clients get the same cookie-cutter solution: every project is quoted in writing and built around what the business actually needs.',
    ],
  },
  services: {
    title: 'Services',
    items: [
      {
        title: 'IT Support',
        desc: 'Remote and on-site help for computers, peripherals and operating systems.',
        points: ['PC diagnosis and repair', '24/7 remote support', 'Monthly preventive maintenance'],
      },
      {
        title: 'Web & Software Development',
        desc: 'Custom sites and apps that automate processes and take your business digital.',
        points: ['Corporate sites and e-commerce', 'Internal systems', 'Transbank and MercadoPago integrations'],
      },
      {
        title: 'Networking',
        desc: 'Design, installation and management of your company network, secure and stable.',
        points: ['LAN and WiFi networks', 'Switches, routers and firewalls', 'VPN and secure remote access'],
      },
      {
        title: 'Software Migration',
        desc: 'Your desktop software turned into a modern web app, hosting included.',
        points: ['Desktop to web', 'Legacy software adaptation', 'Works with your existing databases'],
      },
      {
        title: 'Artificial Intelligence',
        desc: 'AI layers that automate tasks, analyze data and make teams more efficient.',
        points: ['Process automation', 'Predictive analytics', 'Chatbots and virtual assistants'],
      },
      {
        title: 'Cloud Services',
        desc: 'Cloud migration and infrastructure management, flexible and secure.',
        points: ['Amazon Web Services (AWS)', 'Cloud migration', 'Cloud cost optimization'],
      },
    ],
  },
  action: {
    title: 'BeerCat in action',
    lead: 'Behind every service there is a team (and several cats) keeping your company’s tech running.',
    items: [
      { kicker: 'Custom development', title: 'Code written around your business', alt: 'The BeerCat cat coding on a laptop next to a beer' },
      { kicker: 'Servers and cloud', title: 'Your servers never sleep. Our cat does.', alt: 'The BeerCat cat asleep on a server rack' },
      { kicker: 'Networking', title: 'Tidy networks: the only tangle is the cat’s yarn', alt: 'The BeerCat cat playing with yarn next to a network switch' },
      { kicker: 'IT support', title: 'Something broke? A cat is already on it', alt: 'The BeerCat cat with headphones answering support calls' },
    ],
  },
  process: {
    title: 'How we work',
    steps: [
      { title: 'We talk', desc: 'You tell us what you need. We understand your business first, then propose.' },
      { title: 'We quote', desc: 'A clear written quote within 24 hours, free of charge.' },
      { title: 'We build', desc: 'Delivered in stages, with progress you can check at any time.' },
      { title: 'We stay', desc: 'Support, maintenance and hosting after delivery.' },
    ],
  },
  why: {
    title: 'Why BeerCat?',
    items: [
      { label: 'Never the same twice', text: 'Every project is unique and gets its own solution, no temporary patches.' },
      { label: 'Security first', text: 'Every solution ships with security layers by default.' },
      { label: 'No fine print', text: 'A clear written quote before any work starts, no complicated contracts.' },
      { label: 'Scales with you', text: 'From 5 to 500 users, the service grows with your business.' },
    ],
    stack: 'Stack',
  },
  faq: {
    title: 'FAQ',
    items: [
      { q: 'How much does a project cost?', a: 'It depends on what you need. The quote is free and in writing, detailing what is included, before any work starts.' },
      { q: 'Do you work with small businesses?', a: 'Yes. With businesses of every size, from 5 to 500 users, fitting the solution to where your business is.' },
      { q: 'Do you work outside Santiago?', a: 'Yes. Remote support for all of Chile at no extra cost, and on-site support in the Santiago Metropolitan Region.' },
      { q: 'Is hosting included?', a: 'For web development projects, yes: hosting and maintenance included, so you never have to think about servers.' },
      { q: 'What if something breaks at night or on a weekend?', a: 'There is 24/7 remote emergency support, outside office hours too.' },
      { q: 'Can I follow my project’s progress?', a: 'Yes. Every client gets the BeerCat portal: quotes, stages, activity and milestone payments with Webpay.' },
      { q: 'Can you modernize a system we already have?', a: 'Yes. We bring existing software to the web, wired to your current databases, without losing data.' },
    ],
  },
  cta: {
    title: 'Let’s talk about your project',
    text: 'Tell us what you need and we will send you a free quote within 24 hours.',
    primary: 'Request a quote',
  },
}

export const copy: Record<Lang, typeof es> = { es, en }
