# Anuncio UGC #5 «La vida que viniste a buscar» · Holandés Nawar (Meta / TikTok Ads, 9:16): proyecto HyperFrames

Anuncio vertical (1080×1920, 30 fps, 48,3 s) sacado de la grabación `test1.mp4` (carpeta «2026-27 ADS» del Drive): gancho A «Si llevas
años en Holanda y aún no te sientes en casa, escucha esto.» + cuerpo, forma 1 + final común + CTA. El vídeo 2 (gancho C) es un
anuncio distinto con su propio proyecto: `../ugc-nawar-6` (`gen.py` de aquí ya no genera la variante 2).

Los gráficos son la propuesta A, «letra y línea» (`../ugc-nawar-diseno/SISTEMA.md`): letra directamente sobre la imagen y una línea
celeste que avanza al ritmo de la voz. Ninguna pantalla de color, tarjeta, burbuja ni icono.

El gancho B («Si sientes que en Holanda vives a medias por el idioma…») queda de reserva, con el corte ya medido
(`tools/align/takes.json` → `spares`), por si se quiere un tercer vídeo.

## Estructura

| Ruta | Qué es |
|---|---|
| `BRIEF.md` | Petición, decisiones, tomas, estilo y lo que queda abierto |
| `tools/align/takes.json` | Los puntos de corte de cada tramo (medidos sobre la envolvente del audio, en fotograma exacto) y las tomas de reserva |
| `tools/align/scribe_test1.json` | Las palabras de la grabación (ElevenLabs Scribe) |
| `tools/align/take_cuts.json` | Los cortes que ya trae la grabación (jump cuts de `test1.mp4`, fotograma exacto): `edit.py` lleva los bordes de sus planos a ellos y `gen.py` cambia de encuadre en los que quedan dentro de un plano |
| `tools/prep_media.py` | `take.mp4` (la grabación con la voz limpia a −16 LUFS y los dos flujos empezando en 0, sin perder la sincronía) y los 7 vídeos de stock recortados a 9:16 |
| `tools/edit.py` | `VARIANT=1` → `edit.json` (copia en `tools/edit-v1.json`): tramos (con `SEG_ADJ` sobre takes.json), palabras con su tiempo y ventanas de stock, todo en fotograma exacto y ajustado a los jump cuts de la toma (`jumps`) |
| `tools/build_audio.py` | La música («Dreaming of You», Mixkit #952, piano suave) desde 62,0 s, ~23 LU bajo la voz, con una ligera subida en el final |
| `tools/gen.py` | `index.html` y `compositions/*`: encuadres de ella (`LOOK`), stock, las escenas de letra y línea (`hook`, `almost`, `asked`, `english`, `payoff`), botón, subtítulos y efectos |
| `tools/linea.py` | El sistema «letra y línea»: titular, filas, línea, sombra neutra, tipo de los subtítulos. **Idéntico en `../ugc-nawar-6`** |
| `tools/cta_button.py` | El botón «Haz clic en el botón». **Idéntico en `../ugc-nawar-6`** |
| `tools/common.py` | Lectura de `edit.json`, búsqueda de palabras y plantilla de composición. **Idéntico en `../ugc-nawar-6`** |
| `tools/open_zoom.py` | El zoom de apertura sobre el render terminado (×1,30 → ×1 en ~0,11 s con desenfoque radial), copiado de la referencia del cliente |
| `tools/build.sh` | Todo seguido: edit → música → html → check → render → zoom → máster |
| `tools/master.py` | Máster del audio del render: −14 LUFS integrados, pico real ≤ −1,5 dBTP (la imagen se copia tal cual) |
| `tools/brand_logos.py`, `brand/logo-1/` | El logo nuevo del cliente → `assets/img/` (con el pétalo de «corto-nawar» corregido) |
| `tools/fetch_assets.sh` | Descarga y regenera todo lo pesado (`.raw/`, `assets/`) |

## Cómo se rehace

```bash
bash tools/fetch_assets.sh                     # toma, música, stock, fuentes, gsap, efectos, logo → .raw/ y assets/
bash tools/build.sh                           # → renders/nawar-ad5-v6-video1.mp4
```

Sin renderizar: `VARIANT=1 python3 tools/edit.py && python3 tools/build_audio.py && python3 tools/gen.py`, y para ver fotogramas
`npx --yes hyperframes@0.8.139 snapshot . --no-end --at 2,24,30,41 -o /tmp/capturas`. El render necesita más de
1 GB libre en disco (HyperFrames se niega a arrancar con menos).
