import type { APIRoute } from 'astro'
import { ESCUELA_URL } from '../../lib/escuela'

export const prerender = false

/**
 * «Habla con un asesor» (AsesorPopup): nombre, teléfono y qué busca, a
 * Matrículas de la escuela (learnhouse, services/contactos/asesor.py). Se llama
 * dos veces: al dejar el teléfono y al contestar la pregunta.
 *
 * A diferencia de /api/solicitud, aquí SÍ se dice si no se ha guardado: no hay
 * correo ni systeme.io detrás, y la ventana cambia el texto final («escríbenos»
 * en vez de «te contactamos»).
 */
export const POST: APIRoute = async ({ request }) => {
  const b = await request.json().catch(() => null)
  const t = (k: string, tope = 120) => (b?.[k] ?? '').toString().trim().slice(0, tope)
  // La trampa rellena es un robot: se le contesta que sí.
  if (t('website')) return json({ ok: true })
  const telefono = t('telefono', 40)
  if (t('nombre').length < 2 || telefono.replace(/\D/g, '').length < 8) return json({ ok: false }, 400)

  const clave =
    (import.meta.env.SCHOOL_WEB_TOKEN as string | undefined) ||
    (typeof process !== 'undefined' ? process.env.SCHOOL_WEB_TOKEN : undefined)
  try {
    const res = await fetch(`${ESCUELA_URL}/api/v1/contactos/asesor`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', ...(clave ? { 'X-Web-Token': clave } : {}) },
      signal: AbortSignal.timeout(6000),
      body: JSON.stringify({
        nombre: t('nombre'),
        telefono,
        busca: t('busca', 160),
        recorrido: Array.isArray(b?.recorrido)
          ? b.recorrido.filter((x: unknown) => typeof x === 'string' && /^[a-z-]{1,24}$/.test(x)).slice(-12)
          : [],
        referrer: t('referrer'),
        utm_source: t('utmSource'), utm_medium: t('utmMedium'), utm_campaign: t('utmCampaign'),
        utm_content: t('utmContent'), utm_term: t('utmTerm'), utm_placement: t('utmPlacement'),
      }),
    })
    if (!res.ok) console.error('[asesor] la escuela contestó', res.status)
    return json({ ok: res.ok })
  } catch (e) {
    console.error('[asesor] no se pudo avisar a la escuela:', (e as Error).name)
    return json({ ok: false })
  }
}

const json = (data: object, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json' } })
