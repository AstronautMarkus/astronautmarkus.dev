// Home page copy, one object per language (the Jinja partials kept it inline
// with `if es`). Data from the database comes from /api/v1/home instead.
import type { Lang } from '@/api/types'

export interface StatCopy {
  label: string
  note: string
}

export interface HomeCopy {
  meta: { title: string; description: string }
  welcome: { header: string; bio: string[] }
  player: {
    label: string
    playing: string
    paused: string
    previous: string
    toggle: string
    next: string
    menu: string
    select: string
    library: string
    tracks: { stage: string; desc: string }[]
  }
  stats: {
    header: string
    footer: string
    projects: StatCopy
    users: StatCopy
    years: StatCopy
    ghContributions: StatCopy
    ghRepos: StatCopy
    servers: StatCopy
    uptime: StatCopy
    coffee: StatCopy
    monster: StatCopy
    sleep: StatCopy
    windows: StatCopy
    calendarLabel: string
    less: string
    more: string
  }
  blogs: { header: string; more: string }
  projects: { header: string; more: string }
  featured: { header: string; details: string; more: string }
  posts: { header: string; more: string }
  guestbook: { header: string; empty: string; sign: string }
  update: { header: string; more: string; all: string }
  buttons: { header: string; linkback: string }
}

const en: HomeCopy = {
  meta: {
    title: 'Home',
    description:
      'Full-cycle software developer portfolio and blog — web, mobile, and desktop projects, technical articles, and dev experiments by AstronautMarkus.',
  },
  welcome: {
    header: "You're on my turf. Don't touch anything.",
    bio: [
      "I build software end to end: web, mobile, desktop and the servers all of it runs on. I plan it, write it, ship it and, when it falls over at 3 AM, I'm the one who brings it back.",
      "I don't chase trends for the sake of it: I use what works, break what doesn't and write the post afterwards. What I learn doesn't stay on my machine; it ends up on this site, in an open repo or in a homelab nobody asked me to build.",
    ],
  },
  player: {
    label: 'Software development life cycle',
    playing: 'NOW PLAYING',
    paused: 'PAUSED',
    previous: 'Previous',
    toggle: 'Play or pause',
    next: 'Next',
    menu: 'Menu: show the stages',
    select: 'Select',
    library: 'SDLC',
    tracks: [
      { stage: 'Plan', desc: 'Talk to the people who will use it, not the ones who will sell it.' },
      { stage: 'Design', desc: 'Architecture and data first. The framework of the week can wait.' },
      { stage: 'Build', desc: 'Laravel, Tailwind, React and Flask most days. If the project wants another stack, I learn it.' },
      { stage: 'Test', desc: 'Automated tests and QA. And yes, sometimes in production, like the brave.' },
      { stage: 'Deploy', desc: 'My own servers, from the network to the last dependency. Friday 6 PM, no fear.' },
      { stage: 'Maintain', desc: 'Patching CVEs and fixing what I wrote 6 months ago and no longer understand.' },
    ],
  },
  stats: {
    header: 'Rap Sheet',
    footer: 'Priors. All true. Mostly.',
    projects: { label: 'Projects in production', note: 'out in the wild, not rotting in a repo' },
    users: { label: 'Users on my projects', note: 'real people, not bots (probably)' },
    years: { label: 'Years writing code', note: 'without asking permission' },
    ghContributions: { label: 'GitHub contributions', note: 'last year, live' },
    ghRepos: { label: 'Public repos', note: 'open source on GitHub' },
    servers: { label: 'Servers I run', note: 'homelab and cloud, root on all of them' },
    uptime: { label: 'Production uptime', note: "90 days. We don't talk about the 0.02%" },
    coffee: { label: 'Cups of coffee', note: '4-5 a day since 2020' },
    monster: { label: 'Cans of Monster', note: 'heart still holding up... she hurt me much more.' },
    sleep: { label: 'Hours of sleep', note: 'the rest is technical debt' },
    windows: { label: 'Patience with Windows', note: 'and dropping' },
    calendarLabel: '{count} GitHub contributions in the last year',
    less: 'Less',
    more: 'More',
  },
  blogs: { header: 'Latest Blogs', more: 'Whole blog' },
  projects: { header: 'Latest Projects', more: 'Whole portfolio' },
  featured: { header: 'Featured Projects', details: 'Details', more: 'All featured projects' },
  posts: { header: 'Check the Latest Posts', more: 'More News' },
  guestbook: {
    header: 'From the Guestbook',
    empty: 'Nobody has signed yet. The first line is yours.',
    sign: 'Sign the guestbook',
  },
  update: {
    header: 'AstronautMarkusDev {version} Update',
    more: '…and {count} more changes',
    all: 'Every update since 2.0',
  },
  buttons: { header: 'Buttons', linkback: 'Link to this site with my button:' },
}

const es: HomeCopy = {
  meta: {
    title: 'Inicio',
    description:
      'Portafolio y blog de un desarrollador de software full-cycle — proyectos web, móviles y de escritorio, artículos técnicos y experimentos de desarrollo de AstronautMarkus.',
  },
  welcome: {
    header: 'Estás en mi terreno. No toques nada.',
    bio: [
      'Hago software de punta a punta: web, móvil, escritorio y los servidores donde corre todo eso. Lo planifico, lo programo, lo despliego y, si se cae a las 3 AM, soy el que lo levanta.',
      'No sigo tendencias por seguirlas: uso lo que sirve, rompo lo que no y después escribo el post. Lo que aprendo no se queda en mi máquina; termina en este sitio, en un repo abierto o en un homelab que nadie me pidió armar.',
    ],
  },
  player: {
    label: 'Ciclo de vida del desarrollo de software',
    playing: 'REPRODUCIENDO',
    paused: 'EN PAUSA',
    previous: 'Anterior',
    toggle: 'Reproducir o pausar',
    next: 'Siguiente',
    menu: 'Menú: ver las fases',
    select: 'Seleccionar',
    library: 'SDLC',
    tracks: [
      { stage: 'Planificar', desc: 'Hablar con quien lo va a usar, no con quien lo va a vender.' },
      { stage: 'Diseñar', desc: 'Arquitectura y datos primero. El framework de moda puede esperar.' },
      { stage: 'Desarrollar', desc: 'Laravel, Tailwind, React y Flask casi siempre. Si el proyecto pide otro stack, lo aprendo.' },
      { stage: 'Probar', desc: 'Tests automáticos y QA. Y sí, a veces en producción, como los valientes.' },
      { stage: 'Desplegar', desc: 'Mis propios servidores, de la red a la última dependencia. Viernes 18:00, sin miedo.' },
      { stage: 'Mantener', desc: 'Parchar CVEs y arreglar lo que hice hace 6 meses y ya no entiendo.' },
    ],
  },
  stats: {
    header: 'Prontuario',
    footer: 'Antecedentes. Todos ciertos. Casi.',
    projects: { label: 'Proyectos en producción', note: 'en la calle, no olvidados en un repo' },
    users: { label: 'Usuarios en mis proyectos', note: 'gente real, no bots (creo)' },
    years: { label: 'Años programando', note: 'sin pedir permiso' },
    ghContributions: { label: 'Contribuciones en GitHub', note: 'último año, en vivo' },
    ghRepos: { label: 'Repos públicos', note: 'código abierto en GitHub' },
    servers: { label: 'Servidores que administro', note: 'homelab y nube, root en todos' },
    uptime: { label: 'Uptime en producción', note: '90 días. Del 0,02 % no se habla' },
    coffee: { label: 'Tazas de café', note: '4-5 al día desde 2020' },
    monster: { label: 'Latas de Monster', note: 'el corazón aguanta... ella me lastimó mucho más.' },
    sleep: { label: 'Horas de sueño', note: 'el resto es deuda técnica' },
    windows: { label: 'Paciencia con Windows', note: 'y bajando' },
    calendarLabel: '{count} contribuciones en GitHub el último año',
    less: 'Menos',
    more: 'Más',
  },
  blogs: { header: 'Últimos Blogs', more: 'Todo el blog' },
  projects: { header: 'Últimos Proyectos', more: 'Todo el portafolio' },
  featured: { header: 'Proyectos Destacados', details: 'Detalles', more: 'Todos los proyectos destacados' },
  posts: { header: 'Revisa los últimos posts', more: 'Ver Más' },
  guestbook: {
    header: 'Desde el Libro de Visitas',
    empty: 'Nadie ha firmado todavía. La primera línea es tuya.',
    sign: 'Firma el libro',
  },
  update: {
    header: 'Actualización de AstronautMarkusDev {version}',
    more: '…y {count} cambios más',
    all: 'Todas las actualizaciones desde la 2.0',
  },
  buttons: { header: 'Botones', linkback: 'Enlaza este sitio con mi botón:' },
}

export const homeCopy: Record<Lang, HomeCopy> = { en, es }

/** Fill {name} placeholders. */
export const fill = (text: string, values: Record<string, string | number>): string =>
  text.replace(/\{(\w+)\}/g, (_, key: string) => String(values[key] ?? `{${key}}`))
