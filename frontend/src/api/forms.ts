import { ApiError, api } from './client'
import type { ContactFormInfo, GuestbookPage } from './types'

export const fetchGuestbook = (page: number, signal?: AbortSignal) =>
  api.get<GuestbookPage>('/guestbook', { page: page > 1 ? page : undefined }, signal)

export interface GuestbookSignature {
  name: string
  message: string
  /** honeypot: real visitors never see or fill it */
  companySite: string
  formTs: number | null
}

export const signGuestbook = (body: GuestbookSignature) => api.post<{ ok: true }>('/guestbook', body)

export const fetchContactForm = (signal?: AbortSignal) => api.get<ContactFormInfo>('/contact', undefined, signal)

export interface ContactMessage {
  name: string
  email: string
  subject: string
  message: string
  companySite: string
  formTs: number | null
  turnstileToken: string
}

export const sendContact = (body: ContactMessage) => api.post<{ ok: true }>('/contact', body)

/** What a failed form submit means for the page. */
export type SubmitFailure =
  | { kind: 'invalid'; fields: string[] }
  | { kind: 'turnstile' }
  | { kind: 'disabled' }
  | { kind: 'error'; message: string }

export function submitFailure(err: unknown): SubmitFailure {
  if (err instanceof ApiError) {
    const fields = err.body?.fields
    if (err.status === 422 && Array.isArray(fields)) return { kind: 'invalid', fields: fields.map(String) }
    if (err.status === 400 && err.body?.reason === 'turnstile') return { kind: 'turnstile' }
    if (err.status === 503) return { kind: 'disabled' }
  }
  return { kind: 'error', message: err instanceof Error ? err.message : String(err) }
}
