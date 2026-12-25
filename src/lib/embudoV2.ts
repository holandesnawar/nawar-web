/**
 * Lo que comparten las páginas del embudo con la marca nueva (22/12/2026).
 *
 * Mientras vivan en la web de pruebas (/zz-…), las VISITAS no se cuentan en los
 * KPIs del panel ni en Meta: entrar a mirarlas inflaría los números de las de
 * verdad. Al moverlas a su dirección definitiva, empiezan a contar solas.
 * ⚠️ Los formularios sí envían de verdad, también en pruebas.
 */
import { marcarPaso, marcarVideo } from './pasosEmbudo'
import { eventoDelVideo } from './metaNavegador'
import { aceptaPublicidad } from './consentimientoV2'

const cuenta = () => !location.pathname.startsWith('/zz-')

export const paso: typeof marcarPaso = (...a) => { if (cuenta()) marcarPaso(...a) }
export const video: typeof marcarVideo = (...a) => { if (cuenta()) marcarVideo(...a) }
export const eventoVideo: typeof eventoDelVideo = (...a) => { if (cuenta() && aceptaPublicidad()) eventoDelVideo(...a) }

/** El lead de una guía, en su página de gracias (una vez por visita). */
export function leadGuia(marca: string, nombre: string) {
  if (!cuenta() || !aceptaPublicidad()) return
  try {
    if (sessionStorage.getItem(marca)) return
    sessionStorage.setItem(marca, '1')
  } catch {}
  ;(window as any).fbq?.('track', 'Lead', { content_name: nombre })
}

/** Enciende las `n` primeras casas de la calle (diez en total). */
export function encenderCasas(n: number) {
  document.querySelectorAll('#em-calle .casa').forEach((c, i) => c.classList.toggle('viva', i < n))
}
