import { createApp } from 'vue'
import App from './App.vue'
import { vReveal } from './directives/reveal'
import { i18n } from './i18n'
import { router } from './router'
import './styles/tokens.css'
import './styles/styles.css'
import './styles/image-modal.css'
import './styles/skeleton.css'
import './styles/app.css'

document.documentElement.lang = i18n.global.locale.value

createApp(App).use(i18n).use(router).directive('reveal', vReveal).mount('#app')
