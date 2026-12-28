// Datos de la web nueva en pruebas (23/12/2026), compartidos por la home
// (/zz-marca-q7x3k9) y la página de la formación (/zz-marca-q7x3k9/formacion).
// La home cuenta el problema y la solución en corto; la formación explica el
// método entero. Casi todo viene de /formacion (src/pages/formacion/index.astro)
// y de la home actual: si se cambia allí, mirar si traerlo aquí.
// Nada inventado: ni opiniones, ni testimonios, ni cifras sin fuente.
import { CON_VIDEO } from './caminoV2'
import { ic } from './homeV2'

import { EQUIPO, type MiembroEquipo } from './equipo'

/** Antes / después (de /formacion). Nivel A1: nada de prometer trabajos ni exámenes. */
export const CAMBIO = [
  { ico: ic.medico, t: 'En el médico', hoy: 'Alguien entra contigo para explicar qué te pasa.', con: 'Pides la cita y explicas qué te pasa con tus palabras.' },
  { ico: ic.carta, t: 'Con las cartas', hoy: 'Foto al traductor y a cruzar los dedos.', con: 'Entiendes los avisos sencillos y sabes qué te piden.' },
  { ico: ic.familia, t: 'En casa', hoy: 'Tu pareja o tus hijos hacen de intérpretes.', con: 'Hablas tú. Ellos dejan de traducirte.' },
  { ico: ic.charla, t: 'Con la gente', hoy: 'Sonríes y asientes mientras hablan los demás.', con: 'Entras en la conversación con vecinos y compañeros.' },
  { ico: ic.maletin, t: 'En el trabajo', hoy: 'Todo en inglés, siempre un paso por detrás.', con: 'Te presentas y te desenvuelves en el día a día.' },
]

/** Las situaciones con foto (las pasó Rida, 21/12), en el orden de los módulos. */
export const SITUACIONES = [
  { t: 'Con el colegio de tus hijos', d: 'Avisar de que tu hijo está enfermo, hablar con otros padres y presentar a tu familia.', mod: 'Módulo 2 · Familie & vrienden', nl: 'Mijn zoon is vandaag ziek.', es: 'Mi hijo está enfermo hoy.', foto: 'colegio', pos: '50% 50%' },
  { t: 'En el supermercado', d: 'Preguntar dónde está algo, pedir en el mostrador y entender lo que te dicen en la caja.', mod: 'Módulo 3 · Eten en drinken', nl: 'Waar vind ik de kaas?', es: '¿Dónde encuentro el queso?', foto: 'super', pos: '45% 50%' },
  { t: 'En el trabajo', d: 'Decir a qué te dedicas, contar tu horario y presentarte a tus compañeros.', mod: 'Módulo 4 · Het werk', nl: 'Ik werk vier dagen per week.', es: 'Trabajo cuatro días a la semana.', foto: 'trabajo', pos: '38% 50%' },
  { t: 'En casa y con el casero', d: 'Hablar de tu casa y explicar qué no funciona cuando algo se rompe.', mod: 'Módulo 6 · Thuis & wonen', nl: 'De verwarming doet het niet.', es: 'La calefacción no funciona.', foto: 'casa', pos: '66% 50%' },
  { t: 'En el médico', d: 'Explicar qué te pasa y desde cuándo, y entender lo que te dice el médico.', mod: 'Módulo 7 · Gezondheid', nl: 'Ik heb al drie dagen pijn in mijn rug.', es: 'Me duele la espalda desde hace tres días.', foto: 'medico', pos: '40% 50%' },
]

/** Las dos citas en directo de cada semana (de /formacion, 27/10). */
export const EN_DIRECTO = [
  {
    ico: ic.directo, cuando: 'Una vez a la semana · con un profesor', t: 'Masterclass semanal',
    d: 'Cada semana, un tema concreto explicado en directo por un profesor, pensado para que lo pongas en práctica esa misma semana.',
    puntos: ['Un tema por sesión, de principio a fin', 'Preguntas en directo, o antes desde Consultas', 'Queda grabada si no puedes venir'],
  },
  {
    ico: ic.charla, cuando: 'Lunes y viernes · 3 horas cada día', t: 'Spreekclub',
    d: 'Sesiones para hablar en neerlandés con otros alumnos, en grupos pequeños. Aquí no se explica teoría: se habla.',
    puntos: ['Hablas desde la primera semana', 'Grupos pequeños, para que hables de verdad', 'Sin miedo a equivocarte: es para eso'],
  },
]

/** El plan de estudios por etapas (de /formacion). ⚠️ Los temas de los
 *  módulos 5 a 10 están deducidos del nombre del módulo: confirmarlos. */
export const FASES = [
  {
    n: '01', nombre: 'Los cimientos', sub: 'Te presentas y te haces entender', semanas: 'Semanas 1-4',
    objetivo: 'Pasas de cero a mantener tu primera conversación: quién eres, tu familia, tu día y lo que quieres tomar.',
    temas: ['Saludar, presentarte y dar tus datos', 'Los verbos en presente y el orden de la frase', 'Números, precios, días, meses y la hora', 'Tu familia, tu rutina y tus planes', 'Pedir en un café y moverte por el supermercado', 'La pronunciación que más cuesta: vocales largas, ei, ij, ui'],
    hito: 'Te presentas y mantienes tu primera conversación en el Spreekclub.',
    modulos: ['Introductie', 'Over jou', 'Familie & vrienden', 'Eten en drinken'],
  },
  {
    n: '02', nombre: 'Tu vida aquí', sub: 'Trabajo, tiempo libre y casa', semanas: 'Semanas 5-10',
    objetivo: 'Hablas de lo que te preguntan en cualquier conversación: a qué te dedicas, qué te gusta y dónde vives.',
    temas: ['Tu profesión, tus horarios y tu experiencia', 'Poder, querer, tener que: los verbos modales', 'Decir para qué haces las cosas', 'Tus aficiones y quedar con alguien', 'Tu casa, tu barrio y tus vecinos', 'Escribir un correo sencillo'],
    hito: 'Hablas de tu trabajo y de tu vida sin pasarte al inglés.',
    modulos: ['Het werk', "Hobby's & vrije tijd", 'Thuis & wonen'],
  },
  {
    n: '03', nombre: 'Valerte por ti mismo', sub: 'Salud, transporte y citas', semanas: 'Semanas 11-13',
    objetivo: 'Resuelves por tu cuenta las situaciones que hoy te obligan a pedir ayuda.',
    temas: ['El huisarts: pedir cita y explicar qué te pasa', 'El cuerpo, los síntomas y la farmacia', 'El tren, el autobús y los horarios', 'Preguntar cómo llegar y orientarte', 'Pedir, cambiar y confirmar una cita'],
    hito: 'Vas al médico o haces una gestión sin que nadie te acompañe.',
    modulos: ['Gezondheid', 'Vervoer & reizen', 'De stad & afspraken'],
  },
  {
    n: '04', nombre: 'Consolidación', sub: 'Todo junto y afianzado', semanas: 'Semanas 14-16',
    objetivo: 'Juntas todo lo aprendido y lo usas con soltura en tu día a día. Aquí el nivel se asienta.',
    temas: ['Situaciones de la vida diaria, de principio a fin', 'Repaso guiado de todo el nivel', 'Refuerzo de lo que más te cuesta', 'Práctica oral en los grupos de conversación', 'Revisión final de tu progreso'],
    hito: 'Te desenvuelves por tu cuenta en tu día a día.',
    modulos: ['Dagelijks leven', 'Repaso final'],
  },
]

/** Los módulos en español y lo que se ve en cada uno (27/12). Del 1 al 7 salen
 *  de las lecciones de la escuela (learnhouse, lib/exercises-app/courseData.ts).
 *  ⚠️ Del 8 al 10 no hay lecciones escritas: salen del nombre, confirmarlos. */
export const MODULOS: Record<string, { t: string; d: string }> = {
  'Introductie': { t: 'Bienvenida y primeros pasos', d: 'Un vídeo para saber cómo funciona la escuela y por dónde empezar.' },
  'Over jou': { t: 'Presentarte y dar tus datos', d: 'Saludas, dices cómo te llamas, de dónde eres y dónde vives, y deletreas tu nombre. Para eso ves los verbos en presente, los números del 0 al 100 y la diferencia entre vocales cortas y largas.' },
  'Familie & vrienden': { t: 'Hablar de tu familia y de tu día a día', d: 'Presentas a los tuyos y cuentas tu rutina y tus planes, con los días y los meses. Aquí entiendes cómo se ordena la frase, cuándo va «de» y cuándo «het», y los sonidos ei, ij y ui.' },
  'Eten en drinken': { t: 'Pedir en un café y hacer la compra', d: 'Pides, preguntas lo que necesitas y dices qué cantidad quieres y qué te gusta. También aprendes a unir frases con «en», «maar», «of» y «want», para dejar de hablar con palabras sueltas.' },
  'Het werk': { t: 'Contar a qué te dedicas y escribir un correo', d: 'Hablas de tu profesión, de la hora y de tus horarios, y escribes un correo formal y otro informal. Con «hebben» y «zijn», y los verbos para decir que puedes, quieres o tienes que hacer algo.' },
  "Hobby's & vrije tijd": { t: 'Hablar de lo que te gusta', d: 'Cuentas tus aficiones y tu tiempo libre, describes cosas y las comparas entre sí. Para eso ves el plural, los adjetivos y cómo señalar: este, ese, estos y esos.' },
  'Thuis & wonen': { t: 'Describir tu casa y lo que pasa en ella', d: 'Nombras tus habitaciones y tus muebles y explicas dónde está cada cosa. Aprendes a decir que no con «niet» y «geen», que no se usan igual, y a contar lo que estás haciendo ahora mismo.' },
  'Gezondheid': { t: 'Explicar en el médico qué te pasa', d: 'Dices qué te duele, cómo te sientes y desde cuándo, y practicas una consulta completa. Con el vocabulario del cuerpo y la diferencia entre la s y la z.' },
  'Vervoer & reizen': { t: 'Moverte en tren y en autobús', d: 'Entiendes los horarios y preguntas lo que necesitas para llegar a tu destino.' },
  'De stad & afspraken': { t: 'Orientarte y pedir una cita', d: 'Preguntas cómo llegar a un sitio, y pides, cambias y confirmas una cita por tu cuenta.' },
  'Dagelijks leven': { t: 'Juntarlo todo en situaciones reales', d: 'Resuelves situaciones de la vida diaria de principio a fin, con lo aprendido en los nueve módulos anteriores.' },
  'Repaso final': { t: 'Repaso de todo el nivel', d: 'Un repaso guiado, con refuerzo de lo que más te cuesta y la revisión final de tu progreso.' },
}

/** Quién enseña cada módulo, por número (usuario, 26 y 27/12). El 0 y el repaso, sin nadie. */
export const PROFES_MODULO: string[][] = [
  [], ['Luna', 'Bas'], ['Luna', 'Bas'], ['Luna', 'Bas', 'Paul'], ['Paul', 'Bas'], ['Paul', 'Bas'],
  ['Margreet'], ['Marcia', 'Margreet'], ['Marcia', 'Margreet'], ['Margreet', 'Luna'], ['Margreet', 'Luna'],
]
/** «1, 2 y 3» */
export const lista = (a: (string | number)[]) => a.length > 1 ? a.slice(0, -1).join(', ') + ' y ' + a[a.length - 1] : String(a[0] ?? '')
/** Los profesores de la formación. Marcia y Margreet van aquí y no en EQUIPO porque
 *  esa lista también sale en la web de siempre. De Margreet falta el apellido. */
export const PROFESORES: MiembroEquipo[] = [
  ...['Luna', 'Bas', 'Paul'].map((n) => EQUIPO.find((x) => x.nombre.startsWith(n))!),
  { nombre: 'Marcia van der Werf', rol: 'Profesora', foto: '/img/equipo/marcia.webp', bio: '' },
  { nombre: 'Margreet', rol: 'Profesora', foto: '/img/equipo/margreet.webp', bio: '' },
  EQUIPO.find((x) => x.nombre.startsWith('Rida'))!,
]

/** Competencias al terminar (de /formacion), para el dossier. Las palabras entre [ ] se resaltan. */
export const SABRAS = [
  '[Presentarte] y hablar de ti, de tu familia y de tu trabajo.',
  'Pedir [cita con el médico] y explicar qué te pasa con frases sencillas.',
  'Hacer [la compra], pedir en un café y pagar sin pasarte al inglés.',
  'Entender [horarios y fechas]: el tren, el colegio, una cita.',
  'Leer [mensajes y avisos cortos] y saber qué te están pidiendo.',
  'Dar [tus datos]: deletrear tu nombre, tu dirección y tu teléfono.',
  'Mantener [una conversación corta] con un vecino o un compañero.',
  'Seguir avanzando [por tu cuenta], porque ya entiendes cómo funciona el idioma.',
]

/** «¿Te reconoces?» (de /formacion): lo que PIENSA quien llega. No son
 *  testimonios: sin nombre ni foto. ⚠️ Nunca convertirlas en testimonios. */
export const PERFILES = [
  { q: 'Llevo años aquí y sigo tirando de inglés.', r: 'Empiezas por lo que usas cada día, no por listas de palabras.' },
  { q: 'Me mudo en unos meses y quiero llegar con base.', r: 'Llegas sabiendo presentarte, comprar y pedir una cita.' },
  { q: 'Empiezo de cero. No sé ni cómo se saluda.', r: 'Todo explicado en español, desde la primera palabra.' },
  { q: 'Probé apps y no paso de ahí.', r: 'Aquí hay un camino, clases en directo para hablar y alguien que te corrige.' },
]

/** Los tres pasos de la admisión (de /formacion). */
export const PASOS_ADMISION = [
  { t: 'Dejas tus datos', d: 'Nombre, correo y WhatsApp. Te lleva treinta segundos.' },
  CON_VIDEO
    ? { t: 'Ves la formación por dentro', d: 'Un vídeo de 3 minutos: cómo se aprende y qué vas a encontrar.' }
    : { t: 'Nos cuentas tu caso', d: 'Unas preguntas cortas, y eliges el día de tu llamada.' },
  { t: 'Hablamos contigo', d: 'Una llamada para conocerte y ver si la formación encaja contigo. Sin compromiso.' },
]

/** Preguntas frecuentes: las de la home actual (landing.json → faq) y las de
 *  la página. Cada página elige las suyas por número. */
export type Duda = { q: string; a: string; chips: string[] }
export const DUDAS: Duda[] = [
  { q: '¿Qué es Nawar?', a: 'Nawar es nuestra escuela de neerlandés para hispanohablantes. En árabe «Nawar» significa «flor»: crecimiento, constancia y progreso real. Todo el material lo creamos nosotros desde el español: módulos interactivos en nuestra propia plataforma, ejercicios con audio y tu progreso siempre a la vista, clases en directo con profesores, un sistema de consultas para tus dudas y una comunidad de hispanohablantes que avanzan contigo.', chips: [] },
  { q: '¿Necesito conocimientos previos?', a: 'No. La formación está pensada para hispanohablantes desde nivel 0. Usamos estructuras claras y comparaciones con el español, incluso si nunca has estudiado otro idioma.', chips: [] },
  { q: '¿Cómo es la matrícula?', a: 'Dejas tus datos, ' + (CON_VIDEO ? 'ves cómo es la formación por dentro' : 'contestas unas preguntas cortas') + ' y hablamos contigo en una llamada de 30 minutos: de dónde partes, qué quieres conseguir y si la formación encaja contigo.', chips: ['Tu punto de partida', 'Tu objetivo', 'Cómo es la formación', 'Las condiciones'] },
  { q: '¿Cuánto tiempo tengo que dedicarle?', a: 'Con 20 o 30 minutos al día avanzas bien. Las lecciones las haces cuando te viene mejor; lo único con horario son las clases en directo de cada semana.', chips: ['20-30 minutos al día', 'Clases en directo cada semana', 'A tu ritmo', 'Desde el móvil'] },
  { q: '¿Cómo son las clases en directo? ¿Y si no puedo ir?', a: 'Son 7 horas a la semana. Una es la Masterclass: cada semana aprendes algo nuevo, con un objetivo claro, y queda grabada por si no puedes ir. Las otras seis son el Spreekclub, los lunes y los viernes: grupos pequeños para hablar en neerlandés con otros alumnos desde el principio.', chips: [] },
  { q: '¿Qué soporte tengo si me surgen dudas?', a: 'Tienes el sistema de consultas de la escuela: dejas tu duda por escrito y te la responde un profesor. Además, asistencia directa por correo y WhatsApp, y la comunidad de alumnos para resolver dudas y practicar con otros hispanohablantes.', chips: [] },
  { q: '¿Es difícil el holandés para un hispanohablante?', a: 'Tiene sonidos nuevos (la g, la ui, la ij) y un orden de las palabras distinto al del español, pero mucho vocabulario se parece al español o al inglés. Lo que lo hace difícil suele ser aprenderlo con explicaciones pensadas para angloparlantes. Explicado desde el español, cada regla se apoya en lo que ya sabes.', chips: [] },
  { q: '¿Por qué aprender holandés si ya hablo inglés?', a: 'Con el inglés te defiendes, pero muchas cosas del día a día siguen pasando en neerlandés: las cartas, el colegio, el médico, los vecinos. Hablarlo te ayuda en el trabajo y a hacer tus gestiones sin depender de nadie y, según tu caso, es lo que pide el inburgering.', chips: [] },
  { q: '¿Qué nivel necesito para el inburgering?', a: 'Depende de cuándo recibiste tu permiso de residencia: antes del 1 de enero de 2022, el nivel A2; desde esa fecha, el B1. En los dos casos se empieza por la base, el A1, que es justo lo que cubre la formación para principiantes.', chips: [] },
  { q: '¿Holandés o neerlandés?', a: 'Es el mismo idioma. «Neerlandés» es su nombre oficial (Nederlands) y «holandés» es como se le suele llamar en español, por la región de Holanda. Se habla en los Países Bajos y en Flandes, en Bélgica.', chips: [] },
  { q: '¿Y si no es para mí?', a: 'Tienes 15 días de garantía. Si en ese tiempo ves que la formación no es para ti, te devolvemos el dinero.', chips: [] },
  { q: '¿Cuánto dura y hasta cuándo tengo acceso?', a: 'Son 16 semanas, unos cuatro meses, y tienes acceso durante 6. Así, si una semana no puedes o necesitas ir más despacio, no pierdes nada.', chips: ['16 semanas', '6 meses de acceso'] },
  { q: '¿Qué certificado recibo?', a: 'Un certificado de la escuela con tu nombre, cuando completas la formación. Acredita que has completado la formación y el trabajo que has hecho. No sustituye a los exámenes oficiales, como el de inburgering.', chips: [] },
]
