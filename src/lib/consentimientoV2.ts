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
