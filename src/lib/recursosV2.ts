// Los recursos gratis de la web nueva en pruebas (/zz-marca-q7x3k9/recursos),
// 22/12/2026, al estilo de los recursos de UDIA. Son las dos guías de siempre
// (/guia/hebben-zijn y /guia/bases-neerlandes) con su mismo envío: la misma
// etiqueta de systeme.io y el mismo «guia» para la escuela. El texto sale de
// esas páginas y de la propia guía; si cambia allí, cambiarlo aquí.

import { BASE_V2, FORMACION_V2 } from './homeV2'

export interface Recurso {
  slug: string
  /** El nombre corto (migas, portada de la tarjeta). */
  corto: string
  titulo: string
  /** El mismo título en sus dos líneas, para la página de la guía. */
  lineas: [string, string]
  formato: string
  tema: string
  descripcion: string
  llevas: string[]
  paraQuien: string
  formatoLargo: string
  portada: string
  portadaAlt: string
  /** La imagen de la página de Recursos (27/12, del usuario): ruta, ancho y alto. */
  mockup: [string, number, number]
  /** Un trozo de la guía, tal cual está en el PDF: [español, neerlandés, lo que
   *  no se dice]. `tapado`: las filas que se difuminan. */
  previa: { entrada: string; de: string; filas: [string, string, string?][]; tapado: [string, string, string?][] }
  /** El índice, con la página del PDF donde empieza cada parte. */
  indice: [string, number][]
  /** Color de la trama de la tarjeta. */
  color: string
  oscuro: string
  /** La página de captación (/guia/<slug>): los textos de la de siempre. */
  landing: { titulo: [string, string]; entrada: string; puntos: string[]; llevasTitulo: [string, string] }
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
    lineas: ['Las bases del neerlandés,', 'desde cero'],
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
    mockup: ['/img/home-v2/recursos/bases.webp', 1150, 1162],
    previa: {
      entrada: 'Así es por dentro. Estas son algunas frases del capítulo 5.',
      de: 'Capítulo 5 · Frases útiles',
      filas: [['Lo siento', 'Het spijt me'], ['Gracias', 'Bedankt'], ['De nada', 'Graag gedaan'], ['¿Puede hablar más despacio, por favor?', 'Kunt u alstublieft langzamer spreken?']],
      tapado: [['Me llamo…', 'Ik heet…'], ['Mucho gusto', 'Aangenaam']],
    },
    indice: [
      ['Introducción al idioma neerlandés', 3],
      ['Los artículos determinados e indeterminados', 5],
      ['Los pronombres personales y posesivos', 7],
      ['Los verbos regulares e irregulares en presente', 9],
      ['Vocabulario y expresiones básicas', 11],
      ['Gramática y estructura de frases', 13],
    ],
    color: '#2474e5',
    oscuro: '#160e70',
    landing: {
      titulo: ['Las bases', 'del neerlandés'],
      entrada: 'Deja tu correo y recibe <strong>gratis</strong> esta guía de <strong>15 páginas</strong> para empezar desde cero: los artículos, los pronombres, los verbos en presente y el vocabulario que de verdad se usa. Todo explicado desde el español, para que <strong>te defiendas en tu primer mes aquí</strong>.',
      puntos: ['Desde cero, sin experiencia previa', 'Explicado desde el español', 'Con ejemplos y frases del día a día'],
      llevasTitulo: ['Qué trae', 'la guía'],
    },
    envio: { tag: 'Guía Bases', tagNuevo: 'Nuevo Bases', guia: 'bases', gracias: `${BASE_V2}/guia/bases-neerlandes/gracias` },
  },
  {
    slug: 'hebben-zijn',
    corto: 'Hebben of zijn',
    titulo: 'Hebben of zijn? Cuándo usar cada uno',
    lineas: ['Hebben of zijn?', 'Cuándo usar cada uno'],
    formato: 'Guía en PDF',
    tema: 'Gramática',
    descripcion: 'Cuándo usar hebben y cuándo zijn, con explicaciones claras, ejemplos reales, frases espejo y comparaciones con el español.',
    llevas: [
      'Cuándo se usa hebben y cuándo zijn, explicado desde el español.',
      'Ejemplos reales y frases espejo para verlo en contexto.',
      'Comparaciones con el español para no mezclarlos.',
      'Trucos para que no vuelvas a dudar.',
    ],
    paraQuien: 'Para principiantes que dudan entre hebben y zijn. Explicado en español, con frases útiles y visuales.',
    formatoLargo: 'Guía en PDF de más de 25 páginas. Te llega al correo.',
    portada: 'https://d1yei2z3i6k35z.cloudfront.net/9533860/69064525e0b0e_Aprenderneerlandesdesdeelespanol1.png',
    portadaAlt: 'Portada de la guía gratuita Hebben of Zijn',
    mockup: ['/img/home-v2/recursos/hebben.webp', 1136, 1076],
    previa: {
      entrada: 'Así es por dentro. Estas son algunas de las frases que más se confunden.',
      de: 'Frases confusas',
      filas: [['Tengo calor', 'Ik heb het warm', 'Ik ben warm'], ['Tengo hambre', 'Ik heb honger', 'Ik ben honger'], ['Estoy enfermo', 'Ik ben ziek', 'Ik heb ziek']],
      tapado: [['Estoy feliz', 'Ik ben blij', 'Ik heb blij']],
    },
    indice: [
      ['Qué es zijn y qué es hebben', 2],
      ['Cuándo usamos cada uno', 4],
      ['Zijn: identidad, origen, salud, horas…', 8],
      ['Hebben: posesión, sensaciones, expresiones…', 10],
      ['Frases confusas', 11],
      ['Cuándo no usar nunca zijn', 12],
      ['Zijn con adjetivo, hebben con sustantivo', 16],
      ['Diez parejas de frases para verlo claro', 18],
    ],
    color: '#4da3ff',
    oscuro: '#1d0084',
    landing: {
      titulo: ['Hebben', 'of zijn?'],
      entrada: 'Deja tu correo y recibe <strong>gratis</strong> esta guía de <strong>más de 25 páginas</strong> con explicaciones claras, ejemplos reales, frases espejo, comparaciones con el español y trucos para que <strong>nunca más dudes</strong> cuándo usar <strong>hebben</strong> o <strong>zijn</strong>.',
      puntos: ['Ideal para principiantes', 'Explicado en español', 'Con frases útiles y visuales'],
      llevasTitulo: ['Qué trae', 'la guía'],
    },
    envio: { tag: 'Hebben / Zijn', guia: 'hebben', gracias: `${BASE_V2}/guia/hebben-zijn/gracias` },
  },
]

// Las páginas de captación (25/12/2026), con las mismas direcciones que las de
// verdad. Las que acaban en «-a» son las de los ANUNCIOS: misma página, pero el
// contacto llega con «Anuncio» en «Cómo conociste Nawar» y siempre se va a una
// página de gracias, que es donde Meta cuenta el lead.
const [bases, hebben] = RECURSOS
export const GUIAS: { ruta: string; r: Recurso; gracias?: string; anuncio?: boolean }[] = [
  { ruta: 'bases-neerlandes', r: bases, gracias: bases.envio.gracias },
  { ruta: 'bases-neerlandes-a', r: bases, gracias: bases.envio.gracias, anuncio: true },
  { ruta: 'hebben-zijn', r: hebben, gracias: hebben.envio.gracias },
  { ruta: 'hebben-zijn-a', r: hebben, gracias: `${BASE_V2}/guia/hebben-zijn-a/gracias`, anuncio: true },
]
/** Los gracias: el de las bases lo comparten la normal y la de anuncios. Hebben of zijn tiene dos iguales
    (29/12), para que la dirección de los anuncios solo cuente a los de los anuncios. */
export const GRACIAS_GUIA = [
  {
    ruta: 'bases-neerlandes',
    marca: 'lead-bases-neerlandes-a',
    lead: 'Guía Bases del neerlandés',
    descripcion: 'Te hemos enviado la guía de las bases del neerlandés a tu correo.',
    titulo: 'Y si más adelante quieres el camino entero',
    texto: 'Tenemos una formación para principiantes, desde cero, hecha para hispanohablantes: el programa completo explicado desde el español, con 7 horas de clases en directo cada semana y acompañamiento mientras dura. Lo dejamos aquí por si te interesa mirarlo.',
    // 29/12: a la formación, no al proceso de admisión (lo pidió el usuario).
    boton: 'Matricularme',
    href: FORMACION_V2,
  },
  ...['hebben-zijn', 'hebben-zijn-a'].map((ruta) => ({
    ruta,
    marca: 'lead-hebben-zijn-a',
    lead: 'Guía Hebben / Zijn',
    descripcion: 'Te hemos enviado la guía Hebben of Zijn a tu correo.',
    titulo: '¿Quieres ir más allá de la guía?',
    texto: 'La formación para principiantes es el camino entero, explicado desde el español, con 7 horas de clases en directo cada semana.',
    boton: 'Ver la formación',
    href: FORMACION_V2,
  })),
]
