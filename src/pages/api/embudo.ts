import type { APIRoute } from 'astro'
import { enviarEventoServidor, ipDe, urlDelEvento, type NombreEvento } from '../../lib/metaCapi'

export const prerender = false

/**
 * Los eventos del vídeo del embudo del anuncio (VSLVisto y VSL50), mandados
 * también desde el servidor a Meta (ver src/lib/metaCapi.ts). 08/10. Desde el
 * 02/11, también LeadBF (apuntarse a la lista prioritaria de Black Friday) y, desde el
 * 28/12, LeadReto (apuntarse al reto de 7 días; llega desde la escuela, solo si la persona lo permitió).
 *
 * El navegador manda el nombre del evento, el MISMO `event_id` que acaba de
 * dar al píxel (así Meta deduplica) y, si los tiene, el correo, el teléfono y
 * el nombre YA cifrados con SHA-256: esta ruta nunca ve un dato en claro, y
 * lo que no sea una huella se tira antes de mandarlo. Las cookies del píxel
 * (_fbp, _fbc), la IP y el navegador se leen aquí.
 *
 * Lead y Schedule NO entran por aquí: van con /api/cualificacion, que ya
 * recibe los datos de la persona. Solo estos nombres, para que nadie
 * pueda usar la ruta para colar otros eventos en el píxel.
 *
 * Se llama /api/embudo (y no "pixel", "track"…) a propósito: los bloqueadores
 * de anuncios cortan esas direcciones, y esto existe justo para llegar cuando
 * el píxel no llega.
 */
const PERMITIDOS = new Set<NombreEvento>(['VSLVisto', 'VSL50', 'LeadBF', 'LeadReto'])
/** El `content_name` de cada embudo: el del anuncio y el de la web (09/10),
 *  y el de Black Friday (02/11, para LeadBF). */
const CONTENIDOS = new Set(['Formación Nawar FB', 'Formación Nawar web', 'Black Friday', 'Reto 7 días'])

/** El reto se hace en la escuela (30/12/2026), así que su `LeadReto` llega de allí. Solo
 *  ese y solo desde su dirección; con las cookies, para que Meta reconozca el anuncio. */
const ESCUELA = 'https://app.holandesnawar.com'
const permiso = (request: Request): Record<string, string> =>
  request.headers.get('origin') === ESCUELA ? { 'Access-Control-Allow-Origin': ESCUELA, 'Access-Control-Allow-Credentials': 'true', Vary: 'Origin' } : {}

export const OPTIONS: APIRoute = ({ request }) =>
  new Response(null, { status: 204, headers: { ...permiso(request), 'Access-Control-Allow-Methods': 'POST', 'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Max-Age': '86400' } })

export const POST: APIRoute = async (ctx) => {
  const { request, cookies } = ctx
  const body = await request.json().catch(() => null)
  const evento = (body?.evento ?? '').toString() as NombreEvento
  const eventId = (body?.event_id ?? '').toString()
  if (!PERMITIDOS.has(evento) || !/^[a-z0-9-]{6,80}$/.test(eventId)) return new Response(null, { status: 400 })

  const url = urlDelEvento((body?.pagina ?? '').toString(), request)
  if (!url) return new Response(null, { status: 400 })

  const u = (body?.usuario ?? {}) as Record<string, unknown>
  await enviarEventoServidor({
    nombre: evento,
    eventId,
    url,
    usuario: { em: u.em as string, ph: u.ph as string, fn: u.fn as string },
    ip: ipDe(ctx),
    agente: request.headers.get('user-agent') || '',
    fbc: cookies.get('_fbc')?.value,
    fbp: cookies.get('_fbp')?.value,
    contenido: CONTENIDOS.has((body?.contenido ?? '').toString()) ? body.contenido.toString() : 'Formación Nawar FB',
  })
  return new Response(null, { status: 204, headers: permiso(request) })
}
