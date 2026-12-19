// URLs of files Flask serves from backend/app/static (same paths in dev, via
// the Vite proxy, and in production).

export const staticUrl = (path: string): string => `/static/${path.replace(/^\/+/, '')}`

/** An Oxylite icon, like the Jinja `icon()` helper. */
export const icon = (name: string): string => staticUrl(`images/icons/${name}`)
