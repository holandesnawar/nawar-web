// Los recursos gratis de la web nueva en pruebas (/zz-marca-q7x3k9/recursos),
// 22/12/2026, al estilo de los recursos de UDIA. Son las dos guías de siempre
// (/guia/hebben-zijn y /guia/bases-neerlandes) con su mismo envío: la misma
// etiqueta de systeme.io y el mismo «guia» para la escuela. El texto sale de
// esas páginas y de la propia guía; si cambia allí, cambiarlo aquí.

export interface Recurso {
  slug: string
  /** El nombre corto (migas, portada de la tarjeta). */
  corto: string
  titulo: string
  formato: string
  tema: string
  descripcion: string
  llevas: string[]
  paraQuien: string
  formatoLargo: string
  portada: string
  portadaAlt: string
  /** Color de la trama de la tarjeta. */
  color: string
  oscuro: string
  envio: {
    tag: string
    tagNuevo?: string
    guia: 'hebben' | 'bases'
    /** Con página de gracias, se va allí; sin ella, el aviso sale en la misma página. */
    gracias?: string
  }
}

export const RECURSOS: Recurso[] = [
  {
    slug: 'bases-neerlandes',
    corto: 'Las bases del neerlandés',
    titulo: 'Las bases del neerlandés, desde cero',
    formato: 'Guía en PDF',
    tema: 'Desde cero',
    descripcion: 'Los artículos, los pronombres, los verbos en presente y el vocabulario que de verdad se usa. Todo explicado desde el español, en seis capítulos.',
    llevas: [
      'Los artículos de, het y een, y cuándo va cada uno.',
      'Los pronombres personales y los posesivos.',
      'Los verbos en presente, regulares e irregulares, con zijn y hebben.',
      'Vocabulario y expresiones del día a día.',
      'Cómo se ordena una frase en neerlandés.',
    ],
    paraQuien: 'Para quien empieza desde cero, sin experiencia previa, y quiere defenderse en su primer mes aquí. No hace falta saber gramática: todo va explicado en español.',
    formatoLargo: 'Guía en PDF de 15 páginas, en seis capítulos. Te llega al correo.',
    portada: '/img/guia-bases.png',
    portadaAlt: 'Portada de la guía gratuita: las bases del neerlandés para hispanohablantes',
    color: '#2474e5',
    oscuro: '#160e70',
    envio: { tag: 'Guía Bases', tagNuevo: 'Nuevo Bases', guia: 'bases', gracias: '/guia/bases-neerlandes/gracias' },
  },
  {
    slug: 'hebben-zijn',
    corto: 'Hebben o zijn',
    titulo: 'Hebben of zijn? Cuándo usar cada uno',
    formato: 'Guía en PDF',
    tema: 'Gramática',
    descripcion: 'Cuándo usar hebben y cuándo zijn, con explicaciones claras, ejemplos reales, frases espejo y comparaciones con el español.',
    llevas: [
      'Cuándo se usa hebben y cuándo zijn, explicado desde el español.',
      'Ejemplos reales y frases espejo para verlo en contexto.',
      'Comparaciones con el español para no mezclarlos.',
      'Trucos para que no vuelvas a dudar.',
    ],
    paraQuien: 'Para quien está en el nivel A0-A1 y duda entre hebben y zijn. Explicado en español, con frases útiles y visuales.',
    formatoLargo: 'Guía en PDF de más de 25 páginas. Te llega al correo.',
    portada: 'https://d1yei2z3i6k35z.cloudfront.net/9533860/69064525e0b0e_Aprenderneerlandesdesdeelespanol1.png',
    portadaAlt: 'Portada de la guía gratuita Hebben of Zijn',
    color: '#4da3ff',
    oscuro: '#1d0084',
    envio: { tag: 'Hebben / Zijn', guia: 'hebben' },
  },
]
