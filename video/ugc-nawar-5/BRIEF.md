---
workflow: general-video
flow: automation
storyboard: no
message: "La vida que viniste a buscar en Holanda existe, pero se habla en neerlandés: rellena el formulario y una persona de nuestro equipo te atenderá."
destination: meta-tiktok-ads
aspect: 1080x1920
language: es
audience: hispanohablantes que viven en Países Bajos desde hace años y aún viven «a medias» por el idioma
length: 48.3s
angle: ugc-ad
---

## Intent

Petición del cliente (24 dic 2026): «Vamos con nuevos ads. Quiero que veas primero bien los dos y transcribas, y que
hagas una primera versión de uno. Quiero el logo nuevo, y mejores bloques y secciones, más modernos, profesionales,
subtítulos siempre, una canción suave de fondo, efectos de zoom al inicio para que el user pare a verlo, mejoras en
general y vídeos stock de fondo cuando se refiera a una situación. Coge los mejores clips y hacemos una primera versión.
Que sean dos vídeos, ya que son dos hooks y dos formas diferentes que están en el mismo vídeo, para que recortes unas y
otras en cada vídeo. El final sí que es el mismo.»

Guion del cliente: documento «AD 12-26/01-27», AD 1 «La vida que viniste a buscar» (ganchos A, B y C + cuerpo + CTA).

## Decisiones

- **Vídeo 1** = gancho A + forma 1; **vídeo 2** = gancho C (la 3.ª de sus tres tomas: desde el primer fotograma tiene la
  mano junto a la boca) + forma 2. **Final común**: la 2.ª toma de «La vida que viniste a buscar existe…», que enlaza en la
  misma grabación con el único CTA (desde la v4). El gancho B queda de reserva.
- Se respeta su ritmo: nada acelerado, pausas de 0,25–0,33 s entre tramos. Entre «…se habla en neerlandés.» y «Si
  quieres…» queda **su propia pausa y su propio movimiento**: nada congelado. Se quitan los arranques en falso («Cuando llegaste
  tenías--», «La vi--», «el que--») y las tomas repetidas. Los subtítulos dicen lo que ella dice, no el guion: «nunca te
  va a tocar hablar a ti», «el botón de abajo», y en el vídeo 1 «Pero hay parte de esa vida que todavía te cuesta» y «…y
  lo escuchen».
- «…o que te cambie **al** inglés» en el subtítulo: de oído es ambiguo (Scribe entiende «el» o «al»); se escribe como el
  guion y la gramática.
- **v3 (24-12-2026)**: `renders/nawar-ad5-v3-video1.mp4`. El vídeo 2 pasa a ser un anuncio distinto con proyecto propio:
  `../ugc-nawar-6`. Aquí queda solo como variante antigua.

- **v4 (25-12-2026)**: `renders/nawar-ad5-v4-video1.mp4`.
  - «En el 0:41 el vídeo se queda pillado»: era un fotograma congelado 0,27 s (el antiguo respiro antes del CTA). Fuera; se usa
    la 2.ª toma. También se quita el último fotograma sostenido del final. Regla: **ningún fotograma congelado**.
  - El stock de 24/25 fps repetía un fotograma de cada cinco (tironcitos): ahora cada fotograma sale una vez (`ONE_TO_ONE`).
  - «La etiqueta inicial y el color del botón son muy básicos y feos»: titular sin caja y botón nuevos, con un único acento
    naranja holandés #FF5A1F. Tres propuestas y un director de arte; descartados el cartel de calle azul y el botón todo naranja.

  - Fuera la sombra gris que llevaba ella detrás de los subtítulos (se apagaba de golpe al llegar el CTA); los subtítulos llevan
    su propia sombra, como en el vídeo 2. `open_zoom.py` detecta un primer fotograma en blanco y lo sustituye.

- **v5 (25-12-2026)**: gráficos nuevos, propuesta A «letra y línea» (`../ugc-nawar-diseno/SISTEMA.md`).
  - El cliente rechazó los de la v4 («de niño pequeño», «muy IA»: panel con tarjetas, naranja, titular gordo) y eligió la A **sin la
    pantalla azul** de «Shall we speak English?»: ese momento va con ella en cámara.
  - Fuera: el panel «Lo que vives hoy», el logo sobre fondo azul, el naranja, las sombras de abajo en el stock, los «pop» y la escala de
    las palabras del subtítulo. El montaje (voz, cortes, palabras) no cambia.

## Guion gráfico (v5)

Todo encima de su pelo, sobre la imagen en movimiento; solo una línea celeste a la vez, salvo en 27,4–30,7.

| Tiempo | Voz | Imagen y letra |
|---|---|---|
| 0,0–4,0 | «Si llevas años en Holanda y aún no te sientes EN CASA, escucha esto.» | Ella. Titular desde el fotograma 0: «Hablas español. / Vives en Holanda.» |
| 4,0–13,4 | Llegada, familia, trabajo duro | Stock y ella, limpios |
| 13,4–16,4 | «Pero hay parte de esa vida que todavía TE CUESTA.» | Ella. Titular «Lo tienes casi todo. / Te falta el idioma.» (la 2.ª línea en «te cuesta») |
| 16,4–23,0 | Colegio, reunión | Stock limpio. La reunión va recortada en ella: el rótulo de la sala queda fuera y lo escrito en el cristal, desenfocado |
| 23,0–25,4 | «pero te las CALLAS. Y eso no…» | Ella. Ellos «Wat vind jij?» (la línea se llena) / Tú «Eh…» (apagado) |
| 27,4–30,7 | «alguien que te traduzca o que te cambie al INGLÉS,» | Ella, con cambio de encuadre. Tú «Ik wil graag…» (la línea se para donde se paran las palabras) / Ellos «Shall we speak English?» (la línea se llena en «inglés»). Se va con un fundido justo antes del corte que ya trae la grabación |
| 30,7–40,2 | «NUNCA te va a tocar…» → «…existe,» | Limpio |
| 40,2–41,7 | «pero se habla en NEERLANDÉS.» | Ella. Vuelve la pregunta de 23,0, «Wat vind jij?»; en «se habla» se contesta «Ik zie het anders.» y la línea llega al final |
| 41,7–48,3 | CTA | Solo ella y los subtítulos; el botón entra a los 42,85, justo antes de «haz CLIC» (no en el corte de 0:41) |

El final contesta la pregunta que este anuncio hace («Wat vind jij?»), no la de la propuesta aprobada («Haal jij de kinderen op?»):
esa es la escena del colegio del vídeo 2 y aquí nadie la había hecho.

La respuesta final entra en «habla» y no en «neerlandés» (como decía el sistema) para que se lea durante 1,1 s.

## Estilo (v5)

- **Letra**: Poppins 600 (titular 96 px, filas 56 px), Inter 600 (etiquetas 36 px). Blanco y celeste #9AD8FF; botón #4DA3FF con letra
  azul marino #1D0084. Entradas: sube 12 px y aparece en 0,25 s; nada rebota ni cambia de escala.
- **Sombra neutra** arriba (rgb 16,16,20 al 36 %, cae sin escalón hasta y 700): solo mientras hay letra; nunca en el CTA. Se va con la letra antes de
  que la misma pared siga limpia: nunca se apaga de golpe.
- **Subtítulos**: Poppins 600 de 62 px, MAYÚSCULAS en 700, blancos, mismo sitio y misma paginación; sombra propia, más
  ceñida (su blusa es crema). El último subtítulo de cada plano se queda hasta el corte: no hay fotogramas sin subtítulo.
- **Botón**: celeste plano 680×120 (y 1448), sin sombra; sube 16 px al entrar, se hunde un 2 % en «clic» y la flecha baja 6 px en «botón».
- **Sonido**: whoosh muy bajo al entrar en stock y un clic suave en «clic». Nada más.

## Estilo (v4 y anteriores; el logo, la paleta, la apertura, el stock y la música siguen valiendo)

- **Logo nuevo** únicamente (`principal para-fondo-oscuro` en el final) y la paleta del kit: azul marino #1D0084,
  azul fondo #160E70, azul acción #2474E5, celeste #4DA3FF / #8CC4FF, blanco #F7FAFF. Nada de amarillo ni de negro.
- **Apertura** (confirmada por el cliente el 24-12-2026: «ese era el efecto exactamente, quédate con esa copia»; es la
  apertura de la casa para los próximos anuncios): el efecto exacto de la referencia del cliente (grabación de pantalla del 24-12-2026): toda la imagen, con
  subtítulo y titular, sale de golpe de ×1,30 a ×1 en ~0,11 s con desenfoque radial, y luego queda normal. Lo hace
  `tools/open_zoom.py` sobre el render. Sin sonido (la referencia no lleva). El titular
  se lee desde el fotograma 0. Descartados: el golpe a ×1,5 a los 0,7 s (v1) y abrir ampliado y bajar despacio.
- **Titular del gancho** (v4): «Españoles y latinos en / **Holanda**» directamente sobre la pared, las dos líneas al mismo ancho
  (x 133–947, y 185–435, siempre por encima del pelo); la tilde de la ñ es un trazo naranja. Las letras entran en naranja y se
  llenan de blanco; salen justo antes del primer corte.
- **Cada corte dentro de ella cambia de encuadre** (×1–×1,1), exactamente en el corte; sin golpes de zoom en palabras.
- **Los cortes que ya trae la grabación** (`tools/align/take_cuts.json`) coinciden con los nuestros: en la v1 quedaban
  1–4 fotogramas del plano anterior tras algunos cortes (el «mini corte» de 0:30).
- **Stock a pantalla completa en 9:16** (Mixkit, licencia gratuita, recortado de 4K) cuando describe una situación,
  con su voz encima: entra limpio y con un whoosh muy bajo (ninguno cuando se pasa de
  un stock a otro a mitad de frase); empuje lento; mismo etalonaje suave; una sombra neutra (no morada) abajo para los
  subtítulos.
  - «Cuando llegaste… lo que venías a buscar» → la pareja nueva en la puerta de su casa, encuadrada en ella (sonríe con la
    planta de bienvenida; 4725)
  - «estabilidad para ti y toda tu familia» (solo vídeo 1) → una familia paseando con el niño a hombros (39767, aclarado)
  - «trabajo duro» / «Y mucho de eso… gran esfuerzo» → albañil con casco, ahora con la cara y las manos en los ladrillos (1436)
  - «En el colegio de tus hijos…» → una madre lleva de la mano a su hija con la mochila del cole (8717)
  - «Y en el trabajo tienes muchas cosas por decir» → en una reunión, una mujer escucha callada mientras otros presentan
    (42666; sustituye al hombre solo en la mesa del 261)
  - «quien pregunte en las citas» → una cita normal: dos personas sentadas a una mesa, hablando (4804). El dentista (12137)
    no gustó: «no es una cita».
  - «La vida que viniste a buscar existe» → una pareja en bici bajo los árboles (41875, algo más fría y nítida)
- **Panel «Lo que vives hoy»** (3,2 s, sobre «alguien que te traduzca o que te cambie al inglés»; «porque mientras
  exista» queda en ella): centrado sobre los subtítulos (y 516–1156), arranca ya con el título y la primera fila (ningún
  fotograma vacío): «En el colegio · Solo asientes», «En el trabajo · Te las callas» y, en «traduzca», la fila azul
  acción «Te traducen · o te cambian al inglés»; las dos primeras se atenúan; en «inglés» sale la etiqueta 🇳🇱 → 🇬🇧
  sobre la esquina de la fila (no tapa texto). «Nunca te toca hablar a ti» ya no está en el panel: lo dice ella.
- **Final (CTA)**: solo ella a pantalla completa, los subtítulos en su sitio y debajo el botón «Haz clic en el botón»
  (`tools/cta_button.py`, el mismo en los dos anuncios): barra tinta #0F0A36 con una pieza naranja que lleva la flecha; en
  «clic» se pulsa y el naranja llena todo el botón; se vuelve a pulsar en «atenderá» y acaba en naranja. Sin degradado, sin logo («deja solo el botón y subtítulos»; el difuminado no gustó en ningún
  vídeo). El logo nuevo va en el panel «Lo que vives hoy».
- **Subtítulos siempre**: blancos, Poppins 800, palabra a palabra en páginas de ≤3 palabras (4 si son cortas) que nunca
  cruzan un corte ni terminan en «a», «en», «la», «o», «que»…; cada plano nuevo entra ya con su subtítulo; sombra azul
  marino más marcada (legibles sobre su blusa crema y el suelo claro de la bici), sin cajas; en la zona segura
  (y 1258–1422, x 140–940). Siempre en blanco (v3): lo importante va en MAYÚSCULAS y algo más
  grande (`caps` en `tools/edit.py`), sin color.
- **Sonido**: voz con paso alto, reducción de ruido ligera y −16 LUFS; música «Dreaming of You» (Michael Ramir C.,
  Mixkit #952, piano solo, sin batería) desde 62,0 s (ya suena bajo el gancho), ~21 LU bajo la voz, entrada de 0,4 s, la
  subida natural de la pista llega a 38,6 s (en el vídeo 1 justo en «La vida que viniste a buscar», recortada a
  +2,5 LU) y se va en el último 1,6 s. Efectos muy bajos (whoosh en los cortes a stock, pops del panel y del
  botón, clic en «clic»). Máster: −14 LUFS.

## Verificación (v2 los dos vídeos; v3 del vídeo 1, mismos resultados)

- 1080×1920, 30 fps, H.264 + AAC. Vídeo 1: 49,2 s, −14,2 LUFS, pico −1,5 dBTP. Vídeo 2: 50,8 s, −14,1 LUFS, −1,5 dBTP.
- Diferencia entre fotogramas en todos los cortes: cada corte es un único cambio, sin fotogramas del plano anterior; sin
  fotogramas negros. Vistos además a ojo la apertura, los cortes, el final y una hoja a 1 fotograma por segundo.
- Scribe de los renders: coinciden todas las palabras previstas; desfase mediano ~0,05 s (sincronía intacta).

## Abierto / para el cliente

- No hay stock gratuito de «alguien te traduce / te cambian al inglés» (por eso el panel) ni de padres hablando en la
  puerta del colegio (va la madre con la niña de camino al cole). Varios clips mejores de Mixkit son de licencia
  restringida (no comercial) y se descartaron.
- El clip de la familia (39767) es de atardecer con tono frío; está aclarado, pero sigue algo apagado.
- Alternativas preparadas en `tools/align/takes.json`: el empalme del arranque del vídeo 1 si «cuando llegaste…» suena
  a corrección (empieza ~3 semitonos más grave), el final en una pieza (más tranquilo) y la 3.ª toma de «mereces».
- El kit del logo trae «04-corto-nawar» con la punta del pétalo cortada; aquí se usa corregido.
- Stock sin alternativa gratuita mejor (comprobado en Mixkit, dic 2026): no hay ninguna llegada real con maletas/aeropuerto
  de licencia gratuita (22574, 27795, 28180, 27760, 27752, 46586, 15182, 15149 son restringidos; 4642 es solo bokeh de
  siluetas), por eso «Cuando llegaste» sigue siendo la pareja nueva en la puerta; ni una consulta médica con el paciente
  hablando (6411 y 5959 restringidos); la cita es una mesa de oficina con dos personas (4804); ni una bici en una calle
  holandesa (la de 41875 y la madre con la niña de 8717 tienen aire latinoamericano).
- Vídeo 2: la subida de la música (a 38,6 s) llega ~1 s antes de su final (39,7 s), sobre «el que hable en el trabajo…».
- Sincronía: quedan dos desfases mínimos que se compensan (voz ~25 ms tarde por el denoise, imagen 1 fotograma tarde
  en HyperFrames); el neto es ~8 ms y no se toca (habría que corregir los dos a la vez).
