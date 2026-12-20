<script setup lang="ts">
// /guestbook (was main/guestbook*.html): the signing form and the approved
// entries, paged with ?page. Anti-spam is server-side (sign_guestbook()).
import { computed, nextTick, reactive, ref } from 'vue'
import { useRoute } from 'vue-router'
import { fetchGuestbook, signGuestbook, submitFailure } from '@/api/forms'
import FormField from '@/components/forms/FormField.vue'
import EmptyState from '@/components/EmptyState.vue'
import LoadState from '@/components/LoadState.vue'
import { SkeletonLine, SkeletonText } from '@/components/skeleton'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { guestbookCopy } from '@/content/forms'
import { icon } from '@/utils/assets'
import { formatDate } from '@/utils/format'
import '@/styles/pages/home.css'
import '@/styles/pages/contact.css'
import '@/styles/pages/guestbook.css'

const route = useRoute()
const { lang } = useLang()
const copy = computed(() => guestbookCopy[lang.value])

const page = computed(() => Math.max(1, Number(route.query.page) || 1))
const book = useApi((signal) => fetchGuestbook(page.value, signal), { watch: [page] })

const blank = () => ({ name: '', message: '', companySite: '' })
const form = reactive(blank())
const fieldErrors = ref<string[]>([])
const alert = ref<'signed' | 'invalid' | 'failed' | null>(null)
const sending = ref(false)
const alertEl = ref<HTMLElement | null>(null)
const invalid = (field: string) => fieldErrors.value.includes(field)

async function submit(): Promise<void> {
  if (sending.value) return
  sending.value = true
  try {
    await signGuestbook({ ...form, formTs: book.data.value?.formTs ?? null })
    Object.assign(form, blank())
    fieldErrors.value = []
    alert.value = 'signed'
    void book.refresh() // a fresh timing-trap stamp, like the Jinja redirect
  } catch (err) {
    const failure = submitFailure(err)
    fieldErrors.value = failure.kind === 'invalid' ? failure.fields : []
    alert.value = failure.kind === 'invalid' ? 'invalid' : 'failed'
  } finally {
    sending.value = false
  }
  await nextTick()
  alertEl.value?.scrollIntoView({ block: 'nearest' })
}

// dtfmt: '%b %d, %Y' in English, '%d %b, %Y' in Spanish
const date = (iso: string) =>
  lang.value === 'es' ? formatDate(iso, 'es').replace(/ (\d{4})$/, ', $1') : formatDate(iso, 'en')
const pageLink = (p: number | null) => ({ path: route.path, query: p && p > 1 ? { page: String(p) } : {} })

usePageMeta(() => ({ title: copy.value.title, description: copy.value.description }))
</script>

<template>
  <section class="welcome-card">
    <div class="card-header contact-banner-title">
      <img :src="icon('book_open.svg')" class="icon" alt="" />
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> {{ copy.header }}
    </div>
    <div class="card-body">
      <div class="contact-banner-intro">{{ copy.intro }}</div>
    </div>

    <div ref="alertEl" aria-live="polite">
      <div v-if="alert === 'signed'" class="contact-alert contact-alert-success">{{ copy.signed }}</div>
      <div v-else-if="alert === 'invalid'" class="contact-alert contact-alert-error">{{ copy.invalid }}</div>
      <div v-else-if="alert === 'failed'" class="contact-alert contact-alert-error">{{ copy.failed }}</div>
    </div>

    <form class="contact-form" novalidate @submit.prevent="submit">
      <div class="hp-field" aria-hidden="true">
        <label for="company_site">Company Site</label>
        <input id="company_site" v-model="form.companySite" type="text" name="company_site" tabindex="-1" autocomplete="off" />
      </div>

      <FormField id="name" :label="copy.name.label" :error="copy.name.error" :invalid="invalid('name')">
        <input id="name" v-model="form.name" type="text" name="name" :placeholder="copy.name.placeholder" maxlength="100" autocomplete="name" />
      </FormField>

      <FormField id="message" :label="copy.message.label" :error="copy.message.error" :invalid="invalid('message')">
        <textarea id="message" v-model="form.message" name="message" rows="4" :placeholder="copy.message.placeholder" maxlength="1000"></textarea>
      </FormField>

      <button type="submit" class="contact-btn" :disabled="sending">
        <img :src="icon('pencil.svg')" alt="" class="nav-icon" /> {{ copy.submit }}
      </button>
    </form>
  </section>

  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> {{ copy.entries }}
    </div>

    <LoadState :state="book">
      <template #skeleton>
        <div class="guestbook-wall" aria-hidden="true">
          <div v-for="n in 4" :key="n" class="guestbook-entry">
            <div class="guestbook-entry-head"><SkeletonLine width="35%" /></div>
            <SkeletonText :lines="2" last-width="60%" />
          </div>
        </div>
      </template>
      <template #default="{ data }">
        <template v-if="data.entries.length">
          <div class="guestbook-wall">
            <div v-for="(entry, i) in data.entries" :key="`${entry.createdAt}-${i}`" class="guestbook-entry">
              <div class="guestbook-entry-head">
                <span class="guestbook-entry-name">{{ entry.name }}</span>
                <span class="guestbook-entry-date">{{ date(entry.createdAt) }}</span>
              </div>
              <div class="guestbook-entry-message">{{ entry.message }}</div>
            </div>
          </div>

          <div v-if="data.pagination.pages > 1" class="guestbook-pagination-footer">
            <div class="guestbook-pagination">
              <RouterLink
                :to="pageLink(data.pagination.page - 1)"
                class="guestbook-page-btn"
                :class="{ disabled: data.pagination.page <= 1 }"
                >{{ copy.prev }}</RouterLink
              >
              <template v-for="(p, i) in data.pagination.pageList" :key="i">
                <RouterLink
                  v-if="p"
                  :to="pageLink(p)"
                  class="guestbook-page-btn"
                  :class="{ current: p === data.pagination.page }"
                  >{{ p }}</RouterLink
                >
                <span v-else class="guestbook-page-btn disabled">&hellip;</span>
              </template>
              <RouterLink
                :to="pageLink(data.pagination.page + 1)"
                class="guestbook-page-btn"
                :class="{ disabled: data.pagination.page >= data.pagination.pages }"
                >{{ copy.next }}</RouterLink
              >
            </div>
          </div>
        </template>
        <EmptyState v-else icon="book_open.svg" :title="copy.empty" />
      </template>
    </LoadState>
  </section>
</template>
