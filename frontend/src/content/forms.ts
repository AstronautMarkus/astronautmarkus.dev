import type { Lang } from '@/api/types'

// Copy of the guest book and contact pages (templates/main/guestbook*.html,
// contact*.html). `failed` is new: the Jinja forms had no state for a request
// that never reached the server.

export interface FieldCopy {
  label: string
  placeholder: string
  error: string
}

export interface GuestbookCopy {
  title: string
  description: string
  header: string
  intro: string
  signed: string
  invalid: string
  failed: string
  name: FieldCopy
  message: FieldCopy
  submit: string
  entries: string
  empty: string
  prev: string
  next: string
}

export interface ContactCopy {
  title: string
  description: string
  header: string
  intro: string
  sent: string
  invalid: string
  turnstile: string
  disabled: string
  failed: string
  name: FieldCopy
  email: FieldCopy
  subject: FieldCopy
  message: FieldCopy
  submit: string
}

export const guestbookCopy: Record<Lang, GuestbookCopy> = {
  en: {
    title: 'Guest Book',
    description: 'Sign the guest book — leave a note, say hi, or share your thoughts on AstronautMarkus.dev.',
    header: 'Guest Book',
    intro:
      'Leave a note before you go — say hi, share your thoughts, or just let me know you stopped by. Entries are reviewed before they show up below.',
    signed: "Thanks for signing! Your entry will show up here once it's reviewed.",
    invalid: 'Please fill in your name and a message.',
    failed: 'Something went wrong. Please try again.',
    name: { label: 'Name', placeholder: 'Your name', error: 'Name is required.' },
    message: { label: 'Message', placeholder: 'Leave your mark…', error: 'Message cannot be empty.' },
    submit: 'Sign the Guest Book',
    entries: 'Entries',
    empty: 'No entries yet. Be the first to sign!',
    prev: 'Prev',
    next: 'Next',
  },
  es: {
    title: 'Libro de Visitas',
    description:
      'Firma el libro de visitas — deja una nota, saluda o comparte tus impresiones sobre AstronautMarkus.dev.',
    header: 'Libro de Visitas',
    intro:
      'Deja una nota antes de irte — saluda, comparte tus impresiones, o simplemente hazme saber que pasaste por aquí. Las entradas se revisan antes de publicarse abajo.',
    signed: '¡Gracias por firmar! Tu entrada aparecerá aquí una vez que sea revisada.',
    invalid: 'Por favor completa tu nombre y un mensaje.',
    failed: 'Algo salió mal. Por favor inténtalo de nuevo.',
    name: { label: 'Nombre', placeholder: 'Tu nombre', error: 'El nombre es obligatorio.' },
    message: { label: 'Mensaje', placeholder: 'Deja tu huella…', error: 'El mensaje no puede estar vacío.' },
    submit: 'Firmar el Libro de Visitas',
    entries: 'Entradas',
    empty: 'Aún no hay entradas. ¡Sé el primero en firmar!',
    prev: 'Ant.',
    next: 'Sig.',
  },
}

export const contactCopy: Record<Lang, ContactCopy> = {
  en: {
    title: 'Contact',
    description: 'Get in touch with Marcos Reyes — send a message about projects, collaboration, or anything else.',
    header: 'Contact Me',
    intro:
      "Got a question, a project idea, or just want to say hi? Fill in the form below and I'll get back to you as soon as I can.",
    sent: "Your message has been sent! I'll reply to you shortly.",
    invalid: 'Please fill in all required fields correctly.',
    turnstile: 'Security check failed. Please try again.',
    disabled: 'The contact form is temporarily disabled. Please check back later.',
    failed: 'Something went wrong. Please try again.',
    name: { label: 'Full Name', placeholder: 'Your name', error: 'Name is required.' },
    email: { label: 'Email Address', placeholder: 'you@example.com', error: 'A valid email address is required.' },
    subject: { label: 'Subject', placeholder: "What's this about?", error: 'Subject is required.' },
    message: { label: 'Message', placeholder: 'Your message…', error: 'Message cannot be empty.' },
    submit: 'Send Message',
  },
  es: {
    title: 'Contacto',
    description:
      'Ponte en contacto con Marcos Reyes — envíame un mensaje sobre proyectos, colaboraciones o lo que quieras.',
    header: 'Contáctame',
    intro:
      '¿Tienes una pregunta, una idea de proyecto o simplemente quieres saludar? Rellena el formulario y te responderé lo antes posible.',
    sent: '¡Tu mensaje fue enviado! Te responderé en breve.',
    invalid: 'Por favor completa todos los campos correctamente.',
    turnstile: 'La verificación de seguridad falló. Por favor inténtalo de nuevo.',
    disabled: 'El formulario de contacto está temporalmente desactivado. Por favor vuelve más tarde.',
    failed: 'Algo salió mal. Por favor inténtalo de nuevo.',
    name: { label: 'Nombre completo', placeholder: 'Tu nombre', error: 'El nombre es obligatorio.' },
    email: { label: 'Correo electrónico', placeholder: 'tu@ejemplo.com', error: 'Se requiere un correo válido.' },
    subject: { label: 'Asunto', placeholder: '¿De qué se trata?', error: 'El asunto es obligatorio.' },
    message: { label: 'Mensaje', placeholder: 'Tu mensaje…', error: 'El mensaje no puede estar vacío.' },
    submit: 'Enviar mensaje',
  },
}
