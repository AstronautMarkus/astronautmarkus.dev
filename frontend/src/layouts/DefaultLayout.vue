<script setup lang="ts">
// The site shell, a copy of backend/app/templates/base/base.html: top strip,
// banner, main nav, explore sidebar, content, projects sidebar and footer.
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import type { Lang } from '@/api/types'
import AppLink from '@/components/AppLink.vue'
import ImageModal from '@/components/layout/ImageModal.vue'
import NavProgress from '@/components/layout/NavProgress.vue'
import NavDropdown from '@/components/layout/NavDropdown.vue'
import PinupWidget from '@/components/layout/PinupWidget.vue'
import PspWidget from '@/components/layout/PspWidget.vue'
import { useLang } from '@/composables/useLang'
import { useSite } from '@/composables/useSite'
import { pageLeft } from '@/router/pageTransition'
import { icon, staticUrl } from '@/utils/assets'

const route = useRoute()
const site = useSite()
const { lang, setLang } = useLang()

const SPOTIFY_PLAYLIST = 'https://open.spotify.com/playlist/03OXOTX3VQyHLpQMb0lVwW?si=86cf5a71ca834d83'

const mainNav = [
  { section: 'home', to: '/', icon: 'house.svg', label: 'nav.home' },
  { section: 'about', to: '/about-me', icon: 'vcard.svg', label: 'nav.about' },
  { section: 'portfolio', to: '/portfolio/', icon: 'briefcase.svg', label: 'nav.portfolio' },
  { section: 'gallery', to: '/gallery/', icon: 'photos.svg', label: 'nav.gallery' },
  { section: 'blog', to: '/blog/', icon: 'newspaper.svg', label: 'nav.blog' },
  { section: 'contact', to: '/contact', icon: 'email.svg', label: 'nav.contact' },
] as const

const extras = [
  { to: '/extras/pdf-generator', icon: 'page_white_acrobat.svg', label: 'nav.pdf' },
  { to: '/extras/qr-generator', icon: 'qr.svg', label: 'nav.qr' },
  { to: '/widgets', icon: 'share.svg', label: 'nav.widgets' },
] as const

const rssUrl = computed(() => (lang.value === 'es' ? '/blog/rss.xml?lang=es' : '/blog/rss.xml'))

const explore = computed(() => [
  { to: '/', icon: 'house.svg', label: 'nav.home' },
  { to: '/news', icon: 'newspaper.svg', label: 'nav.news' },
  ...(site.data.value?.cvUrl
    ? [{ to: site.data.value.cvUrl, icon: 'page_white_acrobat.svg', label: 'nav.cv' }]
    : []),
  { to: '/homelab', icon: 'servers.svg', label: 'nav.homelab' },
  { to: '/setup', icon: 'monitor.svg', label: 'nav.setup' },
  { to: '/videos/', icon: 'rocket.svg', label: 'nav.videos' },
  { to: '/guestbook', icon: 'book_open.svg', label: 'nav.guestbook' },
  { to: '/agustin', icon: 'paw.svg', label: 'nav.agustin' },
])

const languages: { code: Lang; label: string; flag: string }[] = [
  { code: 'en', label: 'English', flag: 'flag_usa.png' },
  { code: 'es', label: 'Español', flag: 'flag_chile.png' },
]

// The reader look follows the page on screen, not the route: during the
// out-in transition the old page keeps its own padding and type size.
const readerPane = ref(Boolean(route.meta.reader))
const onPageEnter = (): void => {
  readerPane.value = Boolean(route.meta.reader)
}

// Explore menu sounds: on by default, the choice kept across reloads.
const readSoundOn = (): boolean => {
  try {
    return localStorage.getItem('sound') !== 'off'
  } catch {
    return true // storage blocked (cookies off): keep the default
  }
}
const soundOn = ref(readSoundOn())
watch(soundOn, (on) => {
  try {
    localStorage.setItem('sound', on ? 'on' : 'off')
  } catch {}
})
const sfx = (file: string): void => {
  if (!soundOn.value) return
  const audio = new Audio(staticUrl(`sounds/${file}`))
  audio.volume = 0.3
  // browsers block audio until the first click or key press: a hover before that stays silent
  audio.play().catch(() => {})
}
// Delegated, so the Extras toggle inside NavDropdown and its links sound too.
const onMenuHover = (event: MouseEvent): void => {
  const link = (event.target as Element).closest('a')
  if (link && !link.contains(event.relatedTarget as Node | null)) sfx('12.mp3')
}
const onMenuClick = (event: MouseEvent): void => {
  if ((event.target as Element).closest('a')) sfx('13.mp3')
}

const year = computed(() => site.data.value?.year ?? new Date().getFullYear())

</script>

<template>
  <div class="site">
    <div class="topbar">
      <span class="topbar-greeting">{{ $t('layout.motto') }}</span>
      <span class="topbar-langs">
        <!-- the href still works without JS: Flask's /lang/<code> sets the cookie and comes back -->
        <a
          v-for="l in languages"
          :key="l.code"
          :href="`/lang/${l.code}?next=${encodeURIComponent(route.fullPath)}`"
          :class="{ active: lang === l.code }"
          :aria-current="lang === l.code ? 'true' : undefined"
          @click.prevent="setLang(l.code)"
          ><img :src="icon(l.flag)" alt="" class="icon" />{{ l.label }}</a
        >
      </span>
    </div>

    <header class="masthead">
      <AppLink class="logo-area" to="/">
        <span class="logo-title">AstronautMarkus<span class="logo-tld">.Dev</span></span>
        <span class="logo-subtitle"
          ><img :src="staticUrl('images/masthead/tux.webp')" class="logo-mascot" alt="" width="51" height="44" />Endless
          Seeker<img :src="staticUrl('images/masthead/murasa.webp')" class="logo-mascot" alt="" width="33" height="44"
        /></span>
      </AppLink>
      <PspWidget />
    </header>

    <nav class="main-nav" :aria-label="$t('layout.mainNav')" @mouseover="onMenuHover" @click="onMenuClick">
      <AppLink
        v-for="item in mainNav"
        :key="item.section"
        :to="item.to"
        :aria-current="route.meta.section === item.section ? 'page' : undefined"
        ><img :src="icon(item.icon)" alt="" class="nav-icon" />{{ $t(item.label) }}</AppLink
      >
      <NavDropdown :label="$t('nav.extras')" :icon="icon('toolbox.svg')">
        <AppLink v-for="item in extras" :key="item.to" :to="item.to"
          ><img :src="icon(item.icon)" alt="" class="nav-icon" />{{ $t(item.label) }}</AppLink
        >
      </NavDropdown>
    </nav>

    <div class="layout">
      <aside class="sidebar" :aria-label="$t('layout.explore')">
        <div class="panel-box">
          <div class="panel-header">
            <img :src="icon('shop_network.svg')" alt="" class="nav-icon" />{{ $t('layout.explore') }}
          </div>
          <ul class="menu-list" @mouseover="onMenuHover" @click="onMenuClick">
            <li v-for="item in explore" :key="item.to">
              <AppLink :to="item.to"><img :src="icon(item.icon)" alt="" class="nav-icon" />{{ $t(item.label) }}</AppLink>
            </li>
            <li>
              <a :href="rssUrl" type="application/rss+xml"
                ><img :src="icon('rss.svg')" alt="" class="nav-icon" />{{ $t('nav.rss') }}</a
              >
            </li>
          </ul>
        </div>

        <a
          :href="SPOTIFY_PLAYLIST"
          target="_blank"
          rel="noopener"
          class="announcement-link"
          :title="$t('layout.playlist')"
          ><img :src="staticUrl('images/announces/announce.png')" class="announcement-image" :alt="$t('layout.playlist')"
        /></a>

        <img
          :src="site.data.value?.visitorCounterUrl ?? '/visitor-counter'"
          class="visitor-counter"
          :alt="$t('layout.visitorCounter')"
        />

        <img :src="staticUrl('images/announces/agustin.webp')" class="agustin-image" alt="Agustín" />

        <div class="sidebar-objects" aria-hidden="true">
          <img :src="staticUrl('images/desk/ps2-fat.webp')" alt="" width="150" height="183" loading="lazy" />
        </div>

        <button type="button" class="sound-button" @mouseenter="sfx('12.mp3')" @click="soundOn = !soundOn; sfx('13.mp3')">
          <img :src="icon(soundOn ? 'sound.svg' : 'sound_mute.svg')" alt="" class="nav-icon" />{{
            $t(soundOn ? 'layout.soundOn' : 'layout.soundOff')
          }}
        </button>
      </aside>

      <main id="main" class="main-content" :class="{ 'main-content--reader': readerPane }">
        <!-- keyed by path: a new page animates, a query or hash change does not -->
        <RouterView v-slot="{ Component, route: viewRoute }">
          <Transition name="page" mode="out-in" @before-enter="onPageEnter" @after-leave="pageLeft">
            <div :key="viewRoute.path" class="page-view"><component :is="Component" /></div>
          </Transition>
        </RouterView>
      </main>

      <aside class="sidebar-right" :aria-label="$t('layout.projects')">
        <div class="panel-box">
          <div class="panel-header"><img :src="icon('beer.png')" alt="" class="nav-icon" />BeerCat</div>
          <div class="spotlight-content">
            <div class="spotlight-img"></div>
            <div>
              {{ $t('layout.beercat.before') }}<AppLink to="/beercat">{{ $t('layout.beercat.page') }}</AppLink
              >{{ $t('layout.beercat.middle') }}<a href="https://beercat.cl" target="_blank">{{
                $t('layout.beercat.site')
              }}</a
              >{{ $t('layout.beercat.after') }}
            </div>
          </div>
        </div>

        <div class="panel-box">
          <div class="panel-header"><img :src="icon('medal_award_gold.svg')" alt="" class="nav-icon" />Shiro LQ</div>
          <div class="spotlight-content">
            <div class="spotlight-img spotlight-img--shiro"></div>
            <div><a href="https://shiro.astronautmarkus.dev" target="_blank">https://shiro.astronautmarkus.dev</a></div>
          </div>
        </div>

        <PinupWidget />

        <div class="sidebar-objects" aria-hidden="true">
          <img :src="staticUrl('images/desk/crt-monitor.webp')" alt="" width="120" height="127" loading="lazy" />
          <img :src="staticUrl('images/desk/hp-server.webp')" alt="" width="72" height="100" loading="lazy" />
        </div>
      </aside>
    </div>

    <footer class="site-footer">
      <span>&copy;2024 - {{ year }} AstronautMarkus.Dev - {{ $t('layout.rights') }}</span>
      <span
        >{{ $t('layout.poweredBy') }}: <a href="https://vuejs.org/" target="_blank">Vue</a>,
        <a href="https://flask.palletsprojects.com/" target="_blank">Flask</a>,
        <a href="https://caddyserver.com/" target="_blank">Caddy</a>,
        <a href="https://httpd.apache.org/" target="_blank">Apache2</a>,
        <a href="https://aws.amazon.com/" target="_blank">AWS</a>,
        <a href="https://www.debian.org/" target="_blank">Debian 13</a></span
      >
    </footer>
  </div>

  <ImageModal />
  <NavProgress />
</template>
