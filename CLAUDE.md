# CLAUDE.md — nawar-web (la web de Holandés Nawar)

> Memoria del repo de la web para que cualquier sesión nueva arranque con el
> contexto. Escrito el 21/12/2026, al separar en dos chats: **este repo es la
> web** (www.holandesnawar.com); la escuela (la plataforma de los alumnos,
> app.holandesnawar.com) es el repo `holandesnawar/learnhouse`, con su propio
> CLAUDE.md larguísimo. Si hace falta saber algo de la escuela, se lee allí;
> no se toca la escuela desde el chat de webs salvo que el usuario lo pida.

## Lo básico

- **Astro 5** + Tailwind 4, desplegado en **Vercel desde `main`** (cada mezcla a
  `main` publica). El usuario habla español, no es técnico: explicar claro y
  corto.
- Rama de trabajo: la que diga la sesión. Siempre empezar con
  `git fetch origin main && git checkout -B <rama> origin/main` (los PR se
  mezclan con squash y una rama vieja da conflictos).
- GitHub: **solo `gh api` REST** (GraphQL está bloqueado: `gh pr create` no
  funciona). Crear PR:
  `gh api repos/holandesnawar/nawar-web/pulls -f title=… -f head=<rama> -f base=main -F body=@archivo --jq .number`;
  mezclar: `gh api -X PUT repos/holandesnawar/nawar-web/pulls/N/merge -f merge_method=squash`.
  Un 405 «Base branch was modified» se arregla esperando y repitiendo.
- **El trabajo no está entregado hasta que está mezclado en `main`.**
- Nunca poner identificadores de modelo en commits ni PR.

## Reglas fijadas con el usuario (no romperlas)

1. **La web nueva es la publicada desde el 27/12/2026** (ver abajo). Cada mezcla a `main` la
   ve todo el mundo: probar antes en local y publicar solo cuando el usuario lo diga.
2. **Nada de sonidos ni audio en la web** (ni frases que suenan, ni juegos). Se
   probó y no gustó: «se nota muy IA».
3. **Nada inventado**: ni opiniones, ni testimonios, ni cifras sin fuente. Los
   testimonios entran cuando haya reales, con permiso.
4. **Fotos reales**, nunca de banco «de sonrisas». Las de las situaciones las
   pasó el usuario (ver abajo); antes de pasarlas a la home de verdad hay que
   confirmar que se pueden usar.
5. **Iconos sin fondo detrás** (nada de baldosas de colores ni emojis). La confirmación de los
   formularios nuevos es `ic.hecho`: un círculo de línea que se dibuja solo.
6. **Gris sobre blanco, no**: el texto de lectura va en casi negro / azul
   marino de la marca.
7. **Móvil: 24 px de margen a los lados.** Y **nada de `position: sticky` en
   móvil** (la web lleva `body { overflow-x: hidden }` y Safari hace temblar lo
   pegajoso): fijo + IntersectionObserver.
8. **Vocabulario**: es «la escuela», nunca «academia». El idioma se llama
   «holandés» en titulares y SEO («holandés para hispanohablantes»);
   «neerlandés» se usa en textos.
9. **Precios**: en la web no sale ninguno (ver «Asesor por WhatsApp…»). La garantía son
   **15 días** (el desistimiento legal son 14, es otra cosa). Los enlaces de
   pago del panel de la escuela cobran 597 €: no mezclar.
10. **Lead magnets y recursos se entregan desde systeme.io**, no desde el
    correo de la escuela (mucha gente no los recibía).
11. **Probar en local NO es un entorno aislado**: `ESCUELA_URL`
    (`src/lib/escuela.ts`) apunta a producción. Al probar formularios con
    Playwright, **interceptar** `/api/solicitud`, `/api/waitlist`,
    `/api/cualificacion` y similares, o se crean leads de verdad.
12. Contar los botones y enlaces en el **HTML servido** (`astro build` y mirar
    `.vercel/output/static`), no en el código.

## ⚠️ Publicada el 27/12/2026: qué hay y dónde

- Las páginas de `src/pages/zz-marca-q7x3k9/` pasaron a **`src/pages/`** (`BASE_V2` vale `''`).
  Donde esta ficha diga `/zz-marca-q7x3k9/x`, es `/x`. Esa dirección redirige a la nueva. Ahí solo
  quedan `acceso` (diseño) y `dossier` (plantilla del PDF).
- **La web anterior está guardada en `src/pages/zz-web-anterior/`** (se ve en `/zz-web-anterior`), con su
  logo en `marca/web-anterior/`. El Layout pone `noindex` y no mide nada en todo lo que empiece por `/zz-`.
  **No borrarla** (lo pidió el usuario). Para volver atrás del todo: Vercel → Deployments → el de antes.
- **`/formacion-nawar`, `/formacion-a0-a1` (las del precio) y `/matricula-formacion-nawar` mandan a `/formacion`** con sus
  utm (`RETIRADAS` en `lib/redirecciones.ts`); guardadas en `zz-web-anterior`. **Desde la web no se compra**: solo con un
  enlace del equipo (`/api/enroll` cerrada; abría un pago de 435 € y los enlaces del panel cobran 597 €).
- Siguen con el diseño antiguo, sin enlazar desde la web: `formacion-nawar-a0-a1` y `formacion-a0-a1-sept-ads` (sin precio),
  `lista-de-espera`, `bienvenido` y
  `ebook-a0-a1`. **Black Friday se queda como está** (27/12): el QR del ebook lleva ahí.
- **Privacidad: solo se nombran systeme.io, Vercel, Railway y Meta** (27/12, «la competencia puede ver»); lo demás, por tipo de
  servicio y con «escríbenos y te lo decimos», que es lo que pide la ley. Las cookies sí van con su nombre.
- **«Masterclass», con mayúscula**, como Spreekclub (27/12), en los textos en español.
- **Google** (decidido por el usuario): se indexan home, `/formacion`, `/nuestra-vision`, `/blog` y sus artículos y
  `/contacto`. **Nunca las guías, Recursos ni empresas.** Lista en `astro.config.mjs` (mapa del sitio) y `noindex` en
  cada página; `robots.txt` no puede bloquear lo que lleva `noindex` ni `/formacion`. Las canónicas van sin barra
  final (las pone el Layout). Los títulos y descripciones son los de antes: no cambiarlos.
- **Imagen al compartir**: `public/og-nawar-metodo.png` (28/12, hecha por el usuario). Si se cambia, con otro nombre de
  archivo: WhatsApp y Facebook guardan la vieja. La anterior, `og-holandes-nawar.png`, sigue guardada.
- Del blog no se tocan los artículos de inburgering (lo pidió el usuario).

## La web nueva, cómo se hizo: `/zz-marca-q7x3k9`

Hasta el 27/12 vivió ahí, en pruebas. Es la home nueva, hecha mirando udia.es sección a sección y con
nuestra marca. Archivos:

- `src/pages/zz-marca-q7x3k9/index.astro` — la home (datos arriba: `ANILLO`,
  `PROFES`, `ACOMPANAN`, `QUIEN`) y `formacion.astro` — la formación.
- `src/pages/zz-marca-q7x3k9/recursos/index.astro` y `[slug].astro` — Recursos
  (las dos guías, estilo recursos de UDIA), datos en `src/lib/recursosV2.ts`.
- `src/styles/home-v2.css` — todo bajo `.u`.
- `src/components/home-v2/`: `BarraV2` (menú), `PieV2` (pie con el neón),
  `NeonNawar`, `FondoNawar`, `SalidaPopup`, `SemanaEscuela`,
  `CertificadoActual`, `PixelArte`, `PreguntasV2`.
- `src/lib/homeV2.ts` — `BASE_V2`, `ACCESO`, logos e iconos (`ic`).

### Dos páginas (23/12/2026): home corta + página de la formación
El usuario: «solo me gustan las secciones primeras y últimas; las centrales,
donde se describe y soluciona el problema, no me convencen». Se separa:

**Home** (`index.astro`):
1. Cabecera: «La escuela de holandés para hispanohablantes.» + 3 columnas de
   fotos del equipo (las 7 personas) que suben sin repetir cara a la vez; solo
   fotos, sin nombres. La pastilla «+360 lecciones…» va **debajo** de las
   caras. Debajo, la franja «Así es la escuela».
2. «¿Te suena?»: el problema, los 3 primeros dolores de /formacion.
3. La solución: el bloque oscuro «Por qué existe Nawar» («No te falta
   capacidad. Te faltaba un método en español.») + 3 tarjetas con fondo
   animado. Botón a la página de la formación.
4. La formación en resumen: las tarjetas A0-A1 / A1-A2 «próxima» / «¿Ya sabes
   algo?».
5. Equipo · 6. Para quién es · 7. Plan personalizado · 8. Preguntas generales ·
   9. Pie.

**Formación** (`formacion.astro`, `/zz-marca-q7x3k9/formacion`; el menú y el
pie de la web de pruebas llevan aquí con `FORMACION_V2`): la /formacion de
siempre con la marca nueva. Cabecera con portada animada (palabras) → los 6
dolores + «No es falta de capacidad…» → antes/después (tabla) → situaciones
con foto → «Así es una semana» → masterclass y grupos de conversación → plan
por etapas (bloque oscuro, 4 etapas) → «En 16 semanas, esto lo haces tú» +
certificado → la diferencia (comparativa) → «¿Te reconoces?» + «No es para ti
si…» → admisión en 3 pasos → preguntas del método → pie.
(Rehecha en la cuarta vuelta: ver abajo. **Ya tiene formulario**.)

Datos de las dos en `src/lib/formacionV2.ts` (dolores, cambio, situaciones,
directo, fases, competencias, comparativa, perfiles, pasos, preguntas; cada
página elige sus preguntas por número). Preguntas: `PreguntasV2.astro`.

### Segunda vuelta (23/12/2026): el centro con gracia y las subpáginas
- **Solución** (home): un panel azul noche (`.s-panel`) con el título, el
  botón y las 3 piezas con fondo animado (`.s-pilares`; en el móvil se pasan
  con el dedo).
- **La formación en la home**: `CaminoV2.astro`, el camino animado: 4 etapas
  + certificado + «A1-A2 próximamente» (lleva a la lista de espera). La línea
  se va llenando sola mientras se ve; clic en una etapa la fija. En el móvil,
  vertical.
- **Equipo**: `EquipoV2.astro`, las 7 personas como franjas iguales; se abre
  una (sola cada 4,5 s, o al pasar el ratón) con su nombre y su bio. En el
  móvil, tarjetas que se pasan con el dedo. Se usa en la home y en la visión.
- **Etiquetas sin check** (lo pidió el usuario).
- **Preguntas en el móvil**: sin el panel aparte; la respuesta se abre debajo
  de su pregunta (`.u-faq-r`) y «¿Otra duda?» es una fila compacta.
- **Pie en el móvil**: compacto y centrado, como el de UDIA.
- **Subpáginas de pruebas** (el menú y el pie de la web de pruebas llevan a
  ellas): `nuestra-vision` (vídeo, frase y mensaje de Rida, palabra por
  palabra los de la de siempre, + equipo), `contacto` (envía a `/api/contact`
  como la de siempre), `blog` (lista con filtros) y `lista-de-espera-a1-a2` (`LISTA_A1A2` en `homeV2.ts`;
  envía a `/api/waitlist` con la etiqueta de systeme.io **«Lista de espera
  A1-A2»**).

### Tercera vuelta (24/12/2026)
- **La cabecera con las caras no se toca** (es lo que más le gusta).
- **Fuera la sección del equipo de la home** y el enlace «Equipo» del menú:
  las caras ya salen en la cabecera y en el pie. El equipo (`EquipoV2`) queda
  en `/nuestra-vision`.
- **«Por qué existe Nawar»** (`.h-pq`): bloque azul noche con las 5
  situaciones de `CAMBIO` y un interruptor «Hoy / Con Nawar» que las cambia a
  la vez (cambia solo una vez al verlo; luego lo maneja quien lee).
- **La formación** (`.h-ficha`): la ficha de la A0-A1 (lo que incluye +
  botón) con las fotos de las situaciones pasando solas al lado (frase en
  neerlandés y en español), y debajo la franja «A1-A2 próximamente» a la
  lista de espera. `CaminoV2` ya no se usa en la home (no gustó).
- Modo oscuro: **no** lo quiere.
- **Sin cajas**: «Por qué existe Nawar» (fondo azul noche) y la formación
  (fondo blanco) van a todo lo ancho, no en tarjeta con bordes; las fotos de
  la formación, en el móvil, de borde a borde. Tarjetas y letra más grandes.
- **Nuestra visión** como la de siempre: vídeo a pantalla entera y el
  mensaje de Rida en franja azul a todo lo ancho. Sin el equipo.
- **Menú del móvil** (`.u-capa` en `BarraV2`): el de la web de siempre
  (pantalla entera que cae desde arriba, enlaces centrados, «Acceso alumnos»
  con borde, «Matricularme» celeste, X para cerrar) con los colores nuevos.
- **Pie**: enlaces en blanco.

### Cuarta vuelta (22/12/2026): la calle Nawar, el formulario y el camino
El usuario: «profesional, no típico de IA, que marque la diferencia». Norma de
esta vuelta: secciones a todo lo ancho que alternan fondo, letra grande,
filetes en vez de tarjetas, y pastilla de etiqueta solo donde aporta.
- **La calle Nawar** (`src/lib/calleNawar.ts` + `CalleNawar.astro`): dibujo SVG
  propio, **diez casas de canal, una por módulo**, con ventanas que se
  encienden al verla. Entera (con agua y reflejo) o un trozo (`desde`/`hasta`,
  con nombres). `apagada` no se enciende sola. Sustituye al fondo de palabras.
  Las luces van por variables CSS (`--la`…) para que el reflejo (`<use>`) las
  herede. En el móvil la calle entera pasea despacio.
- **Formación**: cabecera de noche con `FormSolicitud` y la calle; «lo que
  cambia» (dolores y antes/después juntos); plan con `PlanV2.astro` (recorrido
  fijo en ordenador, píldoras fijas en el móvil, como /formacion); botón
  pegado. Estilos en `src/styles/formacion-v2.css`.
  ⚠️ El formulario **envía de verdad**: `src/lib/solicitudV2.ts` es copia del
  guion de /formacion (si se cambia uno, cambiar el otro). No marca la
  «visita» del embudo mientras sea prueba; sí «datos».
- Los «Matricularme» de la web de pruebas llevan a `SOLICITUD_V2`.
- **Home** (cabecera intacta): problema con foto y tres frases, «para quién»
  sin tarjetas y la matrícula de noche con la calle.
- **Visión**: vídeo desde arriba del todo con la barra encima (`BarraV2
  oscura`) y la foto de Rida grande. **Contacto y guías**: el formulario sube
  junto al título. **Blog**: el último artículo en grande, sin cajas.
  **Recursos**: una guía por fila. **Lista A1-A2**: la calle a oscuras, que se
  enciende al apuntarse.
- **404 nueva en pruebas**: `/zz-marca-q7x3k9/no-encontrada` («Aquí no vive
  nadie», casas 4-0-4 que se encienden al tocarlas). La de verdad sigue siendo
  `src/pages/404.astro` hasta que el usuario lo diga.

### Quinta vuelta (22/12/2026): el resto de páginas en uso
Decidido con el usuario: **se cambia toda la web a la vez**, así que las que se
usan tienen ya su versión nueva en `/zz-marca-q7x3k9/` **con la misma ruta** que
la de verdad (Black Friday no: no hace falta).
- **Embudo** (`MarcoEmbudo.astro` + `embudo-v2.css`): `formacion/vsl`,
  `formacion/proceso-de-admision`, `proceso-de-admision` y `/paso-3`,
  `proceso-agendar` (la del **QR del ebook**: `/black-friday/oferta` acaba ahí),
  `matricula-a0-a1` y `/gracias`. Noche, solo el logo, y **la calle de abajo se
  enciende casa a casa** según se contesta o avanza el vídeo (`encenderCasas`).
  Las tres de preguntas comparten `PreguntasAdmision.astro` (`modo`) y
  `lib/preguntasV2.ts`; si se cambia el guion de las de siempre, cambiarlo ahí.
  28/12: **sin vídeo por ahora** (el usuario lo va a mejorar): `CON_VIDEO = false` en `lib/admision.ts`, y así no sale en ningún sitio (tampoco en `/proceso-de-admision`, que sin él pide los datos y pasa a las preguntas con `PaginaAdmision`, ni en la web anterior). Del formulario de la
  formación (web y anuncios) se va directo a las preguntas, que se titulan «¡Te falta un paso!»; `/vsl` lleva allí. Con `true`
  vuelve. Esas dos páginas van **en blanco, con un pie de logo sin enlaces y sin la calle** («más seriedad»): `MarcoEmbudo claro`.
  `/proceso-de-admision` (y `/agendar`), igual mientras no haya vídeo; `/proceso-agendar` sigue de noche.
- `lib/embudoV2.ts`: bajo `/zz-` **no** se marcan los pasos de vídeo ni del
  embudo en los KPIs; al mover las páginas empiezan a contar solas. Los
  formularios **sí envían de verdad**. `EMBUDO_V2` (`homeV2.ts`) = las rutas.
- **Legales** (`LegalV2.astro`): contratación y términos, copiados palabra por
  palabra. **Cookies y privacidad son un BORRADOR nuevo** (22/12, lo pidió el
  usuario), con lo pendiente en `<mark>`; las de verdad siguen con el antiguo.
- **Aviso de cookies** (`AvisoV2.astro`, `consentimiento="v2"` en el Layout): en
  TODAS las páginas de la web nueva, también el embudo. Sin permiso no cargan
  Google, Meta ni Metricool, y el servidor tampoco avisa a Meta
  (`lib/consentimientoV2.ts`). De entrada solo «Ajustes» y
  «Aceptar» (26/12, decisión del usuario, avisado de que la autoridad neerlandesa pide el
  rechazo en la primera pantalla); «Rechazar» está dentro de Ajustes. Se reabre
  desde la página de cookies con `data-cookies`. Una página nueva debe llevar esa prop.
  ⚠️ Compilador de Astro: dos `{…}` seguidas dentro del `<body>` del Layout, y la
  segunda sale como texto en TODA la web. Por eso se decide en el frontmatter.
  ⚠️ Las páginas de verdad siguen como estaban (formación, admisión y guías
  cargan sin preguntar): no publicar los textos nuevos antes del cambio.
- **Guías de recursos**: el formulario va junto al título y, en ordenador, se
  queda fijo al bajar (`.r-doble`, sticky; en el móvil no).
- **Empresas** (`bedrijven/`, en neerlandés): rehecha el 24/12 con **los mismos
  bloques, orden y textos que `/bedrijven`** («como la tenía antes, mismos
  bloques»), sin inventar otra estructura. Usa `bedrijven.css` (la de siempre)
  y encima `bedrijven-bloques.css` con la marca nueva; el dossier es
  `DossierV2`. `contact` sigue con `bedrijven-v2.css`.
- **Blog**: `blog/[slug]`, misma colección que `/blog/slug` (`texto-v2.css`).
- «Matricularme» lleva a la formación **arriba del todo**, sin ancla.
- Menú: «Inicio» el primero, también en ordenador.
- Donde la portada decía «tres meses» pone «16 semanas» (como el resto). La
  pregunta «¿…en tres meses…?» sale de `lib/cualificacion.ts`, compartida con
  las de verdad: no se tocó.

### Sexta vuelta (23/12/2026)
- **La calle de casas, fuera de la formación** (cabecera y etapas) y de
  empresas: «no es profesional y no tiene nada que ver con una formación».
  `PlanV2` lista los módulos de cada etapa. Sigue en la matrícula de la home,
  el embudo, el blog, la lista A1-A2 y la 404.
- **«Por qué existe Nawar»**: en «Hoy» la sección está apagada (clara) y «Con
  Nawar» la enciende entera (azul noche). El aspecto de «Con Nawar» gusta.
- **La formación en la home**: portátil con la escuela + las 4 etapas
  (`.h-prog`); las fotos pasando solas no gustaron.
- **Dossier en PDF** (16 hojas; rehecho: «aburrido, todo texto vacío, y yo de
  portada no». Sin personas en la portada, fotos en azul de la marca, letra
  enorme y poco texto; la portada definitiva la trae el usuario): plantilla `zz-marca-q7x3k9/dossier.astro`,
  se genera con `scripts/dossier.cjs` en `public/dossier/`. Descarga directa,
  sin pedir correo. Si cambian los datos de `formacionV2.ts`, regenerarlo.
- **Foco de los campos**: línea de 1 px de color, **sin halo ni borde gordo**.
- **Al pasar el ratón**, azul oscuro (`--clave`), no el claro.
- Aviso de cookies compacto y **sin enlace «cambiar cookies» en el pie** (el
  botón está en la página de cookies). Panel de preguntas en blanco liso.

- **Títulos: cada color en su línea** (primero negro, debajo azul; `.g`/`.b` en
  bloque). En la portada, «hispanohablantes.» en azul. La sección de la home se
  llama «Formación Holandés Nawar A0-A1».
- **«Todo esto es tu formación»** (`.fo-pack`): el mockup del paquete entero
  (`black-friday/escuela-todo.webp`), que pidió el usuario. Lleva el logo viejo.
- **La formación no repite la home**: «lo que hoy hacen por ti» se quitó porque
  era lo mismo que «Por qué existe Nawar». En su sitio, `#metodo` (`FRASES`):
  tres frases en holandés palabra por palabra con el español. La home cuenta el
  problema; la formación enseña el método.
- **Botones sin sombra por fuera**; el pegado, en el azul de los demás y
  **blanco al instante sobre una sección oscura** (`.blanco`; lista en `formacion.astro`). En las
  etapas y el dossier, solo azules del logo: nada de turquesa, lila o amarillo.
- **Textos cercanos**: «Escríbenos, te responde la escuela» le pareció «copy
  basura». Hablar como una persona, no como un anuncio.
- **Claudia** se suma al equipo (cabecera de la home, pie y dossier): ya son 8.
  Falta que el usuario diga su papel; en la web de siempre no está.

### Séptima vuelta (24/12/2026)
- **Blog** como el de UDIA: «El blog de Nawar» en una línea (excepción a los dos
  renglones), temas y buscador debajo de la cabecera, lo último en su tarjeta.
- **«Empresas»** solo en el pie (26/12: en el menú «no es necesario»). Por debajo de 1120 px
  sale el menú del móvil.
- **Cierre de empresas en claro** (`.bz-einde`): en azul noche y pegado al pie
  «se sentían dos footers». No poner una sección oscura justo antes del pie.
  Botón principal, pedir propuesta; el dossier, de segundo.
- **Cabecera de empresas con el contador** a la derecha (`.bz-teller`, 25/12, como
  UDIA), en vez del mockup y del bloque aparte. Cabeceras de empresas y subsidies
  a pantalla completa; el cierre, compacto (a pantalla entera, «demasiado grande»). Al pasar el ratón por un botón con degradado, otro
  degradado (`--boton-hover`): a un color liso la transición pasa por blanco.
- **Dossier de empresas por WhatsApp** (25/12): sin formulario ni correo («el mail
  cualquiera lo puede recibir»); botón con el mensaje escrito (`WA_DOSSIER`).
  El PDF (3 hojas) lo tiene el usuario y **no se sube a la web**. La
  `/bedrijven` de verdad sigue con su formulario hasta el cambio.
- **Empresas en dos idiomas** (25/12): `/bedrijven` (neerlandés) y su calco
  `/empresa` (`/subsidios`, `/contacto`). Las dos salen de las mismas piezas
  (`components/home-v2/empresas/`), con cada texto y su traducción juntos
  (`t('nl', 'es')`); ayudas y rutas en `lib/empresasV2.ts`. Se cambia en las dos a
  la vez. Globo en la barra (`BarraV2 empresa="es" pagina="…"`) a la misma página en
  el otro idioma. «Empresas» del pie en español lleva a `/empresa`. El dossier solo
  existe en neerlandés y la página lo dice.
- **Letra**: Inter se sirve desde la propia web en las páginas nuevas (`home-v2.css`
  importa `fuentes-locales.css`; el Layout no llama a Google Fonts con
  `consentimiento="v2"`). Con la de Google, al usuario le salía la letra del sistema.
- Contenido de los bloques azules a 80 px del borde.
- **Nuestra visión** con los bloques de la publicada: botón en el vídeo y tras la
  frase; Rida **sin foto** (título a la izquierda, texto a la derecha). El vídeo
  es el de la fachada (lo pasó el usuario): se
  ve una vez y se queda en el rótulo. En el móvil va arriba, no a pantalla
  entera, o el rótulo sale cortado. El final claro se queda (separa del pie).

- **Reseña bajo el formulario de la formación** (`.fo-resena`, como UDIA): real,
  con permiso de texto y foto (`public/img/alumnos/alumna-1.webp`), frase
  literal. Firma: «Maite Paiva, alumna de Nawar».

- **Guías gratis** (25/12): `guia/{bases-neerlandes,hebben-zijn}` y sus `-a` de anuncios
  (una sola página, `guia/[slug].astro`) y sus gracias, con los textos y bloques de las de
  siempre. Datos en `recursosV2.ts` (`GUIAS`, `GRACIAS_GUIA`), envío en `lib/guiaV2.ts`
  (compartido con Recursos). El lead de Meta no cuenta mientras estén en `/zz-`.
  Entre la cabecera de noche y el pie va «Qué trae la guía» en claro. ⚠️ Al publicar:
  quitar el noindex solo a las dos normales y poner a las `-a` la canónica a la normal.

### Octava vuelta (26/12/2026): menú y acceso como UDIA
- **Menú del móvil** (`.u-capa`): en claro, logo y X en el sitio de la barra, las
  formaciones primero (`CURSOS` en `BarraV2`, con su portada en pequeño), una fila por enlace
  y los botones al final. En **ordenador**, «Formación» abre un desplegable
  (`.u-mega`) al pasar el ratón o con su flecha; el clic en el texto va a la página.
- **«Todo esto es tu formación»** lleva debajo la ficha del curso (`FICHA`: duración,
  directo, dedicación…), en vez de la lista con iconos.
- **`/zz-marca-q7x3k9/acceso`**: SOLO DISEÑO de la entrada de la escuela; no comprueba nada
  y «Entrar» lleva a la de siempre. La de verdad está en learnhouse
  (`apps/web/app/auth/login`) y no se toca sin que el usuario lo pida.
- **Las pantallas de alrededor** (`acceso/[pantalla].astro`, también SOLO DISEÑO, con
  `MarcoAcceso`, `CampoClave` y `acceso-v2.css`): `contrasena-olvidada`, `contrasena-nueva`,
  `crear-cuenta`, `enlace-usado`, `enlace-caducado`, `correo-verificado`,
  `correo-sin-verificar`, `bienvenida` y `plaza-reservada` (importes de ejemplo). Al enviar
  se ve el paso siguiente, pero no se envía nada.
- Aviso de cookies aún más pequeño (letra 12,5 px, una frase).

- **Campos de formulario**: 48 px de alto, letra 16 px (con menos, el iPhone hace zoom) y
  botón de 52 px, en todos («algo grandes» los de antes). En contacto y guías, enlaces a
  16 px y títulos y párrafos con más interlineado (`.r-*`, `.k-vias`).
- **Contacto** (`.k-guia`): formulario más ancho; en el móvil sin caja, campos de lado a
  lado. La portada del acceso, en el móvil, con los 24 px de la página.

### Repaso (26/12/2026)
- **«Ya sabes más holandés de lo que crees», fuera de la formación** («no me gusta, el color
  no lo usamos y no aporta nada»), y **«Vives aquí, pero otros hablan por ti», fuera de la
  home**: repetía «Por qué existe Nawar». Ya no existen `DOLORES` ni `FRASES`.
- **En titulares, «holandés»**; en textos, «neerlandés». Excepciones: el nombre de la guía
  («Las bases del neerlandés») y **Nuestra visión, con los titulares de la de siempre**.
- **El título y la descripción de Google son los de la página de siempre** (lo pidió el
  usuario, para no perder posiciones): home, formación, visión, contacto, blog y guías. Las
  páginas sin pareja van con «holandés». No cambiarlos sin que lo pida.
- **Plan en el móvil**: las cuatro etapas plegadas (`.pl-abrir`), sin la barra de píldoras.
- **Directo** (27/12, dicho por el usuario): **7 horas a la semana**. Masterclass, 1 h (siempre algo nuevo,
  con un objetivo, grabada). **Spreekclub**, 6 h: lunes 3 h y viernes 3 h, en grupos pequeños para hablar. Y
  aparte, tutorías privadas. En el Spreekclub la primera hora es con profe y las otras dos con monitor, pero
  **eso no se escribe en la web** (nada de «monitor»: «baja calidad»).
- **Logo nuevo en el certificado y en el paquete**: `img/home-v2/escuela-todo.webp` y `certificado-fin-*.webp` (28/12: el de finalización nuevo; el A4 de la escuela con «Tu nombre», recto: girado se pixelaba),
  copias retocadas; las de siempre siguen con el viejo porque las usa la web de verdad.
- **Privacidad**: servicios, grabaciones, borrado y menores salen de la política publicada en la
  escuela (`apps/web/app/auth/privacidad`). Plazos decididos por el
  usuario: 2 años las solicitudes sin matrícula y 1 año los mensajes. Sin `<mark>` pendientes.
- **Portada**: fuera la pastilla «+360 lecciones» y el rótulo «Así es la escuela» (no gustaban);
  se quedan los cinco puntos.
- **Cabecera de Nuestra visión**: título, texto y botón en columna a la izquierda, como la de
  siempre (a dos columnas no gustó).

### Formación y visión, otra vuelta (27/12/2026)
- «Muy secas», rehechas en la formación: **«Lo que sabrás hacer»** (`.fo-fotos`: fotos con la frase
  en neerlandés; en el móvil se pasan con el dedo), **«El método…»** (`.fo-met`: cuatro piezas con
  un trozo de la escuela y, al pie, «En los cursos de siempre»; ya no hay tabla ni `COMPARA`) y
  **«¿Te reconoces?»** (`.fo-caso`, azul noche: eliges tu frase y sale la respuesta).
- **Nuestra visión**, en este orden (lo fijó el usuario, **no moverlo**): vídeo → la frase → «Nuestra
  historia» (Rida). La frase, con el ancho, alto de línea y color de la de siempre y sobre blanco. Fuera
  la sección final (repetía la frase).
- **La calle, como detalle** en la home y el blog: a todo lo ancho pero a media altura
  (`.calle-doble`, dos seguidas). A tamaño entero ocupaba media sección.
- **Vídeo de la fachada**: el 2K del usuario tal cual (`nawar-fachada-2k.mp4`, no recomprimirlo) en
  ordenador y `nawar-fachada-movil.mp4` (720p, sacado de él) en el móvil. **Sin pantalla de carga en la web**: retrasa la entrada y no arregla la nitidez.
- **Cabecera de la formación en claro**, como la de UDIA (`.fo-clara`): etiquetas, titular, cuatro
  cifras y el formulario en blanco con la reseña dentro. La azul de noche no gustó. El aspecto se
  cambia desde `formacion-v2.css`: `FormSolicitud` lo comparte la `/formacion` de verdad.
- `img/home-v2/leccion.webp`: la del portátil con el logo nuevo.

### La formación, como la página de curso de UDIA (27/12/2026)
- Orden: cabecera (formulario fijo a la derecha, cuatro cifras **del mismo ancho** y tres checks) →
  índice pegado (`.fo-indice`, solo ordenador) → de un vistazo (`FICHA` + bloque de las 7 horas) → al
  terminar → una semana (`SEMANA`) → temario → el método → ¿te reconoces? → admisión →
  preguntas de la formación. Abajo, **barra fija** con el botón (`.fo-pegado`), en claro y en oscuro.
- **Temario** (`PlanV2`, `<details>`): etapas de color que se abren con sus módulos y quién los da
  (`PROFES_MODULO`, reparto del usuario: 1-2 Luna y Bas · 3 los dos y Paul · 4-5 Paul y Bas · 6 Margreet · 7-8 Marcia y
  Margreet · 9-10 Margreet y Luna; el 0 y el repaso, sin nadie). Textos en `MODULOS`: del 1 al 7 salen
  de las lecciones de la escuela; **el 0 y del 8 al 10, deducidos**. El título, sin hablar de módulos
  ni de A1 (lo pidió). Cada módulo: título con lo que consigues, dos frases desarrolladas y **solo la foto
  del profesor, sin nombre**; letra suave y apretada (la versión anterior «se ve barata»).
- **Marcia van der Werf y Margreet** (falta su apellido y las bios) están en `PROFESORES`
  (`formacionV2.ts`), no en `lib/equipo.ts`: esa lista sale también en la web de siempre.
- **Títulos en una sola línea en ordenador siempre que quepan** (lo pidió el usuario, 26/12), con sus dos
  colores seguidos; en el móvil, un color por línea.
  Excepción: el de la cabecera de la formación va en **tres** líneas en ordenador (27/12, lo pidió).
- **Títulos en el móvil, en UNA línea siempre que quepan** (28/12, pedido dos veces), con los dos colores seguidos; si no, uno por
  línea (`inline-block`). `.una` (final de `home-v2.css`) ajusta la letra de los que se pasan por poco. Mejor dos que tres. Tamaños en `vw` al final de cada CSS
  de la web nueva; `.largo` para los que necesitan un punto menos. La portada de la home no se tocó.
- **La lista de espera de intermedio** lleva el mismo estilo que la de principiantes (cabecera clara con el
  formulario y ficha «de un vistazo»). La calle a oscuras, fuera de ahí.
  27/12, como la de UDIA: formulario ancho (520 px) con teléfono obligatorio, «Me apunto» y «Así funciona la lista
  de espera» (gratis, sin compromiso). El teléfono viaja a systeme.io en el mismo `/api/waitlist`.
- **El botón de la portada** dice «Ver formación» y va solo (27/12): el otro enlace llevaba al mismo sitio.
- **El botón del menú** dice «Hablar con un asesor» (27/12), no «Matricularme»; abre la ventana del
  asesor (`AsesorPopup`). En el pie, la formación es solo «Principiantes».
- **Una semana** (`.fo-semana`): título en una línea, cuatro pasos con color (azul, **verde**, lila y
  crema: aquí el usuario pidió más colores que los del logo) y un trozo de la escuela en cada uno.
- **El método** (`METODO`, `.fo-met`): dos bloques, «Un curso de siempre» y «Con Nawar». Las cuatro
  piezas con capturas («El método que nadie te había ofrecido») eran «un caos»: no volver a ellas.
- **El dossier de la formación, quitado por ahora** (26/12, lo pidió el usuario) de la home y del
  temario. La plantilla, el guion y el PDF siguen en el repo por si vuelve. El de empresas, igual.
- **Fuera el mockup del paquete** («mejor caras») y **fuera también «Tus profesores»** («no me gusta esa
  sección»): las caras salen solo en el temario.
- Bloques blancos con filete fino (`rgba(18,10,77,.09)`) y esquinas de 26-30 px, como UDIA.

### «Principiantes» en vez de «A0-A1» (26/12/2026)
- En la web nueva la formación se llama **«Holandés Principiante»** (27/12, sin «para» y con mayúscula) y la siguiente **«Holandés
  Intermedio»** (con «del A1 al A2» al lado: el A2 oficial no es intermedio). **Nunca «de cero al A1»**
  (26/12): «de cero a defenderte en tu día a día». El A1 queda solo en preguntas, certificado y Google. Sigue «A0-A1» en contratos, certificado, títulos de Google, URLs y etiquetas de
  systeme.io.
- Portadas del menú: `img/home-v2/portada-{principiantes,intermedio}.webp`, hechas por el usuario.
  En el menú del móvil, `mini-*.webp`: un recorte de sus pétalos sin el nombre (27/12), en vez de las chapas A1/A2.

### La página de los anuncios (27/12/2026)
- **28/12: «acceso indefinido a la plataforma» SOLO aquí** (lo pidió el usuario), siempre con las 16 semanas de clases en directo al lado.
  En la web y en las condiciones sigue poniendo 6 meses.
- **`formacion-nawar-fb`** (+ `/vsl` y `/proceso-de-admision`), con la marca nueva: la MISMA página de la
  formación (`PaginaFormacion.astro`, `anuncio`), sin menú, índice ni popup, con el pie corto y todos los
  botones al formulario. Un cambio en la formación vale para las dos. El vídeo es `VideoAdmision.astro`.
- **`lib/caminoV2.ts`**: lo único que cambia entre la web y los anuncios (rutas, origen, paso del embudo y
  nombre del Lead: «Formación Nawar web» / «Formación Nawar FB»). La conversión de Meta depende de esos
  nombres y de la dirección `/formacion-nawar-fb`: **no cambiarlos**.
- La «visita» de los dos caminos ya empieza a contar sola al salir de `/zz-`.
- **Formación, 27/12**: fuera «¿Te reconoces?» («sobra un poco») y el cuadro «Y además» («queda soso»;
  ahora es la foto del casero). Los trozos de la escuela de «Así es una semana», con la misma cabecera y
  sobre blanco; sin la foto de Luna en la masterclass (no gusta ahí).
- systeme.io (mirado el 27/12, sin tocar): Guía Bases, Nuevos Bases y Hebben / Zijn tienen su regla y su
  campaña activas. Hay justo 10 etiquetas y faltan las que crea la API («Matrícula», «Admisión - datos»…):
  puede ser el tope del plan. Sin confirmar.

### Pasteles en la formación (27/12/2026)
- En «Resuelves tus dudas», sin logo ni «Tu profesor» en la respuesta («no se ve real»): la regla con sus dos frases.
- «Lo que sabrás hacer» (`.fo-sab`): tres bloques de color por etapa, como UDIA, con una frase en
  neerlandés. Las fotos con fondo azul, fuera. El temario, en los mismos pasteles (azul, lila, verde,
  crema, rosa; `--c`/`--ac` en `formacion-v2.css`), no en azules: «cansa un poco azul todo el rato».
- El **certificado se inclina en 3D** siguiendo al ratón (`CertificadoActual`; lo pidió el usuario). En el móvil, quieto.
- Temario de la **0 (Introducción) a la 5 (Tu certificado)**. El **examen final no se nombra** en la web hasta
  que exista en la escuela (decidido con el usuario).

### Colores y estilo (del logo nuevo)
- Variables en `.u`: `--tinta #120a4d`, `--tinta-2 #4b4a74`, `--tinta-3 #8c8bb0`,
  `--fondo #f4f7fe`, `--azul #2474e5`, `--marino #1d0084`, `--clave #2a10a8`,
  `--noche #160e70`.
- Paleta del logo: azul marino #1D0084, azul fondo #160E70, azul acción
  #2474E5, celeste #4DA3FF / #8CC4FF, blanco #F7FAFF.
- **Palabras clave de los títulos en `#2a10a8`** (el azul oscuro del logo; el
  azul medio no gustó).
- **Botones** en el degradado de la palabra «nawar» (`--boton`: #2a10a8 →
  #160070); los blancos llevan letra marino.
- **Etiquetas encima de los títulos = la pastilla de la home actual**
  (`.badge-light` de `nawar-sections.css`: degradado celeste #d6effc → #9fd5f5,
  letra #1D0084, 11 px, mayúsculas, check). Sobre fondo oscuro, la versión
  `.badge-dark` (#025dc7, letra #e0f2ff). Implementado en `.u-eti`.
- Bloques oscuros y pie en azul noche, no en negro.
- **El kit entero del logo** (24/12, lo pasó el usuario) está en `marca/logo/`
  (no se sirve en la web), con su `LEEME.txt`: principal, colores planos, un solo
  color, corto «nawar», solo la N y con borde; SVG, PDF y PNG. Usar siempre esos
  archivos, sin recolorear. Sobre fondo oscuro la N va **blanca con el pétalo
  celeste**; la N morada del dossier (`public/dossier/tulipan.svg`) es un adorno
  recoloreado, no una versión oficial. ⚠️ En los «corto» la punta del pétalo
  sale cortada por arriba (fallo del kit): usar los de `marca/logo-corto-corregido/`.
- Logos nuevos (del zip del usuario): `public/img/home-v2/logo-claro.svg`,
  `logo-oscuro.svg`, `logo-corto-oscuro.svg`.

### El neón del pie (`NeonNawar.astro` + script de `PieV2.astro`)
Las dos animaciones del usuario (`nawar-neon_1.html` y
`nawar-neon-solo-encendido.html`):
- **Primera vez en ese navegador**: la animación entera (el contorno se dibuja
  letra a letra y el logo se enciende con halo y respira). Al terminar se
  guarda `nawar.neon.visto` en localStorage.
- **Después**: en reposo se ve el contorno; se **enciende en 0,2 s** cuando el
  ratón está a **24 px o menos** del logo y se **apaga fundiéndose en 0,9 s**
  al alejarse más de 60 px (clase `.apagando`). En el móvil, al llegar el logo
  a la franja central de la pantalla.
- **El resplandor es una imagen** (`img/home-v2/neon-brillo.webp`, 31/12): con `filter: drop-shadow` en el SVG, Safari lo recorta
  y en el iPhone se veía un cuadro detrás del logo. No volver a los filtros.
- Frases del pie (27/12): «Da igual que empieces de cero.» (negrita, celeste) /
  «Aquí aprendes holandés de verdad.» (grande, 600) / «Escuela de holandés para
  hispanohablantes» (celeste, 600). Las 7 caras repartidas alrededor del logo.
- Redes del pie: iconos sin fondo, 24 px. **Sin el correo** (27/12, el usuario: «no sirve»): ni icono ni texto.
- **Aviso legal** (27/12, `aviso-legal.astro`): titular, KVK e IVA; enlazado en los dos pies. Hacía falta porque
  esos datos solo salían en las condiciones de contratación, que ya no están en el pie.

### Fondos animados de la marca (`FondoNawar.astro`)
⚠️ Desde el 22/12/2026 no se usan en ninguna página (los sustituye la calle).
El script de Rida tal cual en `public/js/nawar-fondos.js` (se carga una vez por
página). Temas: `grachten` (casas del canal), `tulpen` (tulipanes), `molen`
(molino), `woorden` (palabras NL ↔ ES). Puestos: miniaturas de las tarjetas de
«Por qué existe Nawar» (clases → molino, dudas → canal, comunidad →
tulipanes); portadas del camino (A0-A1 → palabras, A1-A2 → canal); en la
formación, la portada de la cabecera (palabras) y las del directo (masterclass
→ molino, conversación → tulipanes). En una
miniatura pequeña las palabras no se leen: van solo en portadas grandes.

### Fotos de las situaciones
`public/img/home-v2/situaciones/{colegio,super,trabajo,casa,medico}.webp`
(las pasó el usuario; webp, 1400 px). Degradado azul abajo para leer la frase.
⚠️ La del súper lleva el logo de Albert Heijn y la del médico parece de banco:
confirmar los derechos antes de pasarlas a la home de verdad. Desde este
entorno **Unsplash y Wikimedia no dejan descargar** (bot-check y límites):
las fotos las pasa el usuario.

### El reto de 7 días: `/reto` (28/12/2026; desde el 30/12, sin formulario)
La página de la campaña de año nuevo (anuncios, bio, historias): sin menú y `noindex`. **No pide datos**: «Empezar el reto» lleva a la
casa del reto, en la escuela (`/auth/reto`), que pregunta primero y los pide al final. El enlace lleva las utm, las páginas vistas, la web
de origen, el número de visita y `m=1` si se puede avisar a Meta; se monta al pulsar (`direccion()`). Al apuntarse, la escuela manda
`LeadReto` a `/api/embudo` (único evento que se admite desde `app.holandesnawar.com`), nunca «Lead». Pregunta a la escuela si está abierto y qué
día empieza: cerrado, la casa sale a oscuras y sin botón; `?prueba=1` lo enseña, pero dentro solo entran las cuentas de prueba. Los días y
las frases son los de la escuela (`services/reto/`).

### Popup «Antes de irte, ¿hablamos?» (`SalidaPopup.astro`)
420 px, tres pasos: nombre + teléfono (prefijo por zona horaria) → correo →
hecho. Envía igual que `/matricula-a0-a1`: `/api/solicitud` (sale en
Matrículas de la escuela) y `/api/waitlist` (systeme.io, etiqueta
«Matrícula»). Sale en ordenador al ir a cerrar la pestaña (tras 8 s); en
móvil al subir deprisa tras bajar media página (tras 15 s). Una vez cada 7
días, nunca a quien ya dejó datos. `?salida=1` lo fuerza.
Solo en la home y la formación (`<BarraV2 salida />`). «Hablar con un asesor» abre OTRA ventana, `AsesorPopup` (ver
abajo), con los mismos estilos; en el móvil sube desde abajo, encima del menú.

### Recursos
`/zz-marca-q7x3k9/recursos` (lista) y `/recursos/bases-neerlandes`,
`/recursos/hebben-zijn`. El formulario envía lo mismo que las guías de
siempre: «Guía Bases» + «Nuevo Bases» y salto a
`/guia/bases-neerlandes/gracias`; «Hebben / Zijn», a `/guia/hebben-zijn/gracias` (29/12; antes, «¡Listo!» en la página).
El botón de los dos gracias lleva a `/formacion`, no al proceso de admisión (29/12).
Sin casilla de privacidad (preferencia del usuario).
27/12, como la de UDIA: la ficha pide también el **teléfono** (`CampoTelefono` + `lib/telefonoV2.ts`, los mismos de la lista
de espera) y lleva vista previa, «Todo lo que incluye» y la otra guía. Todo eso sale de los PDF de verdad
(docs.holandesnawar.com/dossier/…, el enlace está en el correo de systeme.io): si cambia la guía, cambiar `previa` e
`indice`. Las `/guia/...` de captación siguen pidiendo solo nombre y correo. En el menú: «Recursos gratuitos».
La imagen de cada guía es `mockup` (`img/home-v2/recursos/`, del usuario, transparente y con el logo nuevo), también en
`/guia/...` (`portada` es la antigua: ya no se usa).

## La web de verdad (lo que hay en producción)

- **Botones principales** salen de `src/lib/cta.ts` (`CTA_PRINCIPAL`, hoy
  `/formacion`: la página que explica la formación, con su vídeo y preguntas).
  Cambiar el destino ahí, no componente a componente.
- **Embudos**: `/proceso-de-admision` (vídeo + preguntas + Calendly),
  `/formacion-nawar-fb` (anuncios de Meta) y su copia `/formacion`,
  landings antiguas sin precio,
  guías (`/guia/...`), Black Friday (subdominio blackfriday.holandesnawar.com,
  terminado el 30/11; sus páginas siguen).
- **Medición**: píxel de Meta 1410831147818099 (+ API de conversiones en
  `src/lib/metaCapi.ts`, mismo `event_id`); UTM y recorrido del lead
  (`utm.ts`, `recorrido.ts`) que viajan a la escuela; visitas anónimas de toda
  la web (`visitas.ts` → escuela `/api/v1/contactos/visita`); pasos del embudo
  (`pasosEmbudo.ts`).
- **Meta mide de entrada en `/formacion-nawar-fb…` y `/guia/…`** (29/12/2026): manda `mideDeEntrada` en
  `lib/consentimientoV2.ts` (cabecera: LEERLA). «Rechazar» sale a la vista y lo para. En el resto, y Google en todas, si se
  acepta. Las páginas de cookies y privacidad, cortas y sin afirmar nada falso. Las compras siguen pidiendo un sí.
- **Las compras** (29/12/2026): se pagan en la escuela, que avisa a Meta (`Purchase`) solo si la persona aceptó la
  publicidad. Por eso el formulario de admisión manda `publicidad` y `/api/cualificacion` pasa el permiso
  (`permisoDe`, `metaCapi.ts`). Un formulario nuevo que capte alumnos: mandarlo también.
- **La escuela**: `ESCUELA_URL` (`src/lib/escuela.ts`). Las APIs de la web
  (`src/pages/api/*`) llaman a la escuela y a systeme.io.
- Copias sueltas en la raíz del repo (`bienvenido.astro`, etc.) **no se
  sirven**: las de verdad están en `src/pages/`.

## Pie y paso a la escuela en la web de pruebas (27/12/2026)

- **«Preferencias de medición»** abajo del pie, en apagado, reabre el aviso de
  cookies (`data-cookies`). Fuera del pie el enlace «Cookies» y las **condiciones
  de contratación** (el usuario): siguen en las pestañas de los textos legales y
  donde se paga (la caja de la escuela). No
  quitarlas de ahí: quien paga tiene que poder leerlas antes.
- **`EntradaEscuela.astro`** (la lleva `PieV2`): al tocar «Acceso alumnos», azul
  noche y SOLO la N, sin texto (lo pidió el usuario). Sin espera añadida. La escuela abre con
  la misma (repo learnhouse, `lib/nawar/entradaWeb.ts`): si cambia una, la otra.

## Asesor por WhatsApp, precios y textos legales (27/12/2026)
Dicho por el usuario tras el repaso de textos:
- **«Hablar con un asesor» abre una ventana** (`AsesorPopup.astro`, la monta `BarraV2`; la
  abre cualquier enlace con `data-asesor`): nombre y teléfono → qué busca → WhatsApp de la
  asesora con el mensaje escrito (`WHATSAPP_ASESOR` en `homeV2.ts`). Guarda en Matrículas
  por `/api/asesor`, aunque no llegue a escribir. También en la formación. Estilos compartidos con la ventana de salida: `ventana-v2.css`.
  ⚠️ Necesita la escuela con `/contactos/asesor` ya publicada.
- **Ningún precio nuestro, ni nombres de formas de pago, ni en cuántos plazos**, en ninguna
  página («la competencia mira»). Las ayudas de empresas y los exámenes no son precios nuestros.
- **Solo se graba la Masterclass.** Los profesores, «nativos». La formación, 16 semanas.
- **Titular: NAWAR ES**, nombre comercial Holandés Nawar. Los cinco textos legales, al día.
- **Formularios de solicitud y lista de espera**: solo se escribe a esa persona sobre lo que
  pidió. Las guías sí dicen «de vez en cuando, consejos y novedades».
- **Ayudas de 2027** en `lib/empresasV2.ts` (`NL_2027` para el neerlandés). ⚠️ Faltan los
  plazos de SLIM, Doorzaam y SOWIS: no estaban publicados.
- Del blog se corrigió el alfabeto, los títulos de «Los 10 verbos» y tres descripciones para Google.
- La lista de espera de intermedio avisa a la escuela (`lista-intermedio`): systeme.io no
  tiene hueco para su etiqueta.

## Probar en local

```
npx astro build                      # borra .vercel/output
cd .vercel/output/static && python3 -m http.server 4417   # reiniciarlo tras cada build
```
Capturas con Playwright (Chromium ya instalado; `require('playwright')`),
abortando analítica (google, facebook, tiktok, hotjar, clarity, metricool) y
quitando el aviso de cookies (`.nc`). Para fotos, ImageMagick (`convert`).
Desde este entorno el proxy **no deja abrir www.holandesnawar.com ni
app.holandesnawar.com**; la API de la escuela se alcanza por
`https://academia.holandesnawar.nl`.

## Pendiente (web)

- Testimonios reales entre Equipo y «Para quién es», cuando los haya.
- Las páginas que siguen con el diseño antiguo (arriba): decidir si se rehacen o se redirigen.
- Si la portada de la guía hebben/zijn (en cloudfront) no carga, subirla a la
  web como la de las bases.
