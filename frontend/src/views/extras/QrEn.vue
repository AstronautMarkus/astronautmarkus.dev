<script setup lang="ts">
// Converted from the old Jinja page (main/qr_generator.html); English copy of the page.
import { useQrGenerator } from '@/composables/useQrGenerator'
import { icon } from '@/utils/assets'

useQrGenerator()
</script>

<template>
  <section class="pdfgen-card">
    <div class="pdfgen-card-header">
      <img :src="icon('qr.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> QR Generator
    </div>
    <div class="pdfgen-card-body">
      <p class="pdfgen-intro">
        Free QR codes, with style and without strings attached. What you type goes straight into the QR:
        no redirects, no account and no expiry date. Everything is generated in your browser,
        so this site never sees or keeps what you enter.
      </p>
    </div>
  </section>

  <div id="qr-app" class="qr-layout">
    <div>
      <section class="pdfgen-card">
        <div class="pdfgen-card-header">
          <img :src="icon('pencil.svg')" class="icon" alt=""> 1. Content
        </div>
        <div class="pdfgen-card-body">
          <div class="qr-types" role="radiogroup" aria-label="QR type">
            <label><input type="radio" name="qrtype" value="text" checked> Link / Text</label>
            <label><input type="radio" name="qrtype" value="wifi"> Wi-Fi</label>
            <label><input type="radio" name="qrtype" value="vcard"> Contact</label>
            <label><input type="radio" name="qrtype" value="email"> Email</label>
            <label><input type="radio" name="qrtype" value="sms"> SMS</label>
            <label><input type="radio" name="qrtype" value="tel"> Phone</label>
          </div>

          <fieldset class="qr-fields" id="qr-type-text" data-qr-type="text">
            <label class="qr-wide">Link or text
              <textarea name="text" rows="3" maxlength="2900">https://www.google.com</textarea>
            </label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-wifi" data-qr-type="wifi" hidden>
            <label>Network name (SSID) <input type="text" name="ssid" spellcheck="false"></label>
            <label>Password <input type="text" name="password" autocomplete="off" spellcheck="false"></label>
            <label>Security
              <select name="encryption">
                <option value="WPA">WPA / WPA2 / WPA3</option>
                <option value="WEP">WEP</option>
                <option value="nopass">No password</option>
              </select>
            </label>
            <label class="qr-check"><input type="checkbox" name="hiddenNet"> Hidden network</label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-vcard" data-qr-type="vcard" hidden>
            <label>First name <input type="text" name="first"></label>
            <label>Last name <input type="text" name="last"></label>
            <label>Company <input type="text" name="org"></label>
            <label>Job title <input type="text" name="title"></label>
            <label>Phone <input type="tel" name="phone"></label>
            <label>Email <input type="email" name="email"></label>
            <label class="qr-wide">Website <input type="url" name="url" placeholder="https://"></label>
            <label class="qr-wide">Address <input type="text" name="address"></label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-email" data-qr-type="email" hidden>
            <label>To <input type="email" name="to"></label>
            <label>Subject <input type="text" name="subject"></label>
            <label class="qr-wide">Message <textarea name="body" rows="3"></textarea></label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-sms" data-qr-type="sms" hidden>
            <label class="qr-wide">Number <input type="tel" name="phone" placeholder="+1 555 123 4567"></label>
            <label class="qr-wide">Message <textarea name="message" rows="3"></textarea></label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-tel" data-qr-type="tel" hidden>
            <label class="qr-wide">Number <input type="tel" name="phone" placeholder="+1 555 123 4567"></label>
          </fieldset>
        </div>
      </section>

      <section class="pdfgen-card">
        <div class="pdfgen-card-header">
          <img :src="icon('photos.svg')" class="icon" alt=""> 2. Design
        </div>
        <div class="pdfgen-card-body">
          <fieldset class="qr-fields" id="qr-design">
            <label>Dots
              <select name="dotType">
                <option value="square">Square</option>
                <option value="dots">Circles</option>
                <option value="rounded">Rounded</option>
                <option value="extra-rounded">Extra rounded</option>
                <option value="classy">Classy</option>
                <option value="classy-rounded">Classy rounded</option>
              </select>
            </label>
            <label>Error correction
              <select name="ecl">
                <option value="L">Low (7%)</option>
                <option value="M" selected>Medium (15%)</option>
                <option value="Q">High (25%)</option>
                <option value="H">Max (30%)</option>
              </select>
            </label>
            <label>Corners: frame
              <select name="cornerType">
                <option value="square">Square</option>
                <option value="extra-rounded">Rounded</option>
                <option value="dot">Circle</option>
              </select>
            </label>
            <label>Corners: center
              <select name="cornerDotType">
                <option value="square">Square</option>
                <option value="dot">Circle</option>
              </select>
            </label>
            <label>Dot color <input type="color" name="dotColor" value="#000000"></label>
            <label>Corner color <input type="color" name="cornerColor" value="#000000"></label>
            <label>Background color <input type="color" name="bgColor" value="#ffffff"></label>
            <label>Gradient second color <input type="color" name="dotColor2" value="#1d5fd6"></label>
            <label class="qr-check"><input type="checkbox" name="gradient"> Gradient on dots</label>
            <label class="qr-check"><input type="checkbox" name="transparent"> Transparent background</label>
            <label class="qr-wide">Margin <input type="range" name="margin" min="0" max="40" value="12"></label>
            <label>Logo (optional, never uploaded) <input type="file" id="qr-logo" accept="image/*"></label>
            <label>Logo size <input type="range" name="logoSize" min="0.15" max="0.5" step="0.05" value="0.35"></label>
            <label class="qr-check"><input type="checkbox" name="hideDots" checked> Clear dots behind the logo</label>
            <div><button type="button" id="qr-logo-remove" hidden>Remove logo</button></div>
          </fieldset>
        </div>
      </section>
    </div>

    <aside class="qr-preview-col">
      <section class="pdfgen-card">
        <div class="pdfgen-card-header">
          <img :src="icon('information.svg')" class="icon" alt=""> Preview
        </div>
        <div class="pdfgen-card-body">
          <div id="qr-preview" class="qr-preview" aria-label="QR code preview" role="img"></div>
          <p id="qr-status" class="qr-status" aria-live="polite"
            data-empty="Fill in the fields to generate your QR."
            data-too-long="Too much content for a QR code. Shorten it or lower the error correction."></p>
          <p id="qr-contrast-warning" class="qr-warning" hidden>
            <img :src="icon('warning.svg')" class="icon" alt="">
            Low contrast: many scanners won't read it. Use dark dots on a light background.
          </p>
          <label class="qr-size">PNG size
            <select id="qr-size">
              <option value="512">512 px</option>
              <option value="1024" selected>1024 px</option>
              <option value="2048">2048 px</option>
              <option value="4096">4096 px</option>
            </select>
          </label>
          <div class="qr-downloads">
            <button type="button" class="pdfgen-btn" data-qr-download="png">
              <img :src="icon('download_for_linux.svg')" class="icon" alt=""> PNG
            </button>
            <button type="button" class="pdfgen-btn" data-qr-download="svg">
              <img :src="icon('download_for_linux.svg')" class="icon" alt=""> SVG
            </button>
          </div>
          <div class="qr-payload-label">Exact QR content:</div>
          <pre id="qr-payload" class="qr-payload"></pre>
          <p class="pdfgen-note">That's everything inside it. No redirects, no middleman.</p>
        </div>
      </section>
    </aside>
  </div>

  <section class="pdfgen-card" id="why">
    <div class="pdfgen-card-header">
      <img :src="icon('warning.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Why Does This Exist?
    </div>
    <div class="pdfgen-card-body qr-prose">
      <p>
        A lot of "free" QR generators don't put your link inside the code. They put in a link to their own
        server, which then redirects to yours, and call it a "dynamic QR". It works great until the free
        trial ends: then your QR stops working, or starts sending people to a page asking you to pay.
        The menus, flyers and business cards you already printed are now hostages, and every scan went
        through them along the way.
      </p>
      <p>
        A QR code is text drawn as little squares. Making one costs nothing and needs no server. If you
        want a QR to google.com, the QR says google.com. That's it.
      </p>
      <p>
        Need to change where it points after printing? Point the QR to a page you own and change that
        page. Nobody needs to get paid for that.
      </p>
    </div>
  </section>

  <section class="pdfgen-card">
    <div class="pdfgen-card-header">
      <img :src="icon('wrench.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> About This Tool
    </div>
    <div class="pdfgen-card-body">
      <ul class="pdfgen-tech-list">
        <li><img :src="icon('computer_error.svg')" class="icon" alt=""><strong>Where it's made:</strong>&nbsp;in your browser. Once the page has loaded, it works even offline.</li>
        <li><img :src="icon('prohibition_button.svg')" class="icon" alt=""><strong>What's stored:</strong>&nbsp;nothing. The server never even receives what you type.</li>
        <li><img :src="icon('calendar.svg')" class="icon" alt=""><strong>Expiry:</strong>&nbsp;never. Your QR doesn't depend on this site.</li>
        <li><img :src="icon('download_for_linux.svg')" class="icon" alt=""><strong>Formats:</strong>&nbsp;PNG up to 4096 px and vector SVG for print. No watermark.</li>
        <li><img :src="icon('open_source.svg')" class="icon" alt=""><strong>Library:</strong>&nbsp;qr-code-styling (MIT), served from this site, no third-party CDN.</li>
      </ul>
    </div>
  </section>
</template>
