// La calle Nawar (22/12/2026): una calle de canal dibujada en SVG, con DIEZ
// casas, una por cada módulo de la formación A0-A1, en su orden. Las ventanas
// se encienden según se avanza. Es la imagen propia de la escuela: sustituye
// al fondo borroso de palabras («no me convence, debe ser mejor»).
// Todo son formas: ni fotos ni imágenes hechas con IA. Lo pinta CalleNawar.astro.

export const SUELO = 400
export const ALTO = 520

type Fachada = 'escalera' | 'cuello' | 'campana' | 'pico' | 'cornisa' | 'torre'
interface Casa {
  nl: string; es: string
  w: number; h: number; f: Fachada; c: string
  filas: number; cols: number
  bajo: 'puerta' | 'cafe' | 'almacen' | 'farmacia' | 'flores' | 'reloj' | 'panaderia' | 'bici'
}

export const CASAS: Casa[] = [
  { nl: 'Over jou', es: 'Sobre ti', w: 132, h: 262, f: 'cuello', c: '#2b1fa6', filas: 3, cols: 3, bajo: 'puerta' },
  { nl: 'Familie & vrienden', es: 'Familia y amigos', w: 146, h: 226, f: 'escalera', c: '#2450c8', filas: 2, cols: 3, bajo: 'puerta' },
  { nl: 'Eten en drinken', es: 'Comer y beber', w: 150, h: 250, f: 'cornisa', c: '#3a2bbd', filas: 3, cols: 3, bajo: 'cafe' },
  { nl: 'Het werk', es: 'El trabajo', w: 138, h: 288, f: 'pico', c: '#1f3fae', filas: 3, cols: 3, bajo: 'almacen' },
  { nl: "Hobby's & vrije tijd", es: 'Tiempo libre', w: 128, h: 232, f: 'campana', c: '#2f6fdc', filas: 2, cols: 3, bajo: 'bici' },
  { nl: 'Thuis & wonen', es: 'Casa y vivienda', w: 144, h: 270, f: 'cuello', c: '#3423b0', filas: 3, cols: 3, bajo: 'flores' },
  { nl: 'Gezondheid', es: 'Salud', w: 148, h: 242, f: 'escalera', c: '#2a49c4', filas: 2, cols: 3, bajo: 'farmacia' },
  { nl: 'Vervoer & reizen', es: 'Transporte y viajes', w: 150, h: 218, f: 'cornisa', c: '#2b1fa6', filas: 2, cols: 4, bajo: 'reloj' },
  { nl: 'De stad & afspraken', es: 'La ciudad y las citas', w: 156, h: 246, f: 'torre', c: '#2760d2', filas: 2, cols: 4, bajo: 'puerta' },
  { nl: 'Dagelijks leven', es: 'Vida diaria', w: 148, h: 276, f: 'campana', c: '#3a2bbd', filas: 3, cols: 3, bajo: 'panaderia' },
]

/** Dónde empieza cada casa. */
export const XS = CASAS.reduce<number[]>((a, c) => [...a, a[a.length - 1] + c.w], [0])
export const ANCHO = XS[XS.length - 1]

const r = (n: number) => Math.round(n * 10) / 10
const PIEDRA = '#c9dcff'
/** «Azar» fijo: siempre sale la misma calle. */
const azar = (n: number) => { const s = Math.sin(n * 127.1) * 43758.5453; return s - Math.floor(s) }

/** El contorno de la casa (con su frontón) y sus adornos de piedra. */
function contorno(c: Casa): { d: string; adorno: string; cuerpo: number } {
  const { w, h } = c
  const m = w / 2
  const base = SUELO
  const top = base - h
  const piedra = (d: string, g = 3) => `<path d="${d}" fill="none" stroke="${PIEDRA}" stroke-width="${g}" stroke-linejoin="round" stroke-linecap="round"/>`
  if (c.f === 'escalera') {
    const n = 5, alto = 66, cap = 26, paso = (m - cap / 2 - 5) / n, sube = alto / n
    let y = top + alto
    let izq = `M0 ${base}V${r(y)}`
    let x = 0
    const pts: [number, number][] = []
    for (let i = 0; i < n; i++) { x += i === 0 ? 5 + paso * 0.4 : paso * 1.15; y -= sube; if (x > m - cap / 2) x = m - cap / 2; pts.push([x, y]) }
    izq = `M0 ${base}V${r(top + alto)}`
    pts.forEach(([px, py]) => { izq += `H${r(px)}V${r(py)}` })
    let der = `H${r(w - pts[n - 1][0])}`
    for (let i = n - 1; i >= 0; i--) der += `V${r(i ? pts[i - 1][1] : top + alto)}H${r(i ? w - pts[i - 1][0] : w)}`
    let ad = ''
    pts.forEach(([px, py], i) => {
      const sig = i < n - 1 ? pts[i + 1][0] : m
      ad += `<path d="M${r(px - 2)} ${r(py)}H${r(sig + 1)}M${r(w - px + 2)} ${r(py)}H${r(w - sig - 1)}" stroke="${PIEDRA}" stroke-width="3.5"/>`
    })
    ad += `<path d="M-1 ${top + alto}H${r(pts[0][0])}M${w + 1} ${top + alto}H${r(w - pts[0][0])}" stroke="${PIEDRA}" stroke-width="3.5"/>`
    return { d: `${izq}${der}V${base}Z`, adorno: ad, cuerpo: top + alto }
  }
  if (c.f === 'pico') {
    const alto = 74, cap = 24, y = top + alto
    const linea = `M0 ${y}L${m - cap / 2} ${top + 12}V${top}H${m + cap / 2}V${top + 12}L${w} ${y}`
    return { d: `M0 ${base}V${y}L${m - cap / 2} ${top + 12}V${top}H${m + cap / 2}V${top + 12}L${w} ${y}V${base}Z`, adorno: piedra(linea, 3.5), cuerpo: y }
  }
  if (c.f === 'cuello') {
    const alto = 78, k = w * 0.24, y = top + alto
    const linea = `M0 ${y}C${k * 0.2} ${y - 22} ${k * 0.95} ${y - 10} ${k} ${y - 44}V${top + 16}Q${m} ${top - 14} ${w - k} ${top + 16}V${y - 44}C${w - k * 0.95} ${y - 10} ${w - k * 0.2} ${y - 22} ${w} ${y}`
    const ad = piedra(linea, 3.5) + piedra(`M${k - 5} ${top + 18}H${w - k + 5}`, 4) + piedra(`M0 ${y}H${w}`, 3)
    return { d: `M0 ${base}V${y}${linea.slice(linea.indexOf('C'))}V${base}Z`, adorno: ad, cuerpo: y }
  }
  if (c.f === 'campana') {
    const alto = 76, k = w * 0.27, y = top + alto
    const linea = `M0 ${y}C${k * 0.75} ${y - 2} ${k * 0.5} ${top + 34} ${k} ${top + 14}Q${m} ${top - 16} ${w - k} ${top + 14}C${w - k * 0.5} ${top + 34} ${w - k * 0.75} ${y - 2} ${w} ${y}`
    return { d: `M0 ${base}V${y}${linea.slice(linea.indexOf('C'))}V${base}Z`, adorno: piedra(linea, 4) + `<circle cx="${m}" cy="${top - 5}" r="5" fill="${PIEDRA}"/>`, cuerpo: y }
  }
  if (c.f === 'torre') {
    const t = 42, y = top + 56
    const ad = `<path d="M-3 ${y}H${w + 3}" stroke="${PIEDRA}" stroke-width="6"/>`
      + `<path d="M${m - t / 2 - 4} ${top - 22}H${m + t / 2 + 4}" stroke="${PIEDRA}" stroke-width="4"/>`
      + `<path d="M${m - t / 2} ${top - 24}Q${m - 4} ${top - 40} ${m} ${top - 84}Q${m + 4} ${top - 40} ${m + t / 2} ${top - 24}Z" fill="#4da3ff"/>`
      + `<path d="M${m} ${top - 84}V${top - 98}" stroke="${PIEDRA}" stroke-width="2"/><circle cx="${m}" cy="${top - 99}" r="3" fill="${PIEDRA}"/>`
      + `<g class="v" style="--d:${r(azar(9) * 0.6)}s"><circle cx="${m}" cy="${top + 8}" r="14" class="vid" style="fill:var(--la)"/></g><circle cx="${m}" cy="${top + 8}" r="14" fill="none" stroke="${PIEDRA}" stroke-width="2.5"/><path d="M${m} ${top}V${top + 8}L${m + 6} ${top + 12}" fill="none" stroke="#120a4d" stroke-width="2.4" stroke-linecap="round"/>`
    return { d: `M0 ${base}V${y}H${m - t / 2}V${top - 22}H${m + t / 2}V${y}H${w}V${base}Z`, adorno: ad, cuerpo: y }
  }
  // cornisa, con su buhardilla
  const y = top + 34
  const ad = `<path d="M10 ${y}L22 ${top + 6}H${w - 22}L${w - 10} ${y}Z" fill="#120a4d" opacity=".55"/>`
    + `<path d="M${m - 15} ${y}V${top + 10}L${m} ${top - 4}L${m + 15} ${top + 10}V${y}Z" fill="${c.c}" stroke="${PIEDRA}" stroke-width="2.5" stroke-linejoin="round"/>`
    + `<path d="M-3 ${y + 3}H${w + 3}" stroke="${PIEDRA}" stroke-width="7"/><path d="M3 ${y + 11}H${w - 3}" stroke="${PIEDRA}" stroke-width="2" stroke-dasharray="4 5"/>`
  return { d: `M0 ${base}V${y}H${w}V${base}Z`, adorno: ad, cuerpo: y + 6 }
}

/** Una ventana: vidrio (se enciende), marco de piedra, travesaños y alféizar. */
function ventana(x: number, y: number, w: number, h: number, s: number, arco = false): string {
  const d = arco
    ? `M${r(x)} ${r(y + h)}V${r(y + w / 2)}A${r(w / 2)} ${r(w / 2)} 0 0 1 ${r(x + w)} ${r(y + w / 2)}V${r(y + h)}Z`
    : `M${r(x)} ${r(y)}H${r(x + w)}V${r(y + h)}H${r(x)}Z`
  // Una de cada seis se queda a oscuras: una calle con todo encendido no es de verdad.
  const viva = azar(s * 3.7) > 0.16
  // Tres tonos de luz: no todas las bombillas son iguales.
  const tono = ['a', 'b', 'c'][Math.floor(azar(s * 5.3) * 3)]
  return `<g class="${viva ? `v t${tono}` : 'n'}" style="--d:${r(azar(s) * 1.1)}s"><path d="${d}" class="vid"${viva ? ` style="fill:var(--l${tono})"` : ''}/></g>`
    + `<path d="${d}M${r(x + w / 2)} ${r(y)}V${r(y + h)}M${r(x)} ${r(y + h * 0.36)}H${r(x + w)}" fill="none" stroke="${PIEDRA}" stroke-width="1.6" opacity=".85"/>`
    + `<path d="M${r(x - 3)} ${r(y + h + 1.5)}H${r(x + w + 3)}" stroke="${PIEDRA}" stroke-width="3"/>`
}

function puerta(x: number, alto = 50): string {
  const y = SUELO - alto - 6
  return `<path d="M${x - 3} ${SUELO}V${y - 3}H${x + 27}V${SUELO}" fill="#120a4d" stroke="${PIEDRA}" stroke-width="2.5"/>`
    + `<g class="v" style="--d:.1s"><path d="M${x + 3} ${y + 2}h18v10h-18z" class="vid" style="fill:var(--la)"/></g>`
    + `<path d="M${x + 3} ${y + 17}h18v${alto - 18}h-18z" fill="#4da3ff" opacity=".55"/><circle cx="${x + 18}" cy="${SUELO - 26}" r="1.6" fill="#fff"/>`
    + `<path d="M${x - 8} ${SUELO - 2}h40M${x - 5} ${SUELO - 6}h34" stroke="${PIEDRA}" stroke-width="3.5"/>`
}

function escaparate(x: number, w: number, s: number): string {
  const y = SUELO - 50
  let t = `<g class="v" style="--d:${r(azar(s) * 0.5)}s"><path d="M${x} ${y}h${w}v38h${-w}z" class="vid" style="fill:var(--la)"/></g><path d="M${x} ${y}h${w}v38h${-w}z`
  const n = Math.round(w / 24)
  for (let i = 1; i < n; i++) t += `M${r(x + (w / n) * i)} ${y}v38`
  return `${t}" fill="none" stroke="${PIEDRA}" stroke-width="2"/><path d="M${x} ${SUELO - 6}h${w}" stroke="${PIEDRA}" stroke-width="3" opacity=".6"/>`
}

const rotulo = (m: number, y: number, t: string) =>
  `<text x="${m}" y="${y}" text-anchor="middle" fill="#fff" font-family="Inter, system-ui, sans-serif" font-weight="700" font-size="10" letter-spacing="1.6">${t}</text>`

function bajo(c: Casa, k: number): string {
  const { w } = c
  const m = w / 2
  const toldo = (a: string, b: string) => {
    const x = 12, an = w - 24, n = 9, p = an / n, y = SUELO - 62
    let t = ''
    for (let i = 0; i < n; i++) t += `<path d="M${r(x + 4 + ((an - 8) / n) * i)} ${y}h${r((an - 8) / n)}L${r(x + p * (i + 1))} ${y + 16}q${r(-p / 2)} 7 ${r(-p)} 0z" fill="${i % 2 ? b : a}"/>`
    return t
  }
  switch (c.bajo) {
    case 'cafe': return puerta(16) + escaparate(54, w - 68, k) + toldo('#ff7a59', '#fff4ea') + rotulo(m, SUELO - 68, 'CAFÉ')
    case 'panaderia': return puerta(w - 42) + escaparate(14, w - 68, k) + toldo('#4da3ff', '#eef6ff') + rotulo(m, SUELO - 68, 'BAKKERIJ')
    case 'farmacia': return puerta(16) + escaparate(54, w - 68, k) + rotulo(m + 14, SUELO - 60, 'APOTHEEK')
      + `<path d="M17 ${SUELO - 78}h7v7h7v7h-7v7h-7v-7h-7v-7h7z" fill="#5ad1a5"/>`
    case 'almacen': return `<g class="v" style="--d:.3s"><path d="M${m - 26} ${SUELO}v-38a26 26 0 0 1 52 0v38z" class="vid" style="fill:var(--la)"/></g><path d="M${m - 26} ${SUELO}v-38a26 26 0 0 1 52 0v38M${m} ${SUELO}v-64M${m - 26} ${SUELO - 38}h52" fill="none" stroke="${PIEDRA}" stroke-width="2.5"/>` + ventana(14, SUELO - 48, 18, 30, k + 71) + ventana(w - 32, SUELO - 48, 18, 30, k + 72)
    case 'reloj': return puerta(m - 12) + ventana(16, SUELO - 50, 30, 34, k + 73, true) + ventana(w - 46, SUELO - 50, 30, 34, k + 74, true)
    default: return puerta(18) + ventana(60, SUELO - 52, 26, 36, k + 75) + ventana(w - 40, SUELO - 52, 26, 36, k + 76)
  }
}

const TULIPAN = ['#ff7a59', '#ffd06b', '#ff9fb2', '#fff4ea']
function casa(c: Casa, i: number): string {
  const { d, adorno, cuerpo } = contorno(c)
  const { w } = c
  const altoBajo = 84
  const hueco = SUELO - altoBajo - cuerpo - 10
  const paso = hueco / c.filas
  const vw = c.cols === 4 ? 19 : 23
  const sep = (w - vw * c.cols) / (c.cols + 1)
  let t = `<path d="${d}" fill="${c.c}"/>`
  // Hiladas de ladrillo, muy suaves.
  for (let y = cuerpo + 18; y < SUELO - altoBajo; y += 15) t += `<path d="M0 ${r(y)}H${w}" stroke="#fff" stroke-width="1" opacity=".045"/>`
  t += adorno
  for (let f = 0; f < c.filas; f++) for (let k = 0; k < c.cols; k++) {
    const x = sep + k * (vw + sep), y = cuerpo + 12 + f * paso, h = Math.min(40, paso - 14)
    t += ventana(x, y, vw, h, i * 31 + f * 7 + k + 1, c.f === 'pico')
    if (c.bajo === 'flores') {
      t += `<path d="M${r(x - 3)} ${r(y + h + 3)}h${vw + 6}v6h${-vw - 6}z" fill="#120a4d"/>`
      for (let q = 0; q < 5; q++) t += `<circle cx="${r(x + 1 + q * 5.4)}" cy="${r(y + h + 0.5 - (q % 2) * 2)}" r="3" fill="${TULIPAN[(q + k + f) % 4]}"/>`
    }
  }
  // La ventana del frontón, y la viga con su gancho para subir los muebles.
  const top = SUELO - c.h, m = w / 2
  if (c.f === 'pico' || c.f === 'escalera') t += ventana(m - 10, cuerpo - 34, 20, 28, i + 200, true)
  if (c.f === 'cuello' || c.f === 'campana') t += ventana(m - 11, cuerpo - 48, 22, 34, i + 200, true)
  if (c.f === 'cornisa') t += ventana(m - 7, top + 12, 14, 16, i + 200)
  if (c.f === 'pico') t += `<path d="M${m} ${r(cuerpo - 56)}v5a4 4 0 1 1-4 4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>`
  t += `<path d="M0 ${SUELO - altoBajo}H${w}" stroke="${PIEDRA}" stroke-width="3" opacity=".75"/>`
  t += bajo(c, i + 40)
  // El borde con la casa de al lado.
  t += `<path d="M${w} ${cuerpo + 4}V${SUELO}" stroke="#0d0750" stroke-width="2" opacity=".5"/>`
  return t
}

const bici = (x: number, c: string) => `<g transform="translate(${x} ${SUELO - 1})" fill="none" stroke="${c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="0" cy="0" r="11"/><circle cx="32" cy="0" r="11"/><path d="M0 0l9-19h15M9-19l8 19H0M17 0l8-22M32 0L25-24h-6M5-22h8"/></g>`
const farola = (x: number) => `<g transform="translate(${x} ${SUELO + 9})"><path d="M0 0V-74M-4 0h8M-3-12h6" stroke="#0a0540" stroke-width="4" stroke-linecap="round"/><circle cy="-84" r="52" class="halo" fill="url(#calle-halo)"/><path d="M-7-92h14l-3 17h-8z" class="luz"/><path d="M-9-92h18L0-101z" fill="#0a0540"/></g>`

/** Las casas con número en la puerta (página 404). */
export const numero = (i: number, n: string) => `<g transform="translate(${XS[i] + CASAS[i].w / 2} ${SUELO - 66})"><rect x="-19" y="-13" width="38" height="20" rx="4" fill="#fff"/><text y="2" text-anchor="middle" fill="#1d0084" font-family="Inter, system-ui, sans-serif" font-weight="800" font-size="13">${n}</text></g>`

/** Las casas de `desde` a `hasta` (sin incluir), cada una en su sitio. */
export const pintarCasas = (desde = 0, hasta = 10): string =>
  CASAS.slice(desde, hasta).map((c, k) => `<g class="casa" data-casa="${desde + k}" style="--i:${k}" transform="translate(${XS[desde + k]} 0)">${casa(c, desde + k)}</g>`).join('')

/** El muelle: farolas y bicis. Va delante de las casas. */
export const pintarMuelle = (): string =>
  `<path d="M-400 ${SUELO}H${ANCHO + 400}V${SUELO + 16}H-400Z" fill="#0d0750"/><path d="M-400 ${SUELO}H${ANCHO + 400}" stroke="${PIEDRA}" stroke-width="2.5" opacity=".7"/>`
  + bici(XS[4] + 58, '#ffd06b') + bici(XS[7] - 26, '#8cc4ff') + bici(XS[1] + 74, '#ff9fb2')
  + [XS[1] - 4, XS[4] - 6, XS[6] + 2, XS[9] - 2].map(farola).join('')
