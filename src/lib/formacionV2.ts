// Datos de la web nueva en pruebas (23/12/2026), compartidos por la home
// (/zz-marca-q7x3k9) y la página de la formación (/zz-marca-q7x3k9/formacion).
// La home cuenta el problema y la solución en corto; la formación explica el
// método entero. Casi todo viene de /formacion (src/pages/formacion/index.astro)
// y de la home actual: si se cambia allí, mirar si traerlo aquí.
// Nada inventado: ni opiniones, ni testimonios, ni cifras sin fuente.
import { ic } from './homeV2'

/** Los dolores (de /formacion). En la home salen los tres primeros. */
export const DOLORES = [
  { ico: ic.medico, t: 'Al médico, siempre acompañado', d: 'Alguien tiene que entrar contigo para explicar qué te pasa y entender lo que te dicen. Hasta para pedir cita.' },
  { ico: ic.carta, t: 'Llega una carta y ya no estás tranquilo', d: 'La gemeente, el seguro, el colegio. Foto al traductor del móvil y a cruzar los dedos para no equivocarte.' },
  { ico: ic.familia, t: 'Tu pareja o tus hijos hablan por ti', d: 'En la tienda, en la reunión del colegio, al teléfono. Te ayudan con todo el cariño, pero tú quieres poder hacerlo solo.' },
  { ico: ic.charla, t: 'Fuera de la conversación', d: 'Con los vecinos, en el trabajo, en un cumpleaños. Sonríes, asientes y esperas a que alguien te lo cuente después.' },
  { ico: ic.compra, t: 'Lo básico, en inglés o por señas', d: 'La compra, el tren, una pregunta en la ventanilla. Sales del paso, pero así nunca terminas de sentirte de aquí.' },
  { ico: ic.candado, t: 'Puertas que ni te planteas abrir', d: 'Un trabajo mejor, amigos holandeses, algo tuyo. Todo pasa por el idioma, y el idioma se queda para «algún día».' },
]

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
    ico: ic.charla, cuando: 'Dos veces por semana · en grupo', t: 'Grupos de conversación',
    d: 'Sesiones para hablar en neerlandés con otros alumnos y un profe que te guía. Aquí no se explica teoría: se habla.',
    puntos: ['Hablas desde la primera semana', 'Un profe que te guía y te corrige', 'Sin miedo a equivocarte: es para eso'],
  },
]

/** El plan de estudios por etapas (de /formacion). ⚠️ Los temas de los
 *  módulos 5 a 10 están deducidos del nombre del módulo: confirmarlos. */
export const FASES = [
  {
    n: '01', nombre: 'Los cimientos', sub: 'Te presentas y te haces entender', semanas: 'Semanas 1-4',
    objetivo: 'Pasas de cero a mantener tu primera conversación: quién eres, tu familia, tu día y lo que quieres tomar.',
    temas: ['Saludar, presentarte y dar tus datos', 'Los verbos en presente y el orden de la frase', 'Números, precios, días, meses y la hora', 'Tu familia, tu rutina y tus planes', 'Pedir en un café y moverte por el supermercado', 'La pronunciación que más cuesta: vocales largas, ei, ij, ui'],
    hito: 'Te presentas y mantienes tu primera conversación en un grupo de conversación.',
    modulos: ['Over jou', 'Familie & vrienden', 'Eten en drinken'],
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
    n: '04', nombre: 'Consolidación', sub: 'Todo junto, y el A1 cerrado', semanas: 'Semanas 14-16',
    objetivo: 'Juntas todo lo aprendido y lo usas con soltura en tu día a día. Aquí el nivel se asienta.',
    temas: ['Situaciones de la vida diaria, de principio a fin', 'Repaso guiado de todo el nivel', 'Refuerzo de lo que más te cuesta', 'Práctica oral en los grupos de conversación', 'Revisión final de tu progreso'],
    hito: 'Cierras el nivel A1 y recibes tu certificado.',
    modulos: ['Dagelijks leven', 'Repaso final'],
  },
]

/** Competencias al terminar (de /formacion). Las palabras entre [ ] se resaltan. */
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
export const resaltar = (t: string) => t.replace(/\[([^\]]+)\]/g, '<b>$1</b>')

/** La comparativa de la home actual (landing.json → comparison). */
export const COMPARA = [
  { ico: ic.globo, t: 'Punto de partida', nawar: 'Todo explicado desde el español. Cada regla tiene un paralelo con tu idioma materno.', otros: 'Diseñado para angloparlantes. Si partes del español, muchas explicaciones no tienen sentido.' },
  { ico: ic.habla, t: 'Práctica oral', nawar: 'Hablas desde la primera clase en un entorno seguro con otros hispanohablantes.', otros: 'La mayoría de cursos dejan la conversación para niveles avanzados: primero «estudias», luego practicas.' },
  { ico: ic.chat, t: 'Feedback real', nawar: 'Un profesor real corrige tus errores y te explica el porqué, no solo el qué.', otros: 'Repites frases sin que nadie te escuche: nadie te corrige el acento ni te dice qué falla.' },
  { ico: ic.gente, t: 'Comunidad', nawar: 'Aprendes con personas que comparten tu idioma, tu cultura y tus referencias.', otros: 'Estudias solo. No hay con quién practicar ni compartir avances.' },
]

/** «¿Te reconoces?» (de /formacion): lo que PIENSA quien llega. No son
 *  testimonios: sin nombre ni foto. ⚠️ Nunca convertirlas en testimonios. */
export const PERFILES = [
  { q: 'Llevo años aquí y sigo tirando de inglés.', r: 'Empiezas por lo que usas cada día, no por listas de palabras.' },
  { q: 'Me mudo en unos meses y quiero llegar con base.', r: 'Llegas sabiendo presentarte, comprar y pedir una cita.' },
  { q: 'Empiezo de cero. No sé ni cómo se saluda.', r: 'Todo explicado en español, desde la primera palabra.' },
  { q: 'Probé apps y no paso de ahí.', r: 'Aquí hay un camino, clases en directo para hablar y alguien que te corrige.' },
]
export const NO_ES = ['Ya tienes un nivel A2 o superior', 'Buscas resultados sin práctica', 'No puedes dedicarle al menos dos horas a la semana']

/** Los tres pasos de la admisión (de /formacion). */
export const PASOS_ADMISION = [
  { t: 'Dejas tus datos', d: 'Nombre, correo y WhatsApp. Te lleva treinta segundos.' },
  { t: 'Ves la formación por dentro', d: 'Un vídeo de 3 minutos: cómo se aprende y qué vas a encontrar.' },
  { t: 'Hablamos contigo', d: 'Una llamada para conocerte y ver si la formación encaja contigo. Sin compromiso.' },
]

/** Preguntas frecuentes: las de la home actual (landing.json → faq) y las de
 *  la página. Cada página elige las suyas por número. */
export type Duda = { q: string; a: string; chips: string[] }
export const DUDAS: Duda[] = [
  { q: '¿Qué es Nawar?', a: 'Nawar es nuestra escuela de neerlandés para hispanohablantes. En árabe «Nawar» significa «flor»: crecimiento, constancia y progreso real. Todo el material lo creamos nosotros desde el español: módulos interactivos en nuestra propia plataforma, ejercicios con audio y tu progreso siempre a la vista, clases en directo con profesores, un sistema de consultas para tus dudas y una comunidad de hispanohablantes que avanzan contigo.', chips: [] },
  { q: '¿Necesito conocimientos previos?', a: 'No. La formación está pensada para hispanohablantes desde nivel 0. Usamos estructuras claras y comparaciones con el español, incluso si nunca has estudiado otro idioma.', chips: [] },
  { q: '¿Cómo es la matrícula?', a: 'Dejas tus datos, ves cómo es la formación por dentro y hablamos contigo en una llamada de 30 minutos: de dónde partes, qué quieres conseguir y si la formación encaja contigo.', chips: ['Tu punto de partida', 'Tu objetivo', 'Cómo es la formación', 'Las condiciones'] },
  { q: '¿Cuánto tiempo tengo que dedicarle?', a: 'Con 20 o 30 minutos al día avanzas bien. Las lecciones las haces cuando te viene mejor; lo único con horario son las clases en directo de cada semana.', chips: ['20-30 minutos al día', 'Clases en directo cada semana', 'A tu ritmo', 'Desde el móvil'] },
  { q: '¿Cómo son las clases en directo? ¿Y si no puedo ir?', a: 'Cada semana hay una masterclass en directo con un profesor, sobre un tema concreto que pones en práctica esa misma semana, y dos grupos de conversación para hablar en neerlandés con otros alumnos desde el principio. Si un día no puedes ir a la masterclass, queda grabada y la ves después.', chips: [] },
  { q: '¿Qué soporte tengo si me surgen dudas?', a: 'Tienes el sistema de consultas de la escuela: dejas tu duda por escrito y te la responde un profesor. Además, asistencia directa por correo y WhatsApp, y la comunidad de alumnos para resolver dudas y practicar con otros hispanohablantes.', chips: [] },
  { q: '¿Es difícil el neerlandés para un hispanohablante?', a: 'Tiene sonidos nuevos (la g, la ui, la ij) y un orden de las palabras distinto al del español, pero mucho vocabulario se parece al español o al inglés. Lo que lo hace difícil suele ser aprenderlo con explicaciones pensadas para angloparlantes. Explicado desde el español, cada regla se apoya en lo que ya sabes.', chips: [] },
  { q: '¿Por qué aprender neerlandés si ya hablo inglés?', a: 'Hablar neerlandés es clave para acceder a empleos de calidad, estudios universitarios y beneficios migratorios. El inglés ayuda a defenderse, pero quien de verdad destaca es quien domina el neerlandés.', chips: [] },
  { q: '¿Qué nivel necesito para el inburgering?', a: 'Depende de cuándo recibiste tu permiso de residencia: antes del 1 de enero de 2022, el nivel A2; desde esa fecha, el B1. En los dos casos se empieza por la base, el A1, que es justo lo que cubre la Formación A0-A1.', chips: [] },
  { q: '¿Holandés o neerlandés?', a: 'Es el mismo idioma. «Neerlandés» es su nombre oficial (Nederlands) y «holandés» es como se le suele llamar en español, por la región de Holanda. Se habla en los Países Bajos y en Flandes, en Bélgica.', chips: [] },
  { q: '¿Y si no es para mí?', a: 'Tienes 15 días de garantía. Si en ese tiempo ves que la formación no es para ti, te devolvemos el dinero.', chips: [] },
]
