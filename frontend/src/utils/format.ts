import type { Lang } from '@/api/types'

// Dates the way the Jinja `dtfmt` filter wrote them: "Dec 19, 2026" in English,
// "19 dic 2026" in Spanish (lowercase month, no dots).

const LOCALES: Record<Lang, string> = { en: 'en-US', es: 'es-CL' }

function toDate(value: string | Date): Date {
  if (value instanceof Date) return value
  // date-only ISO strings are calendar days, not UTC midnight
  return /^\d{4}-\d{2}-\d{2}$/.test(value) ? new Date(`${value}T00:00:00`) : new Date(value)
}

export function monthShort(value: string | Date, lang: Lang): string {
  return toDate(value)
    .toLocaleString(LOCALES[lang], { month: 'short' })
    .replace('.', '')
}

export function formatDate(value: string | Date | null | undefined, lang: Lang): string {
  if (!value) return '—'
  const d = toDate(value)
  if (Number.isNaN(d.getTime())) return '—'
  const day = String(d.getDate()).padStart(2, '0')
  const month = monthShort(d, lang)
  return lang === 'es'
    ? `${day} ${month} ${d.getFullYear()}`
    : `${month.charAt(0).toUpperCase()}${month.slice(1)} ${day}, ${d.getFullYear()}`
}

/** For <time datetime="...">. */
export function isoDay(value: string | Date): string {
  const d = toDate(value)
  const pad = (n: number) => String(n).padStart(2, '0')
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`
}

export function formatNumber(value: number, lang: Lang, decimals = 0): string {
  return value.toLocaleString(LOCALES[lang], {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
  })
}

/** "%B %d, %Y" as the blog templates wrote it: "January 05, 2026" / "enero 05, 2026". */
export function formatDateLong(value: string | Date | null | undefined, lang: Lang): string {
  if (!value) return '—'
  const d = toDate(value)
  if (Number.isNaN(d.getTime())) return '—'
  const month = d.toLocaleString(LOCALES[lang], { month: 'long' })
  const name = lang === 'es' ? month.toLowerCase() : month
  return `${name} ${String(d.getDate()).padStart(2, '0')}, ${d.getFullYear()}`
}

/** Jinja's `truncate(length)`: cut on a word boundary and add "...", with 5 chars of leeway. */
export function truncate(text: string, length: number, end = '...', leeway = 5): string {
  if (text.length <= length + leeway) return text
  const cut = text.slice(0, length - end.length)
  const lastSpace = cut.lastIndexOf(' ')
  return (lastSpace > 0 ? cut.slice(0, lastSpace) : cut) + end
}

/** "%b %Y" via dtfmt: "Mar 2025" / "mar 2025". */
export function formatMonthYear(value: string | Date, lang: Lang): string {
  const d = toDate(value)
  const month = monthShort(d, lang)
  const name = lang === 'en' ? month.charAt(0).toUpperCase() + month.slice(1) : month
  return `${name} ${d.getFullYear()}`
}

/** For <time datetime="YYYY-MM">. */
export const isoMonth = (value: string | Date): string => isoDay(value).slice(0, 7)
