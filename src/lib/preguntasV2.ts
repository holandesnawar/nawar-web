/**
 * El guion de las preguntas de admisión con la marca nueva (22/12/2026). Es el
 * de src/pages/formacion/proceso-de-admision.astro, con los tres caminos en
 * uno: lo único que cambia entre ellos son los nombres con los que se avisa.
 * ⚠️ Mientras la web nueva sea una prueba, un cambio allí hay que traerlo aquí.
 * Al pasarla a la de verdad, las cuatro copias de siempre sobran.
 */
import { aceptaPublicidad, permisoPublicidad } from './consentimientoV2'
import { leerUTM, guardarUTM } from './utm'
import { contextoDelLead } from './recorrido'
import { CLAVE_DATOS, CLAVE_VIDEO, type DatosAdmision } from './admision'
import { CON_VIDEO } from './caminoV2'
import { nuevoEventId } from './metaNavegador'
import { encenderCasas, paso as marcar } from './embudoV2'

/** `embudo` false = pedir la llamada directamente (/proceso-agendar): no
 *  cuenta en el embudo ni coge los datos del vídeo. */
const MODOS = {
  web: { embudo: 'web', solicitud: 'Formación Nawar web', contenido: 'Formación Nawar web' },
  anuncio: { embudo: 'anuncio', solicitud: 'Formación Nawar FB', contenido: 'Formación Nawar FB' },
  admision: { embudo: 'admision', solicitud: 'Solicitud de plaza (agendar)', contenido: 'Proceso de admisión' },
  llamada: { embudo: false, solicitud: 'Solicitud de plaza (agendar)', contenido: '' },
} as const

export function engancharPreguntas() {
  const pagina = document.getElementById('ag-page') as HTMLElement
  const M = MODOS[(pagina.dataset.modo || 'web') as keyof typeof MODOS]
  const paso = (p: 'formulario' | 'preguntas' | 'reserva') => { if (M.embudo) marcar(M.embudo, p) }
  guardarUTM()
  // KPIs del panel (20/10): llegó al formulario de admisión.
  // Sin vídeo, /proceso-de-admision empieza aquí: es la visita, y los datos se piden dentro.
  const pideDatos = M.embudo === 'admision' && !CON_VIDEO
  if (pideDatos) marcar('admision', 'visita')
  else paso('formulario')

  const form = document.getElementById('ag-form') as HTMLFormElement

  // Lo que viene del paso 1 y 2 (src/lib/admision.ts). Con los datos, se
  // rellenan y "Empezar" va directo a la primera pregunta.
  const leerLocal = <T,>(k: string): T | null => {
    try { const v = localStorage.getItem(k); return v ? (JSON.parse(v) as T) : null } catch { return null }
  }
  const delPaso1 = leerLocal<DatosAdmision>(CLAVE_DATOS)
  // Sin vídeo en este camino no se dice que lo empezó: solo si lo vio otro día.
  const visto = leerLocal<string>(CLAVE_VIDEO) === 'visto'
  const EMBUDO = M.embudo ? { embudo: 'admision', video: visto ? 'visto' : CON_VIDEO ? 'empezado' : '' } : {}
  if (M.embudo && delPaso1) {
    ;(document.getElementById('first_name') as HTMLInputElement).value = delPaso1.first_name || ''
    ;(document.getElementById('email') as HTMLInputElement).value = delPaso1.email || ''
    ;(document.getElementById('phone') as HTMLInputElement).value = delPaso1.phone || ''
    if (delPaso1.first_name && delPaso1.email && delPaso1.phone) {
      ;(document.getElementById('ag-empezar') as HTMLButtonElement).dataset.go = 'q0'
    }
  }
  const panes = Array.from(form.querySelectorAll<HTMLElement>('.ag-pane'))
  const preguntas = panes.filter((p) => p.dataset.clave)
  const fill = document.getElementById('ag-fill') as HTMLElement
  const respuestas: Record<string, string> = {}
  const textos: Record<string, string> = {}
  // La línea: intro 0 %, datos un tramo, y cada pregunta otro.
  const tramos = preguntas.length + 1
  let actual = 'intro'
  let saltando: number | null = null

  const mostrar = (id: string) => {
    if (saltando) { clearTimeout(saltando); saltando = null }
    actual = id
    panes.forEach((p) => { p.hidden = p.dataset.pane !== id })
    // La portada va centrada y sin la línea de progreso, como la de UDIA.
    pagina.classList.toggle('ag-en-portada', id === 'intro')
    let hecho = 0
    if (id === 'datos') hecho = 0.5
    else if (id.startsWith('q')) hecho = 1 + Number(id.slice(1))
    else if (['enviando', 'encajas', 'noreserva', 'apto', 'noapto', 'reservada'].includes(id)) hecho = tramos
    // La calle: una casa por los datos y otra por cada pregunta contestada.
    encenderCasas(id === 'intro' ? 0 : Math.ceil(hecho))
    fill.style.width = `${Math.min(100, Math.round((hecho / tramos) * 100))}%`
    window.scrollTo({ top: 0, behavior: 'smooth' })
    // La pregunta abierta: el cursor ya dentro, sin tener que tocar.
    const pane = panes.find((p) => p.dataset.pane === id)
    const area = pane?.querySelector<HTMLTextAreaElement>('.ag-textarea')
    if (area) setTimeout(() => area.focus(), 60)
  }

  const val = (id: string) => (document.getElementById(id) as HTMLInputElement).value.trim()
  const datosOk = () => {
    const ok = val('first_name').length > 0 && /\S+@\S+\.\S+/.test(val('email')) && val('phone').replace(/\D/g, '').length >= 7
    ;(document.getElementById('ag-err-datos') as HTMLElement).classList.toggle('visible', !ok)
    return ok
  }

  form.querySelectorAll<HTMLButtonElement>('[data-go]').forEach((b) => {
    b.addEventListener('click', () => {
      const destino = b.dataset.go as string
      if (destino === 'q0') {
        if (!datosOk()) return
        if (pideDatos) {
          marcar('admision', 'datos')
          paso('formulario')
        }
        // Lo que hacía la ventanita del vídeo: su matrícula y la etiqueta de systeme.io, una vez.
        const primera = pideDatos && !delPaso1
        if (primera) recordarDatos()
        guardarParcial('', primera ? { matricula: true, hito: 'datos' } : {})
        contarLead()
      }
      mostrar(destino)
    })
  })

  // En cuanto deja sus datos, la escuela ya lo sabe: si cierra a mitad, sale
  // en Panel → Llamadas como "No terminó" y se le puede escribir. Y después,
  // con cada respuesta, se manda otra vez con lo que lleva contestado: quien
  // se va en la pregunta 5 deja cuatro respuestas con las que llamarle en
  // frío. La escuela reescribe su misma línea, no crea otra. Sin esperar la
  // respuesta: la persona no nota nada, y keepalive lo deja salir aunque
  // cierre la pestaña justo después.
  // Aviso al píxel de Meta al dejar los datos, con SU PROPIO evento
  // (SubmitApplication) y NO "Lead": el "Lead" lo disparan las guías y es con
  // lo que miden las campañas. Con "Lead" aquí, quien baja la guía y luego
  // pasa por /agendar contaba dos veces y los números de la guía salían
  // inflados (el usuario lo vio el 29/09). Una vez por visita. Con ?. porque
  // el píxel puede no estar (bloqueadores).
  const contarLead = () => {
    const evento = () => (window as any).fbq?.('track', 'SubmitApplication', { content_name: M.solicitud })
    try {
      if (sessionStorage.getItem('lead-agendar')) return
      sessionStorage.setItem('lead-agendar', '1')
    } catch {}
    evento()
  }

  const recordarDatos = () => {
    try { localStorage.setItem(CLAVE_DATOS, JSON.stringify({ first_name: val('first_name'), email: val('email').toLowerCase(), phone: val('phone') })) } catch {}
  }

  let parcialEnviado = ''
  const guardarParcial = (ultima = '', mas: Record<string, unknown> = {}) => {
    const email = val('email').toLowerCase()
    if (!email) return
    const cuerpo = JSON.stringify({
      parcial: true,
      ...EMBUDO,
      ...mas,
      first_name: val('first_name'),
      last_name: val('last_name'),
      email,
      phone: val('phone'),
      website: (document.getElementById('ag-hp') as HTMLInputElement).value,
      respuestas,
      textos,
      ultima,
      publicidad: permisoPublicidad(),
      pagina: location.href,
      ...contextoDelLead(),
      ...leerUTM(),
    })
    // Si no ha cambiado nada (volvió atrás y adelante), no se repite.
    if (cuerpo === parcialEnviado) return
    parcialEnviado = cuerpo
    try {
      fetch('/api/cualificacion', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        keepalive: true,
        body: cuerpo,
      }).catch(() => {})
    } catch {}
  }

  const indice = (pane: HTMLElement) => Number((pane.dataset.pane as string).slice(1))
  const siguiente = async (pane: HTMLElement) => {
    const i = indice(pane)
    if (i + 1 < preguntas.length) {
      // La última no: esa la manda entera enviar().
      guardarParcial(pane.dataset.clave as string)
      mostrar(`q${i + 1}`)
    } else await enviar()
  }

  /** Elegir una opción (o un punto de la escala): se marca y, tras un
   *  respiro para verla marcada, pasa sola a la siguiente. Como Typeform. */
  const elegir = (pane: HTMLElement, btn: HTMLButtonElement) => {
    pane.querySelectorAll('[role="radio"]').forEach((b) => b.setAttribute('aria-checked', 'false'))
    btn.setAttribute('aria-checked', 'true')
    respuestas[pane.dataset.clave as string] = btn.dataset.valor as string
    pane.querySelector('[data-err]')?.classList.remove('visible')
    if (saltando) clearTimeout(saltando)
    // Una opción que pide algo más ("En otro país" → cuál): se abre su campo
    // y NO pasa sola; sigue con Intro o "Aceptar". Las demás cierran el campo.
    let abierto: HTMLInputElement | null = null
    pane.querySelectorAll<HTMLElement>('[data-detalle-de]').forEach((caja) => {
      const input = caja.querySelector<HTMLInputElement>('input') as HTMLInputElement
      const toca = caja.dataset.detalleDe === btn.dataset.valor
      caja.hidden = !toca
      if (toca) abierto = input
      else delete textos[input.dataset.detalleClave as string]
    })
    if (abierto) {
      setTimeout(() => (abierto as HTMLInputElement).focus(), 60)
      return
    }
    saltando = window.setTimeout(() => { saltando = null; siguiente(pane) }, 420)
  }

  preguntas.forEach((pane) => {
    pane.querySelectorAll<HTMLButtonElement>('[role="radio"]').forEach((btn) => {
      btn.addEventListener('click', () => elegir(pane, btn))
    })
    pane.querySelectorAll<HTMLInputElement>('[data-detalle-clave]').forEach((input) => {
      input.addEventListener('input', () => {
        textos[input.dataset.detalleClave as string] = input.value
        if (input.value.trim().length >= 2) pane.querySelector('[data-err]')?.classList.remove('visible')
      })
      input.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') { e.preventDefault(); continuar(pane) }
      })
    })
    const area = pane.querySelector<HTMLTextAreaElement>('.ag-textarea')
    if (area) {
      area.addEventListener('input', () => {
        textos[pane.dataset.clave as string] = area.value
        if (area.value.trim().length >= Number(area.dataset.minimo || 0)) pane.querySelector('[data-err]')?.classList.remove('visible')
      })
      // Intro = continuar; Mayús+Intro = párrafo nuevo (como Typeform).
      area.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); continuar(pane) }
      })
    }
  })

  const completa = (pane: HTMLElement) => {
    const area = pane.querySelector<HTMLTextAreaElement>('.ag-textarea')
    if (area) return area.value.trim().length >= Number(area.dataset.minimo || 0)
    const elegida = respuestas[pane.dataset.clave as string]
    if (!elegida) return false
    // Si la elegida pide un detalle (el país), hace falta escribirlo.
    const caja = pane.querySelector<HTMLElement>(`[data-detalle-de="${elegida}"]`)
    if (caja) return (caja.querySelector('input') as HTMLInputElement).value.trim().length >= 2
    return true
  }

  const continuar = async (pane: HTMLElement) => {
    if (!completa(pane)) {
      pane.querySelector('[data-err]')?.classList.add('visible')
      return
    }
    await siguiente(pane)
  }

  form.querySelectorAll<HTMLButtonElement>('[data-continuar]').forEach((b) => {
    b.addEventListener('click', () => {
      const pane = panes.find((p) => p.dataset.pane === b.dataset.continuar) as HTMLElement
      continuar(pane)
    })
  })

  // Teclado: la letra elige la opción (o el número, en la escala); Intro
  // continúa. Solo en las preguntas, y nunca mientras se escribe en un campo.
  document.addEventListener('keydown', (e) => {
    if (actual === 'encajas' && !e.metaKey && !e.ctrlKey && !e.altKey) {
      const b = compromiso.querySelector<HTMLElement>(`[data-letra="${e.key.toUpperCase()}"]`)
      if (b) { e.preventDefault(); responderCompromiso(b) }
      return
    }
    if (!actual.startsWith('q')) return
    const objetivo = e.target as HTMLElement | null
    if (objetivo && (objetivo.tagName === 'INPUT' || objetivo.tagName === 'TEXTAREA')) return
    const pane = panes.find((p) => p.dataset.pane === actual) as HTMLElement
    if (e.key === 'Enter') { e.preventDefault(); continuar(pane); return }
    const tecla = e.key.toUpperCase()
    const btn = pane.querySelector<HTMLButtonElement>(`[role="radio"][data-letra="${tecla}"]`)
    if (btn && !e.metaKey && !e.ctrlKey && !e.altKey) { e.preventDefault(); elegir(pane, btn) }
  })

  // ── La reserva, con el calendario de Calendly dentro de la página ──────
  // El script de Calendly se carga solo aquí, al llegar a esta pantalla: los
  // que no encajan nunca lo descargan.
  const calendario = document.getElementById('ag-calendario') as HTMLElement
  const cajaCal = document.getElementById('ag-calendly') as HTMLElement
  let calendlyPuesto = false

  const cargarScript = () =>
    new Promise<void>((ok, mal) => {
      if ((window as any).Calendly) return ok()
      const sc = document.createElement('script')
      sc.src = 'https://assets.calendly.com/assets/external/widget.js'
      sc.async = true
      sc.onload = () => ok()
      sc.onerror = () => mal(new Error('calendly'))
      document.head.appendChild(sc)
    })

  const ponerCalendario = async () => {
    if (calendlyPuesto) return
    calendlyPuesto = true
    const base = calendario.dataset.url as string
    const nombre = `${val('first_name')} ${val('last_name')}`.trim()
    // Colores de la marca (Calendly los aplica si el plan lo permite; si no,
    // los ignora sin romper nada) y sin el aviso de cookies encima.
    // Sin el bloque de detalles del evento (duración, notas…): el texto de la
    // izquierda ya lo cuenta, y así el calendario empieza arriba del todo y
    // cabe sin tener que bajar.
    const url = `${base}${base.includes('?') ? '&' : '?'}hide_event_type_details=1&hide_landing_page_details=1&hide_gdpr_banner=1&primary_color=2a10a8`
    try {
      await cargarScript()
      ;(window as any).Calendly.initInlineWidget({
        url,
        parentElement: cajaCal,
        prefill: { name: nombre, email: val('email').toLowerCase() },
      })
    } catch {
      // Si el script no carga (bloqueador, red), queda el enlace de debajo.
      calendario.classList.add('ag-cal-fallo')
    }
  }

  const esEscritorio = () => window.matchMedia('(min-width: 900px)').matches
  const compromiso = document.getElementById('ag-compromiso') as HTMLElement

  // Encaja → primero la pantalla "Encajas" con el compromiso de asistir.
  const abrirReserva = () => {
    const nombre = val('first_name')
    document.querySelectorAll<HTMLElement>('[data-nombre]').forEach((el) => { el.textContent = nombre ? `${nombre}, ` : '' })
    compromiso.querySelectorAll('[role="radio"]').forEach((b) => b.setAttribute('aria-checked', 'false'))
    mostrar('encajas')
  }

  // "Sí, voy a asistir" → el calendario. En el ordenador, media página con el
  // texto al lado. En el móvil, a pantalla completa con una X para volver.
  const irAlCalendario = () => {
    mostrar('apto')
    calendario.classList.add('abierto')
    // Ordenador: la página entera se parte en dos mitades, sin la línea de
    // pasos ni el logo de arriba, con Calendly desde arriba del todo.
    if (esEscritorio()) document.body.classList.add('ag-split')
    else document.body.classList.add('ag-cal-movil')
    ponerCalendario()
  }

  const cerrarCalendario = () => {
    calendario.classList.remove('abierto')
    document.body.classList.remove('ag-cal-movil', 'ag-split')
    abrirReserva()
  }

  const responderCompromiso = (btn: HTMLElement) => {
    compromiso.querySelectorAll('[role="radio"]').forEach((b) => b.setAttribute('aria-checked', 'false'))
    btn.setAttribute('aria-checked', 'true')
    setTimeout(() => (btn.dataset.valor === 'si' ? irAlCalendario() : mostrar('noreserva')), 380)
  }

  compromiso.querySelectorAll<HTMLElement>('[role="radio"]').forEach((b) => b.addEventListener('click', () => responderCompromiso(b)))
  document.getElementById('ag-cal-cerrar')?.addEventListener('click', cerrarCalendario)
  document.getElementById('ag-cal-volver')?.addEventListener('click', cerrarCalendario)
  document.getElementById('ag-volver-reservar')?.addEventListener('click', abrirReserva)

  // Cuando reserva, Calendly avisa a la página. Se apunta en la escuela para
  // que en Panel → Llamadas salga "Hora reservada", y se da las gracias.
  window.addEventListener('message', (e) => {
    if (e.origin !== 'https://calendly.com') return
    const d = (e as MessageEvent).data
    if (!d || d.event !== 'calendly.event_scheduled') return
    // «Schedule» al píxel y, con el MISMO id, desde el servidor (API de
    // conversiones, en /api/cualificacion): Meta lo cuenta una sola vez.
    const scheduleId = M.embudo ? nuevoEventId('schedule') : ''
    if (M.embudo) {
      try { (window as any).fbq?.('track', 'Schedule', { content_name: M.contenido }, { eventID: scheduleId }) } catch {}
      paso('reserva')
    }
    fetch('/api/cualificacion', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      keepalive: true,
      body: JSON.stringify({
        reservada: true,
        ...EMBUDO,
        first_name: val('first_name'),
        last_name: val('last_name'),
        email: val('email').toLowerCase(),
        phone: val('phone'),
        calendly_evento: d.payload?.event?.uri ?? '',
        publicidad: permisoPublicidad(),
        pagina: location.href,
        ...(M.embudo ? { schedule_event_id: aceptaPublicidad() ? scheduleId : '', schedule_contenido: M.contenido } : {}),
      }),
    }).catch(() => {})
    setTimeout(() => {
      calendario.classList.remove('abierto')
      document.body.classList.remove('ag-split', 'ag-cal-movil')
      mostrar('reservada')
    }, 1800)
  })

  async function enviar() {
    mostrar('enviando')
    const errEnvio = document.getElementById('ag-err-envio') as HTMLElement
    errEnvio.classList.remove('visible')
    try {
      const res = await fetch('/api/cualificacion', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          first_name: val('first_name'),
          last_name: val('last_name'),
          email: val('email').toLowerCase(),
          phone: val('phone'),
          ...EMBUDO,
          website: (document.getElementById('ag-hp') as HTMLInputElement).value,
          respuestas,
          textos,
          ...leerUTM(),
          ...contextoDelLead(),
        }),
      })
      const data = await res.json().catch(() => null)
      if (!res.ok || !data?.ok) throw new Error('no ok')
      if (M.embudo) {
        try { (window as any).fbq?.('trackCustom', 'AdmisionCompletada', { apto: !!data.apto }) } catch {}
        paso('preguntas')
      }
      if (data.apto) {
        abrirReserva()
      } else {
        mostrar('noapto')
      }
    } catch {
      errEnvio.classList.add('visible')
      mostrar(`q${preguntas.length - 1}`)
    }
  }
}
