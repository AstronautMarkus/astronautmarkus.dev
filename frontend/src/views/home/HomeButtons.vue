<script setup lang="ts">
// 88x31 buttons, old-web style, from backend/app/static/images/buttons/. The first
// is this site's own (app/scripts/make_buttons.py), with a snippet so other
// sites can link back; the rest come from the 88x31.nl archive.
import AppLink from '@/components/AppLink.vue'
import type { HomeCopy } from '@/content/home'
import { icon, staticUrl } from '@/utils/assets'

defineProps<{ copy: HomeCopy }>()

const OWN = 'https://astronautmarkus.dev/static/images/buttons/astronautmarkus.png'
const LINKBACK = `<a href="https://astronautmarkus.dev"><img src="${OWN}" width="88" height="31" alt="AstronautMarkus.Dev"></a>`

const buttons: { file: string; label: string; href: string | null }[] = [
  { file: 'astronautmarkus.png', label: 'AstronautMarkus.Dev', href: '/' },
  { file: 'debian.gif', label: 'Powered by Debian', href: 'https://www.debian.org/' },
  { file: 'apache.gif', label: 'Powered by Apache', href: 'https://httpd.apache.org/' },
  { file: 'linux-now.gif', label: 'Linux Now!', href: 'https://kernel.org/' },
  { file: 'mysql.gif', label: 'MySQL', href: 'https://www.mysql.com/' },
  { file: 'darwin.gif', label: 'Powered by Darwin', href: 'https://github.com/apple-oss-distributions/xnu' },
  { file: 'spotify.gif', label: 'My playlist on Spotify', href: 'https://open.spotify.com/playlist/03OXOTX3VQyHLpQMb0lVwW' },
  { file: 'coffee.gif', label: 'Fueled by coffee', href: null },
  { file: 'best-1024.gif', label: 'Best viewed at 1024x768', href: null },
]

const select = (event: Event) => (event.target as HTMLInputElement).select()
</script>

<template>
  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('share.svg')" alt="" class="nav-icon" />
      {{ copy.buttons.header }}
    </div>
    <div class="buttons-body">
      <div class="buttons-row">
        <template v-for="b in buttons" :key="b.file">
          <a
            v-if="b.href?.startsWith('http')"
            :href="b.href"
            :title="b.label"
            target="_blank"
            rel="noopener noreferrer"
            ><img :src="staticUrl(`images/buttons/${b.file}`)" width="88" height="31" :alt="b.label" class="button-88"
          /></a>
          <AppLink v-else-if="b.href" :to="b.href" :title="b.label"
            ><img :src="staticUrl(`images/buttons/${b.file}`)" width="88" height="31" :alt="b.label" class="button-88"
          /></AppLink>
          <img
            v-else
            :src="staticUrl(`images/buttons/${b.file}`)"
            width="88"
            height="31"
            :alt="b.label"
            class="button-88"
          />
        </template>
      </div>
      <label class="buttons-linkback">
        <span>{{ copy.buttons.linkback }}</span>
        <input type="text" readonly :value="LINKBACK" @click="select" />
      </label>
    </div>
  </section>
</template>
