<script setup lang="ts">
// Converted from the old Jinja page (main/homelab.html); English copy of the page.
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
        <img :src="cdn('images/homelab/rack-hero.jpg')" class="homelab-hero-photo modal-image" data-modal-group="homelab" alt="Home server rack">
      </div>
      <div class="homelab-hero-text">
        <p>
          This is the real thing — not a mockup. I run <strong>two ISPs</strong> into the house: Entel over a
          Huawei ONT that I patched to escape CG-NAT and get a real, reachable IP, and Mundo Pacífico —
          allegedly the fastest internet in LatAm — on a 10-Gigabit-capable FiberHome ONT, running the 2 Gbps
          plan. Through an RJ45-to-SFP+ transceiver, I connect from the router to a 2.5G switch backed by a
          10G gateway, so the upper floor can make use of the line's speed without depending on Wi-Fi.
        </p>
        <p>
          Both lines land on a <strong>FortiGate 60D</strong> I picked up somewhere — no further questions,
          please — which splits the lab into zones: a DMZ where the servers hang off a 24-port TP-Link switch,
          and an IoT zone on a Layer 3 Enterasys PoE switch, with one VLAN for small servers and another for
          VoIP. Mundo Pacífico also feeds the main home network straight from its router, outside the
          firewall, through the 2.5G switch and a Huawei WiFi AX2 access point. The architecture is deliberately spread
          out: an old Core 2 Duo does nothing but reverse-proxy everything through <strong>Caddy</strong> so
          no single box is a single point of failure, a Ryzen 5 does the actual heavy lifting, and an old HP
          ProLiant runs Proxmox, mostly idle, as backup muscle.
        </p>
      </div>
    </div>
  </section>

  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('share.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Network Topology
    </div>
    <div class="homelab-card-body">

      <div class="topology-canvas-hint">The cables are live. On small screens, scroll sideways to see every zone.</div>

      <HomelabTopology />

      <table class="vlan-table"><tbody>
        <tr>
          <th>Segment</th>
          <th>Gear</th>
          <th>Purpose</th>
        </tr>
        <tr>
          <td class="vlan-id">WAN1</td>
          <td>Entel · Huawei HG8145X6</td>
          <td>Primary internet, CG-NAT bypassed for a reachable public IP. Lands on the FortiGate as wan-entel-zone.</td>
        </tr>
        <tr>
          <td class="vlan-id">WAN2</td>
          <td>Mundo Pacífico · FiberHome HG5853SF</td>
          <td>Second uplink into the FortiGate (wan-mundo-zone). Outside the firewall, the same router also feeds the home network.</td>
        </tr>
        <tr>
          <td class="vlan-id">Home</td>
          <td>192.168.1.0/24 · HORACO 2.5G + Huawei AX2 AP</td>
          <td>The house network, straight off the Mundo Pacífico router and never through the FortiGate. The HORACO takes a 10G SFP+ uplink and serves 2.5G to the PCs and the AX2 access point. The TVs and the printer go over WiFi, to the Mundo router or the AP depending on where they sit.</td>
        </tr>
        <tr>
          <td class="vlan-id">DMZ</td>
          <td>servers-zone · 10.10.0.0/16 · TP-Link TL-SG1024</td>
          <td>Everything published to the internet comes in through Caddy on the ThinkCentre (10.10.10.10), which hands it to Proxmox on the DL360 (10.10.10.11) and La Bestia (10.10.10.12). A Cisco AP broadcasts a 2.4 GHz IoT WiFi for the DMZ, which is how the Pi Zero 2W gets in.</td>
        </tr>
        <tr>
          <td class="vlan-id">LAN</td>
          <td>internal · 192.168.10.0/24 · built-in switch, ports 1–4</td>
          <td>Configured, but nothing is plugged in yet.</td>
        </tr>
        <tr>
          <td class="vlan-id">IoT</td>
          <td>internal7 · 10.20.10.0/24 · Enterasys B5G124-48P2</td>
          <td>VLAN 10 for small servers (Pi 4B) and VLAN 20 for VoIP: FreePBX on the ThinkPad X270 serves the Cisco 7911G and the SPA504G.</td>
        </tr>
      </tbody></table>
    </div>
  </section>

  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('toolbox.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Hardware Components
    </div>

    <div class="homelab-grid">

      <div class="homelab-item">
        <img :src="cdn('images/homelab/entel-wan.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Huawei HG8145X6 ONT router">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('information.svg')" class="icon" alt="">
            WAN1 — Huawei HG8145X6
          </div>
          <span class="homelab-item-floor">WAN</span> <span class="homelab-item-role">Entel ONT/Router</span>
          <div class="homelab-item-desc">
            Entel's gigabit ONT, wired straight into WAN1 on the firewall. Modified to escape carrier-grade
            NAT so I actually get a usable public IP instead of sharing one with half the neighborhood.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">GPON</span> <span class="homelab-tag">CG-NAT Bypass</span> <span class="homelab-tag">WAN1</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/mundo-wan.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="FiberHome HG5853SF ONT">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('information.svg')" class="icon" alt="">
            WAN2 — FiberHome HG5853SF
          </div>
          <span class="homelab-item-floor">WAN</span> <span class="homelab-item-role">Mundo Pacífico ONT</span>
          <div class="homelab-item-desc">
            A 10-Gigabit-capable ONT currently running a 2 Gbps plan — supposedly the fastest residential
            fiber in LatAm. The bottleneck right now isn't the line, it's rewiring the house to actually
            carry that speed everywhere.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">10G Port</span> <span class="homelab-tag">2 Gbps Plan</span> <span class="homelab-tag">WAN2</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/fortigate-60d.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="FortiGate 60D firewall">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('prohibition_button.svg')" class="icon" alt="">
            FortiGate 60D
          </div>
          <span class="homelab-item-floor">Perimeter</span> <span class="homelab-item-role">Firewall</span>
          <div class="homelab-item-desc">
            A secondhand find — I'll leave it at that. Takes both WANs (Entel on wan1, Mundo Pacífico
            on wan2) and splits the inside into zones: the DMZ for servers, internal7 as the IoT zone, and
            the built-in LAN switch, which has nothing plugged in yet.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Dual WAN</span> <span class="homelab-tag">DMZ + IoT Zone</span> <span class="homelab-tag">Secondhand Find</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/switch.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="24-port rackmount gigabit switch">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            TP-Link TL-SG1024
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Core Switch</span>
          <div class="homelab-item-desc">
            24-port rackmount Gigabit switch off the FortiGate's DMZ port. Every server in the DMZ hangs
            off this one, plus the Cisco access point.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">24-Port</span> <span class="homelab-tag">Gigabit</span> <span class="homelab-tag">Rackmount</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/cisco-1042n.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Cisco AIR-LAP1042N access point">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('information.svg')" class="icon" alt="">
            Cisco AIR-LAP1042N-A-K9
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Access Point</span>
          <div class="homelab-item-desc">
            Cisco access point hanging off the DMZ's TP-Link switch, powered by its own PoE injector. It
            broadcasts a 2.4 GHz IoT WiFi for the DMZ, which is how the Pi Zero 2W (no Ethernet port) gets on
            the network.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">802.11n</span> <span class="homelab-tag">2.4 GHz IoT WiFi</span> <span class="homelab-tag">PoE Injector</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/enterasys.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Enterasys B5G124-48P2 48-port PoE switch">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            Enterasys B5G124-48P2
          </div>
          <span class="homelab-item-floor">IoT Zone</span> <span class="homelab-item-role">Layer 3 Switch</span>
          <div class="homelab-item-desc">
            48-port managed PoE switch off the FortiGate's port 7. It runs the IoT zone's VLANs —
            VLAN 10 for small servers and VLAN 20 for VoIP — and powers the IP phones over PoE.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">48-Port</span> <span class="homelab-tag">PoE</span> <span class="homelab-tag">Layer 3</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/thinkcentre.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Lenovo ThinkCentre small desktop tower">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            Lenovo ThinkCentre M70e
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Gateway</span>
          <div class="homelab-item-desc">
            LGA775, Core 2 Duo E7500, 4 GB RAM, 500 GB HDD — ancient, and it barely uses any of it, because
            its only job is running <strong>Caddy</strong> as a reverse proxy in front of everything else.
            Keeping routing separate from compute means one box going down doesn't take the whole lab with it.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Core 2 Duo E7500</span> <span class="homelab-tag">4 GB RAM</span> <span class="homelab-tag">Caddy Reverse Proxy</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/bestia.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Desktop tower case for the lab server">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('servers.svg')" class="icon" alt="">
            "La Bestia" — Lab Server
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Compute</span>
          <div class="homelab-item-desc">
            Ryzen 5 5500, 24 GB RAM. Used to pay for itself running a paid Minecraft server hosting side
            business — that's on hold for now — and currently runs the sites and services I keep active.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ryzen 5 5500</span> <span class="homelab-tag">24 GB RAM</span> <span class="homelab-tag">Ex-Minecraft Hosting</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/dl360.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="HP ProLiant DL360 rack server">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('servers.svg')" class="icon" alt="">
            HP ProLiant DL360
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">Legacy Iron</span>
          <div class="homelab-item-desc">
            An old titan — 64 GB of RAM and multiple CPUs — that mostly sits idle these days. Don't need it
            often, but when I do, it's nice to have that much headroom sitting in the rack.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">64 GB RAM</span> <span class="homelab-tag">Multi-CPU</span> <span class="homelab-tag">Proxmox</span> <span class="homelab-tag">Mostly Idle</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/raspberry-pi.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Raspberry Pi 4 board">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('linux.svg')" class="icon" alt="">
            Raspberry Pi 4B
          </div>
          <span class="homelab-item-floor">IoT Zone</span> <span class="homelab-item-role">Spare</span>
          <div class="homelab-item-desc">
            Used to be the proxy server before I scaled up to the ThinkCentre. Retired from that job, now
            sitting spare for whatever small always-on task comes up next.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ex-Proxy</span> <span class="homelab-tag">ARM/Linux</span> <span class="homelab-tag">VLAN 10</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/switch5.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Small 5-port gigabit switch">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            Linksys SE3005
          </div>
          <span class="homelab-item-floor">Unused</span> <span class="homelab-item-role">Retired</span>
          <div class="homelab-item-desc">
            A small 5-port Gigabit switch that used to feed the access point and the SPA504G from the upstairs
            2-post rack. Both moved elsewhere, so it's still around but doesn't do anything right now.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">5-Port</span> <span class="homelab-tag">Gigabit</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/patch-panel.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Bedroom network patch panel">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('category.svg')" class="icon" alt="">
            Patch Panel — Bedroom
          </div>
          <span class="homelab-item-floor">Home Network</span> <span class="homelab-item-role">Cabling</span>
          <div class="homelab-item-desc">
            Distributes the room's Gigabit runs and feeds the 2.5G HORACO switch through the 10G SFP+
            transceiver, finally giving the upstairs rack a real backbone instead of relying on Wi-Fi.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">2.5G/10G Backbone</span> <span class="homelab-tag">Feeds HORACO</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/huawei-ax2.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Huawei AX2 WiFi 6 router in access point mode">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('information.svg')" class="icon" alt="">
            Huawei WiFi AX2 — Access Point
          </div>
          <span class="homelab-item-floor">Home Network</span> <span class="homelab-item-role">Access Point</span>
          <div class="homelab-item-desc">
            Wired to the HORACO 2.5G switch and set up in access-point mode, extending WiFi coverage
            up there without losing speed or stability compared to the main network.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">WiFi 6</span> <span class="homelab-tag">Access Point</span> <span class="homelab-tag">Wired Uplink</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/switch-25.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="2.5G switch for the upper floor">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            HORACO 2.5G
          </div>
          <span class="homelab-item-floor">Home Network</span> <span class="homelab-item-role">2.5G Switch</span>
          <div class="homelab-item-desc">
            2.5G switch that receives the 10G backbone through the SFP+ transceiver and distributes that
            speed to the wired side of the home network: the Mac Mini M1, the PCs and the AX2 access point.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">2.5G Switch</span> <span class="homelab-tag">10G Backbone</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/10g.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="10G SFP+ transceiver for network backbone">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('share.svg')" class="icon" alt="">
            10G SFP+ Transceiver
          </div>
          <span class="homelab-item-floor">Home Network</span> <span class="homelab-item-role">Backbone Uplink</span>
          <div class="homelab-item-desc">
            10G SFP+ transceiver used to connect to the network backbone from upstairs.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">10G Backbone</span> <span class="homelab-tag">RJ45 → SFP+</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/zero2w.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Raspberry Pi Zero 2 W board">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('linux.svg')" class="icon" alt="">
            Raspberry Pi Zero 2 W
          </div>
          <span class="homelab-item-floor">DMZ</span> <span class="homelab-item-role">No Fixed Role</span>
          <div class="homelab-item-desc">
            Used to be the phone PBX running Asterisk, until that job moved to a ThinkPad X270 running
            FreePBX. Now it lives in the DMZ with no fixed role, and since it has no Ethernet, it joins over the Cisco AP's 2.4 GHz IoT WiFi.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ex-PBX</span> <span class="homelab-tag">ARM/Linux</span> <span class="homelab-tag">WiFi 2.4 GHz</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/x270.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="ThinkPad X270 running FreePBX">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('servers.svg')" class="icon" alt="">
            ThinkPad X270 — FreePBX
          </div>
          <span class="homelab-item-floor">IoT Zone</span> <span class="homelab-item-role">VoIP PBX</span>
          <div class="homelab-item-desc">
            Took over phone duty from the Pi Zero 2W. Runs FreePBX as the SIP server on VLAN 20, and
            both IP phones register to it.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">FreePBX</span> <span class="homelab-tag">SIP Server</span> <span class="homelab-tag">VLAN 20</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/7911.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Cisco 7911 IP phone">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('toolbox.svg')" class="icon" alt="">
            Cisco 7911
          </div>
          <span class="homelab-item-floor">IoT Zone</span> <span class="homelab-item-role">VoIP Phone</span>
          <div class="homelab-item-desc">
            VoIP phone on VLAN 20 of the IoT zone, powered over PoE by the Enterasys and registered to
            FreePBX on the ThinkPad X270.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ethernet</span> <span class="homelab-tag">PoE</span> <span class="homelab-tag">VLAN 20</span>
          </div>
        </div>
      </div>

      <div class="homelab-item">
        <img :src="cdn('images/homelab/spa504g.jpg')" class="homelab-item-photo modal-image" data-modal-group="homelab" alt="Cisco SPA504G IP phone">
        <div class="homelab-item-body">
          <div class="homelab-item-title">
            <img :src="icon('toolbox.svg')" class="icon" alt="">
            Cisco SPA504G
          </div>
          <span class="homelab-item-floor">IoT Zone</span> <span class="homelab-item-role">VoIP Phone</span>
          <div class="homelab-item-desc">
            VoIP phone on VLAN 20 of the IoT zone, also registered to FreePBX on the ThinkPad X270.
          </div>
          <div class="homelab-item-specs">
            <span class="homelab-tag">Ethernet</span> <span class="homelab-tag">PoE</span> <span class="homelab-tag">Gotcha: it's technically in my bedroom, heh</span>
          </div>
        </div>
      </div>

    </div>
  </section>

  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('wrench.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Power &amp; UPS
    </div>
    <div class="homelab-card-body">
      <div class="power-grid">
        <div class="power-box">
          <img :src="cdn('images/homelab/ups.jpg')" class="power-box-photo modal-image" data-modal-group="homelab" alt="Hikvision UPS">
          <div class="power-box-body">
            <div class="power-box-title">
              <img :src="icon('wrench.svg')" class="icon" alt="">
              AC — Hikvision UPS
            </div>
            <div class="power-box-desc">
              Everything that runs on mains power — both ONTs, the FortiGate, the TP-Link switch, and all four
              servers on the ground floor — is backed by a Hikvision UPS.
            </div>
          </div>
        </div>
        <div class="power-box">
          <img :src="cdn('images/homelab/ups12.jpg')" class="power-box-photo modal-image" data-modal-group="homelab" alt="12V UPS for cameras">
          <div class="power-box-body">
            <div class="power-box-title">
              <img :src="icon('wrench.svg')" class="icon" alt="">
              DC — 12V Camera UPS
            </div>
            <div class="power-box-desc">
              Smaller DC loads, like the IP cameras, run off a dedicated 12V UPS instead — about 2.0A, roughly
              24W. A friend from university walked me through why sizing it that way makes sense, and it's
              worked great since.
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="homelab-card">
    <div class="homelab-card-header">
      <img :src="icon('open_source.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> What Runs Where
    </div>
    <div class="homelab-card-body homelab-stack-grid">
      <div>
        <div class="homelab-stack-title">ThinkCentre M70e — Gateway</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">Caddy</span> <span class="homelab-tag">Reverse Proxy</span> <span class="homelab-tag">Routing Only</span>
        </div>
      </div>
      <div>
        <div class="homelab-stack-title">"La Bestia" — Lab Server</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">Active Sites &amp; Services</span> <span class="homelab-tag">Ex-Minecraft Hosting</span>
        </div>
      </div>
      <div>
        <div class="homelab-stack-title">HP ProLiant DL360</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">Proxmox VE</span> <span class="homelab-tag">On-Demand Testing</span> <span class="homelab-tag">Heavy Workloads</span>
        </div>
      </div>
      <div>
        <div class="homelab-stack-title">Raspberry Pi 4B</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">Cold Spare</span> <span class="homelab-tag">Former Proxy</span>
        </div>
      </div>
      <div>
        <div class="homelab-stack-title">ThinkPad X270 — FreePBX</div>
        <div class="homelab-tag-list">
          <span class="homelab-tag">FreePBX</span> <span class="homelab-tag">SIP Server</span> <span class="homelab-tag">VLAN 20</span>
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
          <span class="homelab-roadmap-status done">Done</span>
          <div class="homelab-roadmap-text">
            <strong>CG-NAT bypass on Entel</strong> — got a real, reachable public IP on WAN1 instead of
            sharing one behind carrier NAT.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status done">Done</span>
          <div class="homelab-roadmap-text">
            <strong>Split gateway from compute</strong> — moved reverse-proxy duty onto its own dedicated
            box (the ThinkCentre) so the lab server going down doesn't take routing with it.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status done">Done</span>
          <div class="homelab-roadmap-text">
            <strong>Wire the house for 2 Gbps</strong> — the Mundo Pacífico line can already deliver it; the
            internal cabling, not yet.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status done">Done</span>
          <div class="homelab-roadmap-text">
            <strong>10G/2.5G RJ45 transceiver</strong> — off the Mundo Pacífico router's 10G port, finally
            giving the 2nd-floor rack a real uplink instead of relying on Wi-Fi.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status done">Done</span>
          <div class="homelab-roadmap-text">
            <strong>Expand the bedroom patch panel</strong> — to match what the transceiver upgrade ended up
            delivering.
          </div>
        </li>
        <li class="homelab-roadmap-item">
          <span class="homelab-roadmap-status planned">Idea</span>
          <div class="homelab-roadmap-text">
            <strong>Segment the DMZ</strong> — as the lab grows past "one flat zone," proper VLANs are the
            obvious next step. Not committed yet.
          </div>
        </li>
      </ul>
    </div>
  </section>
</template>
