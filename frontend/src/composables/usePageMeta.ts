import { watchEffect, type MaybeRefOrGetter, toValue } from 'vue'

const SITE = 'AstronautMarkus.Dev'

// Title and description for client-side navigation. The first load gets them
// from Flask in the HTML (SEO); this keeps them right as the visitor moves around.
export function usePageMeta(meta: MaybeRefOrGetter<{ title: string; description?: string }>): void {
  watchEffect(() => {
    const { title, description } = toValue(meta)
    document.title = `${title} | ${SITE}`
    if (description) {
      let tag = document.querySelector<HTMLMetaElement>('meta[name="description"]')
      if (!tag) {
        tag = document.createElement('meta')
        tag.name = 'description'
        document.head.append(tag)
      }
      tag.content = description
    }
  })
}
