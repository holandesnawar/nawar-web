# Reels de Holandés Nawar

Fábrica de reels de Instagram de la escuela: escribes el guion en un JSON y sale el vídeo
(1080×1920, con voz, música y efectos) y su portada.

Está aparte de la web: nada de esta carpeta entra en el build de Astro ni en Vercel.

## Cómo se hace un reel

1. Copia `src/reels/je-preguntas.json` con otro nombre y cambia el contenido.
2. Prepara el audio y los emojis:
   ```bash
   ELEVENLABS_API_KEY=... npm run preparar -- mi-reel
   ```
3. Renderiza el vídeo y la portada:
   ```bash
   npm run render -- mi-reel
   ```
   Salen en `out/mi-reel.mp4` y `out/mi-reel-portada.png`.
4. Para verlo y retocarlo en directo: `npm run studio`.

La primera vez: `npm install` dentro de `reels/`, y la letra SF Pro (ver abajo).

### La letra: SF Pro Display

Los reels usan SF Pro Display, la letra de Apple (la misma que los reels actuales). Su licencia
no deja subirla al repositorio, así que cada uno la pone en su ordenador:

- **En Mac:** instala SF Pro desde <https://developer.apple.com/fonts/> y listo.
- **En otro ordenador:** copia `SF-Pro-Display-Medium/Semibold/Bold/Heavy/Black.otf` del
  instalador de Apple a `public/fonts/sf/` (esa carpeta no se sube a git).

Si no la encuentra, el vídeo sale con Inter (y avisa en la consola). Las comillas “ ” salen de
Open Sauce Sans (licencia OFL), que las tiene curvas como en los originales.

## Qué hace solo

| Momento                        | Imagen                                                        | Sonido          |
| ------------------------------ | ------------------------------------------------------------- | --------------- |
| Gancho (segundo 0)             | Logo y el texto palabra a palabra al ritmo de la voz           | bass impact     |
| Entra la lista                 | El gancho se va con zoom y cae el título                       | swish whoosh    |
| Cada fila aparece              | Entra borrosa (no se lee hasta que le toca); al acabar su turno queda en blanco, legible | pop |
| Le toca a una frase            | Se enfoca, se acerca la cámara, número naranja                 | swish whoosh    |
| Mientras suena la frase        | Cada palabra se ilumina al decirla; la clave (`highlight`) en naranja | (voz)    |
| Sale la traducción             | Junto con la frase, tecleada muy rápido con 👉🏻; barra 3/10     | keyboard typing |
| Antes de la segunda página     | Brillo que recorre las filas                                   | metallic riser  |
| Cambio de página y cierre      | Destello blanco                                                | camera flash    |
| Llamada a la acción            | Cintas + tarjeta del perfil; un dedo pulsa "Seguir"            | bell ding       |

- **Voz:** Yair con Eleven v4 (`eleven_v4`) en los dos idiomas (ver «Voz» más abajo); el
  neerlandés forzando el idioma `nl` y un poco más despacio. Después de cada frase
  hay casi 2 s para leerla y repetirla. La sincronización usa
  los tiempos por palabra que devuelve ElevenLabs, así que no hay que ajustar nada a mano.
  Todas las frases se igualan de volumen (ElevenLabs las da a niveles distintos).
  Para usar otra voz en las frases en neerlandés: `"voice": { "nl": "<voice_id>" }`.
- **Pronunciación del gancho:** la voz lee `hook.say`; en pantalla sale `hook.show`, con el
  mismo número de palabras (por ejemplo «ye» en la voz para que diga *je* bien, y “je” en
  pantalla). Lo que va `*entre asteriscos*` sale en una cápsula naranja.
- **Música:** `public/music/lofi-1.mp3` (ElevenLabs Music), muy baja: unos 19 dB por debajo
  de la voz, y baja aún más mientras habla. `"music": false` la quita.
- **Volumen final:** normalizado a −14 LUFS, el estándar de Instagram.
- **Caché:** cada frase se genera una sola vez (`public/voice/`). Si cambias un texto, solo
  se vuelve a generar ese audio.

## Plantilla `errores` (errores típicos de hispanohablantes)

Ejemplo: `src/reels/errores-hispanos.json`. Gancho rápido con frases cortas enormes al ritmo
de la voz; luego, por cada error: lo que quieres decir → ❌ «así no» (se tacha) → subida
metálica con hueco de «¿Cómo se dice?» → ✅ «así sí» → el truco de un profe del equipo, con su
foto (`teacher`), tecleado. La voz dice la frase en español, el error y la forma correcta.

```jsonc
{
  "template": "errores",
  "title": "Errores típicos 🇳🇱",
  "hook": { "say": "Si dices esto...", "show": "Si dices *esto*...", "emoji": "😬" },
  "teacher": { "name": "Rida", "photo": "photos/rida.webp" },
  "items": [{
    "es": "Tengo 30 años", "esSay": "Tengo treinta años.", "emoji": "🎂",
    "wrong": "Ik heb dertig jaar.", "right": "Ik ben dertig jaar.",
    "tip": "La edad va con «zijn» (ser), no con «hebben» (tener)."
  }]
}
```

Antes de producir, el neerlandés se revisa con la skill de revisión de contenido (uso nativo,
no solo gramática).

## Plantilla `chat` (conversación de mensajes, sin fondo de plantilla)

Ejemplo: `src/reels/chat-vecina.json`. Gancho rápido; se abre una pantalla de mensajes estilo
iPhone y la conversación avanza sola: «escribiendo…» y la burbuja con su voz (voz holandesa
nativa para la otra persona, Yair para ti), y la traducción debajo. En `reveal` se elige el
mensaje del giro: zoom, rotulador sobre `mark`, subida metálica y una tarjeta con la
explicación. La portada se monta sola con los dos mensajes del giro.

```jsonc
{
  "template": "chat",
  "contact": { "name": "Sanne (buurvrouw)", "initials": "S" },
  "time": "17:42",
  "messages": [{ "from": "them", "nl": "...", "es": "..." }, { "from": "me", "nl": "...", "es": "..." }],
  "reveal": { "message": 3, "mark": "half zeven", "title": "half zeven = 6:30 🕡", "text": "...", "say": "..." },
  "cover": { "title": "Tu vecina holandesa\nte escribe esto…", "pill": "¿Lo entenderías?", "emoji": "📦" }
}
```

### Quiz en el chat

En vez de `reveal`, un chat puede llevar `quiz` (ejemplo: `src/reels/chat-jefe.json`). Tras el
mensaje `message` sale la pregunta con 2-3 opciones, una cuenta atrás 3-2-1 con la subida
metálica y, con el flash, se marca la correcta (`correct`, empieza en 0). Yair dice `say` y se
ve `explain`. La traducción de ese mensaje no aparece hasta la respuesta.

```jsonc
"quiz": {
  "message": 0,
  "question": "¿Qué te pide tu jefe? 🤔",
  "options": ["Que le llames un momento", "Que le llames esta tarde", "Que le mandes un audio"],
  "correct": 0,
  "explain": "«Even» = un momento…",
  "say": "Even es un momento: que le llames ya."
}
```

## Plantilla `flash` (palabras trampa a toda velocidad)

Ejemplo: `src/reels/falsos-amigos.json`. Cada palabra: la palabra enorme con su artículo (voz
holandesa nativa), lo que el hispano cree (`trap`, se tacha en rojo) y, con flash y subida
metálica, el corte a fondo celeste con lo que significa de verdad (`means`, Yair dice `meansSay`).

```jsonc
{
  "template": "flash",
  "title": "Falsos amigos 🇳🇱",
  "hook": { "say": "...", "show": "Palabras en neerlandés que *NO* significan lo que crees", "emoji": "😳" },
  "items": [{ "nl": "pan", "art": "de", "trap": "🍞 pan", "means": "🍳 sartén", "meansSay": "Sartén" }],
  "cta": "¿CUÁL TE HA PILLADO? 👇"
}
```

## Gancho y fondo

- Gancho (`TitleHook`): el título entero en pantalla desde el primer fotograma, mini zoom con un
  golpe de bajo suave y la voz más rápida. Las palabras `*entre asteriscos*` van en celeste.
- Fondo liso en degradado azul, sin dibujos. Las portadas se hacen al final, cuando el reel
  está aprobado: sin `cover` en el JSON, `render.mjs` no saca portada.

## Plantilla `piezas` (Holandés por piezas: palabras compuestas)

Ejemplos: `src/reels/animales-por-piezas.json` y `src/reels/kerst-por-piezas.json`. Sin portada:
el título sale en la primera pantalla y sube a la cabecera. Aparecen las piezas con su emoji, sale
la traducción literal (solo texto) y hay tiempo para adivinar; encajan con el clic de la serie
(`sfx/snap.mp3`), Yair dice la palabra en neerlandés, pausa, y se revela qué es (Yair lo dice una
sola vez); el emoji vuela a su hueco del álbum. Abajo, el logo de la escuela. Movimiento tranquilo: entradas suaves, sin rebotes, giros ni temblores.
La palabra montada va en una tarjeta marino, cada pieza en blanco / celeste.

- `pieces[].art` (opcional): de/het en la última pieza, para enseñar que el artículo de la
  palabra compuesta lo pone siempre la última pieza.
- `message` (opcional): tarjeta crema con un mensaje a la comunidad antes del cierre
  (`title`, `text` con `*resaltado*` y `\n`, `sign`, `say`; `nl` se dice en neerlandés en su
  propio audio y luego `sayAfter`).
- `bgPhoto`: foto de fondo (en `public/`), quieta, en gris y con el degradado azul de la marca
  encima. `brand/bg-navidad.jpg` es un árbol de Navidad desenfocado (bokeh) dibujado para este reel.
- Para que Yair diga «Nawar» en español (y no «Nouar» en inglés), escríbelo «Naguaar» (con la a doble, para que el acento caiga al final) solo en el texto de voz (`say`, `sayAfter`); en pantalla sigue «Nawar».
- `outro: false`: sin cierre de «Síguenos»; el vídeo acaba en la tarjeta del mensaje.
- `music` / `musicLevel`: otra pista de `public/music/` y su volumen relativo (1 = el de siempre).
  `music/navidad.mp3`: música navideña original generada con ElevenLabs Music (90 s, instrumental).
- Palabras que v4 lee en inglés dentro del español: escribirlas a la española en `meansSay`
  («jerséi»); en pantalla sale `means`.

```jsonc
{
  "template": "piezas",
  "title": "Holandés por piezas 🧩",
  "items": [{
    "pieces": [{ "nl": "Nijl", "es": "Nilo", "emoji": "🏞️" }, { "nl": "paard", "es": "caballo", "emoji": "🐴" }],
    "word": "nijlpaard", "art": "het",
    "literal": "Caballo del Nilo…", "means": "🦛 hipopótamo", "meansSay": "¡El hipopótamo!"
  }]
}
```

## Plantilla `propositos` (frases con una estructura: «Ik ga…»)

Ejemplo: `src/reels/propositos-2027.json` (Año Nuevo). Por cada frase:

1. Sale en español en una tarjeta blanca y Yair la dice.
2. «¿Cómo se dice? 🤔» en cristal, unos segundos para pensar.
3. Sale en neerlandés (clic), Yair la dice despacio y debajo aparece palabra por palabra
   (`gloss`). La segunda palabra va en cápsula celeste y la última en celeste.
4. Con la primera frase sale la regla (`rule`): Yair la explica una vez, repite la frase entera
   y la regla se queda en pantalla.
5. El emoji pasa a la lista de abajo.

Termina con la tarjeta `message` (Yair dice `say` y luego `nl` en neerlandés). Fondo (`bg`):
`foto` (la de `bgPhoto`, desenfocada en azul con zoom lento; el elegido para Año Nuevo), `aurora`
(degradado con luces que se mueven), `confeti`, o `chispas` (por defecto con `bgPhoto`):
`brand/bg-nochevieja.jpg`, fuegos artificiales desenfocados dibujados para este reel, con luces
y chispas de bengala que suben despacio y titilan para que el fondo no quede estático. Música:
`music/ano-nuevo.mp3`, instrumental original de ElevenLabs Music.

## Voz

Siempre Yair con `eleven_v4` y sus ajustes guardados (estabilidad 0,9, parecido 0,91, estilo
0,07), también para las palabras en neerlandés (`language_code: nl`). v4 no respeta la velocidad,
así que el ritmo se ajusta con atempo: gancho ×1,15, resto ×1,08 y neerlandés ×0,9 (algo lento).
Las frases en español de un reel se graban en una sola toma y se cortan en trozos; no meter
palabras holandesas dentro de esa toma (las lee en inglés): van en su propio audio.

## Colores y volumen

- Paleta de los reels actuales: azul, azul marino, celeste, blanco y crema. Sin naranja.
- La voz manda: música y efectos van 15-20 dB por debajo (`src/lib/sfx.ts` y `SoundTrack`).

## Formato del JSON (plantilla `lista`)

```jsonc
{
  "id": "je-preguntas",             // nombre del archivo de salida
  "template": "lista",
  "theme": "azul",                  // azul | crema
  "title": "Línea 1\nLínea 2 🇳🇱",   // caja de arriba, admite emojis
  "hook": {
    "say": "Diez preguntas con «ye» que...",       // lo que dice Yair
    "show": "10 preguntas con *“je”* que..."       // lo que se ve (mismas palabras)
  },
  "highlight": "je",                // palabra que se resalta en cada frase
  "items": [{ "nl": "Ben je klaar?", "es": "¿Estás listo/a?" }],
  "perPage": 5,
  "cta": { "top": "COMENTA SI TE HA GUSTADO", "bottom": "Y SÍGUENOS PARA MÁS", "say": "..." },
  "cover": {
    "theme": "azul",
    "photo": "photos/estudiando.jpg", // opcional: sin foto sale el fondo de la marca
    "align": "left",
    "lines": [
      { "text": "Título", "style": "title" },   // title | naranja | celeste | sub | acento
      { "text": "Cápsula", "style": "naranja" },
      { "text": "Subtítulo", "style": "sub" }
    ],
    "emojis": [{ "char": "🤔", "x": 870, "y": 1190, "size": 170, "rotate": -6 }]
  }
}
```

## Recursos

- `public/brand/`: fondos azul y crema con los dibujos de la marca (sacados de los reels
  originales), logo y avatar de la cuenta.
- `public/sfx/`: los 7 efectos, generados con ElevenLabs Sound Effects.
- `public/fonts/`: Inter y Open Sauce Sans (licencia OFL). SF Pro va aparte (ver arriba).
- Emojis: los de Apple. `npm run preparar` copia a `public/emoji/` los que usa cada reel
  (diseño actual de `emoji-datasource-apple` y, para los grandes, 160 px de `emoji-image`).
  Son imágenes de Apple, así que tampoco se suben a git.
- Remotion es gratis para particulares y empresas de hasta 3 personas; con más, necesita
  licencia de empresa (remotion.pro).
