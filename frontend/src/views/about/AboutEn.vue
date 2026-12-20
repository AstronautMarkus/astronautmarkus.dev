<script setup lang="ts">
// Converted from the old Jinja page (main/about.html); English copy of the page.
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
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> About Me
    </div>
    <div class="about-card-body profile-body">
      <div class="profile-photo" :style="`background-image: url('${cdn('images/home/profile.jpg')}')`"></div>
      <div class="bio-text">
        <p>
          My name is <strong>Marcos Andrés Alberto Reyes Martínez</strong> — a bit too long to fit on a business
          card — so I go by "Markus". It's a common enough name that I feel comfortable using it as a handle for
          my online presence. I am a <strong>full-cycle software developer</strong> <img :src="icon('briefcase.svg')" alt="Software Developer"
            class="icon"> with a passion for building web, mobile, and desktop applications. I enjoy working on
          projects that challenge me to learn new technologies and improve my skills.
        </p>
        <p>
          I work on <strong>private projects</strong> for clients, building <strong>CRM</strong>,
          <strong>ERP</strong> <img :src="icon('server_database.svg')" alt="Business Software"
            class="icon">, and other business software. It's a rewarding experience, but the hardest part is
          understanding the <strong>business needs</strong> and translating them into software solutions. I am
          always looking for new opportunities to collaborate on interesting projects and contribute to the
          <strong>open-source community</strong>.
          <img :src="icon('open_source.svg')" alt="Open Source"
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
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Tech Stack
    </div>
    <TechStack :groups="data?.techStack ?? null" />
  </section>

  <section class="about-card" v-reveal>
    <div class="about-card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Timeline
    </div>
    <div class="about-card-body">
      <ul class="timeline">
        <li class="timeline-item">
          <div class="timeline-year">2026</div>
          <div class="timeline-text">
            <img :src="icon('briefcase.svg')" alt="Working"
              class="icon"> <strong>Working</strong> — I started working at a school — not the same one where
            I wrote that .vbs script, by the way — building a <strong>CRM + SaaS school management
              platform</strong>. I'm also working on a personal project, a <strong>SaaS for managing
              e-commerce stores</strong> <img :src="icon('shop_network.svg')" alt="E-commerce SaaS"
              class="icon">.
          </div>
        </li>
        <li class="timeline-item">
          <div class="timeline-year">2025</div>
          <div class="timeline-text">
            <img :src="icon('medal_gold_blue.svg')" alt="Career Degree"
              class="icon"> <strong>Career Degree</strong> — Expected to graduate with a degree in
            <strong>Computer Science</strong>, with a perfect score on my final software project. Hehe.
          </div>
        </li>
        <li class="timeline-item">
          <div class="timeline-year">2024</div>
          <div class="timeline-text">
            <img :src="icon('ecommerce_server.svg')"
              alt="Professional Practice" class="icon"> <strong>Professional Practice</strong> — I started
            working on real-world projects, building an <strong>ERP</strong> to manage e-commerce stores and
            integrating with the <strong>MercadoLibre API</strong>.
          </div>
        </li>
        <li class="timeline-item">
          <div class="timeline-year">2022</div>
          <div class="timeline-text">
            <img :src="icon('rocket.svg')" alt="Started a career"
              class="icon"> <strong>Started a career</strong> — started building real software for real
            users. <strong>I have a dream.</strong>
          </div>
        </li>
        <li class="timeline-item">
          <div class="timeline-year">Early</div>
          <div class="timeline-text">
            <img :src="icon('computer_error.svg')" alt="First Script"
              class="icon"> <strong>I wrote my first .vbs script</strong> — a simple "troll" script to shut
            down the Windows computers at my school. I got banned from using the school computers, lmao.
          </div>
        </li>
      </ul>
    </div>
  </section>

  <section class="about-card">
    <div class="about-card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Fun Facts
    </div>
    <div class="about-card-body">
      <OsJourney />
      <div class="facts-grid">
      <div class="fact-item">
        <span class="fact-label">Banned from School Computers... then admin</span>
        In primary school, I was banned from using the school computers for writing a simple .vbs script that shut them down. Now I'm the <strong>admin</strong> of the school's network and servers <img :src="icon('administrator.svg')" alt="Administrator" class="icon"> — and I'm the one banning students who try to hack the school computers. <img :src="icon('prohibition_button.svg')" alt="Prohibition Button" class="icon">
      </div>
      <div class="fact-item">
        <span class="fact-label">Bye bye Windows, Hello Unix</span>
        In 2024, midway through my degree, after a tense situation and a failed first attempt with <strong>Ubuntu</strong> <img :src="icon('ubuntu.png')" alt="Ubuntu" class="icon">, I gave it another shot — but this time with more thought. The change was radical: the optimization, the experience, everything. I was learning it all — the terminal, commands, the filesystem, the philosophy behind it. I finally understood what a <strong>kernel</strong> really is, what <strong>Unix</strong> is, the difference between <strong>Linux</strong> and <strong>Windows NT</strong>, what <strong>GNU/Linux</strong> means, and more. I was learning, and I was loving it. I was finally free from the chains of Windows, and I was ready to embrace the power of Unix. <img :src="icon('download_for_linux.svg')" alt="Embrace Unix" class="icon">
      </div>
      <div class="fact-item">
        <span class="fact-label">Then Linux, Now Darwin</span> <strong>Linux</strong> <img :src="icon('linux.svg')" alt="Linux" class="icon"> is unique, great, and powerful, but I wanted to try something new, something different. Philosophy matters, but you also need to get things done at work, so I decided to buy an Intel <strong>MacBook Air 2017</strong>, the A1466 <img :src="icon('apple.svg')" alt="Apple" class="icon"> — and I was amazed: the experience, the optimization, the performance, the battery life, everything. Then I bought a <strong>Mac Mini M1</strong>, and I was amazed again: the experience, the optimization, the performance, the energy efficiency, everything. Finally, I bought a <strong>MacBook Neo</strong>, the "iPhone" of laptops, and I was amazed all over again. For day-to-day use, I'd definitely go with a Mac; it's second to none for work. But for the real me — the sysadmin, the hacker, the tinkerer, the one who loves to explore and learn — Linux is still my first love. I'll always have a special place in my heart for both Linux and Darwin. By the way, who the hell is this "Windows" guy?
      </div>
      <div class="fact-item">
        <span class="fact-label">Always Learning</span>
        "There is knowledge that is not power" - Ralph Waldo Emerson. I am always learning, always exploring, always tinkering. I am a lifelong learner, and I will never stop learning. I am a hacker, a tinkerer, a sysadmin, a developer, a student, a teacher, a mentor, a friend, a human being. I am <strong>Markus</strong>. <strong>AstronautMarkusDev</strong>. <img :src="icon('brain.svg')" alt="Always Learning" class="icon"> <br><br>Life is hard, but it is beautiful. Be strong, be kind, be humble, be honest, be brave, be curious, be creative, be passionate, be patient, be persistent, be resilient, be resourceful, be respectful, be responsible, be self-aware, be self-disciplined, be self-motivated, be self-reliant, be self-sufficient, be selfless, be empathetic, be compassionate, be generous, be grateful, be happy, be healthy, be humble, be kind, be loving, be mindful, be optimistic, be positive, be proactive, be productive, be purposeful, be resilient, be resourceful, be respectful, be responsible, and most importantly... be yourself.
      </div>
      </div>
    </div>
  </section>
</template>
