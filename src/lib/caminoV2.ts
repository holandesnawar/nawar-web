/**
 * Los dos caminos de la formación en la web nueva (27/12/2026): el de la web
 * (/formacion) y el de los anuncios de Meta (/formacion-nawar-fb). Las páginas
 * son las mismas piezas (PaginaFormacion, VideoAdmision, PreguntasAdmision);
 * aquí está TODO lo que cambia: direcciones, origen, paso del embudo y el nombre
 * con el que Meta cuenta cada lead. Los valores son los de EMBUDO_FB y EMBUDO_WEB
 * (lib/admision.ts): no cambiarlos, la conversión de la campaña depende de ellos.
 */
import { EMBUDO_FB, EMBUDO_WEB, LEAD_FB, LEAD_WEB } from './admision'
import { BASE_V2 } from './homeV2'

/** El vídeo entre el formulario y las preguntas. `false` desde el 28/12/2026 (el
 *  usuario va a mejorarlo): del formulario se va directo a las preguntas y las
 *  direcciones /vsl llevan allí. Para que vuelva, `true`. */
export const CON_VIDEO = false

const con = (e: typeof EMBUDO_FB | typeof EMBUDO_WEB) => ({
  landing: BASE_V2 + e.landing, video: BASE_V2 + e.video, formulario: BASE_V2 + e.formulario,
  siguiente: BASE_V2 + (CON_VIDEO ? e.video : e.formulario), origen: e.origen,
})
export const CAMINOS = {
  web: { embudo: 'web', ...con(EMBUDO_WEB), lead: LEAD_WEB, contenido: 'Formación Nawar web' },
  anuncio: { embudo: 'anuncio', ...con(EMBUDO_FB), lead: LEAD_FB, contenido: 'Formación Nawar FB' },
} as const
export type Camino = keyof typeof CAMINOS

/** En el navegador: el camino de la página en la que estamos. */
export const caminoActual = () => CAMINOS[location.pathname.includes('/formacion-nawar-fb') ? 'anuncio' : 'web']
