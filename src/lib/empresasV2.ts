/**
 * Las páginas de empresas de la web nueva, en dos idiomas (25/12/2026): el
 * neerlandés (/bedrijven) y su calco en español (/empresa). Las dos salen de
 * las MISMAS piezas (components/home-v2/empresas/), donde cada texto lleva su
 * traducción al lado: `t('Nederlands', 'español')`. Si se cambia uno, el otro.
 */
import { BASE_V2 } from './homeV2'
import { ALTIJD, REGELINGEN, WA_DOSSIER, waLink, type Regeling } from './bedrijven'

export type Idioma = 'nl' | 'es'
export type PaginaEmpresa = 'inicio' | 'subsidios' | 'contacto'

const NL = `${BASE_V2}/bedrijven`
const ES = `${BASE_V2}/empresa`
export const RUTAS_EMPRESA: Record<Idioma, Record<PaginaEmpresa, string>> = {
  nl: { inicio: NL, subsidios: `${NL}/subsidies`, contacto: `${NL}/contact` },
  es: { inicio: ES, subsidios: `${ES}/subsidios`, contacto: `${ES}/contacto` },
}

export const waDossier = (lang: Idioma) =>
  lang === 'es' ? waLink('¡Hola! Me gustaría recibir el dossier para empresas.') : WA_DOSSIER

/** Los datos son los de REGELINGEN (lib/bedrijven.ts); aquí, solo traducidos. */
const AYUDAS: Record<string, Omit<Regeling, 'id'>> = {
  slim: {
    naam: 'SLIM-regeling (pymes)',
    voor: 'Pymes de todos los sectores. Las empresas grandes, solo junto con pymes (excepto en agricultura, hostelería y ocio).',
    situatie: 'Eres una pyme y quieres invertir en el desarrollo de tu gente',
    hoogte: '60 % de los costes, hasta 24.999 € por solicitud',
    periode: 'Con plazos fijos. En 2026: del 7 de abril al 4 de mayo y del 19 de agosto al 7 de septiembre (agrupaciones de empresas: del 22 de junio al 20 de julio).',
    gebruik: 'Aprendizaje y desarrollo en sentido amplio, también cursos de idioma dentro de un plan de formación.',
    let_op: 'SLIM pide un plan razonado de aprendizaje y desarrollo en tu organización. El presupuesto es limitado: ayuda pedirla pronto.',
  },
  doorzaam: {
    naam: 'Doorzaam (trabajo temporal)',
    voor: 'Agencias de trabajo temporal (uitzendbureaus) y empresas que contratan a través de ellas, para trabajadores temporales que aún no dominan el neerlandés.',
    situatie: 'Trabajas con personal de agencias temporales',
    hoogte: 'Presupuesto para neerlandés de hasta 1.500 € (sin IVA) por trabajador temporal',
    periode: 'Por rondas. En 2026: 12 de enero, 13 de abril y 7 de septiembre.',
    gebruik: 'Un curso de neerlandés, en grupo o individual.',
    let_op: 'Tu organización tiene que cotizar a SFU. Se reparte por orden de llegada: si una ronda se agota, toca esperar a la siguiente.',
  },
  ras: {
    naam: 'RAS (limpieza y limpieza de cristales)',
    voor: 'Empresas de limpieza y de limpieza de cristales.',
    situatie: 'Te dedicas a la limpieza o a la limpieza de cristales',
    hoogte: 'Hasta 3.950 € por participante y curso (2026)',
    periode: 'Todo el año. El curso tiene que empezar dentro del año natural.',
    gebruik: 'Cursos de idioma para hablar, leer y escribir mejor en neerlandés en el trabajo.',
    let_op: 'Pide la ayuda antes de empezar el curso o al empezarlo (en mijn.ras.nl). Si empiezas antes de pedirla, la pierdes.',
  },
  colland: {
    naam: 'Colland Arbeidsmarkt (agrario y verde)',
    voor: 'Empresas de invernaderos, jardinería, ganadería, cultivos al aire libre, bosque y naturaleza, cultivo de setas y venta al por mayor de bulbos de flor.',
    situatie: 'Estás en el sector agrario o verde',
    hoogte: 'Depende del sector: de 1.000 € a 1.800 € por empleado y año',
    periode: 'Todo el año.',
    gebruik: 'Los cursos que aparecen en el listado de tu sector.',
    let_op: 'Los porcentajes y los importes están en un listado propio de cada sector. La declaración tiene que llegar en los dos meses siguientes al último día de curso.',
  },
  sol: {
    naam: 'SOL (industria alimentaria)',
    voor: 'Empresas de la industria alimentaria.',
    situatie: 'Estás en la industria alimentaria',
    hoogte: 'Aportación a los costes; con ESF+, el 40 % de los costes de formación para empleados hasta nivel mbo-4',
    periode: 'Todo el año, a través del fondo del sector.',
    gebruik: 'Conocimientos del oficio y competencias básicas, entre ellas el neerlandés en el trabajo.',
    let_op: 'Pregunta al fondo qué vía corresponde a tu caso.',
  },
  oom: {
    naam: 'OOM (metal)',
    voor: 'Empresas del metal (metaalbewerking).',
    situatie: 'Estás en el sector del metal',
    hoogte: 'Depende de cada ayuda (entre otras, Persoonlijke Trainingstoelage y Ontwikkelbudget)',
    periode: 'Todo el año, en mijnoom.nl.',
    gebruik: 'Formación y desarrollo de los empleados, también idioma y comunicación.',
    let_op: 'Para empleados contratados desde el 1 de julio de 2025 existe además Kickstart (4.000 € por empleado). OOM fija el importe de cada ayuda.',
  },
  handel: {
    naam: 'Handel Groeit (venta al por mayor)',
    voor: 'Mayoristas, entre otros de patatas, verdura y fruta.',
    situatie: 'Tienes una empresa de venta al por mayor',
    hoogte: '40 % de un curso de neerlandés',
    periode: 'Todo el año.',
    gebruik: 'Cursos de idioma como parte de la formación continua.',
    let_op: 'Handel Groeit trabaja con una lista de escuelas aprobadas. Si la escuela no está en ella, pide primero la aprobación, antes de que empiece el curso.',
  },
  sowis: {
    naam: 'SOWIS (refugiados con permiso, statushouders)',
    voor: 'Empresas que contratan de forma estable a statushouders (refugiados con permiso de residencia).',
    situatie: 'Contratas a refugiados con permiso de residencia (statushouders)',
    hoogte: '3.000 € por persona, hasta 24.000 € por solicitud',
    periode: 'En 2026: del 8 de junio al 30 de septiembre.',
    gebruik: 'Acompañamiento en el trabajo: adaptación al puesto, vocabulario del oficio, cultura laboral y coaching.',
    let_op: 'Máximo 8 personas por solicitud, con un contrato de al menos un año y de 20 horas semanales como mínimo.',
  },
}
const SIEMPRE = [
  {
    naam: 'Exención fiscal',
    tekst: 'Para todas las empresas: los costes de formación relacionados con el trabajo se pueden pagar libres de impuestos. No hay que solicitar nada; háblalo con quien lleva tus nóminas o tu contabilidad.',
  },
  {
    naam: 'Fondos del sector y vías regionales',
    tekst: '¿Tu sector no aparece? Mira en el fondo de formación de tu convenio (cao), en el UWV y en el centro de trabajo de tu región (werkcentrum). Los ayuntamientos también tienen fondos propios para la educación de adultos.',
  },
]
export const ayudas = (lang: Idioma): Regeling[] =>
  lang === 'es' ? REGELINGEN.map((r) => ({ id: r.id, ...AYUDAS[r.id] })) : REGELINGEN
export const siempre = (lang: Idioma) => (lang === 'es' ? SIEMPRE : ALTIJD)
