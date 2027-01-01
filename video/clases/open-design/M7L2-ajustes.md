# M7 L2 «Ik heb pijn»: ajustes para Open Design

Pega esto en el proyecto de M7 L2 en Open Design, con el deck abierto. Sale de revisar el deck contra el vídeo de Margreet y contra el sistema de diseño. Antes de exportar, cambia tú la foto de la cabeza (punto 1).

---

> Ajusta el deck de M7 L2 «Ik heb pijn» con estos cambios. No toques nada más del diseño ni del contenido.
>
> **Imprescindible**
> 1. **Foto de «hoofd» (diapositivas 5, 6, 13 y 14):** tiene la marca de agua «dreamstime» encima de la mejilla. Pon en las cuatro una foto sin marca de agua, a ser posible de una persona con la mano en la sien (dolor de cabeza). La que te paso: [adjunta una foto].
> 2. **Portada:** «Lección 2 → Cómo decir que te duele algo» se parte en dos líneas. Cámbialo a «Lección 2 → Decir qué te duele», que cabe en una sola, sin cambiar el tamaño.
> 3. **Diapositiva 15 (ejercicio «Welke foto's passen?»):** quita la barra vertical que separa las 4 primeras fotos de las 2 últimas, porque delata la respuesta. Las 6 fotos en una rejilla de 6 columnas iguales, en el mismo orden.
> 4. **Resaltados que salen partidos:**
>    - Diapositivas 7 y 19: el `data-hl="nota"` está en un `<span>` dentro del texto. Pásalo al `div` de la tarjeta lateral entera y quita el del `span`.
>    - Diapositivas 13 y 15: `data-hl="dokter"` y `data-hl="patient"` están en la fila completa. Pásalos a la burbuja del diálogo.
>    - Diapositiva 11: envuelve la etiqueta «MEERVOUD · PLURAL» y sus dos filas (ogen, longen) en un `div` con `data-hl="plural"`, y quita los `data-hl` de dentro (nunca `data-hl` anidados).
>    - Diapositiva 10: quita los `data-hl` de los `<strong>` «ik» y «mijn» y pon un solo `data-hl="regla"` en la tarjeta celeste.
>
> **Correcciones de estilo (según el sistema de diseño)**
> 5. **Respuestas de Nakijken** (diapositivas 4, 6, 9, 14, 16, 18 y 19): subrayado **verde #17C85D**, no azul. En la 19, «doen» va subrayado en rojo: también en verde.
> 6. **Tarjeta lateral de las correcciones** (4, 6, 9, 14, 16, 18 y 19): tarjeta oscura, como en M6 L4, con fondo #120081, sin borde, micro-título #9AD8FF 24px/800 y texto blanco 26px/500.
> 7. **Sin cambios de color dentro de una frase:**
>    - Diapositiva 7: la parte del cuerpo (been, arm, voet, hart, maag, hoofd) va en blanco 800, no en celeste. La frase va en 600.
>    - Diapositiva 10: «Ik» y «mijn» en blanco 800 con subrayado #9AD8FF.
> 8. **Huecos de los ejercicios** (3, 5 y 8): los «……» caen solos en otra línea. Sustitúyelos por una línea de respuesta debajo de la frase (un `div` de 180px con borde inferior de 3px #9AD8FF). En la 5, frase a 26px para que quepa en una línea.
> 9. **Fotos más grandes:** las rejillas acaban muy arriba y dejan medio vacío abajo. Sube la altura de las fotos para que las tarjetas acaben entre y≈900 y y≈1000, sin pasar de 1020: 3, 4, 5, 6, 8, 9, 13, 17, 18 y 19.
> 10. **Textos pequeños:** nada por debajo de 24px.
>     - Etiquetas de bloque a 24px/800 con emoji: «👤 ENKELVOUD · SINGULAR», «👥 MEERVOUD · PLURAL», «🔤 TRADUCCIÓN LITERAL», «💡 RECUERDA» (diapositivas 10, 11 y 17).
>     - Diapositiva 13 y 15: rol del diálogo a 24px/800 y frase a 34px.
>     - Diapositiva 12: «(lit. …)» a 24px.
>     - Diapositiva 17: título a 60px.
> 11. **Diapositiva 12:** quita el emoji 🩺 del título (casi no se ve sobre el azul y desplaza el título).
>
> **Textos**
> 12. **Diapositiva 4, nota lateral:** «Normalmente se usa *aan* con partes del cuerpo que se ven: el hombro, la rodilla, el tobillo.»
> 13. **Diapositiva 14, subtítulo:** «La respuesta correcta», porque solo hay una.
> 14. **Diapositivas 18 y 19, subtítulo:** «Algunas respuestas correctas».
> 15. **Diapositiva 16:** «✗ niet correct» se parte en dos líneas. Cámbialo por «✗ fout» y sube la opacidad de esas dos tarjetas a 0,7.
> 16. **Diapositiva 20:** añade `data-hl="repasa"` a la tarjeta «No olvides repasar lo aprendido y practicar más» (Margreet lo dice). Haz que los recuadros de «Goed gedaan!» (20) y «Doei! ¡Chao!» (21) se ciñan al texto: `display:inline-flex; width:fit-content; border-radius:16px; padding:4px 14px`.
> 17. **Diapositiva 21 (cierre):** debajo de «¡Hasta la próxima clase!», como en M6 L4: «Ya sabes decir qué te duele: **Ik heb pijn in mijn buik!**»
>
> **Opcional**
> 18. **Diapositiva 11:** fórmula «mijn + parte del cuerpo + doet / doen pijn». Añade en la tarjeta lateral una línea con `data-hl="sinme"`: «*Mijn* ya dice de quién es: no hace falta “me”.»
> 19. **Diapositiva 17:** `data-hl="preguntas"` en el título «Waar heb je last van? Waar heb je pijn?».
> 20. **Diapositiva 9:** que las tres tarjetas acaben a la misma altura (`align-items: stretch`).

---

Exporta el HTML y pásamelo; lo vuelvo a revisar y monto el vídeo.
