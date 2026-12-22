/** El índice de los textos largos (legales y blog) marca por dónde se va. */
export function seguirIndice() {
  const enlaces = Array.from(document.querySelectorAll<HTMLAnchorElement>('.t-indice a'))
  const partes = enlaces.map((a) => document.getElementById(decodeURIComponent(a.hash.slice(1))))
  let pendiente = false
  const mirar = () => {
    pendiente = false
    let n = 0
    partes.forEach((p, i) => { if (p && p.getBoundingClientRect().top < 160) n = i })
    enlaces.forEach((a, i) => a.classList.toggle('aqui', i === n))
  }
  window.addEventListener('scroll', () => { if (!pendiente) { pendiente = true; requestAnimationFrame(mirar) } }, { passive: true })
  mirar()
}
