/**
 * El envío del formulario de las guías gratis (25/12/2026): lo comparten la
 * ficha de Recursos y la página de captación (/guia/…). Manda lo mismo que las
 * guías de siempre. ⚠️ Envía DE VERDAD: al probar, interceptar /api/waitlist.
 * Todo sale de los `data-` del formulario: etiqueta, guía, gracias y anuncio.
 */
import { contextoDelLead } from './recorrido'
import { leerUTM } from './utm'
import { montarTelefono, AVISO_TELEFONO } from './telefonoV2'

export function montarGuia() {
  const form = document.getElementById('r-form') as HTMLFormElement | null
  const error = document.getElementById('r-error') as HTMLElement | null
  const hecho = document.getElementById('r-hecho') as HTMLElement | null
  const decir = (t: string) => { if (error) { error.textContent = t; error.hidden = !t } }
  if (!form) return
  // Solo la ficha de Recursos lo pide; las páginas de captación (/guia/…), no.
  const telefono = montarTelefono()

  form.addEventListener('submit', async (e) => {
    e.preventDefault()
    const v = (n: string) => ((form.elements.namedItem(n) as HTMLInputElement | null)?.value || '').trim()
    const name = v('nombre')
    const email = v('correo').toLowerCase()
    if (name.length < 2) return decir('Escribe tu nombre.')
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return decir('Revisa el correo: parece que falta algo.')
    const phone = telefono?.() ?? ''
    if (telefono && !phone) return decir(AVISO_TELEFONO)
    decir('')
    const boton = form.querySelector('button') as HTMLButtonElement
    boton.disabled = true
    const d = form.dataset
    try {
      const res = await fetch('/api/waitlist', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          email,
          ...(phone ? { phone } : {}),
          tagName: d.tag,
          ...(d.tagNuevo ? { tagNuevo: d.tagNuevo } : {}),
          website: v('website'),
          ...(d.guia === 'bases' ? leerUTM() : {}),
          ...(d.conociste ? { conociste: d.conociste } : {}),
          guia: d.guia,
          ...contextoDelLead(),
        }),
      })
      const data = await res.json().catch(() => null)
      if (res.ok && data?.success) {
        if (d.gracias) { window.location.href = d.gracias; return }
        form.hidden = true
        if (hecho) hecho.hidden = false
        return
      }
      decir('No se pudo enviar. Vuelve a intentarlo en un momento.')
    } catch {
      decir('Hubo un problema de red. Revisa tu conexión y vuelve a intentarlo.')
    }
    boton.disabled = false
  })
}
