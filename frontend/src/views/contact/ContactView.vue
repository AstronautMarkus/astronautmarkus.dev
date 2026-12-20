<script setup lang="ts">
// /contact (was main/contact*.html). The form renders at once; /api/v1/contact
// says whether it is enabled, the Turnstile site key and the timing-trap stamp.
// Validation, anti-spam and mail all happen server-side (submit_contact()).
import { computed, nextTick, reactive, ref } from 'vue'
import { fetchContactForm, sendContact, submitFailure } from '@/api/forms'
import FormField from '@/components/forms/FormField.vue'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { useTurnstile } from '@/composables/useTurnstile'
import { contactCopy } from '@/content/forms'
import { icon } from '@/utils/assets'
import '@/styles/pages/home.css'
import '@/styles/pages/contact.css'

const { lang } = useLang()
const copy = computed(() => contactCopy[lang.value])
const info = useApi(fetchContactForm)

const blank = () => ({ name: '', email: '', subject: '', message: '', companySite: '' })
const form = reactive(blank())
const fieldErrors = ref<string[]>([])
const alert = ref<'sent' | 'invalid' | 'turnstile' | 'disabled' | 'failed' | null>(null)
const sending = ref(false)

const disabled = computed(() => info.data.value?.enabled === false || alert.value === 'disabled')
const siteKey = computed(() => (disabled.value ? null : (info.data.value?.turnstileSiteKey ?? null)))
const turnstileEl = ref<HTMLElement | null>(null)
const turnstile = useTurnstile(turnstileEl, siteKey)

const alertEl = ref<HTMLElement | null>(null)
const invalid = (field: string) => fieldErrors.value.includes(field)

async function submit(): Promise<void> {
  if (sending.value) return
  sending.value = true
  try {
    await sendContact({ ...form, formTs: info.data.value?.formTs ?? null, turnstileToken: turnstile.token.value })
    Object.assign(form, blank())
    fieldErrors.value = []
    alert.value = 'sent'
    void info.refresh() // a fresh timing-trap stamp, like the Jinja redirect
  } catch (err) {
    const failure = submitFailure(err)
    fieldErrors.value = failure.kind === 'invalid' ? failure.fields : []
    alert.value = failure.kind === 'error' ? 'failed' : failure.kind
  } finally {
    sending.value = false
    turnstile.reset()
  }
  await nextTick()
  alertEl.value?.scrollIntoView({ block: 'nearest' })
}

usePageMeta(() => ({ title: copy.value.title, description: copy.value.description }))
</script>

<template>
  <section class="welcome-card">
    <div class="card-header contact-banner-title">
      <img :src="icon('email.svg')" class="icon" alt="" />
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> {{ copy.header }}
    </div>
    <div class="card-body">
      <div class="contact-banner-intro">{{ copy.intro }}</div>
    </div>

    <div ref="alertEl" aria-live="polite">
      <div v-if="alert === 'sent'" class="contact-alert contact-alert-success">{{ copy.sent }}</div>
      <div v-else-if="alert === 'invalid'" class="contact-alert contact-alert-error">{{ copy.invalid }}</div>
      <div v-else-if="alert === 'turnstile'" class="contact-alert contact-alert-error">{{ copy.turnstile }}</div>
      <div v-else-if="alert === 'failed'" class="contact-alert contact-alert-error">{{ copy.failed }}</div>
    </div>

    <div v-if="disabled" class="contact-alert contact-alert-error">{{ copy.disabled }}</div>
    <form v-else class="contact-form" novalidate @submit.prevent="submit">
      <div class="hp-field" aria-hidden="true">
        <label for="company_site">Company Site</label>
        <input id="company_site" v-model="form.companySite" type="text" name="company_site" tabindex="-1" autocomplete="off" />
      </div>

      <div class="form-row">
        <FormField id="name" :label="copy.name.label" :error="copy.name.error" :invalid="invalid('name')">
          <input id="name" v-model="form.name" type="text" name="name" :placeholder="copy.name.placeholder" autocomplete="name" />
        </FormField>
        <FormField id="email" :label="copy.email.label" :error="copy.email.error" :invalid="invalid('email')">
          <input id="email" v-model="form.email" type="email" name="email" :placeholder="copy.email.placeholder" autocomplete="email" />
        </FormField>
      </div>

      <FormField id="subject" :label="copy.subject.label" :error="copy.subject.error" :invalid="invalid('subject')">
        <input id="subject" v-model="form.subject" type="text" name="subject" :placeholder="copy.subject.placeholder" />
      </FormField>

      <FormField id="message" :label="copy.message.label" :error="copy.message.error" :invalid="invalid('message')">
        <textarea id="message" v-model="form.message" name="message" rows="7" :placeholder="copy.message.placeholder"></textarea>
      </FormField>

      <div v-if="siteKey" ref="turnstileEl" class="cf-turnstile"></div>

      <button type="submit" class="aero-btn" :disabled="sending">
        <img :src="icon('email.svg')" alt="" class="nav-icon" /> {{ copy.submit }}
      </button>
    </form>
  </section>
</template>
