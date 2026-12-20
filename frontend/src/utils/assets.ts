// URLs of files in public/static: Vite serves them in dev and copies them to
// dist/ on build; Flask reads the same folder for its Jinja pages.

export const staticUrl = (path: string): string => `/static/${path.replace(/^\/+/, '')}`

/** An Oxylite icon, like the Jinja `icon()` helper. */
export const icon = (name: string): string => staticUrl(`images/icons/${name}`)
