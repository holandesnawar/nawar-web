# Anuncio UGC #6 «Te callas» · Holandés Nawar (Meta / TikTok Ads, 9:16): proyecto HyperFrames

Vídeo 2 de la grabación «La vida que viniste a buscar» (el vídeo 1 es `../ugc-nawar-5`). 1080×1920, 30 fps, 49,9 s.
Gráficos «letra y línea» (propuesta A de `../ugc-nawar-diseno/SISTEMA.md`): letra directamente sobre la imagen y una línea celeste al
ritmo de la voz. Lo que piensas y no dices son dos filas; al final, la segunda se contesta. Sin pantallas, tarjetas ni burbujas.
El guion plano a plano está en `BRIEF.md`.

## Cómo se rehace

```bash
bash tools/fetch_assets.sh     # toma, stock, música, efectos, fuentes, gsap y logo → .raw/ y assets/ (no están en git)
bash tools/build.sh            # edit → música → html → check → render → zoom → máster: renders/nawar-ad6-v3.mp4
```

El render tarda unos 8 minutos y necesita más de 1 GB libre. Para revisar sin renderizar:
`npx --yes hyperframes@0.8.139 snapshot . --no-end --at 1.2,20,31 -o /tmp/capturas`.

## Archivos

| Ruta | Qué es |
|---|---|
| `tools/edit.py` | Tramos de la toma, planos que la cubren (`INSERTS`), palabras en MAYÚSCULAS (`CAPS`); todo en fotograma exacto y ajustado a los cortes que ya trae la grabación → `edit.json` (copia en `tools/edit-v2.json`) |
| `tools/gen.py` | `index.html` y `compositions/*`: encuadres de ella (`LOOK`), stock, las escenas de letra y línea (`list`, `school`, `work`, `years`, `english`, `said`, `close`), botón, subtítulos y efectos |
| `tools/linea.py`, `tools/cta_button.py` | El sistema «letra y línea» y el botón. **Idénticos en `../ugc-nawar-5`** |
| `tools/common.py` | Lectura de `edit.json`, búsqueda de palabras y plantilla de composición. **Idéntico en `../ugc-nawar-5`** |
| `tools/prep_media.py` | Recorte y etalonaje de cada vídeo de stock (`STOCK`) y voz limpia |
| `tools/build_audio.py`, `tools/arrange_834.py` | Música «It's Love» (Mixkit #834): el ritmo entra tras el gancho y el bajo en «La vida que viniste a buscar existe» |
| `tools/open_zoom.py`, `tools/master.py` | Zoom de apertura (el de la v2, sin tocar) y máster a −14 LUFS |
| `tools/align/` | Cortes elegidos, palabras de Scribe y cortes propios de la grabación |

Stock (Mixkit, licencia libre): 4368 avión, 50036 cocina, 42128 repartidor, 4511 ventana, 4788 grupo,
4794 mesa (labios apretados y hablando), 305 teléfono, 13763 terraza.
