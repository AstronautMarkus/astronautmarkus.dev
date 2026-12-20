<script setup lang="ts">
// Network topology diagram (was _homelab_topology.html, modeled on
// "Topologia 2026.drawio"), with its full-screen button. Looks: homelab.css.
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { useLang } from '@/composables/useLang'
import { dev, lane } from './geometry'
import TopoCable from './TopoCable.vue'
import TopoDev from './TopoDev.vue'
import TopoLane from './TopoLane.vue'

const { lang } = useLang()
const es = computed(() => lang.value === 'es')

const frame = ref<HTMLElement | null>(null)
// element fullscreen, or the fixed-overlay fallback (iPhone Safari has no element fullscreen)
const native = ref(false)
const overlay = ref(false)
const open = computed(() => native.value || overlay.value)

function toggle(): void {
  const el = frame.value
  if (!el) return
  if (document.fullscreenElement === el) void document.exitFullscreen()
  else if (overlay.value) overlay.value = false
  else if (el.requestFullscreen) el.requestFullscreen().catch(() => (overlay.value = true))
  else overlay.value = true
}
const onFullscreenChange = () => (native.value = document.fullscreenElement === frame.value)
const onKeydown = (e: KeyboardEvent) => {
  if (e.key === 'Escape' && overlay.value) overlay.value = false
}

onMounted(() => {
  document.addEventListener('fullscreenchange', onFullscreenChange)
  document.addEventListener('keydown', onKeydown)
})
onBeforeUnmount(() => {
  document.removeEventListener('fullscreenchange', onFullscreenChange)
  document.removeEventListener('keydown', onKeydown)
  if (document.fullscreenElement === frame.value) void document.exitFullscreen()
})
</script>

<template>
  <div id="homelab-topology" ref="frame" class="topology-frame" :class="{ 'is-fullscreen': overlay }">
    <button type="button" class="topology-fullscreen-btn" @click="toggle">
      {{ open ? (es ? 'Salir de pantalla completa' : 'Exit full screen') : es ? 'Pantalla completa' : 'Full screen' }}
    </button>
    <div class="topology-canvas-wrap">
      <svg class="topo-svg" viewBox="0 0 1300 726" role="img" aria-labelledby="topo-svg-title">
      <title id="topo-svg-title">{{ es ? 'Topología de red del homelab: dos ISP, FortiGate 60D, DMZ, LAN, zona IoT y red doméstica' : 'Homelab network topology: two ISPs, FortiGate 60D, DMZ, LAN, IoT zone and home network' }}</title>
      <defs>
          <pattern id="topo-grid" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="0.8" fill="#E5E7EB"/></pattern>
          <marker id="arr-proxy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="#C55A11"/></marker>
          <marker id="arr-sip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="#7030A0"/></marker>

          <symbol id="ico-cloud" viewBox="0 0 120 70"><path d="M28 62H94C108 62 116 52 114 41C112 31 103 25 94 27C92 14 80 6 67 8C57 9 50 15 47 22C42 17 33 16 26 20C19 24 17 31 18 37C9 39 4 46 5 52C7 59 15 62 28 62Z" fill="#DCE8F7" stroke="#4A6FA5" stroke-width="1.5"/></symbol>
          <symbol id="ico-router" viewBox="0 0 60 34"><g fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"><path d="M2 10V24A28 8 0 0 0 58 24V10"/><ellipse cx="30" cy="10" rx="28" ry="8"/></g><path d="M17 10H43M30 5V15" stroke="#4D4D4D" stroke-width="1.5"/></symbol>
          <symbol id="ico-switch" viewBox="0 0 70 24"><rect x="1" y="1" width="68" height="22" rx="3" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"/><path d="M7 9h5v6H7zM14 9h5v6h-5zM21 9h5v6h-5zM28 9h5v6h-5zM35 9h5v6h-5zM42 9h5v6h-5zM49 9h5v6h-5z" fill="#4D4D4D"/><circle cx="61" cy="12" r="2" fill="#2E7D32"/></symbol>
          <symbol id="ico-firewall" viewBox="0 0 90 44"><rect x="1" y="1" width="88" height="42" rx="2" fill="#F4CCCC" stroke="#B00000" stroke-width="1.2"/><path d="M1 11.5H89M1 22H89M1 32.5H89M23 1V11.5M45 1V11.5M67 1V11.5M12 11.5V22M34 11.5V22M56 11.5V22M78 11.5V22M23 22V32.5M45 22V32.5M67 22V32.5M12 32.5V43M34 32.5V43M56 32.5V43M78 32.5V43" fill="none" stroke="#B00000"/></symbol>
          <symbol id="ico-tower" viewBox="0 0 30 44"><rect x="1" y="1" width="28" height="42" rx="2" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"/><path d="M6 8H24M6 13H24" stroke="#4D4D4D" stroke-width="1.5"/><circle cx="15" cy="34" r="3" fill="none" stroke="#4D4D4D" stroke-width="1.2"/></symbol>
          <symbol id="ico-rack" viewBox="0 0 64 22"><rect x="1" y="1" width="62" height="20" rx="2" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"/><path d="M6 6h8v4H6zM16 6h8v4h-8zM26 6h8v4h-8zM6 12h8v4H6zM16 12h8v4h-8zM26 12h8v4h-8z" fill="#BFC5CC"/><path d="M44 6V16M48 6V16M52 6V16" stroke="#4D4D4D"/><circle cx="58" cy="11" r="1.8" fill="#2E7D32"/></symbol>
          <symbol id="ico-board" viewBox="0 0 40 28"><rect x="1" y="1" width="38" height="26" rx="3" fill="#E2F0D9" stroke="#4D4D4D" stroke-width="1.2"/><rect x="14" y="10" width="12" height="11" fill="#4D4D4D"/><path d="M5 5H35" stroke="#C9A227" stroke-width="2" stroke-dasharray="1.5 1.5"/></symbol>
          <symbol id="ico-pc" viewBox="0 0 40 34"><rect x="1" y="1" width="38" height="25" rx="2" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"/><rect x="4" y="4" width="32" height="19" fill="#DCE8F7"/><path d="M16 26L14 32H26L24 26" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"/></symbol>
          <symbol id="ico-tv" viewBox="0 0 48 32"><rect x="1" y="1" width="46" height="26" rx="2" fill="#4D4D4D"/><rect x="3.5" y="3.5" width="41" height="21" fill="#DCE8F7"/><path d="M10 27L7 31M38 27L41 31" stroke="#4D4D4D" stroke-width="1.5"/></symbol>
          <symbol id="ico-printer" viewBox="0 0 40 34"><rect x="10" y="1" width="20" height="10" fill="#FFFFFF" stroke="#4D4D4D" stroke-width="1.2"/><rect x="1" y="10" width="38" height="16" rx="3" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"/><rect x="8" y="22" width="24" height="11" fill="#FFFFFF" stroke="#4D4D4D" stroke-width="1.2"/><circle cx="32" cy="15" r="1.6" fill="#2E7D32"/></symbol>
          <symbol id="ico-phone" viewBox="0 0 40 32"><path d="M4 31L8 14H32L36 31Z" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2" stroke-linejoin="round"/><path d="M3 10C3 3 37 3 37 10L31 12C30 9 10 9 9 12Z" fill="#4D4D4D"/><g fill="#4D4D4D"><circle cx="16" cy="19" r="1.2"/><circle cx="20" cy="19" r="1.2"/><circle cx="24" cy="19" r="1.2"/><circle cx="16" cy="23" r="1.2"/><circle cx="20" cy="23" r="1.2"/><circle cx="24" cy="23" r="1.2"/><circle cx="16" cy="27" r="1.2"/><circle cx="20" cy="27" r="1.2"/><circle cx="24" cy="27" r="1.2"/></g></symbol>
          <symbol id="ico-laptop" viewBox="0 0 52 34"><rect x="7" y="1" width="38" height="25" rx="2" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"/><rect x="10" y="4" width="32" height="19" fill="#DCE8F7"/><path d="M7 26H45L51 33H1Z" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2" stroke-linejoin="round"/></symbol>
          <symbol id="ico-ap" viewBox="0 0 44 34"><path d="M10 20V12M34 20V12" stroke="#4D4D4D" stroke-width="1.5"/><rect x="2" y="20" width="40" height="12" rx="3" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"/><circle cx="8" cy="26" r="1.5" fill="#2E7D32"/></symbol>
          <symbol id="ico-ceilap" viewBox="0 0 44 20"><rect x="2" y="3" width="40" height="14" rx="7" fill="#F2F2F2" stroke="#4D4D4D" stroke-width="1.2"/><circle cx="22" cy="10" r="2.2" fill="#1F6FB2"/><path d="M8 10h6M30 10h6" stroke="#BFC5CC" stroke-width="1.5" stroke-linecap="round"/></symbol>
          <symbol id="ico-poe" viewBox="0 0 24 14"><rect x="1" y="1" width="22" height="12" rx="2" fill="#FFF6D5" stroke="#4D4D4D" stroke-width="1.2"/><path d="M13 2.5L8.5 7.5H12L10.5 11.5L15.5 6H12Z" fill="#C9A227"/></symbol>
      </defs>

      <rect width="1300" height="726" fill="#FFFFFF"/>
      <rect width="1300" height="726" fill="url(#topo-grid)"/>

      <!-- ── Legend ── -->
      <rect x="12" y="12" width="150" height="172" rx="6" fill="#FFFFFF" stroke="#D1D5DB"/>
      <text x="24" y="32" class="n">{{ es ? 'Leyenda' : 'Legend' }}</text>
      <TopoCable d="M24,54H52" /><text x="60" y="57">{{ es ? 'Enlace activo' : 'Active link' }}</text>
      <TopoCable d="M24,76H52" kind="tengig" /><text x="60" y="79">{{ es ? 'Enlace 10 GbE' : '10 GbE link' }}</text>
      <TopoCable d="M24,98H52" kind="wifi" /><text x="60" y="101">{{ es ? 'Enlace WiFi' : 'WiFi link' }}</text>
      <TopoCable d="M24,120H52" kind="nolink" /><text x="60" y="123">{{ es ? 'Sin enlace físico' : 'No physical link' }}</text>
      <TopoCable d="M24,142H50" kind="proxy" /><text x="60" y="145">{{ es ? 'Publicación vía Caddy' : 'Published via Caddy' }}</text>
      <TopoCable d="M24,164H50" kind="sip" /><text x="60" y="167">{{ es ? 'Señalización SIP' : 'SIP signaling' }}</text>

      <!-- ── WAN + home network (top row) ── -->
      <rect x="172" y="12" width="576" height="180" rx="8" fill="#FDF1F1" stroke="#E3A3A3" stroke-dasharray="8 4"/>
      <rect x="760" y="12" width="528" height="292" rx="8" fill="#F6F1FB" stroke="#B4A7D6" stroke-dasharray="8 4"/>
      <text x="186" y="34" class="t-band c-wan">WAN (2)</text>
      <text x="774" y="34" class="t-band c-home">{{ es ? 'Red doméstica' : 'Home network' }} · ISP Mundo (192.168.1.0/24)</text>
      <text x="774" y="50" class="c-note">{{ es ? 'Detrás del router de Mundo, sin pasar por el FortiGate' : 'Behind the Mundo router, never through the FortiGate' }}</text>

      <TopoCable d="M400,62H340V133" />
      <TopoCable d="M520,62H640V133" />
      <TopoCable d="M340,167V214H455V240" />
      <TopoCable d="M640,167V214H485V240" />
      <TopoCable d="M670,150H1010" kind="tengig" />
      <TopoCable d="M1080,150H1178" />
      <TopoCable v-for="x in [982, 1067, 1152]" :key="x" :d="`M1045,162V196H${x}V223`" />
      <!-- WiFi only because of where they sit: TV 1 + printer on the Mundo router, TV 2 on the AP. -->
      <TopoCable d="M655,166V205H812V224" kind="wifi" />
      <TopoCable d="M655,166V205H897V223" kind="wifi" />
      <TopoCable d="M1215,164V205H1237V223" kind="wifi" />
      <text x="348" y="208" class="elabel">wan1 · wan-entel-zone</text>
      <text x="632" y="208" class="elabel" text-anchor="end">wan2 · wan-mundo-zone</text>
      <text x="840" y="143" class="elabel c-10g" text-anchor="middle">10 GbE RJ45 → SFP+</text>

      <g class="dev"><use href="#ico-cloud" x="400" y="27" width="120" height="70"/><text x="460" y="70" text-anchor="middle" class="n t-cloud">Internet</text></g>
      <TopoDev v-bind="dev('router', 340, 150, 60, 34, ['ISP Entel', 'Router · 192.168.100.0/24'], 'left')" />
      <TopoDev v-bind="dev('router', 640, 150, 60, 34, ['ISP Mundo', 'Router · 192.168.1.0/24', (es ? 'Puerto' : 'Port') + ' 10 GbE RJ45'], 'left')" />
      <TopoDev v-bind="dev('firewall', 470, 262, 90, 44, ['FortiGate 60D', 'Firewall · dual WAN'], 'left')" />
      <TopoDev v-bind="dev('switch', 1045, 150, 70, 24, ['Switch 2.5 GbE · HORACO', 'Uplink SFP+ 10G'], 'above')" />
      <TopoDev v-bind="dev('ap', 1200, 148, 44, 34, ['Huawei WiFi AX2', 'Access Point'], 'above')" />
      <TopoDev v-bind="dev('tv', 812, 240, 48, 32, ['Smart TV 1', 'Samsung 52″'], 'below', 270)" />
      <TopoDev v-bind="dev('printer', 897, 240, 40, 34, [es ? 'Impresora' : 'Printer', 'HP Smart Tank 720'], 'below', 270)" />
      <TopoDev v-bind="dev('pc', 982, 240, 40, 34, ['“Koakuma”', 'PC'], 'below', 270)" />
      <TopoDev v-bind="dev('pc', 1067, 240, 40, 34, ['“Carla”', 'PC'], 'below', 270)" />
      <TopoDev v-bind="dev('pc', 1152, 240, 40, 34, ['Mac Mini M1', 'PC'], 'below', 270)" />
      <TopoDev v-bind="dev('tv', 1237, 240, 48, 32, ['Smart TV 2', 'Samsung 52″'], 'below', 270)" />

      <!-- ── DMZ ── -->
      <rect x="12" y="340" width="568" height="374" rx="8" fill="#FFF6EC" stroke="#F0B477" stroke-dasharray="8 4"/>
      <text x="26" y="362" class="t-band c-dmz">DMZ (1)</text>
      <TopoLane v-bind="lane(26, 374, 540, 326, 40, '#C55A11', '#A0480D')" />
      <text x="40" y="392" class="t-zone">dmz · servers-zone</text>
      <text x="40" y="407" class="t-zsub">{{ es ? 'Puerto DMZ' : 'DMZ port' }} · 10.10.0.0/16 · GW 10.10.10.1</text>
      <text x="274" y="360" class="elabel">dmz</text>

      <!-- ── LAN band background: internal (empty) + internal7 IoT zone, shifted 60px right ── -->
      <g transform="translate(60,0)">
      <rect x="534" y="340" width="694" height="374" rx="8" fill="#EEF4FC" stroke="#9DB7E0" stroke-dasharray="8 4"/>
      <text x="548" y="362" class="t-band c-lan">LAN (2)</text>
      <TopoLane v-bind="lane(548, 374, 160, 326, 40, '#2F5597', '#24447A')" />
      <text x="560" y="392" class="t-zone">internal · LAN</text>
      <text x="560" y="407" class="t-zsub">{{ es ? 'Switch · puertos 1–4' : 'Switch · ports 1–4' }}</text>
      <TopoLane v-bind="lane(722, 374, 492, 326, 40, '#2F5597', '#24447A')" />
      <text x="736" y="392" class="t-zone">internal7 · iot-zone</text>
      <text x="736" y="407" class="t-zsub">{{ es ? 'Puerto 7' : 'Port 7' }} · 10.20.10.0/24 · GW 10.20.10.1</text>
      <TopoLane v-bind="lane(736, 486, 130, 144, 34, '#E2F0D9', '#70AD47')" />
      <text x="746" y="501" class="t-vlan c-v10">VLAN 10</text>
      <text x="746" y="513" class="c-v10">{{ es ? 'Servidores' : 'Servers' }}</text>
      <TopoLane v-bind="lane(880, 486, 320, 144, 34, '#FCE4D6', '#ED7D31')" />
      <text x="890" y="501" class="t-vlan c-v20">VLAN 20</text>
      <text x="890" y="513" class="c-v20">VoIP</text>
      <text x="636" y="360" class="elabel">internal</text>
      <text x="983" y="360" class="elabel">internal7</text>
      </g>

      <!-- ── FortiGate downlinks: drawn after every zone background so they stay visible ── -->
      <TopoCable d="M450,284V326H266V438" />
      <TopoCable d="M470,284V336H688V374" kind="nolink" />
      <TopoCable d="M490,284V316H1035V434" />

      <TopoCable v-for="[x, top] in [[90, 513], [205, 524], [315, 513], [425, 517]]" :key="x" :d="`M266,462V486H${x}V${top}`" />
      <TopoCable d="M447,525H494" kind="wifi" />
      <TopoCable d="M96,604V620H205V605" kind="proxy" />
      <TopoCable d="M84,604V636H315V605" kind="proxy" />
      <text x="200" y="652" class="elabel c-proxy" text-anchor="middle">{{ es ? 'proxy inverso' : 'reverse proxy' }}</text>

      <TopoDev v-bind="dev('switch', 266, 450, 70, 24, ['TP-Link TL-SG1024', es ? '24 puertos · Gigabit' : '24 ports · Gigabit'], 'right')" />
      <TopoDev v-bind="dev('tower', 90, 535, 30, 44, [es ? 'Proxy inverso · Caddy' : 'Reverse proxy · Caddy', 'Lenovo ThinkCentre M70e', '10.10.10.10'], 'below', 572)" />
      <TopoDev v-bind="dev('rack', 205, 535, 64, 22, [es ? 'Nodo Proxmox' : 'Proxmox node', 'HP ProLiant DL360 G7', '10.10.10.11'], 'below', 572)" />
      <TopoDev v-bind="dev('tower', 315, 535, 30, 44, ['“La Bestia”', 'AMD Ryzen 5 5500', '10.10.10.12'], 'below', 572)" />
      <use href="#ico-poe" x="413" y="494" width="24" height="14"/>
      <text x="408" y="505" class="elabel" text-anchor="end">{{ es ? 'Inyector PoE' : 'PoE injector' }}</text>
      <TopoDev v-bind="dev('ceilap', 425, 525, 44, 20, ['Cisco AP 1042N', 'AIR-LAP1042N-A-K9', 'WiFi IoT · 2.4 GHz'], 'below', 572)" />
      <TopoDev v-bind="dev('board', 515, 525, 40, 28, ['“Switchboard”', 'RPi Zero 2 W', es ? 'sin rol fijo' : 'no fixed role'], 'below', 572)" />
      <text x="40" y="676">{{ es ? 'Todo el tráfico entrante hacia servicios publicados en' : 'All incoming traffic for services published on the' }}</text>
      <text x="40" y="689">{{ es ? 'Internet pasa por Caddy (10.10.10.10).' : 'internet goes through Caddy (10.10.10.10).' }}</text>
      <text x="372" y="676">{{ es ? 'La Zero 2W no tiene Ethernet: entra por' : 'The Zero 2W has no Ethernet, so it joins' }}</text>
      <text x="372" y="689">{{ es ? 'la WiFi IoT 2.4 GHz del AP Cisco.' : "the Cisco AP's 2.4 GHz IoT WiFi." }}</text>

      <!-- ── LAN band contents (same 60px shift as its background) ── -->
      <g transform="translate(60,0)">
      <use href="#ico-switch" x="593" y="443" width="70" height="24" opacity="0.45"/>
      <rect x="578" y="486" width="100" height="22" rx="11" fill="#F3F4F6" stroke="#9CA3AF"/>
      <text x="628" y="501" text-anchor="middle" class="n c-pill">○ {{ es ? 'SIN ENLACE' : 'NO LINK' }}</text>
      <text x="560" y="536">192.168.10.0/24</text>
      <text x="560" y="549">GW 192.168.10.1</text>
      <text x="560" y="567" class="c-note">{{ es ? 'Sin equipos conectados' : 'Nothing plugged in' }}</text>

      <TopoCable v-for="[x, top] in [[820, 556], [960, 554], [1065, 553], [1165, 554]]" :key="x" :d="`M975,458V472H${x}V${top}`" />
      <TopoCable d="M980,566H1037" kind="sip" />
      <TopoCable d="M1145,566H1093" kind="sip" />
      <text x="1009" y="559" class="elabel c-sip" text-anchor="middle">SIP</text>
      <text x="1119" y="559" class="elabel c-sip" text-anchor="middle">SIP</text>

      <TopoDev v-bind="dev('switch', 975, 446, 70, 24, ['Enterasys B5G124-48P2', es ? 'Capa 3 · 48 puertos · PoE' : 'Layer 3 · 48 ports · PoE'], 'right')" />
      <TopoDev v-bind="dev('board', 820, 570, 40, 28, ['Raspberry Pi 4B', es ? 'repuesto' : 'spare'], 'below', 602)" />
      <TopoDev v-bind="dev('phone', 960, 570, 40, 32, ['Cisco SPA504G', es ? 'Teléfono IP' : 'IP phone'], 'below', 602)" />
      <TopoDev v-bind="dev('laptop', 1065, 570, 52, 34, ['FreePBX · SIP', 'ThinkPad X270'], 'below', 602)" />
      <TopoDev v-bind="dev('phone', 1165, 570, 40, 32, ['Cisco 7911G', es ? 'Teléfono IP' : 'IP phone'], 'below', 602)" />
      <text x="736" y="656">{{ es ? 'FreePBX en la X270 atiende ambos teléfonos por SIP;' : 'FreePBX on the X270 serves both phones over SIP;' }}</text>
      <text x="736" y="669">{{ es ? 'el Enterasys los alimenta por PoE.' : 'the Enterasys powers them over PoE.' }}</text>
      </g>
      </svg>
    </div>
  </div>
</template>
