<script setup lang="ts">
// Converted from the old Jinja page (main/beercat.html); English copy of the page.
import { icon, staticUrl } from '@/utils/assets'
</script>

<template>
  <div class="beercat-hero-wrap">
    <img :src="staticUrl('images/announces/beercat-banner.png')" class="beercat-hero-img" alt="BeerCat">
    <div class="beercat-hero-overlay">
      <div class="beercat-hero-title">BeerCat — Informática</div>
      <div class="beercat-hero-tagline">"Tecnología que impulsa tu empresa hacia adelante"</div>
    </div>
    <a href="https://www.beercat.cl" target="_blank" rel="noopener noreferrer" class="beercat-hero-external">
      <img :src="icon('rocket.svg')" class="icon" alt="">
      beercat.cl
    </a>
  </div>

  <section class="welcome-card">
    <div class="card-header beercat-intro-title">
      <img :src="icon('beer.png')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> What is BeerCat?
    </div>
    <div class="card-body">
      <div class="beercat-intro-text">
        <p>
          BeerCat (Informática BeerCat) is my own IT services company, based in Chile. It started in 2025 as
          Reyes&amp;Friends, building custom software for local clients, and in 2026 became Informática
          BeerCat — offering the same quality of service to businesses of any size, without the complications.
        </p>
        <p>
          No two clients get the same cookie-cutter solution — every project is scoped, quoted in writing,
          and built around what the business actually needs.
        </p>
      </div>
    </div>
  </section>

  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Services
    </div>
    <div class="card-body">
      <div class="beercat-services-grid">
        <div class="beercat-service-item">
          <img :src="icon('wrench.svg')" class="beercat-service-icon" alt="">
          <div>
            <div class="beercat-service-title">Technical Support</div>
            <div class="beercat-service-desc">Remote and on-site assistance, with 24/7 availability for remote support.</div>
          </div>
        </div>
        <div class="beercat-service-item">
          <img :src="icon('open_source.svg')" class="beercat-service-icon" alt="">
          <div>
            <div class="beercat-service-title">Web &amp; Software Development</div>
            <div class="beercat-service-desc">Custom applications, e-commerce, and integrations built to spec.</div>
          </div>
        </div>
        <div class="beercat-service-item">
          <img :src="icon('servers.svg')" class="beercat-service-icon" alt="">
          <div>
            <div class="beercat-service-title">Networks &amp; Connectivity</div>
            <div class="beercat-service-desc">LAN/WiFi infrastructure and security systems, set up right.</div>
          </div>
        </div>
        <div class="beercat-service-item">
          <img :src="icon('timeline.svg')" class="beercat-service-icon" alt="">
          <div>
            <div class="beercat-service-title">Software Migration</div>
            <div class="beercat-service-desc">Converting legacy desktop apps into modern, maintainable web solutions.</div>
          </div>
        </div>
        <div class="beercat-service-item">
          <img :src="icon('brain.svg')" class="beercat-service-icon" alt="">
          <div>
            <div class="beercat-service-title">AI Solutions</div>
            <div class="beercat-service-desc">Automation, predictive analytics, and chatbots for real workflows.</div>
          </div>
        </div>
        <div class="beercat-service-item">
          <img :src="icon('ecommerce_server.svg')" class="beercat-service-icon" alt="">
          <div>
            <div class="beercat-service-title">Cloud Services</div>
            <div class="beercat-service-desc">AWS migration and ongoing infrastructure management.</div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Why BeerCat?
    </div>
    <div class="card-body">
      <div class="beercat-facts-grid">
        <div class="beercat-fact-item">
          <span class="beercat-fact-label">Custom-built</span>
          "Nunca realizamos lo mismo dos veces" — every project is unique and gets its own solution.
        </div>
        <div class="beercat-fact-item">
          <span class="beercat-fact-label">No fine print</span>
          A clear, written quote before any work starts — no complicated contracts.
        </div>
        <div class="beercat-fact-item">
          <span class="beercat-fact-label">National coverage</span>
          On-site support in the Santiago Metropolitan Region, remote support nationwide at no extra cost.
        </div>
        <div class="beercat-fact-item">
          <span class="beercat-fact-label">Built for the cloud</span>
          Flexibility, scalability, and security baked into every cloud migration.
        </div>
      </div>
      <div class="beercat-tag-list">
        <span class="beercat-tag">Laravel</span> <span class="beercat-tag">React</span> <span class="beercat-tag">Node.js</span> <span class="beercat-tag">AWS</span> <span class="beercat-tag">Docker</span>
      </div>
    </div>
  </section>

  <section class="welcome-card">
    <div class="card-header">
      <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Get in Touch
    </div>
    <div class="beercat-cta-body">
      <div class="beercat-cta-text">
        Need IT support, a custom system, or help moving to the cloud? BeerCat handles the tech so you can run
        the business.
      </div>
      <a href="https://www.beercat.cl" target="_blank" rel="noopener noreferrer" class="beercat-cta-btn">
        <img :src="icon('rocket.svg')" alt="">
        Visit BeerCat.cl
      </a>
    </div>
    <ul class="beercat-contact-list">
      <li><strong>Email:</strong> contacto@beercat.cl</li>
      <li><strong>Coverage:</strong> National, with on-site support in the Santiago Metropolitan Region (RM)</li>
    </ul>
  </section>
</template>
