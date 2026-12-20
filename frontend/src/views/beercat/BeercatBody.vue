<script setup lang="ts">
// The /beercat page in both languages: the text is in copy.ts.
import { computed } from 'vue'
import { useLang } from '@/composables/useLang'
import { icon } from '@/utils/assets'
import { copy, logo, photos, serviceIcons } from './copy'

const { lang } = useLang()
const t = computed(() => copy[lang.value])

const SITE = 'https://beercat.cl'
const EMAIL = 'contacto@beercat.cl'
const stack = ['Laravel', 'React', 'Node.js', 'AWS', 'Docker']
// The fake terminal in the intro; `kind` picks the colour.
const terminal = [
  { kind: 'cmd', text: 'ssh admin@gateway' },
  { kind: 'cmd', text: 'docker compose up -d' },
  { kind: 'ok', text: 'api      Started' },
  { kind: 'ok', text: 'worker   Started' },
  { kind: 'cmd', text: 'ping -c1 10.0.0.1' },
  { kind: 'out', text: '64 bytes from 10.0.0.1  time=0.42 ms' },
]
</script>

<template>
  <div class="beercat">
    <header class="beercat-hero">
      <div class="beercat-hero-text">
        <div class="beercat-kicker"><img :src="icon('beer.png')" alt=""> {{ t.hero.kicker }}</div>
        <h1 class="beercat-hero-title">
          {{ t.hero.before }}<span class="beercat-accent">{{ t.hero.accent }}</span>{{ t.hero.after }}
        </h1>
        <p class="beercat-hero-lead">{{ t.hero.lead }}</p>
        <div class="beercat-actions">
          <a :href="`${SITE}/#contacto`" target="_blank" rel="noopener noreferrer" class="beercat-btn beercat-btn-primary">
            <img :src="icon('rocket.svg')" alt=""> {{ t.hero.primary }}
          </a>
          <a :href="SITE" target="_blank" rel="noopener noreferrer" class="beercat-btn">
            <img :src="icon('external.svg')" alt=""> {{ t.hero.secondary }}
          </a>
        </div>
        <ul class="beercat-chips">
          <li v-for="chip in t.hero.chips" :key="chip"><img :src="icon('tick_circle_frame.svg')" alt=""> {{ chip }}</li>
        </ul>
      </div>
      <div class="beercat-hero-art" aria-hidden="true">
        <img :src="logo" alt="" class="beercat-hero-logo">
      </div>
    </header>

    <ul class="beercat-stats">
      <li v-for="stat in t.stats" :key="stat.value" class="beercat-stat">
        <strong>{{ stat.value }}</strong>
        <span>{{ stat.label }}</span>
      </li>
    </ul>

    <section class="welcome-card">
      <h2 class="card-header">
        <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> {{ t.about.title }}
      </h2>
      <div class="beercat-about">
        <div class="beercat-about-text">
          <p v-for="p in t.about.paragraphs" :key="p">{{ p }}</p>
        </div>
        <div class="beercat-term" aria-hidden="true">
          <div class="beercat-term-bar"><i></i><i></i><i></i> admin@beercat: ~</div>
          <div class="beercat-term-body">
            <div v-for="(line, i) in terminal" :key="i" :class="`beercat-term-line is-${line.kind}`" :style="{ '--i': i }">
              {{ line.text }}
            </div>
            <div class="beercat-term-line is-cmd" :style="{ '--i': terminal.length }"><span class="beercat-cursor"></span></div>
          </div>
        </div>
      </div>
    </section>

    <section class="welcome-card">
      <h2 class="card-header">
        <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> {{ t.services.title }}
      </h2>
      <div class="beercat-services">
        <article v-for="(service, i) in t.services.items" :key="service.title" class="beercat-service">
          <div class="beercat-service-icon"><img :src="icon(serviceIcons[i])" alt=""></div>
          <h3>{{ service.title }}</h3>
          <p>{{ service.desc }}</p>
          <ul>
            <li v-for="point in service.points" :key="point">{{ point }}</li>
          </ul>
        </article>
      </div>
    </section>

    <section class="welcome-card">
      <h2 class="card-header">
        <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> {{ t.action.title }}
      </h2>
      <p class="beercat-lead">{{ t.action.lead }}</p>
      <div class="beercat-gallery">
        <figure v-for="(item, i) in t.action.items" :key="item.kicker" class="beercat-shot">
          <img :src="photos[i]" :alt="item.alt" loading="lazy">
          <figcaption>
            <span>{{ item.kicker }}</span>
            {{ item.title }}
          </figcaption>
        </figure>
      </div>
    </section>

    <section class="welcome-card">
      <h2 class="card-header">
        <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> {{ t.process.title }}
      </h2>
      <ol class="beercat-steps">
        <li v-for="step in t.process.steps" :key="step.title" class="beercat-step">
          <h3>{{ step.title }}</h3>
          <p>{{ step.desc }}</p>
        </li>
      </ol>
    </section>

    <section class="welcome-card">
      <h2 class="card-header">
        <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> {{ t.why.title }}
      </h2>
      <div class="beercat-why">
        <div v-for="item in t.why.items" :key="item.label" class="beercat-why-item">
          <h3>{{ item.label }}</h3>
          <p>{{ item.text }}</p>
        </div>
      </div>
      <div class="beercat-stack">
        <span class="beercat-stack-label">{{ t.why.stack }}</span>
        <span v-for="tech in stack" :key="tech" class="beercat-pill">{{ tech }}</span>
      </div>
    </section>

    <section class="beercat-cta">
      <img :src="logo" alt="" class="beercat-cta-logo">
      <h2>{{ t.cta.title }}</h2>
      <p>{{ t.cta.text }}</p>
      <div class="beercat-actions">
        <a :href="`${SITE}/#contacto`" target="_blank" rel="noopener noreferrer" class="beercat-btn beercat-btn-primary">
          <img :src="icon('rocket.svg')" alt=""> {{ t.cta.primary }}
        </a>
        <a :href="`mailto:${EMAIL}`" class="beercat-btn">
          <img :src="icon('email.svg')" alt=""> {{ EMAIL }}
        </a>
      </div>
    </section>
  </div>
</template>
