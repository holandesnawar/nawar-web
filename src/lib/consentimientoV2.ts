/**
 * Lo que la persona eligió en el aviso de cookies de la web nueva
 * (AvisoV2.astro, 22/12/2026). El píxel ya no existe si no se acepta; esto es
 * para lo que sale desde el SERVIDOR hacia Meta: sin permiso, la página no
 * manda el id del evento y la API no avisa a Meta.
 */
export const CLAVE_COOKIES = 'nawar.cookies'

export function aceptaPublicidad(): boolean {
  try {
    return JSON.parse(localStorage.getItem(CLAVE_COOKIES) || 'null')?.publicidad === true
  } catch {
    return false
  }
}

/** Lo que eligió, para mandarlo con sus datos: la escuela solo le cuenta a Meta una
 *  compra si esa persona dijo que sí (learnhouse, services/stats/meta_compras.py).
 *  Vacío = todavía no ha elegido. */
export function permisoPublicidad(): 'si' | 'no' | '' {
  try {
    const v = JSON.parse(localStorage.getItem(CLAVE_COOKIES) || 'null')?.publicidad
    return v === true ? 'si' : v === false ? 'no' : ''
  } catch {
    return ''
  }
}
