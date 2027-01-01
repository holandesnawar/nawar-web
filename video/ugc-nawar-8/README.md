# Anuncio UGC #8 «No es para mí» · Holandés Nawar (Meta / TikTok Ads, 9:16): proyecto HyperFrames

Vídeo B de la grabación «Este año puede ser el tuyo» (Año Nuevo 2027; el A es `../ugc-nawar-7`). 1080×1920, 30 fps, 58,5 s.
Mismo sistema que `../ugc-nawar-5` y `../ugc-nawar-6`: gráficos «letra y línea» (`../ugc-nawar-diseno/SISTEMA.md`). El guion está en `BRIEF.md`.

## Cómo se rehace

```bash
bash tools/fetch_assets.sh     # toma, stock, música, efectos, fuentes y gsap → .raw/ y assets/ (no están en git)
bash tools/build.sh            # edit → música → html → check → render → zoom → máster: renders/nawar-ad8-v2.mp4
```

La toma (`test2.mp4`, del cliente) se deja a mano en `.raw/`. Las palabras de Scribe ya están en el repo.

## Archivos

| Ruta | Qué es |
|---|---|
| `tools/edit.py` | Tramos de la toma, planos que la cubren (tabla `INSERTS`), palabras en MAYÚSCULAS (`CAPS`) → `edit.json`. Todo en fotograma exacto; si un corte propio de la grabación fuera a asomar, mueve el plano o se para y lo dice |
| `tools/align/` | `takes.json` (tramos elegidos y por qué, los dos vídeos), `take_cuts.json` (cortes propios de la grabación), palabras de Scribe |
| `tools/prep_media.py` | `take.mp4` (voz igualada por tramos, limpia y a −16 LUFS; sin fotogramas repetidos) y el recorte y etalonaje del stock (`STOCK`). `take.mp4` es el mismo fichero en los dos proyectos |
| `tools/gen.py` | `index.html` y `compositions/*` |
| `tools/build_audio.py`, `tools/arrange8.py` | Música (opción 1 o 2), cortada por compases: −41 LUFS en la parte tranquila |
| `tools/swap_music.py` | Cambia la música de un render terminado sin volver a renderizar |
| `tools/linea.py`, `cta_button.py`, `common.py`, `open_zoom.py`, `master.py` | **Idénticos a `../ugc-nawar-6`** |

El render tarda unos 10 minutos y necesita más de 1 GB libre. Para revisar sin renderizar:
`npx --yes hyperframes@0.8.139 snapshot . --no-end --at 1.2,20,31 -o /tmp/capturas`.

Escenas de letra y línea (`gen.py`): `quote`, `hardest`, `spanish`, `neighbour`, `list`, `close`.

Stock (Mixkit, licencia libre): 31218 cajas, 42264 abrazo, 4531 biblioteca, 4517 cansada, 12118 y 12119 la vecina, 12169 balcón. De reserva, 50117.
Los dos profesores salen de sus lecciones (`../clases/.raw`: M5 L5 y M6 L4), así que esos dos recortes no se pueden descargar: hacen falta los brutos.
**No publicar sin el sí del cliente a esas dos caras** (plan B en `BRIEF.md`).
Son de webcam (720p o 1080p, ampliados); a la del M5 L5, que solo da unas 10 imágenes nuevas por segundo, se le interpola el movimiento.

Música (el cliente rechazó «Slow Pop», #351): opción 1 «I Believe in Us» (Mixkit #1030, piano cálido) u opción 2 «A Special
Feeling» (Mixkit #1087, teclados y ritmo ligero). La subida cae en «Y un día…». Pendiente de que el cliente elija.
