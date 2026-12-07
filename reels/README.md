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

La primera vez: `npm install` dentro de `reels/`.

## Qué hace solo

| Momento                          | Imagen                                  | Sonido            |
| -------------------------------- | --------------------------------------- | ----------------- |
| Gancho (segundo 0)               | El título entra de golpe                | bass impact       |
| Cada fila aparece                | Entrada en cascada                      | pop               |
| Se resalta una frase             | Zoom sobre la fila                      | swish whoosh      |
| Se escribe la traducción         | Texto que se teclea con cursor          | keyboard typing   |
| Antes de la segunda página       | (tensión)                               | metallic riser    |
| Cambio de página y cierre        | Destello blanco                         | camera flash      |
| Llamada a la acción              | Cintas de "comenta / síguenos"          | bell ding         |

- **Voz:** Yair (ElevenLabs). El español con `eleven_multilingual_v2`; el neerlandés con
  `eleven_turbo_v2_5` forzando el idioma `nl` y un poco más despacio. La sincronización usa
  los tiempos que devuelve ElevenLabs, así que no hay que ajustar nada a mano.
  Para usar otra voz en las frases en neerlandés: `"voice": { "nl": "<voice_id>" }`.
- **Pronunciación del gancho:** la voz lee `hook.say`, no el título. Escribe ahí cómo debe
  sonar (por ejemplo «ye» para que diga *je* bien).
- **Música:** `public/music/lofi-1.mp3`, generada con ElevenLabs Music, al 11 % y con fundido.
  `"music": false` la quita.
- **Volumen final:** normalizado a −14 LUFS, el estándar de Instagram.
- **Caché:** cada frase se genera una sola vez (`public/voice/`). Si cambias un texto, solo
  se vuelve a generar ese audio.

## Formato del JSON (plantilla `lista`)

```jsonc
{
  "id": "je-preguntas",             // nombre del archivo de salida
  "template": "lista",
  "theme": "azul",                  // azul | crema
  "title": "Línea 1\nLínea 2 🇳🇱",   // caja de arriba, admite emojis
  "hook": { "say": "Lo que dice Yair al empezar" },
  "items": [{ "nl": "Ben je klaar?", "es": "¿Estás listo/a?" }],
  "perPage": 5,
  "cta": { "top": "COMENTA SI TE HA GUSTADO", "bottom": "Y SÍGUENOS PARA MÁS", "say": "..." },
  "cover": {
    "theme": "azul",
    "photo": "photos/estudiando.jpg", // también hay fotos del equipo en photos/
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
- `public/fonts/`: Inter (licencia OFL), la tipografía del Brand Board.
- Emojis: Fluent Emoji 3D de Microsoft (licencia MIT). `npm run preparar` copia a
  `public/emoji/` los que usa cada reel.
- Remotion es gratis para particulares y empresas de hasta 3 personas; con más, necesita
  licencia de empresa (remotion.pro).
