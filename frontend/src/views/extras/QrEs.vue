<script setup lang="ts">
// Converted from the old Jinja page (main/qr_generator_es.html); Spanish copy of the page.
import { useQrGenerator } from '@/composables/useQrGenerator'
import { icon } from '@/utils/assets'

useQrGenerator()
</script>

<template>
  <section class="pdfgen-card">
    <div class="pdfgen-card-header">
      <img :src="icon('qr.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Generador de QR
    </div>
    <div class="pdfgen-card-body">
      <p class="pdfgen-intro">
        Códigos QR gratis, con diseño y sin trampas. Lo que escribes va directo dentro del QR:
        sin redirecciones, sin cuenta y sin fecha de vencimiento. Todo se genera en tu navegador,
        así que este sitio nunca ve ni guarda lo que pones.
      </p>
    </div>
  </section>

  <div id="qr-app" class="qr-layout">
    <div>
      <section class="pdfgen-card">
        <div class="pdfgen-card-header">
          <img :src="icon('pencil.svg')" class="icon" alt=""> 1. Contenido
        </div>
        <div class="pdfgen-card-body">
          <div class="qr-types" role="radiogroup" aria-label="Tipo de QR">
            <label><input type="radio" name="qrtype" value="text" checked> Enlace / Texto</label>
            <label><input type="radio" name="qrtype" value="wifi"> Wi-Fi</label>
            <label><input type="radio" name="qrtype" value="vcard"> Contacto</label>
            <label><input type="radio" name="qrtype" value="email"> Email</label>
            <label><input type="radio" name="qrtype" value="sms"> SMS</label>
            <label><input type="radio" name="qrtype" value="tel"> Teléfono</label>
          </div>

          <fieldset class="qr-fields" id="qr-type-text" data-qr-type="text">
            <label class="qr-wide">Enlace o texto
              <textarea name="text" rows="3" maxlength="2900">https://www.google.com</textarea>
            </label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-wifi" data-qr-type="wifi" hidden>
            <label>Nombre de la red (SSID) <input type="text" name="ssid" spellcheck="false"></label>
            <label>Contraseña <input type="text" name="password" autocomplete="off" spellcheck="false"></label>
            <label>Seguridad
              <select name="encryption">
                <option value="WPA">WPA / WPA2 / WPA3</option>
                <option value="WEP">WEP</option>
                <option value="nopass">Sin contraseña</option>
              </select>
            </label>
            <label class="qr-check"><input type="checkbox" name="hiddenNet"> Red oculta</label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-vcard" data-qr-type="vcard" hidden>
            <label>Nombre <input type="text" name="first"></label>
            <label>Apellido <input type="text" name="last"></label>
            <label>Empresa <input type="text" name="org"></label>
            <label>Cargo <input type="text" name="title"></label>
            <label>Teléfono <input type="tel" name="phone"></label>
            <label>Email <input type="email" name="email"></label>
            <label class="qr-wide">Sitio web <input type="url" name="url" placeholder="https://"></label>
            <label class="qr-wide">Dirección <input type="text" name="address"></label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-email" data-qr-type="email" hidden>
            <label>Para <input type="email" name="to"></label>
            <label>Asunto <input type="text" name="subject"></label>
            <label class="qr-wide">Mensaje <textarea name="body" rows="3"></textarea></label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-sms" data-qr-type="sms" hidden>
            <label class="qr-wide">Número <input type="tel" name="phone" placeholder="+56 9 1234 5678"></label>
            <label class="qr-wide">Mensaje <textarea name="message" rows="3"></textarea></label>
          </fieldset>

          <fieldset class="qr-fields" id="qr-type-tel" data-qr-type="tel" hidden>
            <label class="qr-wide">Número <input type="tel" name="phone" placeholder="+56 9 1234 5678"></label>
          </fieldset>
        </div>
      </section>

      <section class="pdfgen-card">
        <div class="pdfgen-card-header">
          <img :src="icon('photos.svg')" class="icon" alt=""> 2. Diseño
        </div>
        <div class="pdfgen-card-body">
          <fieldset class="qr-fields" id="qr-design">
            <label>Puntos
              <select name="dotType">
                <option value="square">Cuadrados</option>
                <option value="dots">Círculos</option>
                <option value="rounded">Redondeados</option>
                <option value="extra-rounded">Muy redondeados</option>
                <option value="classy">Elegantes</option>
                <option value="classy-rounded">Elegantes redondeados</option>
              </select>
            </label>
            <label>Corrección de errores
              <select name="ecl">
                <option value="L">Baja (7%)</option>
                <option value="M" selected>Media (15%)</option>
                <option value="Q">Alta (25%)</option>
                <option value="H">Máxima (30%)</option>
              </select>
            </label>
            <label>Esquinas: marco
              <select name="cornerType">
                <option value="square">Cuadrado</option>
                <option value="extra-rounded">Redondeado</option>
                <option value="dot">Círculo</option>
              </select>
            </label>
            <label>Esquinas: centro
              <select name="cornerDotType">
                <option value="square">Cuadrado</option>
                <option value="dot">Círculo</option>
              </select>
            </label>
            <label>Color de puntos <input type="color" name="dotColor" value="#000000"></label>
            <label>Color de esquinas <input type="color" name="cornerColor" value="#000000"></label>
            <label>Color de fondo <input type="color" name="bgColor" value="#ffffff"></label>
            <label>Segundo color del degradado <input type="color" name="dotColor2" value="#1d5fd6"></label>
            <label class="qr-check"><input type="checkbox" name="gradient"> Degradado en los puntos</label>
            <label class="qr-check"><input type="checkbox" name="transparent"> Fondo transparente</label>
            <label class="qr-wide">Margen <input type="range" name="margin" min="0" max="40" value="12"></label>
            <label>Logo (opcional, no se sube a ningún lado) <input type="file" id="qr-logo" accept="image/*"></label>
            <label>Tamaño del logo <input type="range" name="logoSize" min="0.15" max="0.5" step="0.05" value="0.35"></label>
            <label class="qr-check"><input type="checkbox" name="hideDots" checked> Despejar puntos detrás del logo</label>
            <div><button type="button" id="qr-logo-remove" hidden>Quitar logo</button></div>
          </fieldset>
        </div>
      </section>
    </div>

    <aside class="qr-preview-col">
      <section class="pdfgen-card">
        <div class="pdfgen-card-header">
          <img :src="icon('information.svg')" class="icon" alt=""> Vista previa
        </div>
        <div class="pdfgen-card-body">
          <div id="qr-preview" class="qr-preview" aria-label="Vista previa del código QR" role="img"></div>
          <p id="qr-status" class="qr-status" aria-live="polite"
            data-empty="Completa los campos para generar tu QR."
            data-too-long="Demasiado contenido para un QR. Acorta el texto o baja la corrección de errores."></p>
          <p id="qr-contrast-warning" class="qr-warning" hidden>
            <img :src="icon('warning.svg')" class="icon" alt="">
            Poco contraste: muchos lectores no podrán escanearlo. Usa puntos oscuros sobre fondo claro.
          </p>
          <label class="qr-size">Tamaño del PNG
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
          <div class="qr-payload-label">Contenido exacto del QR:</div>
          <pre id="qr-payload" class="qr-payload"></pre>
          <p class="pdfgen-note">Esto es todo lo que va dentro. Sin redirecciones ni intermediarios.</p>
        </div>
      </section>
    </aside>
  </div>

  <section class="pdfgen-card" id="why">
    <div class="pdfgen-card-header">
      <img :src="icon('warning.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> ¿Por Qué Existe Esto?
    </div>
    <div class="pdfgen-card-body qr-prose">
      <p>
        Muchos generadores de QR "gratis" no meten tu enlace dentro del código. Meten un enlace a su
        propio servidor, que después redirige al tuyo, y le llaman "QR dinámico". Funciona perfecto hasta
        que se acaba la prueba gratis: ahí tu QR deja de funcionar o empieza a mandar a la gente a una
        página que te pide pagar. Los menús, volantes y tarjetas que ya imprimiste quedan de rehenes,
        y de pasada cada escaneo pasa por ellos.
      </p>
      <p>
        Un QR es texto dibujado en cuadritos. Hacerlo no cuesta nada y no necesita servidor. Si quieres
        un QR a google.com, el QR dice google.com y listo.
      </p>
      <p>
        ¿Necesitas cambiar el destino después de imprimir? Apunta el QR a una página tuya y cambia esa
        página. No hay que pagarle a nadie por eso.
      </p>
    </div>
  </section>

  <section class="pdfgen-card">
    <div class="pdfgen-card-header">
      <img :src="icon('wrench.svg')" class="icon" alt=""> <img :src="icon('bullet_arrow_right.svg')" alt="" class="nav-icon"> Sobre Esta Herramienta
    </div>
    <div class="pdfgen-card-body">
      <ul class="pdfgen-tech-list">
        <li><img :src="icon('computer_error.svg')" class="icon" alt=""><strong>Dónde se genera:</strong>&nbsp;en tu navegador. Una vez cargada la página, funciona hasta sin internet.</li>
        <li><img :src="icon('prohibition_button.svg')" class="icon" alt=""><strong>Qué se guarda:</strong>&nbsp;nada. El servidor ni siquiera recibe lo que escribes.</li>
        <li><img :src="icon('calendar.svg')" class="icon" alt=""><strong>Vencimiento:</strong>&nbsp;nunca. Tu QR no depende de este sitio.</li>
        <li><img :src="icon('download_for_linux.svg')" class="icon" alt=""><strong>Formatos:</strong>&nbsp;PNG hasta 4096 px y SVG vectorial para imprenta. Sin marca de agua.</li>
        <li><img :src="icon('open_source.svg')" class="icon" alt=""><strong>Librería:</strong>&nbsp;qr-code-styling (MIT), servida desde este mismo sitio, sin CDN de terceros.</li>
      </ul>
    </div>
  </section>
</template>
