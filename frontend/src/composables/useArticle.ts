// Reading helpers for blog posts and portfolio projects (was static/js/reader.js):
// table of contents built from the rendered Markdown's headings, reading
// progress, the heading currently in view, and copy buttons on code blocks.
// The content comes in as v-html, so this works on the DOM after it renders.
import { nextTick, onBeforeUnmount, onMounted, ref, watch, type Ref, type WatchSource } from 'vue'

export interface TocEntry {
  id: string
  text: string
  depth: number
}

// Same rule as reader.js, so anchors shared before the move keep working.
function slugify(text: string, used: Set<string>): string {
  const base =
    text
      .toLowerCase()
      .replace(/[^\w\s\-áéíóúüñàèìòùâêîôûäëïöü]/g, '')
      .trim()
      .replace(/[\s_]+/g, '-')
      .replace(/-+/g, '-') || 'heading'
  let id = base
  let n = 1
  while (used.has(id) || document.getElementById(id)) id = `${base}-${++n}`
  used.add(id)
  return id
}

async function copyText(text: string): Promise<void> {
  if (navigator.clipboard && window.isSecureContext) {
    try {
      await navigator.clipboard.writeText(text)
      return
    } catch {
      /* fall through */
    }
  }
  const ta = document.createElement('textarea')
  ta.value = text
  ta.style.position = 'fixed'
  ta.style.opacity = '0'
  document.body.append(ta)
  ta.select()
  try {
    document.execCommand('copy')
  } catch {
    /* nothing else to try */
  }
  ta.remove()
}

/** How far the active heading may sit below the top edge (px), as in reader.js. */
const ACTIVE_OFFSET = 96

export function useArticle(
  prose: Ref<HTMLElement | null>,
  content: WatchSource<unknown>,
  labels: Ref<{ copy: string; copied: string }>,
) {
  const toc = ref<TocEntry[]>([])
  const activeIndex = ref(-1)
  const progress = ref(0)

  let headings: HTMLElement[] = []
  let ticking = false

  function update(): void {
    ticking = false
    const max = document.documentElement.scrollHeight - window.innerHeight
    progress.value = max > 0 ? Math.min(1, window.scrollY / max) : 0
    let active = -1
    headings.forEach((h, i) => {
      if (h.getBoundingClientRect().top <= ACTIVE_OFFSET) active = i
    })
    activeIndex.value = active
  }

  function onScroll(): void {
    if (!ticking) {
      ticking = true
      requestAnimationFrame(update)
    }
  }

  function addCopyButtons(root: HTMLElement): void {
    root.querySelectorAll('pre').forEach((pre) => {
      const code = pre.querySelector('code')
      if (!code || pre.parentElement?.classList.contains('code-block-wrap')) return
      const wrap = document.createElement('div')
      wrap.className = 'code-block-wrap'
      pre.before(wrap)
      wrap.append(pre)

      const btn = document.createElement('button')
      btn.type = 'button'
      btn.className = 'code-copy-btn'
      btn.textContent = labels.value.copy
      wrap.append(btn)
      btn.addEventListener('click', async () => {
        await copyText(code.textContent ?? '')
        btn.textContent = labels.value.copied
        btn.classList.add('copied')
        setTimeout(() => {
          btn.textContent = labels.value.copy
          btn.classList.remove('copied')
        }, 1500)
      })
    })
  }

  async function scan(): Promise<void> {
    await nextTick()
    const root = prose.value
    if (!root) {
      headings = []
      toc.value = []
      return
    }
    headings = [...root.querySelectorAll<HTMLElement>('h1, h2, h3')]
    const used = new Set<string>()
    const minLevel = Math.min(...headings.map((h) => Number(h.tagName[1])))
    toc.value = headings.map((h) => {
      if (!h.id) h.id = slugify(h.textContent?.trim() ?? '', used)
      return { id: h.id, text: h.textContent?.trim() ?? '', depth: Number(h.tagName[1]) - minLevel }
    })
    addCopyButtons(root)
    update()
    // a shared link to a heading: the heading only exists now, so jump to it here
    if (location.hash) document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView()
  }

  watch(content, () => void scan())

  onMounted(() => {
    void scan()
    window.addEventListener('scroll', onScroll, { passive: true })
    window.addEventListener('resize', update)
  })
  onBeforeUnmount(() => {
    window.removeEventListener('scroll', onScroll)
    window.removeEventListener('resize', update)
  })

  return { toc, activeIndex, progress }
}

/** True while the window is wide enough for the sidebar (styles.css: the window layout). */
export function useWideLayout(): Ref<boolean> {
  const query = matchMedia('(min-width: 769px)')
  const wide = ref(query.matches)
  const onChange = (e: MediaQueryListEvent) => (wide.value = e.matches)
  onMounted(() => query.addEventListener('change', onChange))
  onBeforeUnmount(() => query.removeEventListener('change', onChange))
  return wide
}
