/** El campo de CampoTelefono.astro: pone el prefijo del país por la zona horaria
 *  y devuelve cómo leer el número entero (vacío si faltan cifras). Sin el campo
 *  en la página, devuelve null: ese formulario no pide teléfono. */
import { telefonoCompleto } from './admision'

export function montarTelefono(): (() => string) | null {
  const pref = document.getElementById('r-pref') as HTMLSelectElement | null
  const tel = document.getElementById('r-tel') as HTMLInputElement | null
  if (!pref || !tel) return null
  const pintar = () => {
    document.getElementById('r-pref-ver')!.textContent = `${pref.selectedOptions[0]?.dataset.bandera ?? ''} ${pref.value}`
  }
  try {
    const zona = Intl.DateTimeFormat().resolvedOptions().timeZone
    const suyo = ({ 'Europe/Brussels': '+32', 'Europe/Madrid': '+34', 'Atlantic/Canary': '+34' } as Record<string, string>)[zona]
    if (suyo) pref.value = suyo
  } catch {}
  pintar()
  pref.addEventListener('change', pintar)
  return () => {
    const n = telefonoCompleto(pref.value, tel.value)
    return n.replace(/\D/g, '').length < 8 ? '' : n
  }
}
export const AVISO_TELEFONO = 'Revisa el teléfono: parece que faltan números.'
