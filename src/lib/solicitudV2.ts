/**
 * El guion del formulario de solicitud para la página de la formación nueva
 * (/zz-marca-q7x3k9/formacion, 22/12/2026). Es una COPIA del de
 * src/pages/formacion/index.astro, palabra por palabra: mismos datos, mismo
 * origen, mismo Lead de Meta. Sirve a los dos caminos, la web y los anuncios: lo
 * que cambia entre ellos está en lib/caminoV2.ts.
 * ⚠️ Si se cambia allí, traerlo aquí. Al pasar esta página a la de verdad,
 * que /formacion use este archivo y se borre la copia.
 *
 * La «visita» del embudo no se cuenta mientras sea una prueba (bajo /zz-); al
 * pasar la página a su dirección, empieza sola (`paso`, lib/embudoV2.ts).
 */
import { aceptaPublicidad, permisoPublicidad } from './consentimientoV2'
import { leerUTM, guardarUTM } from './utm'
import { contextoDelLead } from './recorrido'
import { marcarPaso } from './pasosEmbudo'
import { paso } from './embudoV2'
import { caminoActual, CON_VIDEO } from './caminoV2'
import { CLAVE_DATOS, PIXEL_META, conLaEntrada, telefonoCompleto, type DatosAdmision } from './admision'

export function engancharSolicitud() {
  const C = caminoActual()
  guardarUTM()
  paso(C.embudo, 'visita')

  const leer = <T>(k: string): T | null => {
    try { const v = localStorage.getItem(k); return v ? (JSON.parse(v) as T) : null } catch { return null }
  }
  const guardar = (k: string, v: unknown) => { try { localStorage.setItem(k, JSON.stringify(v)) } catch {} }
  const previos = leer<DatosAdmision>(CLAVE_DATOS)
  let enviado = false

  // ── Los formularios de la página ──────────────────────
  document.querySelectorAll<HTMLFormElement>('[data-fv-form]').forEach((form) => {
    const campo = <T extends HTMLElement>(n: string) => form.querySelector(`[data-campo="${n}"]`) as T
    const nombreEl = campo<HTMLInputElement>('nombre')
    const emailEl = campo<HTMLInputElement>('email')
    const telEl = campo<HTMLInputElement>('tel')
    const sel = campo<HTMLSelectElement>('prefijo')
    const pintarPrefijo = () => {
      const o = sel.options[sel.selectedIndex]
      campo('prefijo-ver').textContent = `${o.dataset.bandera} ${o.dataset.prefijo}`
    }
    sel.addEventListener('change', pintarPrefijo)

    // Quien vuelve: sus datos ya puestos.
    if (previos) {
      nombreEl.value = previos.first_name || ''
      emailEl.value = previos.email || ''
      const op = Array.from(sel.options).find((o) => previos.phone?.startsWith(o.dataset.prefijo || '~') && o.dataset.pais === previos.pais)
      if (op) {
        sel.value = op.value
        pintarPrefijo()
        telEl.value = previos.phone.slice((op.dataset.prefijo || '').length)
      }
    }

    // El prefijo de Bélgica, solo (08/10). La campaña va a Países Bajos y
    // Bélgica, y el desplegable sale siempre en +31: un belga que no lo
    // cambiara dejaría un número que no existe. Dos pistas, y ninguna manda
    // si la persona ya ha elegido el prefijo a mano:
    //  - la zona horaria del móvil: Europe/Brussels → +32;
    //  - lo que escribe: 045-049… es un móvil belga (los de NL son 06), y
    //    06… con +32 puesto es uno de NL.
    let prefijoAMano = false
    sel.addEventListener('change', () => { prefijoAMano = true })
    const elegirPrefijo = (prefijo: string) => {
      const o = Array.from(sel.options).find((x) => x.dataset.prefijo === prefijo)
      if (o && sel.value !== o.value) { sel.value = o.value; pintarPrefijo() }
    }
    if (!previos) {
      try { if (Intl.DateTimeFormat().resolvedOptions().timeZone === 'Europe/Brussels') elegirPrefijo('+32') } catch {}
    }
    telEl.addEventListener('input', () => {
      if (prefijoAMano) return
      const d = telEl.value.replace(/\D/g, '')
      const actual = sel.options[sel.selectedIndex]?.dataset.prefijo
      if (actual === '+31' && /^04[5-9]/.test(d)) elegirPrefijo('+32')
      else if (actual === '+32' && /^06/.test(d)) elegirPrefijo('+31')
    })

    form.addEventListener('submit', (e) => {
      e.preventDefault()
      if (enviado) return
      const nombre = nombreEl.value.trim()
      const email = emailEl.value.trim().toLowerCase()
      const opcion = sel.options[sel.selectedIndex]
      const phone = telefonoCompleto(opcion.dataset.prefijo || '', telEl.value)
      const ok = nombre.length > 0 && /\S+@\S+\.\S+/.test(email) && phone.replace(/\D/g, '').length >= 8
      campo('err').classList.toggle('visible', !ok)
      if (!ok) return
      enviado = true
      const boton = campo<HTMLButtonElement>('enviar')
      boton.disabled = true
      boton.classList.add('enviando')

      const datos: DatosAdmision = { first_name: nombre, email, phone, pais: opcion.dataset.pais || '' }
      guardar(CLAVE_DATOS, datos)

      // A la escuela, como la ventanita del proceso de admisión: ya es una
      // matrícula ("pidió plaza") y entra en systeme.io con «Admisión - datos».
      // Se ESPERA la respuesta (como mucho 10 s): el Lead del píxel solo se
      // manda si el servidor la ha guardado (ver abajo).
      const corte = new AbortController()
      const reloj = setTimeout(() => corte.abort(), 10000)
      // El id del Lead, el MISMO para el píxel del navegador y para el que
      // manda el servidor (CAPI): con él, Meta lo cuenta una sola vez.
      const leadId = `lead-${Date.now()}-${Math.random().toString(36).slice(2, 10)}`
      // Si en esta visita ya se contó el Lead (reenvío), el servidor tampoco
      // lo vuelve a mandar.
      const leadYaContado = (() => { try { return !!sessionStorage.getItem(C.lead) } catch { return false } })()
      fetch('/api/cualificacion', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        keepalive: true,
        signal: corte.signal,
        body: JSON.stringify({
          parcial: true,
          matricula: true,
          hito: 'datos',
          embudo: 'admision',
          origen: C.origen,
          video: CON_VIDEO ? 'empezado' : '',
          first_name: nombre,
          last_name: '',
          email,
          phone,
          website: campo<HTMLInputElement>('hp').value,
          respuestas: {},
          textos: {},
          ...contextoDelLead(),
          ...leerUTM(),
          // Si no se mide a esta persona, el servidor tampoco avisa a Meta.
          lead_event_id: leadYaContado || !aceptaPublicidad() ? '' : leadId,
          lead_contenido: C.contenido,
          publicidad: permisoPublicidad(),
          pagina: location.href,
        }),
      })
        .then(async (r) => r.ok && (await r.json().catch(() => ({})))?.ok !== false)
        .catch(() => false)
        .then((guardado) => {
          clearTimeout(reloj)
          // Quien ha rechazado la publicidad en esta misma página no sale hacia Meta.
          const fbq = aceptaPublicidad() ? (window as any).fbq : undefined
          // Píxel: la misma marca que el proceso de admisión, para no contar doble.
          try {
            if (!sessionStorage.getItem('lead-agendar')) {
              sessionStorage.setItem('lead-agendar', '1')
              fbq?.('track', 'SubmitApplication', { content_name: C.contenido })
            }
          } catch {}
          // ⚠️ El "Lead" (en Meta, «Cliente potencial») es la conversión con
          // la que se optimiza la campaña de esta página (07/10). SOLO cuando
          // el servidor ha contestado OK: nunca al pulsar ni al cargar (si
          // no, se cuentan leads que no han llegado a la escuela). Antes, el
          // píxel se vuelve a arrancar con el correo, el teléfono y el nombre
          // (coincidencia avanzada; el píxel los cifra): así Meta reconoce a
          // la persona y atribuye mejor. Una vez por visita, con el eventID que
          // también lleva el Lead del servidor (CAPI): Meta deduplica.
          if (guardado) {
            try {
              if (!sessionStorage.getItem(C.lead)) {
                sessionStorage.setItem(C.lead, 'hecho')
                fbq?.('init', PIXEL_META, { em: email, ph: phone.replace(/\D/g, ''), fn: nombre.toLowerCase() })
                fbq?.('track', 'Lead', { content_name: C.contenido }, { eventID: leadId })
              }
            } catch {
              fbq?.('track', 'Lead', { content_name: C.contenido })
            }
          }
          // Al vídeo o, sin él, a las preguntas (CON_VIDEO en caminoV2.ts), con TODA la dirección de entrada (?fbclid=, ?utm_…):
          // sin el fbclid no hay cookie _fbc y Meta pierde la atribución.
          // `d=1`: por si el navegador no deja guardar nada (ventana
          // privada), que la página del vídeo no le devuelva aquí. Medio
          // segundo de margen para que salga el aviso del píxel.
          marcarPaso(C.embudo, 'datos')
          setTimeout(() => { window.location.href = conLaEntrada(C.siguiente, { d: '1' }) }, guardado ? 500 : 150)
        })
    })
  })
}
