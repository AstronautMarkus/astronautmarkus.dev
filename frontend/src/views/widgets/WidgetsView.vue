<script setup lang="ts">
// /widgets (was main/widgets.html): the live SVG cards and their embed code.
import { computed } from 'vue'
import { fetchWidgets } from '@/api/pages'
import LoadState from '@/components/LoadState.vue'
import { SkeletonBlock, SkeletonLine } from '@/components/skeleton'
import { useApi } from '@/composables/useApi'
import { useLang } from '@/composables/useLang'
import { usePageMeta } from '@/composables/usePageMeta'
import { icon } from '@/utils/assets'
import '@/styles/pages/home.css'
import '@/styles/pages/widgets.css'
import WidgetSnippets from './WidgetSnippets.vue'

const { lang } = useLang()
const es = computed(() => lang.value === 'es')
const widgets = useApi(fetchWidgets)

usePageMeta(() => ({
  title: 'Widgets',
  description: es.value
    ? 'Tarjetas SVG en vivo con datos de AstronautMarkus.Dev para pegar en un README de GitHub o cualquier web.'
    : 'Live SVG cards with AstronautMarkus.Dev data to drop into a GitHub README or any web page.',
}))
</script>

<template>
  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> Widgets
    </div>
    <div class="widget-body">
      <p v-if="es">
        Tarjetas SVG que se generan en vivo con los datos de este sitio. Pégalas en un README de GitHub, en tu firma de
        un foro o en cualquier página que acepte imágenes. Tienen un estilo neutro que cambia solo entre claro y oscuro
        según el visitante, y se actualizan más o menos cada una hora.
      </p>
      <p v-else>
        SVG cards generated live from this site's data. Drop them into a GitHub README, a forum signature or any page
        that accepts images. They use a neutral style that switches between light and dark to match the viewer, and
        refresh about once an hour.
      </p>
    </div>
  </section>

  <LoadState :state="widgets">
    <template #skeleton>
      <section v-for="n in 3" :key="n" class="welcome-card" aria-hidden="true">
        <div class="card-header"><SkeletonLine width="35%" /></div>
        <div class="widget-body">
          <SkeletonBlock height="120px" />
          <SkeletonLine width="20%" />
          <SkeletonBlock height="48px" />
        </div>
      </section>
    </template>
    <template #default="{ data }">
      <section v-for="card in data.cards" :key="card.img" class="welcome-card">
        <div class="card-header">
          <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" /> {{ card.label }}
        </div>
        <WidgetSnippets :card="card" />
      </section>

      <section v-if="data.projects.length" class="welcome-card">
        <div class="card-header">
          <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" />
          {{ es ? 'Proyectos del portafolio' : 'Portfolio projects' }}
        </div>
        <details v-for="project in data.projects" :key="project.img" class="widget-project">
          <summary>{{ project.label }}</summary>
          <WidgetSnippets :card="project" />
        </details>
      </section>

      <section class="welcome-card">
        <div class="card-header">
          <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon" />
          {{ es ? 'Contador de visitas' : 'Visitor counter' }}
        </div>
        <WidgetSnippets :card="data.counter" />
      </section>
    </template>
  </LoadState>
</template>
