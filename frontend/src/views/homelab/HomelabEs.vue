<script setup lang="ts">
// Converted from the old Jinja page (main/homelab_es.html); Spanish copy of the page.
import HomelabTopology from './topology/HomelabTopology.vue'
import { useCdn } from '@/composables/useCdn'
import { icon } from '@/utils/assets'

const { cdn } = useCdn()
</script>

<template>
  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('servers.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Homelab
    </div>
    <div class="homelab-card-body homelab-hero">
      <div class="homelab-hero-photo-wrap">
        <img :src="cdn('images/homelab/rack-hero.jpg')" class="homelab-hero-photo modal-image" data-modal-group="homelab" alt="Rack de servidores casero">
      </div>
      <div class="homelab-hero-text">
        <p>
          Esto es real, no un montaje. Tengo <strong>dos ISP</strong> entrando a la casa: Entel por un ONT
          Huawei que modifiqué para escapar del CG-NAT y tener una IP realmente alcanzable, y Mundo Pacífico
          — supuestamente el internet más rápido de Latinoamérica — sobre un ONT FiberHome capaz de 10 Gigabit,
          utilizando el plan de 2 Gbps. Mediante un transceptor a RJ45 SFP+, conecto desde el router a un switch de 2.5G pero con un gateway de 10G, para que la planta alta pueda aprovechar la velocidad de la línea sin depender del Wi-Fi.
        </p>
        <p>
          Ambas líneas llegan a un <strong>FortiGate 60D</strong> que encontré por ahí — no daré más
          detalles — que separa el lab en zonas: una DMZ donde los servidores cuelgan de un switch TP-Link de
          24 puertos, y una zona IoT sobre un switch Enterasys PoE de capa 3, con una VLAN para servidores
          chicos y otra para VoIP. Mundo Pacífico además alimenta la red principal de la casa directo desde
          su router, por fuera del firewall, con el switch de 2.5G y un Huawei WiFi AX2 como access point. La arquitectura está
          pensada para repartir la carga a propósito: un viejo Core 2 Duo no hace nada más que servir de
          reverse proxy con <strong>Caddy</strong> para que ningún equipo sea un punto único de falla, un
          Ryzen 5 hace el trabajo pesado de verdad, y un viejo HP ProLiant corre Proxmox, casi siempre en
          reposo, como músculo de respaldo.
        </p>
      </div>
    </div>
  </section>

  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('share.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Topología de Red
    </div>
    <div class="homelab-card-body">

      <div class="topology-canvas-hint">Los cables están vivos. En pantallas chicas, desliza hacia el costado para ver todas las zonas.</div>

      <HomelabTopology />

      <table class="vlan-table"><tbody>
        <tr>
          <th>Segmento</th>
          <th>Equipo</th>
          <th>Propósito</th>
        </tr>
        <tr>
          <td class="vlan-id">WAN1</td>
          <td>Entel · Huawei HG8145X6</td>
          <td>Internet primario, CG-NAT evadido para tener IP pública alcanzable. Entra al FortiGate como wan-entel-zone.</td>
        </tr>
        <tr>
          <td class="vlan-id">WAN2</td>
          <td>Mundo Pacífico · FiberHome HG5853SF</td>
          <td>Segundo enlace del FortiGate (wan-mundo-zone). Por fuera del firewall, el mismo router alimenta la red doméstica.</td>
        </tr>
        <tr>
          <td class="vlan-id">Casa</td>
          <td>192.168.1.0/24 · HORACO 2.5G + Huawei AX2 AP</td>
          <td>La red de la casa, directo desde el router de Mundo Pacífico y sin pasar nunca por el FortiGate. El HORACO recibe un enlace 10G SFP+ y reparte 2.5G a los PC y al access point AX2. Las TV y la impresora van por WiFi, al router de Mundo o al AP según dónde están.</td>
        </tr>
        <tr>
          <td class="vlan-id">DMZ</td>
          <td>servers-zone · 10.10.0.0/16 · TP-Link TL-SG1024</td>
          <td>Todo lo publicado en internet entra por Caddy en la ThinkCentre (10.10.10.10), que lo reparte al Proxmox del DL360 (10.10.10.11) y a La Bestia (10.10.10.12). Un AP Cisco emite una WiFi IoT de 2.4 GHz para la DMZ, y por ahí entra la Pi Zero 2W.</td>
        </tr>
        <tr>
          <td class="vlan-id">LAN</td>
          <td>internal · 192.168.10.0/24 · switch integrado, puertos 1–4</td>
          <td>Configurada, pero todavía no hay nada conectado.</td>
        </tr>
        <tr>
          <td class="vlan-id">IoT</td>
          <td>internal7 · 10.20.10.0/24 · Enterasys B5G124-48P2</td>
          <td>VLAN 10 para servidores chicos (Pi 4B) y VLAN 20 para VoIP: FreePBX en la ThinkPad X270 atiende al Cisco 7911G y al SPA504G.</td>
        </tr>
      </tbody></table>
    </div>
  </section>

  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('toolbox.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Componentes de Hardware
    </div>

    <div class="homelab-grid">

      <div class="homelab-item">
        <img :src="cdn('images/homelab/entel-wan.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Router ONT Huawei HG8145X6">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('information.svg')" class="icon" alt="">
            WAN1 — Huawei HG8145X6
          </div>
          <span class="homelab-item-floor">WAN</span> <span class="homelab-item-role">ONT/Router Entel</span>
          <div class="homelab-item-desc">
            El ONT gigabit de Entel, conectado directo al WAN1 del firewall. Modificado para escapar del
            CG-NAT y tener una IP pública de verdad, en vez de compartir una con medio barrio.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">GPON</span> <span class="homelab-tag">Bypass CG-NAT</span> <span class="homelab-tag">WAN1</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/mundo-wan.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="ONT FiberHome HG5853SF">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('information.svg')" class="icon" alt="">
            WAN2 — FiberHome HG5853SF
          </div>
          <span class="homelab-item-floor">WAN</span> <span class="homelab-item-role">ONT Mundo Pacífico</span>
          <div class="homelab-item-desc">
            Un ONT capaz de 10 Gigabit corriendo hoy un plan de 2 Gbps — supuestamente el internet residencial
            más rápido de LatAm. El cuello de botella ahora mismo no es la línea, es recablear la casa para
            de verdad llevar esa velocidad a todos lados.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Puerto 10G</span> <span class="homelab-tag">Plan 2 Gbps</span> <span class="homelab-tag">WAN2</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/fortigate-60d.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Firewall FortiGate 60D">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('prohibition_button.svg')" class="icon" alt="">
            FortiGate 60D
          </div>
          <span class="homelab-item-floor">Perímetro</span> <span class="homelab-item-role">Firewall</span>
          <div class="homelab-item-desc">
            Lo encontré por ahí — hasta ahí lo dejo. Recibe ambos WAN (Entel en wan1, Mundo Pacífico en
            wan2) y separa lo de adentro en zonas: la DMZ para servidores, internal7 como zona IoT, y el
            switch LAN integrado, que todavía no tiene nada conectado.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Doble WAN</span> <span class="homelab-tag">DMZ + Zona IoT</span> <span class="homelab-tag">Hallazgo de Segunda Mano</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/switch.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Switch gigabit de 24 puertos para rack">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            TP-Link TL-SG1024
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Switch Core</span>
          <div class="homelab-item-desc">
            Switch Gigabit de 24 puertos para montaje en rack, colgado del puerto DMZ del FortiGate. Todos los
            servidores de la DMZ cuelgan de acá, más el access point Cisco.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">24 Puertos</span> <span class="homelab-tag">Gigabit</span> <span class="homelab-tag">Rack</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/cisco-1042n.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Access point Cisco AIR-LAP1042N">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('information.svg')" class="icon" alt="">
            Cisco AIR-LAP1042N-A-K9
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Access Point</span>
          <div class="homelab-item-desc">
            Access point Cisco colgado del switch TP-Link de la DMZ, alimentado por su propio inyector PoE.
            Emite una WiFi IoT de 2.4 GHz para la DMZ, que es por donde se conecta la Pi Zero 2W (no tiene
            puerto Ethernet).
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">802.11n</span> <span class="homelab-tag">WiFi IoT 2.4 GHz</span> <span class="homelab-tag">Inyector PoE</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/enterasys.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Switch PoE de 48 puertos Enterasys B5G124-48P2">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            Enterasys B5G124-48P2
          </div>
          <span class="homelab-item-floor">Zona IoT</span> <span class="homelab-item-role">Switch Capa 3</span>
          <div class="homelab-item-desc">
            Switch PoE administrable de 48 puertos colgado del puerto 7 del FortiGate. Maneja las VLAN
            de la zona IoT — la VLAN 10 para servidores chicos y la VLAN 20 para VoIP — y alimenta los
            teléfonos IP por PoE.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">48 Puertos</span> <span class="homelab-tag">PoE</span> <span class="homelab-tag">Capa 3</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/thinkcentre.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Torre de escritorio pequeña Lenovo ThinkCentre">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            Lenovo ThinkCentre M70e
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Gateway</span>
          <div class="homelab-item-desc">
            LGA775, Core 2 Duo E7500, 4 GB de RAM, 500 GB de disco — viejísimo, y apenas usa nada de eso,
            porque su único trabajo es correr <strong>Caddy</strong> como reverse proxy delante de todo lo
            demás. Separar el ruteo del cómputo hace que si un equipo se cae, no se caiga todo el lab con él.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Core 2 Duo E7500</span> <span class="homelab-tag">4 GB RAM</span> <span class="homelab-tag">Reverse Proxy Caddy</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/bestia.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Gabinete de torre para el servidor de lab">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('servers.svg')" class="icon" alt="">
            "La Bestia" — Servidor Lab
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Cómputo</span>
          <div class="homelab-item-desc">
            Ryzen 5 5500, 24 GB de RAM. Antes se pagaba solo vendiendo hosting de servidores de Minecraft —
            eso está pausado por ahora — y hoy corre las páginas y servicios que sigo teniendo activos.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ryzen 5 5500</span> <span class="homelab-tag">24 GB RAM</span> <span class="homelab-tag">Ex-Hosting Minecraft</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/dl360.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Servidor de rack HP ProLiant DL360">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('servers.svg')" class="icon" alt="">
            HP ProLiant DL360
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Hierro Viejo</span>
          <div class="homelab-item-desc">
            Un viejo titán — 64 GB de RAM y varios CPU — que la mayoría del tiempo está en reposo. No lo
            necesito seguido, pero cuando sí, se agradece tener ese margen guardado en el rack.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">64 GB RAM</span> <span class="homelab-tag">Multi-CPU</span> <span class="homelab-tag">Proxmox</span> <span class="homelab-tag">Mayormente en Reposo</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/raspberry-pi.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Placa Raspberry Pi 4">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('linux.svg')" class="icon" alt="">
            Raspberry Pi 4B
          </div>
          <span class="homelab-item-floor">Zona IoT</span> <span class="homelab-item-role">Repuesto</span>
          <div class="homelab-item-desc">
            Antes era el servidor proxy, antes de escalar a la ThinkCentre. Se retiró de ese puesto y ahora
            queda de repuesto para lo próxima tarea chica y siempre encendida que aparezca.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ex-Proxy</span> <span class="homelab-tag">ARM/Linux</span> <span class="homelab-tag">VLAN 10</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/switch5.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Switch chico gigabit de 5 puertos">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            Linksys SE3005
          </div>
          <span class="homelab-item-floor">Sin Uso</span> <span class="homelab-item-role">Retirado</span>
          <div class="homelab-item-desc">
            Un switch Gigabit chico de 5 puertos que alimentaba al access point y al SPA504G desde el bastidor
            de 2 postes de arriba. Ambos se movieron, así que sigue ahí pero hoy no hace nada.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">5 Puertos</span> <span class="homelab-tag">Gigabit</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/patch-panel.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Patch panel de red en la habitación">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('category.svg')" class="icon" alt="">
            Patch Panel — Habitación
          </div>
          <span class="homelab-item-floor">Red Doméstica</span> <span class="homelab-item-role">Cableado</span>
          <div class="homelab-item-desc">
            Reparte las tiradas Gigabit de la habitación y alimenta al switch HORACO de 2.5G a través del
            transceptor SFP+ de 10G, dándole por fin al bastidor de arriba un backbone real en vez de
            depender del Wi-Fi.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Backbone 2.5G/10G</span> <span class="homelab-tag">Alimenta a HORACO</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/huawei-ax2.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Router WiFi 6 Huawei AX2 en modo access point">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('information.svg')" class="icon" alt="">
            Huawei WiFi AX2 — Access Point
          </div>
          <span class="homelab-item-floor">Red Doméstica</span> <span class="homelab-item-role">Access Point</span>
          <div class="homelab-item-desc">
            Conectado por cable al switch HORACO de 2.5G y configurado en modo access point, para
            ampliar ahí la cobertura WiFi sin perder velocidad ni estabilidad respecto a la red principal.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">WiFi 6</span> <span class="homelab-tag">Access Point</span> <span class="homelab-tag">Enlace Cableado</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/switch-25.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Switch de 2.5G para la planta alta">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            HORACO 2.5G
          </div>
          <span class="homelab-item-floor">Red Doméstica</span> <span class="homelab-item-role">Switch 2.5G</span>
          <div class="homelab-item-desc">
            Switch de 2.5G que recibe el backbone de 10G a través del transceptor SFP+ y reparte esa
            velocidad a la parte cableada de la red doméstica: el Mac Mini M1, los PC y el access point AX2.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Switch 2.5G</span> <span class="homelab-tag">Backbone 10G</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/10g.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Transceptor SFP+ 10G para backbone de red">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            Transceptor SFP+ 10G
          </div>
          <span class="homelab-item-floor">Red Doméstica</span> <span class="homelab-item-role">Enlace Backbone</span>
          <div class="homelab-item-desc">
            Transceptor SFP+ de 10G utilizado para conectarse al backbone de la red desde la planta alta.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Backbone 10G</span> <span class="homelab-tag">RJ45 → SFP+</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/zero2w.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Placa Raspberry Pi Zero 2 W">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('linux.svg')" class="icon" alt="">
            Raspberry Pi Zero 2 W
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Sin Rol Fijo</span>
          <div class="homelab-item-desc">
            Era la centralita telefónica con Asterisk, hasta que ese trabajo pasó a una ThinkPad X270 con
            FreePBX. Ahora vive en la DMZ sin un rol fijo, y como no tiene Ethernet, se conecta por la WiFi IoT 2.4 GHz del AP Cisco.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ex-Centralita</span> <span class="homelab-tag">ARM/Linux</span> <span class="homelab-tag">WiFi 2.4 GHz</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/x270.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="ThinkPad X270 corriendo FreePBX">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('servers.svg')" class="icon" alt="">
            ThinkPad X270 — FreePBX
          </div>
          <span class="homelab-item-floor">Zona IoT</span> <span class="homelab-item-role">Centralita VoIP</span>
          <div class="homelab-item-desc">
            Tomó el trabajo de telefonía que hacía la Pi Zero 2W. Corre FreePBX como servidor SIP en la
            VLAN 20, y ambos teléfonos IP se registran en ella.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">FreePBX</span> <span class="homelab-tag">Servidor SIP</span> <span class="homelab-tag">VLAN 20</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/7911.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Teléfono IP Cisco 7911">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('toolbox.svg')" class="icon" alt="">
            Cisco 7911
          </div>
          <span class="homelab-item-floor">Zona IoT</span> <span class="homelab-item-role">Teléfono VoIP</span>
          <div class="homelab-item-desc">
            Teléfono VoIP en la VLAN 20 de la zona IoT, alimentado por PoE desde el Enterasys y registrado
            en el FreePBX de la ThinkPad X270.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ethernet</span> <span class="homelab-tag">PoE</span> <span class="homelab-tag">VLAN 20</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/spa504g.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Teléfono IP Cisco SPA504G">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('toolbox.svg')" class="icon" alt="">
            Cisco SPA504G
          </div>
          <span class="homelab-item-floor">Zona IoT</span> <span class="homelab-item-role">Teléfono VoIP</span>
          <div class="homelab-item-desc">
            Teléfono VoIP en la VLAN 20 de la zona IoT, también registrado en el FreePBX de la ThinkPad X270.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ethernet</span> <span class="homelab-tag">PoE</span> <span class="homelab-tag">Trampa: técnicamente está en mi habitación, jeje</span>
          </div>
        </div>
      </div>

    </div>
  </section>

  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('wrench.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Energía y UPS
    </div>
    <div class="homelab-card-body">
      <div class="power-grid">
        <div class="power-box">
          <img :src="cdn('images/homelab/ups.jpg')" class="power-box-photo modal-image" data-modal-group="homelab" alt="UPS Hikvision">
          <div class="power-box-body">
            <div class="power-box-title">
              <img :src="icon('wrench.svg')" class="icon" alt="">
              AC — UPS Hikvision
            </div>
            <div class="power-box-desc">
              Todo lo que corre en 220V — ambos ONT, el FortiGate, el switch TP-Link y los cuatro servidores de
              la planta baja — queda respaldado por un UPS Hikvision.
            </div>
          </div>
        </div>
        <div class="power-box">
          <img :src="cdn('images/homelab/ups12.jpg')" class="power-box-photo modal-image" data-modal-group="homelab" alt="UPS de 12V para cámaras">
          <div class="power-box-body">
            <div class="power-box-title">
              <img :src="icon('wrench.svg')" class="icon" alt="">
              DC — UPS de 12V para Cámaras
            </div>
            <div class="power-box-desc">
              Las cargas más chicas en DC, como las cámaras IP, van con un UPS de 12V dedicado — unos 2.0A, más
              o menos 24W. Una amiga de la universidad me explicó por qué dimensionarlo así tiene sentido, y
              desde entonces ha funcionado muy bien.
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('open_source.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Qué Corre Dónde
    </div>
    <div class="homelab-card-body homelab-stack-grid">
      <div>
        <div class="homelab-stack-title">ThinkCentre M70e — Gateway</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">Caddy</span> <span class="homelab-tag">Reverse Proxy</span> <span class="homelab-tag">Solo Ruteo</span>
        </div>
      </div>
      <div>
        <div class="homelab-stack-title">"La Bestia" — Servidor Lab</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">Páginas y Servicios Activos</span> <span class="homelab-tag">Ex-Hosting Minecraft</span>
        </div>
      </div>
      <div>
        <div class="homelab-stack-title">HP ProLiant DL360</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">Proxmox VE</span> <span class="homelab-tag">Pruebas Puntuales</span> <span class="homelab-tag">Cargas Pesadas</span>
        </div>
      </div>
      <div>
        <div class="homelab-stack-title">Raspberry Pi 4B</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">Repuesto en Frío</span> <span class="homelab-tag">Ex-Proxy</span>
        </div>
      </div>
      <div>
        <div class="homelab-stack-title">ThinkPad X270 — FreePBX</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">FreePBX</span> <span class="homelab-tag">Servidor SIP</span> <span class="homelab-tag">VLAN 20</span>
        </div>
      </div>
    </div>
  </section>

  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('timeline.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Roadmap
    </div>
    <div class="homelab-card-body">
      <ul class="homelab-roadmap">
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status done">Listo</span>
          <div class="homelab-roadmap-text">
            <strong>Bypass de CG-NAT en Entel</strong> — conseguí una IP pública de verdad alcanzable en el
            WAN1, en vez de compartir una detrás del NAT del carrier.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status done">Listo</span>
          <div class="homelab-roadmap-text">
            <strong>Separar gateway de cómputo</strong> — moví el rol de reverse proxy a su propio equipo
            dedicado (la ThinkCentre) para que si se cae el servidor de lab, no se caiga el ruteo con él.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status done">Listo</span>
          <div class="homelab-roadmap-text">
            <strong>Cablear la casa para 2 Gbps</strong> — la línea de Mundo Pacífico ya puede darlos; el
            cableado interno, todavía no.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status done">Listo</span>
          <div class="homelab-roadmap-text">
            <strong>Transceptor RJ45 10G/2.5G</strong> — desde el puerto 10G del router de Mundo Pacífico,
            para por fin darle al bastidor del segundo piso un uplink de verdad en vez de depender del Wi-Fi.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status done">Listo</span>
          <div class="homelab-roadmap-text">
            <strong>Expandir el patch panel de la habitación</strong> — para estar a la altura de lo que
            termine entregando la mejora del transceptor.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status planned">Idea</span>
          <div class="homelab-roadmap-text">
            <strong>Segmentar la DMZ</strong> — a medida que el lab crece más allá de "una sola zona plana",
            VLANs de verdad son el siguiente paso obvio. Todavía sin comprometerme.
          </div>
        </li>
      </ul>
    </div>
  </section>
</template>
