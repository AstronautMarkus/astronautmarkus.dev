// URLs of files in public/static: Vite serves them in dev, Flask in production
// (they are not copied to dist/, see vite.config.ts).

export const staticUrl = (path: string): string => `/static/${path.replace(/^\/+/, '')}`

/** An Oxylite icon, like the Jinja `icon()` helper. */
export const icon = (name: string): string => staticUrl(`images/icons/${name}`)
