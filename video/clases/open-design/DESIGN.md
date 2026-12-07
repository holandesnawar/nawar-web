# Holandés Nawar — Sistema de diseño · Lecciones grabadas

> Sistema de diseño para Open Design («Sistemas de diseño» → nuevo → pega este archivo).
> Fuente: guía «CLAUDE-CODE - Lecciones grabadas Nawar.md» (§4–8) + lo medido en los vídeos finales M1–M8.
> Formato del deck: 1920×1080, una `<section>` por diapositiva, estilos en línea, Inter 400–900, texto ≥ 24px.

## Regla de contenido (prioridad máxima)
- Seguir **la presentación del profe**: mismo orden, mismo contenido, mismas imágenes.
- **No añadir ejercicios** ni diapositivas de práctica que el profe no tenga (orden del dueño, dic 2026).
- Sí se puede: dividir una diapositiva con demasiadas palabras en 2, añadir la portada, «Wat ga je leren?», «Wat heb je geleerd?» y el cierre «Tot ziens», y tarjetas de apoyo cortas (¡OJO!, FÍJATE) solo con lo que el profe dice.
- Bilingüe siempre (neerlandés + español), español de «tú».

## Lo que el vídeo necesita del diseño (no tocar)
- **Hueco de cámara** en todas las diapositivas salvo portada y cierre: `left:64px; top:92px; 412×230; radius 20`, vacío, sin texto. En el montaje la cámara se coloca encima a 424×239 en x54 y92 (lo tapa entero). Nada de contenido en x < 490 por encima de y 340.
- **Cierre**: no lleva hueco dibujado, pero esa zona también queda libre: el profe se despide en ella.
- Las reglas de ejercicios de abajo (⏸ PAUZEER / NAKIJKEN, «Nu jij!») solo se aplican si el profe trae ejercicios.

## Composición — lo que hace que una diapositiva se vea bien (modelo: M7 L1)
Referencias visuales: `Modulo 7 - Leccion 1 - Het lichaam en klachten.html` (vocabulario con fotos) y `Modulo 5 - Leccion 4 - Bijvoeglijke naamwoorden.html` (reglas, ejemplos, ejercicios y listas). Copia su forma de componer.
- **Llenar sin inflar.** El contenido empieza en `top:318px`. Las rejillas con imágenes y las listas largas bajan hasta ~1020px. Las listas de texto **no estiran sus filas más de ~104px**: si hay poco contenido, la letra sube (hasta 36–40px) y el bloque queda arriba con aire debajo, en vez de tarjetas gigantes medio vacías.
- **Peso de letra con jerarquía (no todo en negrita).** Título 800. Frases en neerlandés **600**, y solo la palabra clave en 800 (mismo color). Español **500** y un punto más pequeño. Etiquetas pequeñas en mayúsculas 800. Si todo va en negrita, nada destaca.
- **Márgenes y padding fijos.** Tarjetas y filas: padding lateral 28–40px, separación entre filas 10–14px (listas) o 18–22px (tarjetas). La tarjeta de regla (celeste `#9AD8FF`) va arriba del bloque y deja 20px antes de la primera fila.
- **Texto grande.** Neerlandés de las tarjetas 34–40px/800; español 24–28px/600; filas de tabla 30px. Título 72px (ver «Encabezado»). Nada por debajo de 24px.
- **Imágenes que llenan su hueco.** Fotos con `object-fit:cover` ocupando todo el alto que deja el texto de la tarjeta (la imagen es la parte flexible: `flex:1`). `contain` solo para esquemas, dibujos muy verticales o imágenes que no se pueden recortar.
- **Tarjetas de vocabulario** = imagen arriba (sin márgenes, esquinas de la tarjeta) + debajo «artículo + palabra», plural y español.
- **Columna izquierda** (debajo de la cámara): primero un bloque de sección o progreso (p. ej. «HET LICHAAM · 2/5»), luego como mucho una tarjeta de apoyo corta. Puede quedar aire; el contenido de la derecha no.
- **Diapositivas blancas** (sí se usan, ritmo 3 azules / 2 blancas): fondo blanco radial, tarjetas `#fff` con borde `2px #CBD7F2` y sombra suave, texto `#120081`, español `#1B2A6B`, acentos `#025DC7`. Mismo tamaño y composición que las azules; solo cambian los colores.
- **Portada completa**: incluye «Holandés Nawar» abajo en el panel blanco y la línea de descripción en `#9AD8FF` (§5.4).

## Marca — lo que no se negocia (de las lecciones aprobadas M4 L3 y M6 L3, dic 2026)
- **Portada idéntica a las aprobadas**: panel blanco 0–632 + línea `#9AD8FF` 4px; a la derecha, centrado en vertical: módulo en cursiva 34px/400; título en minúsculas normales (no mayúsculas) 104px/800 con sombra suave de texto; «Lección N → tema» 56px/700; 👨🏻‍💻 grande + «SILENCIA EL MÓVIL, CIERRA PESTAÑAS / Y TOMA APUNTES» 34px/600. **Sin círculo decorativo, sin descripción, sin «Holandés Nawar».**
- **Emojis de Apple** (imágenes, no la fuente del sistema), con **un espacio después**. Dan vida: uno al principio de cada fila de ejemplos o vocabulario, en los títulos de ejercicio (✍️), en las etiquetas de las tarjetas laterales.
  También en los micro-títulos de las tarjetas (✅ NORMAAL, 👂 KORTE KLINKER…): el emoji va como imagen o en su propio `<span style="margin-right:10px">`, nunca escrito como carácter pegado al texto en mayúsculas (en el navegador se monta encima de la primera letra).
- **Tarjetas planas**: sin sombras exteriores. En azul, degradado `#203FAF→#202DA6` + borde 1.5px `rgba(154,216,255,0.6)`; en blanco, `#fff` + borde 2px `#CBD7F2`. Las diapositivas blancas son **blanco puro** `#FFFFFF`.
- **Títulos** 80px/800 (68/60 si son largos, siempre en una línea) con sombra de texto suave solo en azul.
- **Números**: «1 ·» en negrita del color de acento. **Nunca un círculo o fondo detrás de una cifra.**
- **Nada de texto rojo**: el rojo solo en la pastilla ⏸ PAUZEER y en frases tachadas de «Wat is fout?». Las etiquetas ⚠️ van en azul `#025DC7`.
- **Flechas** → y ↔ dibujadas en negrita del color del texto (Inter de Google Fonts no las trae: usar SVG).
- **Cierre** «👋 Tot ziens!» sin círculo decorativo (igual que la portada).
- **Correcciones**: etiqueta verde «✅ DE ANTWOORDEN · LAS RESPUESTAS» sobre el título, diapositiva blanca, tarjeta lateral oscura `#120081` «👀 ¡OJO!».
- **Ejercicios**: diapositiva azul, pastilla ⏸ PAUZEER DE VIDEO + español corto al lado, título con ✍️, tarjeta «🫵🏼 Nu jij!» en la columna izquierda.
- Contenido a ~24px bajo el título (`top:266px`); tarjeta lateral en `top:352px`.

## Encabezado y marcas de texto (decidido con Rida, dic 2026)
- **Encabezado = opción 1.** Arriba (`top:112px`) una etiqueta pequeña en MAYÚSCULAS espaciadas (24px/700, letter-spacing 3px, `#9AD8FF` en azul, `#025DC7` en blanco) con el **español del título**, o la pastilla ⏸ con el español al lado. Debajo, con 18px de aire, **el título en neerlandés solo**. **Nunca una frase debajo del título.**
- **Sin cambios de color dentro de una frase.** La palabra clave va en **negrita del mismo color**. Si hay que señalar una forma (p. ej. el adjetivo sin -e), negrita + **subrayado** de color (4px, separado 8px del texto).
- **Respuestas (NAKIJKEN)**: la respuesta en **negrita con subrayado verde `#17C85D`**. Sin pistas entre paréntesis en la corrección. Número «1 ·» en negrita, sin círculo.
- El español de tarjetas y filas, en gris suave (`#5A6A92` en blanco, `rgba(234,242,255,0.72)` en azul), un punto más pequeño que el neerlandés.

## Requisitos técnicos (para que Claude pueda montar el vídeo)
- Un solo archivo `.html`. Cada diapositiva es un `<section>` con un `<div>` de exactamente 1920×1080 dentro; todo con estilos en línea. Nada de JavaScript.
- Imágenes con `<img>` normales (nada de `image-slot` ni fondos CSS para fotos), con ruta relativa `assets/…` o incrustadas.
- **Resaltado**: cada elemento que el profe lee en voz alta lleva `data-hl="clave"` (minúsculas, sin espacios ni acentos):
  - tarjetas de vocabulario → la palabra (`data-hl="hoofd"`);
  - filas de una tabla o lista → la palabra clave (`data-hl="koorts"`);
  - objetivos → `obj1`, `obj2`, `obj3`;
  - frases de ejemplo → `ej1`, `ej2`…
  El vídeo ilumina ese elemento cuando el profe lo dice y atenúa los demás de la misma diapositiva.
- Referencia completa del formato: `lecciones/M7L1/Modulo 7 - Leccion 1 - Het lichaam en klachten.html`.
- **Portada**: panel blanco izquierdo 0–632 px a toda altura + línea #9AD8FF de 4px en x632. En el vídeo ese panel lo ocupa la cámara del profe.
- Nada importante pegado a los bordes: margen mínimo 60px.

## 5. Diseño — reglas fijas

### 5.1 Formato y base
- Lienzo **1920×1080**, un `<section>` por diapositiva con `data-label`, `data-screen-label` ("01", "02"…) y `data-speaker-notes` (nota en español para el profe: qué decir o hacer en esa diapositiva).
- Fuente **Inter** (Google Fonts, pesos 400-900). Todos los estilos **inline**.
- Texto mínimo **24px**.
- **Logo** `assets/nawar.png` arriba a la derecha en TODAS: `top:40px;right:60px;height:60px` (en portada y cierre: `top:44px;height:66px`).

### 5.2 Fondos — ritmo 3 azules / 2 blancas
- **Azul**: `radial-gradient(circle at 50% 50%, #025DC7 0%, #120081 100%)`, texto `#fff`.
- **Blanca**: `radial-gradient(circle at 50% 38%, #FBFCFF 0%, #E7EEFB 100%)`, texto `#120081`.
- Repetir bloques de 3 azules + 2 blancas (B B B W W B B B W W…). Portada, objetivos, resumen y cierre siempre azules. Un par ejercicio + corrección puede compartir color o ir en el cambio de bloque.

### 5.3 Paleta
| Uso | Color |
|---|---|
| Azul oscuro / tinta | `#120081` |
| Azul | `#025DC7` |
| Celeste (subtítulos sobre azul, tarjetas destacadas) | `#9AD8FF` |
| Texto claro sobre azul | `#EAF2FF` / `#C7D6FF` |
| Texto secundario sobre blanco | `#1B2A6B` |
| Borde de tarjeta blanca | `#CBD7F2` |
| Acierto / check / NAKIJKEN | `#17C85D` |
| Aviso / excepción / PAUZEER | `#ED4645` |

### 5.4 Portada — SIEMPRE igual
```html
<section data-label="Portada" data-screen-label="01" data-speaker-notes="Bienvenida. …">
  <div style="position:relative;width:1920px;height:1080px;background:radial-gradient(circle at 50% 50%, #025DC7 0%, #120081 100%);font-family:Inter,sans-serif;color:#fff;overflow:hidden;">
    <div style="position:absolute;right:-120px;bottom:-180px;width:560px;height:560px;border-radius:50%;background:rgba(255,255,255,0.04);"></div>
    <div style="position:absolute;left:0;top:0;width:632px;height:1080px;background:#fff;"></div>
    <div style="position:absolute;left:632px;top:0;width:4px;height:1080px;background:#9AD8FF;"></div>
    <div style="position:absolute;left:0;bottom:74px;width:632px;text-align:center;font-size:30px;font-weight:800;color:#120081;">Holandés Nawar</div>
    <img src="assets/nawar.png" alt="Nawar" style="position:absolute;top:44px;right:60px;height:66px;">
    <div style="position:absolute;left:732px;top:286px;width:1120px;">
      <div style="font-style:italic;font-size:30px;font-weight:700;letter-spacing:6px;color:#9AD8FF;">MODULE 6 · THUIS &amp; WONEN</div>
      <h1 style="margin:18px 0 0;font-size:118px;font-weight:900;letter-spacing:-3px;line-height:0.94;">TITEL</h1>
      <div style="margin-top:24px;font-size:44px;font-weight:600;color:#EAF2FF;">Lección N → Subtítulo en español</div>
      <div style="margin-top:16px;font-size:30px;font-weight:500;color:#9AD8FF;line-height:1.35;">Descripción corta de lo que se ve.</div>
      <div style="display:flex;align-items:center;gap:18px;margin-top:48px;">
        <span style="font-size:44px;">👨🏻‍💻</span>
        <span style="font-size:24px;font-weight:700;letter-spacing:2px;color:#fff;line-height:1.4;">SILENCIA EL MÓVIL, CIERRA PESTAÑAS<br>Y TOMA APUNTES</span>
      </div>
    </div>
  </div>
</section>
```
- El panel blanco izquierdo (632px) es para la cámara del profe en la portada.
- Si el título es largo, el h1 puede bajar a ~100px y partirse en 2 líneas (`top:270px`).

### 5.5 Diapositiva normal (con cámara)
- **Hueco de cámara** arriba a la izquierda, vacío y sin ninguna etiqueta:
  - azul: `left:64px;top:92px;width:412px;height:230px;border:1px solid rgba(255,255,255,0.10);border-radius:20px;background:rgba(255,255,255,0.05)`
  - blanca: igual, con `border:1px solid rgba(18,0,129,0.10);background:rgba(2,93,199,0.05)`
- **NUNCA** poner "CÁMARA DEL PROFE · 16:9" ni ningún texto bajo el hueco.
- **Columna izquierda** (debajo de la cámara, `left:64px;width:412px`, desde `top:352px` y/o `bottom:70px`): tarjetas de apoyo (¡OJO!, regla, imagen, Nu jij).
- **Contenido** a la derecha: `position:absolute;left:564px;top:104-130px;width:1296px`.
  - h1 68-80px/800, `letter-spacing:-1.5px`.
  - Subtítulo 30-32px/500: `#9AD8FF` sobre azul, `#025DC7` sobre blanco.
  - Bloque principal a `margin-top:34-54px`.

### 5.6 Diapositiva de práctica intensa
Tercio izquierdo blanco a toda altura (`left:0;width:640px;height:1080px;background:#fff`) + línea celeste de 4px en `left:640px`, y el contenido a la derecha.

### 5.7 Tarjetas
- **Sobre azul**: `background:linear-gradient(180deg,#203FAF,#202DA6);border:1.5px solid rgba(154,216,255,0.40);border-radius:20px;box-shadow:0 6px 18px rgba(0,0,0,0.16);padding:24px 26px`. Neerlandés en blanco 800, español en `#9AD8FF` o `#EAF2FF`.
- **Sobre blanco**: `background:#fff;border:2px solid #CBD7F2;border-radius:20px;box-shadow:0 6px 20px rgba(2,93,199,0.10);padding:24px 26px`. Neerlandés 38px/800 `#120081`, español 27px/600 `#025DC7`.
- **Destacada**: `background:#9AD8FF;border-radius:20px`, texto `#120081`.
- **Vocabulario**: cada tarjeta lleva su **emoji** como ancla visual (o la imagen del profe).
- **Objetivo**: tarjeta azul + check verde SVG de 40px:
  `<svg width="40" height="40" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="12" fill="#17C85D"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>`

### 5.8 Micro-títulos de bloque (24px/800, letter-spacing 1px, con emoji)
🎯 EL RETO · ⚠️ EXCEPCIONES · 👀 ¡OJO! / 👀 FÍJATE · 👂 LET OP · 🎙️ OEFENEN · 💬 EEN GESPREK · 💬 ZEG HET ZO · 💬 DE VRAAG · 🔊 UITSPRAAK
- Color `#025DC7` sobre blanco y `#9AD8FF` sobre azul; ⚠️ en `#ED4645`.

### 5.9 Pastillas de ejercicio
- Ejercicio: `<span style="display:inline-flex;align-items:center;gap:12px;background:#ED4645;color:#fff;font-size:24px;font-weight:700;letter-spacing:2px;border-radius:999px;padding:10px 24px;">⏸ PAUZEER DE VIDEO</span>`
- Corrección (siguiente diapositiva): igual, con `background:#17C85D` y el texto `NAKIJKEN · CORREGIR`.

### 5.10 Tarjeta "Nu jij!" (en las diapositivas de práctica, columna izquierda abajo)
```html
<div style="position:absolute;left:64px;bottom:70px;width:412px;background:#9AD8FF;border-radius:20px;padding:22px 26px;">
  <div style="font-size:38px;">🫵🏼</div>
  <div style="margin-top:6px;font-size:32px;font-weight:900;color:#120081;">Nu jij!</div>
  <div style="font-size:26px;font-weight:600;color:#1B2A6B;">Instrucción corta.</div>
</div>
```
(En una diapositiva blanca puede ser una tarjeta blanca con borde `#CBD7F2`.)

### 5.11 Diálogos en formato chat
- Empleado o profe a la **izquierda**: tarjeta blanca con borde `#CBD7F2` (o azul con borde), radio `22px 22px 22px 6px`.
- Cliente o alumno a la **derecha**: `#9AD8FF`, radio `22px 22px 6px 22px`.
- Dentro de cada burbuja: rol con emoji (24px/800 `#025DC7`) → frase en neerlandés (34px/800) → español (26px/600 `#1B2A6B`).
- En la columna izquierda, una tarjeta 💬 EEN GESPREK con los roles ("👩 ANNA vraagt / 🧑 DAVID antwoordt").

### 5.12 Imágenes
- Usar las imágenes del profe de la PPTX, en tarjeta blanca con `overflow:hidden` y `object-fit:contain`.
- Si falta una imagen, dejar un hueco con placeholder y avisar al usuario. **No dibujar** ilustraciones con SVG.

### 5.13 Cierre
Azul. Logo de 66px y los círculos decorativos. Bloque en `left:560px;top:320px`:
- h1 118px/900 `<span style="font-size:84px;">👋</span> Tot ziens!`
- "¡Hasta la próxima clase!" 48px/700 `#9AD8FF`
- Resumen de una frase de lo aprendido, 36px/500 `#EAF2FF`
- Pastilla `#9AD8FF` con `HUISWERK · …` (26px/800 `#120081`)

## 6. Contenido — reglas
- **Bilingüe siempre**: el neerlandés destacado (grande, en negrita) y el español más pequeño en color secundario.
- **Neerlandés real y natural** de nivel A1-A2. Nada de traducciones literales del español. En caso de duda, marcarlo para que lo revise el profe nativo.
- Español neutro, dirigido al alumno de "tú".
- Las notas de orador en español, cortas, describen qué hace el profe.
- Sin relleno: cada diapositiva enseña o practica algo.
- Respetar el orden y los ejercicios del profe; se puede mejorar la explicación y añadir ejemplos.

## 7. Qué NO hacer
- Texto bajo el hueco de cámara ("CÁMARA DEL PROFE…").
- Alternar azul/blanca una a una (el ritmo es 3/2).
- Texto de menos de 24px.
- Quitar los emojis de vocabulario y micro-títulos (son "vida visual").
- Inventar colores fuera de la paleta.
- Que una palabra con borde o pastilla no quede centrada: usa `display:inline-flex;align-items:center;justify-content:center`.
- Contenido que se salga de 1920×1080 o que pise el logo o el hueco de cámara.

## 8. Checklist antes de entregar
- [ ] Portada idéntica al patrón 5.4 (módulo, título, Lección N → subtítulo, descripción, línea 👨🏻‍💻).
- [ ] Logo en todas las diapositivas.
- [ ] Ritmo 3 azules / 2 blancas.
- [ ] Hueco de cámara vacío en todas (menos portada y cierre).
- [ ] Cada ejercicio ⏸ tiene su NAKIJKEN.
- [ ] Nu jij! en las de práctica; emojis en vocabulario y micro-títulos.
- [ ] Todo bilingüe; neerlandés natural.
- [ ] Nada se sale ni se solapa; texto ≥ 24px.
- [ ] `data-screen-label` correlativo y una nota de orador en cada diapositiva.
- [ ] Cierre 👋 Tot ziens! + resumen + huiswerk.

