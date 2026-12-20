<script setup lang="ts">
// Converted from the old Jinja page (main/about_es.html); Spanish copy of the page.
import type { AboutData } from '@/api/types'
import GithubCard from '@/components/github/GithubCard.vue'
import GithubCardSkeleton from '@/components/github/GithubCardSkeleton.vue'
import { useCdn } from '@/composables/useCdn'
import { icon } from '@/utils/assets'
import AboutSystem from './AboutSystem.vue'
import OsJourney from './OsJourney.vue'
import TechStack from './TechStack.vue'

defineProps<{ data: AboutData | null }>()

const { cdn } = useCdn()
</script>

<template>
  <section class="about-card">
    <div class="about-card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Sobre Mí
    </div>
    <div class="about-card-body profile-body">
      <div class="profile-photo" :style="`background-image: url('${cdn('images/home/profile.jpg')}')`"></div>
      <div class="bio-text">
        <p>
          Mi nombre es <strong>Marcos Andrés Alberto Reyes Martínez</strong> — un poco largo para una tarjeta de
          presentación — así que uso "Markus". Es un nombre lo bastante común como para sentirme cómodo
          usándolo como identidad para mi presencia en línea. Soy un <strong>desarrollador de software
            full-cycle</strong> <img :src="icon('briefcase.svg')" alt="Desarrollador de Software"
            class="icon"> apasionado por construir aplicaciones web, móviles y de escritorio. Disfruto
          trabajar en proyectos que me desafíen a aprender nuevas tecnologías y mejorar mis habilidades.
        </p>
        <p>
          Trabajo en <strong>proyectos privados</strong> para clientes, construyendo <strong>CRM</strong>,
          <strong>ERP</strong> <img :src="icon('server_database.svg')"
            alt="Software de Negocios" class="icon">, y otro software de negocios. Es una experiencia
          gratificante, pero la parte más difícil es entender las <strong>necesidades del negocio</strong> y
          traducirlas en soluciones de software. Siempre estoy buscando nuevas oportunidades para colaborar en
          proyectos interesantes y contribuir a la <strong>comunidad de código abierto</strong>.
          <img :src="icon('open_source.svg')" alt="Código Abierto"
            class="icon">
        </p>
      </div>
    </div>
  </section>

  <AboutSystem :years-coding="data?.yearsCoding ?? null" />

  <GithubCard v-if="data?.github" :github="data.github" />
  <GithubCardSkeleton v-else-if="!data" />

  <section class="about-card" v-reveal>
    <div class="about-card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Stack Tecnológico
    </div>
    <TechStack :groups="data?.techStack ?? null" />
  </section>

  <section class="about-card" v-reveal>
    <div class="about-card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Cronología
    </div>
    <div class="about-card-body">
      <ul class="timeline">
        <li class="timeline-item">
          <div class="timeline-year">2026</div>
          <div class="timeline-text">
            <img :src="icon('briefcase.svg')" alt="Trabajando"
              class="icon"> <strong>Trabajando</strong> — Empecé a trabajar en un colegio — no el mismo
            colegio donde escribí ese script .vbs, por cierto — construyendo una <strong>plataforma CRM +
              SaaS de gestión escolar</strong>. También estoy trabajando en un proyecto personal, un
            <strong>SaaS para gestionar tiendas de e-commerce</strong> <img :src="icon('shop_network.svg')" alt="SaaS E-commerce"
              class="icon">.
          </div>
        </li>
        <li class="timeline-item">
          <div class="timeline-year">2025</div>
          <div class="timeline-text">
            <img :src="icon('medal_gold_blue.svg')" alt="Título Profesional"
              class="icon"> <strong>Título Profesional</strong> — Se espera que me titule con un grado en
            <strong>Ingeniería en Informática</strong>, con puntaje perfecto en mi proyecto de título. Jeje.
          </div>
        </li>
        <li class="timeline-item">
          <div class="timeline-year">2024</div>
          <div class="timeline-text">
            <img :src="icon('ecommerce_server.svg')"
              alt="Práctica Profesional" class="icon"> <strong>Práctica Profesional</strong> — Empecé a
            trabajar en proyectos reales, construyendo un <strong>ERP</strong> para gestionar tiendas de
            e-commerce e integrándolo con la <strong>API de MercadoLibre</strong>.
          </div>
        </li>
        <li class="timeline-item">
          <div class="timeline-year">2022</div>
          <div class="timeline-text">
            <img :src="icon('rocket.svg')" alt="Comencé una carrera"
              class="icon"> <strong>Comencé una carrera</strong> — empecé a construir software real para
            usuarios reales. <strong>Tengo un sueño.</strong>
          </div>
        </li>
        <li class="timeline-item">
          <div class="timeline-year">Antes</div>
          <div class="timeline-text">
            <img :src="icon('computer_error.svg')" alt="Primer Script"
              class="icon"> <strong>Escribí mi primer script .vbs</strong> — un simple script "troll" para
            apagar los computadores con Windows de mi colegio. Me prohibieron usar los computadores del
            colegio, jaja.
          </div>
        </li>
      </ul>
    </div>
  </section>

  <section class="about-card">
    <div class="about-card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Datos Curiosos
    </div>
    <div class="about-card-body">
      <OsJourney />
      <div class="facts-grid">
      <div class="fact-item">
        <span class="fact-label">Prohibido de los Computadores del Colegio... y después admin</span>
        En la básica, me prohibieron usar los computadores del colegio por escribir un simple script .vbs que los apagaba. Ahora soy el <strong>administrador</strong> de la red y los servidores del colegio <img :src="icon('administrator.svg')" alt="Administrador" class="icon"> — y soy yo quien prohíbe a los estudiantes que intentan hackear los computadores del colegio. <img :src="icon('prohibition_button.svg')" alt="Prohibido" class="icon">
      </div>
      <div class="fact-item">
        <span class="fact-label">Chao Windows, Hola Unix</span>
        En 2024, a mitad de la carrera, después de una situación tensa y un primer intento fallido con <strong>Ubuntu</strong> <img :src="icon('ubuntu.png')" alt="Ubuntu" class="icon">, le di otra oportunidad — pero esta vez con más cabeza. El cambio fue radical: la optimización, la experiencia, todo. Estaba aprendiendo de todo — la terminal, los comandos, el sistema de archivos, la filosofía detrás. Finalmente entendí qué es realmente un <strong>kernel</strong>, qué es <strong>Unix</strong>, la diferencia entre <strong>Linux</strong> y <strong>Windows NT</strong>, qué significa <strong>GNU/Linux</strong>, y más. Estaba aprendiendo, y me encantaba. Finalmente estaba libre de las cadenas de Windows, y listo para abrazar el poder de Unix. <img :src="icon('download_for_linux.svg')" alt="Abrazando Unix" class="icon">
      </div>
      <div class="fact-item">
        <span class="fact-label">Después Linux, Ahora Darwin</span> <strong>Linux</strong> <img :src="icon('linux.svg')" alt="Linux" class="icon"> es único, genial y poderoso, pero quería probar algo nuevo, algo diferente. La filosofía importa, pero en el trabajo también hay que hacer las cosas, así que decidí comprarme un Intel <strong>MacBook Air 2017</strong>, el A1466 <img :src="icon('apple.svg')" alt="Apple" class="icon"> — y quedé impresionado: la experiencia, la optimización, el rendimiento, la batería, todo. Después me compré un <strong>Mac Mini M1</strong>, y quedé impresionado de nuevo: la experiencia, la optimización, el rendimiento, la eficiencia energética, todo. Finalmente, me compré un <strong>MacBook Neo</strong>, el "iPhone" de los laptops, y quedé impresionado otra vez. Para el día a día, definitivamente elegiría un Mac; no hay nada mejor para trabajar. Pero para el verdadero yo — el sysadmin, el hacker, el tinkerer, el que ama explorar y aprender — Linux sigue siendo mi primer amor. Siempre voy a tener un lugar especial en mi corazón tanto para Linux como para Darwin. Por cierto, ¿quién diablos es ese tipo "Windows"?
      </div>
      <div class="fact-item">
        <span class="fact-label">Siempre Aprendiendo</span>
        "Hay conocimiento que no es poder" - Ralph Waldo Emerson. Siempre estoy aprendiendo, siempre explorando, siempre toqueteando cosas. Soy un aprendiz de por vida, y nunca voy a dejar de aprender. Soy un hacker, un tinkerer, un sysadmin, un desarrollador, un estudiante, un profesor, un mentor, un amigo, un ser humano. Soy Markus. AstronautMarkusDev. <img :src="icon('brain.svg')" alt="Siempre Aprendiendo" class="icon"> <br><br>La vida es difícil, pero es hermosa. Sé fuerte, sé amable, sé humilde, sé honesto, sé valiente, sé curioso, sé creativo, sé apasionado, sé paciente, sé persistente, sé resiliente, sé recursivo, sé respetuoso, sé responsable, sé consciente de ti mismo, sé autodisciplinado, sé automotivado, sé autosuficiente, sé desprendido, sé empático, sé compasivo, sé generoso, sé agradecido, sé feliz, sé saludable, sé humilde, sé amable, sé cariñoso, sé consciente, sé optimista, sé positivo, sé proactivo, sé productivo, sé decidido, sé resiliente, sé recursivo, sé respetuoso, sé responsable, y lo más importante... sé tú mismo.
      </div>
      </div>
    </div>
  </section>
</template>
