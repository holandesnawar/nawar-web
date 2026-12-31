// Formato de un reel. Cada reel es un JSON en src/reels/<id>.json.

export type Theme = 'azul' | 'crema';

export type ListItem = {
  /** Frase en neerlandés (se ve y se lee). */
  nl: string;
  /** Traducción que se escribe en pantalla cuando se ha dicho la frase. */
  es: string;
  /** Texto que dice la voz si no es igual a `nl` (por ejemplo, para corregir la pronunciación). */
  say?: string;
};

export type CoverLine = {
  text: string;
  /**
   * title: texto grande (blanco en azul, azul en crema)
   * naranja / celeste: cápsula de color
   * sub: subtítulo
   * acento: texto naranja sin cápsula
   */
  style: 'title' | 'naranja' | 'celeste' | 'sub' | 'acento';
};

export type CoverEmoji = {
  char: string;
  /** Posición en píxeles sobre 1080×1920 (centro del emoji). */
  x: number;
  y: number;
  size?: number;
  rotate?: number;
};

export type CoverSpec = {
  theme: Theme;
  /** Foto de fondo, ruta dentro de public/ (por ejemplo photos/estudiando.jpg). Sin foto, sale el fondo de la marca. */
  photo?: string;
  /** Encuadre de la foto (CSS object-position). */
  photoPosition?: string;
  /** Filtro CSS de la foto (p. ej. en gris y más clara para que se vea bajo el azul). */
  photoFilter?: string;
  /** Tamaño del texto (1 = el de siempre; 1.35 = como las portadas del perfil de Instagram). */
  scale?: number;
  /** Ancho del logo en px (por defecto 334). */
  logoWidth?: number;
  /** Fondo animado de la plantilla propositos, quieto en la portada. */
  bg?: 'aurora' | 'confeti';
  align?: 'left' | 'center';
  lines: CoverLine[];
  emojis?: CoverEmoji[];
  /** Tarjetas ❌ / ✅ debajo del título (para los reels de errores). */
  compare?: { wrong: string; right: string };
};

export type ListaSpec = {
  id: string;
  template: 'lista';
  theme: Theme;
  /** Título de la caja superior. Usa \n para saltos de línea. */
  title: string;
  /**
   * Gancho. `say` es lo que dice la voz; `show`, lo que sale en pantalla palabra a palabra
   * (mismo número de palabras que `say`; *entre asteriscos* va resaltado en naranja).
   */
  hook: { say: string; show?: string };
  /** Palabra que se resalta en naranja dentro de cada frase (por ejemplo "je"). */
  highlight?: string;
  items: ListItem[];
  perPage?: number;
  /** Viñeta delante de la traducción. */
  bullet?: string;
  cta: { top: string; bottom: string; say: string };
  cover: CoverSpec;
  /** Música de fondo (ruta en public/), o false para no poner. Por defecto music/lofi-1.mp3. */
  music?: string | false;
  voice?: {
    /** Voz de ElevenLabs para el español (por defecto Yair). */
    es?: string;
    /** Voz para el neerlandés (por defecto la misma que el español). */
    nl?: string;
  };
};

/** Plantilla "errores": lo que decimos mal los hispanos ❌ y cómo se dice de verdad ✅. */
export type ErrorItem = {
  /** Lo que quieres decir, en español (se ve). */
  es: string;
  /** Cómo lo lee la voz si no es igual (por ejemplo, números en letra). */
  esSay?: string;
  emoji?: string;
  /** El error típico. */
  wrong: string;
  /** Cómo se dice de verdad. */
  right: string;
  /** Explicación corta (se teclea en pantalla). */
  tip: string;
};

export type ErroresSpec = {
  id: string;
  template: 'errores';
  theme: Theme;
  /** Cabecera fija arriba (por ejemplo "Errores típicos 🇳🇱"). */
  title: string;
  hook: { say: string; show?: string; emoji?: string };
  items: ErrorItem[];
  /** Persona del equipo que firma los trucos. */
  teacher?: { name: string; photo: string };
  cta: { top: string; bottom: string; say: string };
  cover: CoverSpec;
  music?: string | false;
  voice?: { es?: string; nl?: string };
};

/** Plantilla "chat": una conversación de mensajes en neerlandés con traducción y un giro. */
export type ChatMessage = {
  from: 'them' | 'me';
  nl: string;
  es: string;
};

export type ChatSpec = {
  id: string;
  template: 'chat';
  /** Contacto de la conversación (arriba, como en el móvil). */
  contact: { name: string; initials: string };
  /** Hora que sale en la barra de estado y encima de los mensajes. */
  time: string;
  hook: { say: string; show?: string; emoji?: string };
  messages: ChatMessage[];
  /** El momento clave: zoom sobre una parte de un mensaje y una explicación. */
  reveal?: { message: number; mark: string; title: string; text: string; say: string };
  /** Quiz sobre un mensaje: opciones A/B/C, cuenta atrás y respuesta (la traducción se esconde hasta entonces). */
  quiz?: { message: number; question: string; options: string[]; correct: number; explain: string; say: string };
  cta: { top: string; bottom: string; say: string };
  /** Título de la portada (la portada se monta sola con dos mensajes del chat). */
  cover?: { title: string; pill: string; emoji?: string };
  music?: string | false;
  voice?: { es?: string; them?: string; me?: string };
};

/** Plantilla "flash": palabras a toda velocidad (falsos amigos y parecidos). */
export type FlashItem = {
  /** Palabra en neerlandés (enorme). */
  nl: string;
  /** Artículo (de / het), sale pequeño delante. */
  art?: string;
  /** Frase real en la que la dice un holandés (nota de voz, voz nativa). */
  note: string;
  /** Traducción de la frase; sale después de revelar el significado. */
  noteEs: string;
  /** Lo que crees que significa (se tacha), con emoji. */
  trap: string;
  /** Lo que significa de verdad, con emoji. */
  means: string;
  /** Lo que explica Yair (todas las frases van en una sola toma de voz). */
  say: string;
  /** Palabra de `say` con la que sale lo que crees (se tacha) y con la que se revela. */
  trapWord: string;
  revealWord: string;
};

export type FlashSpec = {
  id: string;
  template: 'flash';
  /** Cabecera pequeña arriba ("Falsos amigos 🇳🇱"). */
  title: string;
  hook: { say: string; show?: string; emoji?: string };
  items: FlashItem[];
  cta: { top: string; bottom: string; say: string };
  cover?: CoverSpec;
  music?: string | false;
  voice?: { es?: string; nl?: string };
};

/** Una pieza de una palabra compuesta: "paard" = caballo 🐴. */
/** Una pieza; `art` (de/het) se muestra en la última para enseñar que manda ella. */
export type Pieza = { nl: string; es: string; emoji: string; art?: string };

export type PiezasItem = {
  pieces: Pieza[];
  /** La palabra montada, sin artículo ("nijlpaard"). */
  word: string;
  art?: string;
  /** Traducción literal de las piezas, solo en pantalla ("Caballo del Nilo…"). */
  literal: string;
  /** Lo que significa de verdad, con emoji ("🦛 hipopótamo"). */
  means: string;
  /** Cómo lo dice Yair al revelarlo ("¡El hipopótamo!"). */
  meansSay: string;
};

export type PiezasSpec = {
  id: string;
  template: 'piezas';
  title: string;
  hook: { say: string; show?: string; emoji?: string };
  items: PiezasItem[];
  /** Mensaje corto a la comunidad antes del cierre (tarjeta + voz): Yair dice `say`, luego
   * `nl` en neerlandés (audio aparte) y luego `sayAfter`. */
  message?: { title: string; text: string; sign?: string; say: string; nl?: string; sayAfter?: string };
  cta: { top: string; bottom: string; say: string };
  cover?: CoverSpec;
  music?: string | false;
  /** Multiplicador del volumen de la música (1 = el de siempre). */
  musicLevel?: number;
  /** false: sin cierre de "Síguenos"; el vídeo acaba en el mensaje. */
  outro?: false;
  /** Fondo: foto (en public/) desenfocada con el azul de la marca encima. */
  bgPhoto?: string;
  voice?: { es?: string; nl?: string };
};

/** Un propósito: en español, en neerlandés y palabra por palabra ("Ik" = yo, "ga" = voy a…). */
export type PropositoItem = {
  /** En español, con su emoji ("Voy a hacer más deporte 💪"); Yair lo dice. */
  es: string;
  /** En neerlandés ("Ik ga meer sporten."); Yair lo dice despacio. */
  nl: string;
  /** Palabra por palabra, solo en pantalla, debajo de cada palabra. */
  gloss: [string, string][];
};

export type PropositosSpec = {
  id: string;
  template: 'propositos';
  title: string;
  hook: { say: string; show?: string };
  /** La regla (sale con el primer propósito y se queda): Yair la explica una vez. */
  rule: { say: string; top: string; bottom: string };
  items: PropositoItem[];
  message?: PiezasSpec['message'];
  cta?: { top: string; bottom: string; say: string };
  cover?: CoverSpec;
  music?: string | false;
  musicLevel?: number;
  outro?: false;
  bgPhoto?: string;
  /** Fondo: aurora (degradado con luces que se mueven), foto (bgPhoto desenfocada en azul),
   * confeti (confeti suave de la marca) o chispas (fuegos y bengalas). */
  bg?: 'aurora' | 'foto' | 'confeti' | 'chispas';
  voice?: { es?: string; nl?: string };
};

export type ReelSpec = ListaSpec | ErroresSpec | ChatSpec | FlashSpec | PiezasSpec | PropositosSpec;

export type WordTime = { w: string; start: number; end: number };

export type VoiceClip = {
  /** Ruta dentro de public/. */
  src: string;
  /** Volumen para que todas las frases suenen igual de alto. */
  gain?: number;
  /** Segundos hasta que termina de hablar. */
  speechEnd: number;
  /** Segundos que dura el archivo (o el trozo). */
  duration: number;
  /** Si la frase es un trozo de una toma más larga: segundo de la toma donde empieza. */
  from?: number;
  /** Cuándo se dice cada palabra (para los subtítulos y el karaoke). */
  words?: WordTime[];
};

export type AudioMap = Record<string, VoiceClip>;
