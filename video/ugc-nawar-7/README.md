# Anuncio UGC #7 «Propósito de año nuevo» · Holandés Nawar (Meta / TikTok Ads, 9:16): proyecto HyperFrames

Vídeo A de la grabación «Este año puede ser el tuyo» (Año Nuevo 2027; el B es `../ugc-nawar-8`). 1080×1920, 30 fps, 58,1 s.
Mismo sistema que `../ugc-nawar-5` y `../ugc-nawar-6`: gráficos «letra y línea» (`../ugc-nawar-diseno/SISTEMA.md`). El guion está en `BRIEF.md`.

## Cómo se rehace

```bash
bash tools/fetch_assets.sh     # toma, stock, música, efectos, fuentes y gsap → .raw/ y assets/ (no están en git)
bash tools/build.sh            # edit → música → html → check → render → zoom → máster: renders/nawar-ad7-v1.mp4
```

La toma (`test2.mp4`, del cliente) se deja a mano en `.raw/`. Las palabras de Scribe ya están en el repo.

## Archivos

| Ruta | Qué es |
|---|---|
| `tools/edit.py` | Tramos de la toma, planos que la cubren (tabla `INSERTS`), palabras en MAYÚSCULAS (`CAPS`) → `edit.json`. Todo en fotograma exacto; si un corte propio de la grabación fuera a asomar, mueve el plano o se para y lo dice |
| `tools/align/` | `takes.json` (tramos elegidos y por qué, los dos vídeos), `take_cuts.json` (cortes propios de la grabación), palabras de Scribe |
| `tools/prep_media.py` | `take.mp4` (voz igualada por tramos, limpia y a −16 LUFS; sin fotogramas repetidos) y el recorte y etalonaje del stock (`STOCK`). `take.mp4` es el mismo fichero en los dos proyectos |
| `tools/make_call_clean.py`, `tools/make_bread_clean.py`, `tools/make_lesson_tablet.py` | Los tres planos hechos a medida: la videollamada sin la chapa de la aplicación, el pan sin los rótulos a mano y una lección real de la academia (Módulo 7, Lección 5) en la tableta |
| `tools/gen.py` | `index.html` y `compositions/*`: encuadres de ella (`LOOK`), stock, las escenas de letra y línea (`goals`, `detour`, `bakery`, `p-*`, `close`), botón, subtítulos y efectos. La línea que serpentea de `detour` (`road`, `draw`) vive aquí para no tocar `linea.py` |
| `tools/build_audio.py`, `tools/arrange_690.py` | Música «Hollidays» (Mixkit #690): guitarra sola; bajo y batería en «Y un día…»; −39 LUFS en la parte tranquila |
| `tools/linea.py`, `cta_button.py`, `common.py`, `open_zoom.py`, `master.py` | **Idénticos a `../ugc-nawar-6`** |

Para revisar sin renderizar: `npx --yes hyperframes@0.8.139 snapshot . --no-end --at 1.7,18.9,22,31 -o /tmp/capturas`.

Stock (Mixkit, licencia libre): 101720 piso y maletas (se baja a mano desde su página), 39781 videollamada, 995 pan, 41229 mostrador,
4602 tableta, 4844 portátil, 261 grupo. En su página pone «Free» en todos menos 4602, que no se ha podido volver a leer:
**hay que mirar su página antes de publicar**. En `.raw/stock/` quedan descartes que ya no se usan (4348 y los `spare-*`).
