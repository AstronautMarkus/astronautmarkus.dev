// Portfolio copy (was main/portfolio_list*.html, portfolio_detail*.html and
// the portfolio.* strings in backend/app/i18n.py). Status, role and type
// labels come from the API.
import type { Lang } from '@/api/types'

export interface PortfolioCopy {
  list: {
    title: string
    metaDescription: string
    kicker: string
    heading: string
    lede: string
    note: string
    cv: string
    contact: string
    statProjects: string
    statTech: string
    statProduction: string
    searchPlaceholder: string
    searchLabel: string
    count: (n: number) => string
    typeFilter: string
    techFilter: string
    all: string
    visit: string
    source: string
    noMatch: string
    empty: string
  }
  project: {
    kicker: string
    visit: string
    source: string
    otherLang: { label: string; lang: Lang }
    contents: string
    gallery: (software: boolean) => string
    image: (software: boolean, n: number) => string
    allProjects: string
    copy: string
    copied: string
  }
  featured: string
  client: string
  location: string
  present: string
}

const en: PortfolioCopy = {
  list: {
    title: 'Portfolio',
    metaDescription: 'Software, infrastructure and networking projects built by AstronautMarkus.dev.',
    kicker: 'AstronautMarkus.Dev · Portfolio',
    heading: 'Portfolio & Projects by Marcos R.',
    lede: "Web pages, applications, infrastructure and networking work I've built over time.",
    note: 'Each card opens a full write-up with the tech stack, my role and where the project stands today. Search by name or filter by type and technology to find something specific.',
    cv: 'Download CV',
    contact: 'Contact',
    statProjects: 'Projects',
    statTech: 'Technologies',
    statProduction: 'In production',
    searchPlaceholder: 'Search projects…',
    searchLabel: 'Search projects',
    count: (n) => `${n} project${n === 1 ? '' : 's'}`,
    typeFilter: 'Filter by type:',
    techFilter: 'Filter by technology:',
    all: 'All',
    visit: 'Visit',
    source: 'Source',
    noMatch: 'No projects match this filter.',
    empty: 'No projects yet. Check back soon.',
  },
  project: {
    kicker: 'Portfolio',
    visit: 'Visit project',
    source: 'View source',
    otherLang: { label: 'Leer en español', lang: 'es' },
    contents: 'Contents',
    gallery: (software) => (software ? 'Project screenshots' : 'Project photos'),
    image: (software, n) => `${software ? 'Screenshot' : 'Photo'} ${n}`,
    allProjects: '← All projects',
    copy: 'Copy',
    copied: 'Copied!',
  },
  featured: 'Featured',
  client: 'Client',
  location: 'Location',
  present: 'present',
}

const es: PortfolioCopy = {
  list: {
    title: 'Portafolio',
    metaDescription: 'Proyectos de software, infraestructura y redes construidos por AstronautMarkus.dev.',
    kicker: 'AstronautMarkus.Dev · Portafolio',
    heading: 'Portafolio y proyectos de Marcos R.',
    lede: 'Páginas web, aplicaciones y trabajos de infraestructura y redes que he hecho a lo largo del tiempo.',
    note: 'Cada tarjeta abre una reseña completa con las tecnologías, mi rol y el estado actual del proyecto. Busca por nombre o filtra por tipo y tecnología para encontrar algo en particular.',
    cv: 'Descargar CV',
    contact: 'Contacto',
    statProjects: 'Proyectos',
    statTech: 'Tecnologías',
    statProduction: 'En producción',
    searchPlaceholder: 'Buscar proyectos…',
    searchLabel: 'Buscar proyectos',
    count: (n) => `${n} proyecto${n === 1 ? '' : 's'}`,
    typeFilter: 'Filtrar por tipo:',
    techFilter: 'Filtrar por tecnología:',
    all: 'Todos',
    visit: 'Ver proyecto',
    source: 'Código',
    noMatch: 'Ningún proyecto coincide con este filtro.',
    empty: 'No hay proyectos todavía. Vuelve pronto.',
  },
  project: {
    kicker: 'Portafolio',
    visit: 'Visitar proyecto',
    source: 'Ver código',
    otherLang: { label: 'Read in English', lang: 'en' },
    contents: 'Contenido',
    gallery: (software) => (software ? 'Capturas del proyecto' : 'Fotos del proyecto'),
    image: (software, n) => `${software ? 'Captura' : 'Foto'} ${n}`,
    allProjects: '← Todos los proyectos',
    copy: 'Copiar',
    copied: '¡Copiado!',
  },
  featured: 'Destacado',
  client: 'Cliente',
  location: 'Ubicación',
  present: 'presente',
}

export const portfolioCopy: Record<Lang, PortfolioCopy> = { en, es }
