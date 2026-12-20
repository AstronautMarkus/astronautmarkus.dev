<script setup lang="ts">
// OS journey strip at the top of Fun Facts (was _about_os_journey.html): a packet
// runs Windows -> Ubuntu -> Linux -> Darwin and lights each stop (about_me.css).
import { computed } from 'vue'
import { useLang } from '@/composables/useLang'
import { icon } from '@/utils/assets'

const { lang } = useLang()
const es = computed(() => lang.value === 'es')
const stops = computed(() => [
  { name: 'Windows', icon: 'computer_error.svg', note: es.value ? 'Donde empezó: un .vbs y un baneo' : 'Where it started: one .vbs and a ban' },
  { name: 'Ubuntu', icon: 'ubuntu.png', note: es.value ? 'Primer intento, 2024. Falló.' : 'First attempt, 2024. It failed.' },
  { name: 'Linux', icon: 'linux.svg', note: es.value ? 'Segundo intento: ahí todo cuadró' : 'Second try: it all clicked' },
  { name: 'Darwin', icon: 'apple.svg', note: 'Air 2017, Mac Mini M1, MacBook Neo' },
])
</script>

<template>
  <ol class="os-journey" :aria-label="es ? 'Mi camino por los sistemas operativos' : 'My operating system journey'">
    <li v-for="stop in stops" :key="stop.name">
      <span class="os-node"><img :src="icon(stop.icon)" alt="" class="icon" />{{ stop.name }}</span>
      <span class="os-note">{{ stop.note }}</span>
    </li>
  </ol>
</template>
