# Anuncio UGC #5 «La vida que viniste a buscar» · Holandés Nawar (Meta / TikTok Ads, 9:16): proyecto HyperFrames

Dos anuncios verticales (1080×1920, 30 fps) que salen de **una sola grabación** (`test1.mp4`, carpeta «2026-27 ADS» del
Drive) y de **un solo código**. Cada vídeo es un gancho y una forma de decir el cuerpo; el final es el mismo en los dos:

| | Gancho | Cuerpo | Duración |
|---|---|---|---|
| **Vídeo 1** | A «Si llevas años en Holanda y aún no te sientes en casa, escucha esto.» | forma 1 («…trabajo duro», «…todavía te cuesta», «…quien pregunte en las citas») | 49,3 s |
| **Vídeo 2** | C «Si en Holanda te callas más de lo que te gustaría, escucha esto.» (toma 3) | forma 2 («…un futuro mejor… gran esfuerzo», «…ves desde afuera», «…el que agende las citas») | 50,9 s |
| Final (los dos) | «La vida que viniste a buscar existe, pero se habla en neerlandés.» + CTA | | 3,9 s + respiro 0,3 s + 6,6 s + 0,4 s |

El gancho B («Si sientes que en Holanda vives a medias por el idioma…») queda de reserva, con el corte ya medido
(`tools/align/takes.json` → `spares`), por si se quiere un tercer vídeo.

## Estructura

| Ruta | Qué es |
|---|---|
| `BRIEF.md` | Petición, decisiones, tomas, estilo y lo que queda abierto |
| `tools/align/takes.json` | Los puntos de corte de cada tramo (medidos sobre la envolvente del audio, en fotograma exacto) y las tomas de reserva |
| `tools/align/scribe_test1.json` | Las palabras de la grabación (ElevenLabs Scribe) |
| `tools/prep_media.py` | `take.mp4` (la grabación con la voz limpia a −16 LUFS y los dos flujos empezando en 0, sin perder la sincronía) y los 7 vídeos de stock recortados a 9:16 |
| `tools/edit.py` | `VARIANT=1\|2` → `edit.json` (y una copia en `tools/edit-v<N>.json`): tramos (con `SEG_ADJ` sobre takes.json y el respiro `BEAT` antes del CTA), palabras con su tiempo, ventanas de stock y del panel |
| `tools/build_audio.py` | La música («Dreaming of You», Mixkit #952, piano suave) desde 62,0 s, ~21 LU bajo la voz, con una ligera subida en el final |
| `tools/gen.py` | `index.html` y `compositions/*` de la variante: encuadres, stock, panel, chip del gancho, tarjeta final, subtítulos, efectos |
| `tools/common.py` | Sistema de diseño nuevo (paleta del logo nuevo, Poppins + Inter, tarjetas de cristal, iconos) |
| `tools/master.py` | Máster del audio del render: −14 LUFS integrados, pico real ≤ −1,5 dBTP (la imagen se copia tal cual) |
| `tools/brand_logos.py`, `brand/logo-1/` | El logo nuevo del cliente → `assets/img/` (con el pétalo de «corto-nawar» corregido) |
| `tools/fetch_assets.sh` | Descarga y regenera todo lo pesado (`.raw/`, `assets/`) |

## Cómo se rehace

```bash
bash tools/fetch_assets.sh                     # toma, música, stock, fuentes, gsap, efectos, logo → .raw/ y assets/
# vídeo 1
VARIANT=1 python3 tools/edit.py && python3 tools/build_audio.py && python3 tools/gen.py
npx --yes hyperframes@0.8.139 check
npx --yes hyperframes@0.8.139 render . --quality high --frames-cache-dir off -o renders/nawar-ad5-v1-video1.raw.mp4
python3 tools/master.py renders/nawar-ad5-v1-video1.raw.mp4 renders/nawar-ad5-v1-video1.mp4
# vídeo 2: lo mismo con VARIANT=2 y renders/nawar-ad5-v1-video2*.mp4
```

`index.html` y `compositions/` son siempre de la última variante generada (ahora: vídeo 1). El render necesita más de
1 GB libre en disco (HyperFrames se niega a arrancar con menos).
