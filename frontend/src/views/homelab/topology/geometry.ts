// The Jinja macros of _homelab_topology.html (cable, dev, lane) as data for the
// Topo* components, so the diagram markup can keep calling them the same way.

export type CableKind = 'ok' | 'tengig' | 'wifi' | 'nolink' | 'proxy' | 'sip'
export type LabelPos = 'below' | 'above' | 'left' | 'right'

export interface DevProps {
  icon: string
  x: number
  y: number
  w: number
  h: number
  lines: string[]
  pos: LabelPos
  ly: number | null
}

/** Device icon centered on (x, y); labels below / above / left / right, the first line bold. */
export const dev = (
  icon: string,
  x: number,
  y: number,
  w: number,
  h: number,
  lines: string[],
  pos: LabelPos = 'below',
  ly: number | null = null,
): DevProps => ({ icon, x, y, w, h, lines, pos, ly })

export interface LaneProps {
  x: number
  y: number
  w: number
  h: number
  head: number
  fill: string
  stroke: string
}

/** Zone box with a colored, rounded header band (drawio "swimlane"). */
export const lane = (x: number, y: number, w: number, h: number, head: number, fill: string, stroke: string): LaneProps => ({
  x,
  y,
  w,
  h,
  head,
  fill,
  stroke,
})
