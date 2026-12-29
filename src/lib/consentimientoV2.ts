/**
 * Lo que la persona eligió en el aviso de cookies de la web nueva
 * (AvisoV2.astro, 22/12/2026). El píxel no existe si no se acepta (o, donde se mide de
 * entrada, si se rechaza); esto es
 * para lo que sale desde el SERVIDOR hacia Meta: sin permiso, la página no
 * manda el id del evento y la API no avisa a Meta.
 */
export const CLAVE_COOKIES = 'nawar.cookies'

/**
 * Las páginas de los anuncios y de las guías miden con Meta DE ENTRADA, salvo que la
 * persona lo rechace (29/12/2026, decisión del usuario, avisado de que en Países Bajos se
 * pide permiso antes). En el resto de la web sigue haciendo falta aceptar. Dos
 * condiciones: «Rechazar» a la vista y que pare de verdad, y que las políticas de cookies
 * y de privacidad lo digan. Si cambia esta lista, cambiarlas también.
 */
export const mideDeEntrada = (ruta: string) => /^\/(formacion-nawar-fb|guia)(\/|$)/.test(ruta)

export function aceptaPublicidad(): boolean {
  // Lo que acaba de elegir en esta página, por si el navegador no deja guardar nada.
  const ahora = document.documentElement.dataset.publicidad
  if (ahora) return ahora === 'si'
  let guardado: unknown
  try { guardado = JSON.parse(localStorage.getItem(CLAVE_COOKIES) || 'null')?.publicidad } catch {}
  return typeof guardado === 'boolean' ? guardado : mideDeEntrada(location.pathname)
}

/** Lo que eligió, para mandarlo con sus datos: la escuela solo le cuenta a Meta una
 *  compra si esa persona dijo que sí (learnhouse, services/stats/meta_compras.py).
 *  Vacío = todavía no ha elegido (aunque la página mida de entrada: una compra solo se
 *  cuenta con un sí). */
export function permisoPublicidad(): 'si' | 'no' | '' {
  try {
    const v = JSON.parse(localStorage.getItem(CLAVE_COOKIES) || 'null')?.publicidad
    return v === true ? 'si' : v === false ? 'no' : ''
  } catch {
    return ''
  }
}
