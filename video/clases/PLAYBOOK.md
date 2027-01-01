# Lecciones grabadas — flujo completo (PPTX del profe + vídeo bruto → clase terminada)

Basado en el análisis de **28 vídeos finales** (M1 L1–6, M2 L1–6, M3 L1/3–6, M4 L1/2/4–6, M5 L1–3, M6 L1–2, M8 L1; M4 L3 no se pudo bajar: enlace roto), el bruto de M5 L1 comparado con su final, los 33 decks del proyecto Claude Design y la guía «CLAUDE-CODE - Lecciones grabadas Nawar.md». Fecha: dic 2026.

## 0. Entrada y salida
- **Entra**: PPTX del profe (sin diseño) + vídeo bruto de su cámara (MP4 / MOV, 720p–1080p).
- **Sale**: `Modulo X - Leccion Y - Tema.html` (deck diseñado) + `Modulo X - Leccion Y.mp4` (1920×1080, 30 fps, H.264 + AAC). Opcional: `.fcpxml` para retocar en Final Cut.

## 1. Paso a paso
1. **Descargar** a `.raw/` (ignorado por git; el contenedor se borra, así que se vuelve a bajar cada sesión): `python3 -I tools/drive_mirror.py FOLDER_ID .raw/DEST`.
2. **Extraer la PPTX**: texto por diapositiva y `ppt/media/*` (imágenes del profe). Las imágenes se comprimen (≤ 1600 px, JPG/WebP) para que el deck pese poco.
3. **Transcribir** el bruto con ElevenLabs Scribe (`scribe_v1`, palabras con tiempos). Con eso se sabe cuándo habla de cada diapositiva.
4. **Deck** (Claude): HTML con una `<section>` por diapositiva según `open-design/DESIGN.md`. **Solo lo que trae el profe**, sin ejercicios añadidos. Comprobar con `node tools/render_deck.mjs DECK.html OUT/` (PNG por diapositiva + `slides.json`).
5. **Ajustes visuales** (Rida, en Open Design): ver §5. Devuelve el HTML exportado.
6. **Guion de montaje** (Claude): `edit.json` = lista de tramos `{desde, hasta, layout, diapositiva}` sacada de la transcripción, con las reglas de §2.
7. **Render** (ffmpeg): diapositivas PNG + cámara recortada/escalada + audio limpio → MP4. Una sola línea de tiempo, sin huecos (§3).
8. **Revisión**: `python3 tools/analyze_final.py VIDEO OUT/` + hojas de contacto, y Scribe sobre el resultado para comprobar que no se ha cortado ninguna palabra.

## 2. Reglas de montaje (lo que hacía el editor)
**Layouts (solo 4):**
| Layout | Cuándo | Geometría |
|---|---|---|
| Portada | Saludo inicial: hasta el final de la frase que nombra el tema (6–33 s, típico 10–17 s) | Cámara a toda altura en el panel izquierdo x 0–636, recorte centrado en la cara; el deck en el resto |
| Diapositiva + cámara | Casi todo el vídeo | Diapositiva a pantalla completa; cámara 16:9 con esquinas redondeadas (r≈20) en **x54 y92, 424×239**: tapa el hueco del deck (64,92 412×230) |
| Cámara completa (ya no se usa: decisión dic 2026) | Frases de transición sin contenido en la diapositiva: «vamos a practicar», «¿has terminado?», anunciar una regla nueva, comentarios personales, gestos, demostraciones con objetos. 2–20 s, 4–30 % del vídeo (más reciente, M6/M8: ~7–9 %) | Cámara 1920×1080 |
| Partido (opcional) | Diapositivas «práctica intensa» / ejercicios ⏸ / pronunciación | Como la portada: cámara en el panel izquierdo, diapositiva a la derecha |

**Tiempos de corte (medidos en M6 L2):**
- Cambio de diapositiva en el silencio entre frases, nunca dentro de una palabra: **0,15–0,4 s después** de la última palabra; la nueva diapositiva llega **0,3–0,9 s antes** de que empiece a hablar de ella. Nunca tarde.
- Entrada a cámara completa 0,2–0,4 s antes de la frase; salida 0,1–0,2 s después.
- Cierre: la diapositiva «Tot ziens» entra justo antes de la despedida, con la cámara en el hueco; el vídeo termina 0,2 s después de la última palabra o del saludo con la mano. Sin fundido.
- Silencios: los de más de ~1,5 s se dejan en 0,5–0,8 s (0,3 s tras la última palabra, 0,25 s antes de la siguiente). Se quitan repeticiones y equivocaciones. Tras «pon el vídeo en pausa» se dejan 3–4 s. Los saltos de corte se ven en la cámara: el editor no los disimulaba.
- Ritmo natural: en el final se habla el ~56 % del tiempo. No se recorta al máximo.

**Siempre:** cortes secos. **Nunca:** música, efectos de sonido, transiciones, zooms, rótulos, subtítulos ni intro/outro (el logo ya va en las diapositivas).

**Audio:** solo la voz del profe, limpia (reducción de ruido suave), normalizada. Los finales no eran coherentes (−14 a −27,6 LUFS); propuesta **−19 LUFS, pico −1 dBTP** (lo más repetido en M2/M3).

## 2b. Brutos con imagen entrecortada o desincronizada (M5, dic 2026)
Algunas cámaras graban a ~8–12 imágenes reales por segundo y repiten fotogramas para llegar a 30 fps; además la imagen llega tarde respecto al sonido (Rida lo arreglaba en local con RIFE + `reparar.sh`).
1. **Detectar**: `ffmpeg -ss 700 -t 30 -i BRUTO -an -vf mpdecimate,showinfo -f null -` → si salen muchas menos de 900 imágenes en 30 s, hay fotogramas repetidos.
2. **Interpolar a 30 fps reales**: `mpdecimate` + `minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1` a 1280×720 (lo que se ve en el recuadro y la portada), en 4 trozos en paralelo de 186 s (múltiplo de fotograma). ~2,5× la duración del tramo.
3. **Medir el desfase**: `tools/bilabial_sync.py VIDEO SCRIBE.json --crop … --from … --to …` mide, en cada palabra que empieza por p/b/m, cuándo se abren los labios respecto al inicio de la palabra. Referencia en sincronía (M7 L1): **−0,11 s**. M5 L4 bruto: +0,19 s → imagen 0,30 s tarde → retrasar el audio 0,30 s. Confirmar midiendo otra vez en el resultado.
4. Montar la fuente `…_sync.mp4` = vídeo interpolado + audio original desplazado, y usarla en `plan.json`.

## 3. Errores del montaje antiguo que NO hay que repetir
- Fotogramas negros con solo la cámara (1–25 frames) en las uniones cámara completa → diapositiva. Aparecen en casi todos los módulos. El render de una sola línea de tiempo lo evita: comprobar que no hay huecos.
- La cámara desaparece del hueco en los últimos 0,1–0,2 s.
- Hueco vacío + silencio digital de 1,5–4 s en diapositivas de pausa o corrección (M3, M8).
- Medios equivocados en el panel (M4 L6: 95 s de recuadro gris; M3 L5: código de tiempo «IMG_2825» quemado en la imagen).
- Diapositiva equivocada en pantalla (M6 L2: los objetivos se quedan durante toda la corrección del ejercicio 3).
- Línea verde de 2 px abajo en los brutos de Clipchamp (M5): recortar 2 px.
- Erratas en portada («→El alfabeto» en M1 L5).

## 4. Diseño (resumen; detalle en `open-design/DESIGN.md`)
- Base: el deck más reciente **M6 L3 «Voorzetsels van plaats»**: 1 a 1 con las diapositivas del profe + cierre.
- Portada §5.4 siempre igual (panel blanco 632 px = sitio de la cámara). Objetivos, resumen y cierre en azul. Ritmo 3 azules / 2 blancas.
- Imágenes del profe en tarjetas blancas `object-fit:contain`. Nunca dibujos SVG.
- Problemas conocidos del proyecto Claude Design: faltan las imágenes de más de 1 MB en la copia de Drive (M6 L2: 5, M6 L3: 6, recuperables desde la PPTX del profe); hay huecos de imagen vacíos en M1 L2 v2, M2 L1 v2, M2 L5 v2, M4 L2 v2 y M8 L1.
- Decks que faltan: M3 L2–6, M5 L6, M6 L4–6 (hay PPTX del profe para M6 L4 y L6), M7 entero, M8 L2+.

## 5. Open Design (ajustes manuales sin gastar tokens de API)
- **Una vez**: Ajustes → «Sistemas de diseño» → nuevo → pegar `open-design/DESIGN.md`, con el nombre «Holandés Nawar — Lecciones».
- **Coste**: el motor debe ser **Claude Code** con tu suscripción. En la terminal del Mac, `claude` → `/status` debe mostrar tu cuenta Claude (no «API key») y `echo $ANTHROPIC_API_KEY` debe salir vacío. Ignora el panel «Consigue créditos / Registrarse».
- **Flujo (desde dic 2026)**: el deck se crea y se ajusta **en Open Design** (con `open-design/PROMPT-nueva-leccion.md` + la PPTX del profe) → **Exportar → HTML** → a Claude con el bruto → Claude lo valida (render + checklist + `data-hl`), monta el vídeo y devuelve el MP4. Los cambios de reglas van a `open-design/DESIGN.md` en el repo (fuente única) y se vuelven a pegar en Open Design.
- Para abrir un deck del repo en Open Design: `python3 tools/inline_assets.py DECK.html OUT.html` da un solo archivo con las imágenes dentro.
- **No tocar**: el hueco de cámara (arriba a la izquierda) ni el panel blanco de la portada. El vídeo coloca ahí al profe.
- Si Open Design cambia la estructura (no una `<section>` por diapositiva de 1920×1080), exportar también PDF: se puede montar el vídeo desde el PDF.

## 6. Herramientas
- `tools/analyze_final.py VIDEO OUT/`: estructura de un final (layouts por segundo, cambios, loudness, hojas de contacto). Avisos: confunde el layout partido con «cover»; si el profe viste de azul puede fallar; los «slide_changes» dentro de cámara completa son movimiento, no cortes.
- `tools/render_deck.mjs DECK.html OUT/ [--slides 1,3-5] [--fallback-root DIR]`: diapositivas a PNG sin ejecutar el JS del deck (~4 s por deck). Lee `.dc.html` de Claude Design y HTML normal.
- `tools/drive_mirror.py FOLDER_ID DEST`: copia una carpeta pública de Drive.

## 7. Próxima: M7 L1 «Het lichaam & klachten» (Margreet)
- PPTX del profe: 9 diapositivas. Bruto: 677,9 s, 1280×720 30 fps (se escala a 1080p). La transcripción ya está hecha.
- Deck previsto (sin ejercicios): Portada · Wat ga je leren? (3 objetivos del profe) · El cuerpo: cabeza · Torso · Brazo · Pierna · Dentro del cuerpo · Klachten (10, quizá en 2 diapositivas de 5) · Wat heb je geleerd? · Tot ziens. 10–11 diapositivas, imágenes del profe (image2–34).
- Secciones en el audio: ~41 s cabeza, ~175 s torso, ~229 s brazo, ~300 s pierna, ~385 s dentro del cuerpo, ~470 s klachten, ~652 s resumen y despedida. El bruto está limpio; quedará en ~10 min.
- Decidido con Rida (dic 2026): **−19 LUFS**, **sin planos de cámara completa**, y **resaltado** de la tarjeta / fila / objetivo que el profe está leyendo (la activa con anillo y algo más grande, las demás atenuadas).
- Archivos: `lecciones/M7L1/build.py` (deck), `plan.py` → `plan.json` (montaje), render con `tools/render_deck.mjs … --highlights` y `tools/lesson_video.py lecciones/M7L1/plan.json`.

## 8. Subir a Bunny Stream (dic 2026)
- Biblioteca **675650**; colección «Modulo 5» = `46b0bbd2-c8e9-47a1-badd-235d7cfb6ac5` (una colección por módulo).
- La clave es la **API Key de la biblioteca** (Stream → biblioteca → API), guardada en el entorno como *Network secret*: host `video.bunnycdn.com`, encabezado `AccessKey`, **sin prefijo**. El proxy la añade; el script manda `AccessKey: proxy`.
- `python3 tools/bunny_upload.py "VIDEO.mp4" --library 675650 --collection-id GUID --title "Modulo 5 - Leccion 4"` → crea el vídeo, lo sube, espera a que Bunny lo codifique y da la URL de inserción. Si ya existe el título, para (`--replace` lo sustituye).
- Microcortes de audio (rachas de ceros de 30–130 ms en plena voz, M5 L3: 46; M5 L5: 4): `python3 -I tools/fix_dropouts.py BRUTO OUT.wav` los rellena continuando la voz (misma duración, la sincronía no cambia). Comprobar antes de montar cada bruto de M5.
- Sincronía M5 (dic 2026): medir sobre el `…_30fps.mp4` con `--scribe-offset` 0 / 0.25 / 0.40 / 0.50 y elegir D donde sale ≈ −0,11 (la medida se sesga cerca del borde de la ventana): L2 0,40 · L3 0,46 · L4–L6 0,36–0,42. M6 (Margreet, 30 fps reales): L4 en sincronía, L3 0,07.
- Vibración de fondo (M5, grabación con un tono tipo ventilador de 400–1500 Hz que cambia de tono): `python3 tools/dehum.py IN OUT.mp4` (anlmdn s=12, mismo volumen, imagen sin recodificar). Versiones limpias de M5 L1–L6 subidas con el título «… (sin vibración)».
  Guids (colección «Modulo 5»): L1 `cc26bcde-83fe-4df1-8c65-ca615c6ec5c6`, L2 `9a22f114-6703-4c4a-b557-2749d3538ddb`, L3 `2c5ae746-5331-45cd-a975-ea7454f4294a`, L4 `f50f6b59-c199-49a2-b563-686b68f1eee0`, L5 `a0235639-4f5a-4421-9742-93cf0a4ce8b8`, L6 `fd44bf7c-f5bc-4294-a236-93ad75f41750`. Las versiones anteriores siguen subidas, sin tocar.
  Nueva edición con los decks nuevos (desde el bruto, sin vibración): M5 L2 `bdc1d0cf-bcaa-46ee-b72c-94cacb1ad08f`, M5 L3 `96f6e916-54b6-44ed-a83b-6f4243f3093f` («… (nueva edición)», colección M5).
  Colección **M6** (`--collection M6`): M6 L1 `5af80b99-298d-4d66-aeee-f9497ea64041` y M6 L2 `a37a379c-c6e6-4ceb-83ec-1b377da0d835` (finales del editor, de Drive), M6 L3 `aca8900a-867f-4f6e-928e-83081570c36b` (portada nueva, 30 dic; la anterior, `854e3892-a84d-4d39-ad9a-df27a755171e`, sigue subida), M6 L4 `23e044af-8772-458d-8d30-58a7c2e5fa7e`, M6 L5 `a2db0841-c029-4531-84bf-fce6b93bbdb6`, M6 L6 `2e85f80a-a2d9-40ae-b0b4-164cca4b7392`.
  Colección **M7** (`--collection M7`): M7 L2 `fadb6dab-40c1-41f7-aceb-bc1093bea870`, M7 L3 `a4db23b3-678f-4b1e-91a9-47be7b264cab`, M7 L4 `760a741d-a4ab-43c6-afb7-6ee7b5bd338c`.
- Miniatura: `--thumbnail auto` (al subir) elige el fotograma de la portada en que el profe sonríe (`tools/cover_thumbnail.py`); para cambiarla después: `--set-thumbnail IMG.jpg --library 675650 --video GUID`. M5 L4 y L5 ya la tienen.
- Comprobar la clave: `curl -s -H "AccessKey: proxy" "https://video.bunnycdn.com/library/675650/collections?page=1&itemsPerPage=1&orderBy=date"` → 200. Un 401 = clave equivocada, con «Bearer» o aún no cargada (un secreto nuevo puede necesitar sesión nueva).
- Subidos: **M5 L4** → `f688a6e8-490e-4377-a3fa-8066b991a426` (https://iframe.mediadelivery.net/embed/675650/f688a6e8-490e-4377-a3fa-8066b991a426; sustituye al 0ccbd7fa del 3 dic).
  **M5 L5** → `9604e1b4-9c36-48af-881c-1fea4cfd747d` (https://iframe.mediadelivery.net/embed/675650/9604e1b4-9c36-48af-881c-1fea4cfd747d). Para rehacer y subir una lección en un contenedor nuevo, ver `lecciones/M5L4/rebuild_and_upload.sh`.
- Ojo: un *Network secret* nuevo solo lo carga una sesión nueva; la que estaba abierta seguía dando 401.
- Logo nuevo (dic 2026): `python3 tools/relogo.py ENTRADA SALIDA` cambia el logo antiguo por el nuevo en un vídeo ya terminado (solo toca la esquina; sonido copiado). Imprime cuántos fotogramas llevaban logo y los dudosos: revisar esos antes de subir.
  Colección **M8** (con el logo nuevo, 30 dic): M8 L1 `7ccff8e2-2eea-4691-b4b4-dc28187fb929`, M8 L2 `35eb6376-fb6e-4d63-81c7-88da402b41de`, M8 L3 `d4ba2eeb-2571-4e47-b400-835cb0275f05`, M8 L4 `f83482c8-3626-4521-a790-27409e357414`, M8 L5 `cdd4c45c-dcef-445a-9ca2-e0bd57796b97`, M8 L6 `51cb004a-e63e-4952-953b-6f178ffdfbb6`.
  ⚠️ Logo CORTADO, no usar (31 dic; le faltaban 8 px a la izquierda y la punta del tulipán; los buenos se llaman «… (logo completo)»): M5: L1 `d232ae66-7ff6-4711-9a1a-a478c8ffe3ac`, L2 `138f008b-5337-4b8d-bad8-303d58753355`, L3 `016aa1d4-9140-405c-a29e-28dd422eb96e`, L4 `5116fbd9-c3b5-432f-b61e-48310b159576`, L5 `8ffc8104-7cd5-4fcd-a3ef-8e5ae6aabc05`, L6 `f09fe1d8-fbc6-42dc-abc3-35d0b436e931`; M6: L1 `3fa8343b-3796-4260-9917-a88b7f8593a7`, L2 `cd86c4e7-ddca-48e5-be02-2bdaf34ad52a`, L3 `ad416414-0a73-41ba-b9d4-ac5cd66a3f76`, L4 `f81499ae-2256-4066-a8ab-e6e71f68dac8`, L5 `a0b906ff-88a8-499f-8c0a-95b949104f2e`, L6 `cd1dc532-bd31-4fdc-a2f9-d3a1b8539cc3`; M7: L1 `d14f1991-edb7-4b92-ac9c-84c3ca51518d`, L2 `8f397e0d-b87b-45c5-be90-b23a9678b004`, L3 `75277b51-5299-412d-9050-c07eb42dad94`, L4 `57ece266-1e45-4e40-b757-a7fe7c2463f6`, L5 `3fe9cd3a-4d34-4162-af61-a0135b69a965`, L6 `3c892cc2-c298-4727-8be3-aeb4763bc264`. Los de antes siguen en Bunny.
  **Los buenos, «… (logo completo)», puestos en la escuela (31 dic)**: M1: L1 `78a8d821-9935-44f0-80b3-93c20ed7c0b1`, L2 `832c5669-7a6a-411c-9087-a7f441193253`, L3 `62b380bc-a63d-48a9-bf90-5469f90dd9cb`, L4 `735d97ab-997f-41d6-b02c-649ac2546aad`, L5 `ff2e7b77-a0b8-4d8f-8ea2-7b4881ecc6a7`, L6 `7fe6cdd9-3d58-49d9-91b4-695464c5351e`; M2: L1 `4958fcfb-c3ae-420a-9310-90f9d5b97d56`, L2 `583dc6e8-eb91-48c5-95a9-693f52b0cde4`, L3 `294062b3-774c-4f67-a3e3-feaa980a4d77`, L4 `59ef8b02-42bb-450c-bd51-0c98bc1dcd0a`, L5 `a03f2fda-0280-4872-96d6-1e8c6847dc0b`, L6 `dac87157-c802-4c23-8dcb-5c632e2f63b2`; M3: L1 `cfcd60c6-495a-4a26-9a38-6cf69e9fd280` (falta ponerle la miniatura de portada); M5: L1 `03d8501d-8212-4b0b-a119-a3fd26135cc3`, L2 `ffa6d2c9-15ce-427f-b1f6-8a82a4325a84`, L3 `bbc5eead-1ea2-4869-a509-ecd4c00c0dc4`, L4 `a78a9ced-92cf-40a4-9bfd-90c1a8ed8f5c`, L5 `9df82e73-66d1-47db-9645-72e230fca591`, L6 `9e328d4b-f752-4f96-bd45-0f105e7721b9`; M6: L1 `025962f8-c13c-46ec-836f-865afe859661`, L2 `8639ad21-e88c-4f79-8657-dec4d7b01103`, L3 `d048c6f5-e102-4379-a37e-312ccd141a38`, L4 `b0f0a666-c6ca-4d26-89e5-cbaa064ca5f6`, L5 `b488a34d-2ad6-4852-8ebf-3d358253ab15`, L6 `bf270122-0d8e-45db-a29d-0459ee4ee56d`; M7: L1 `5e915395-944f-434d-9369-10ee90059f79`, L2 `41b3782e-63ea-480e-b5d6-11f59d06fef8`, L3 `73796351-5e53-485c-99f9-22232d679e95`, L4 `f2185e57-1eca-4091-94e8-feed9afd8bd3`, L5 `1646a646-6352-4acb-84b8-e80cd68a9934`, L6 `8c611e69-2464-4ef7-8e32-cb828dfde402`; M8: L1 `409571ae-931f-454e-bf55-333d0d41e39c`, L2 `cab843f8-c66c-4696-8dbb-4344041df676`, L3 `7ddda7ab-439b-48f6-84cb-b4f07dd7b68c`, L4 `42548c8b-28a3-48a8-aeb1-ffe0a0b827a2`, L5 `659b0517-565c-4108-b7d2-69379a772fc5`, L6 `74bb7180-d5f3-445e-956a-289a7d434243`.
- ⚠️ **El logo corto de la marca viene cortado**: a los PNG/SVG de `04-corto-nawar` les falta la punta del tulipán (viewBox desde −190; hace falta −216). Usar siempre `assets/logo-nuevo/nawar-{oscuro,claro}`. `relogo_left.py` comprueba que el logo sale entero; mirar además una ampliación junto al original, no solo la hoja pequeña.
- **Poner los vídeos nuevos en la escuela** (app.holandesnawar.com, LearnHouse; el usuario no quiere hacerlo a mano): `python3 tools/escuela_videos.py .raw/escuela-antes [M1L2 …] [--dry]`. Busca en Bunny los «Modulo X - Leccion Y (logo completo)» y cambia solo el vídeo dentro de la clase «Y - Video | …» de su módulo: mismo id de clase, así nadie pierde el progreso. Mira antes que esté codificado y dure lo mismo, guarda la clase como estaba y la escuela guarda también su versión anterior. La clave la pone el proxy (Ajustes → Claves de acceso; cursos y actividades, leer y actualizar; sin permiso de crear).
- Crear en la escuela las clases de vídeo de un módulo nuevo: `python3 tools/escuela_crear.py lecciones/M8-escuela.json` (M8 creado y publicado el 31 dic; se puede repetir, no duplica). El PDF de la presentación lo pone la escuela sola si está en su repo como `m8-les-N.pdf` (solo está el 1).
- Después de `relogo.py`: `python3 tools/relogo_left.py VÍDEO` busca restos del logo antiguo (en la portada de M1 L1 era más grande y asomaba la «r»). Drive corta las descargas si se bajan muchos GB seguidos («Too many users have viewed…», más de 10 h).
- Reemplazar un vídeo de Bunny conservando su enlace: **no se puede** por la API (probado el 30-12-2026 con un vídeo de prueba: un segundo PUT da 400 «The video has already been uploaded» y al crear no deja elegir el guid). Cada versión nueva lleva enlace nuevo.
