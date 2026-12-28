# Anuncio UGC #8 «No es para mí» (vídeo B de la grabación «Este año puede ser el tuyo»)

Gancho: «Si alguna vez has pensado que el neerlandés no es para ti, escucha esto.» Se publica hacia el 1 de enero de 2027.
De la misma grabación sale el A (`../ugc-nawar-7`): tienen que parecer anuncios distintos (otro stock, otra música, otros gráficos, otras tomas) y
no repetir nada de `ugc-nawar-5` ni `ugc-nawar-6`.

## Reglas del cliente (todas en vigor)

- Zoom de apertura: el de siempre (`tools/open_zoom.py`), nada más.
- Subtítulos siempre, siempre blancos; las palabras destacadas en MAYÚSCULAS.
- CTA: solo ella, los subtítulos y el botón celeste «Haz clic en el botón», que entra justo antes de «haz clic». Sin difuminados ni logo.
- Nada congelado, repetido ni a tirones; ningún fotograma suelto tras un corte.
- Gráficos: solo letra y línea celeste fina. Ni tarjetas, ni burbujas, ni iconos, ni emojis, ni naranja, ni rebotes, ni sonidos de juguete, ni fondos de color a pantalla completa.
- Música muy por debajo de la voz (−41 LUFS en la parte tranquila desde la v2).
- Titular de dos líneas: la segunda entra como mucho 0,35 s después de la primera.
- Neerlandés correcto y natural; una etiqueta pequeña dice quién habla.
- El stock enseña literalmente lo que ella nombra: adultos, vida real, sin rótulos legibles en otro idioma ni marcas.

## Guion plano a plano (58,5 s)

| Tiempo | Voz | Imagen y letra |
|---|---|---|
| 0,0–4,7 | «Si alguna vez has pensado que el neerlandés no es para ti, escucha esto.» | Ella + zoom de apertura. Titular de cita desde el primer fotograma: «“El neerlandés / no es para mí.”»; se va antes de «escucha esto» |
| 4,7–6,8 | «Ya hiciste lo más difícil: dejar tu país» | Ella. Titular «Lo más difícil / ya lo hiciste.» (la 2.ª línea, 0,33 s después) |
| 6,8–8,1 | «y empezar de cero» | Un hombre solo entre cajas de mudanza |
| 8,1–9,4 | «sin tus seres queridos.» | El abrazo de despedida, quieto, los ojos cerrados (algo ralentizado) |
| 9,4–13,2 | «Comparado con eso, el neerlandés está mucho más cerca de lo que crees.» | Ella, limpia |
| 13,2–15,1 | «A muchos les cuesta porque intentan» | Estudia en una biblioteca, la cabeza en la mano. Sin gráfico |
| 15,1–17,2 | «aprenderlo a través del inglés,» | Otra persona, cansada, se frota las sienes. Sin gráfico |
| 17,2–20,5 | «que es como si estuvieras aprendiendo dos idiomas a la vez.» | Ella, limpia |
| 20,5–24,5 | «Pero si te explican en español, todo empieza a tener mucho más sentido.» | Ella (corte propio de la grabación). En «en español»: titular «En español, / se entiende.» |
| 24,5–27,8 | «Y un día te pasa algo pequeño que lo cambia todo.» | Ella, limpia |
| 27,8–28,9 | «Empiezas a hablar» | La puerta ya abriéndose: la vecina, sonriendo. Limpio |
| 28,9–30,6 | «neerlandés en la panadería» | Ella, limpia |
| 30,6–33,5 | «con tu vecina y te contestan en neerlandés.» | La misma vecina, en el sofá, charlando. Tú «Blijf je eten?» («¿Te quedas a comer?») / Vecina «Ja, gezellig!» («¡Sí, qué bien!») |
| 33,5–36,6 | «Ese día por fin sientes que vives aquí de verdad.» | Un café en el balcón, casas de ladrillo. Limpio |
| 36,6–39,6 | «Nosotros te acompañamos hasta que ese día llegue» | Ella, limpia |
| 39,6–41,2 | «con un equipo de expertos nativos» | Un profesor de la academia, en su propia lección (Module 5 · Les 5). Limpio |
| 41,2–42,6 | «que hablan tu idioma.» | Una profesora, sonriendo (Module 6 · Les 4). Limpio |
| 42,6–50,4 | «Lecciones grabadas para estudiar cuando tú puedas, clases en directo y grupos de conversación para que pierdas el miedo a hablar neerlandés.» | Ella cuenta 1, 2, 3 con los dedos. Lista: Lecciones grabadas / Clases en directo / Grupos de conversación; la línea baja con la voz. Limpio de 48,3 a 49,5 |
| 49,5–52,0 | «neerlandés. Este año puede ser tuyo.» | Titular «El neerlandés / sí es para ti.»: le da la vuelta al gancho; entra con su «neerlandés» y sigue sobre el corte a «Este año…» |
| 52,0–58,5 | «Si estás listo para comenzar, haz clic en el botón de abajo, rellena el formulario y una persona de nuestro equipo te atenderá.» | CTA: solo ella, subtítulos y botón (entra en 53,3) |

## Decisiones de montaje

- **Gancho: toma 1 de 3.** Es la única en la que la cara dice la frase (cejas arriba, mueca, la mano plana en «no es para ti»); la 2 y la 3 sonríen y se parecerían al anuncio A. Reserva: la 3, limpia desde el fotograma 691.
- **«Ya hiciste…»: toma 3** (la de «sin tus seres queridos»). **Producto: 1.ª toma**, en la que cuenta con los dedos; el corte propio 2600 (de dos dedos a tres) se queda como cambio de encuadre.
- **«Este año puede ser tuyo» y CTA: 2.ª toma**, una sola grabación.
- **Pausas.** Las de más de 0,6 s entre frases se quedan en 0,3–0,45 s, siempre cortando en silencio; las suyas dentro de una frase no se tocan.
- **La grabación repite cinco fotogramas** (1, 405, 2290, 2954 y 3013 de la toma): `prep_media.py` los cambia por uno intermedio. No se añade ni se quita ninguno, así que los labios no se mueven.
- **La voz** venía a niveles distintos (hasta 7 dB entre «Y un día…» y «Este año puede ser tuyo»): cada tramo se corrige y todos quedan dentro de 1,2 dB.
- «Nosotros» suena 2 fotogramas antes del corte propio de la grabación (2289): el plano de «ese día…» dura hasta ese corte.
- **El titular de cierre entra 0,9 s antes de «Este año puede ser tuyo».** La frase dura 1,5 s: solo encima de ella no daba tiempo a leer seis palabras.
- **«En español, / se entiende.»** en vez de «Explicado en español, / se entiende.»: la frase larga no cabe en una línea al tamaño del sistema.
- **Lo de la vecina se dice en el sofá.** «Goedemorgen, buurvrouw!» es un saludo de puerta o de calle; en ese plano ya están sentadas charlando. «Blijf je eten?» / «Ja, gezellig!» sale de la escena (llega y se queda). Falta que un nativo confirme las dos frases.
- **Los dos profesores son de verdad**: Module 5 · Les 5 y Module 6 · Les 4. **Pendiente: el sí del cliente a usar esas dos caras en un anuncio de pago; sin él no se publica.** Entran con «con un equipo», no antes. La del Module 8 · Les 3 se quitó: ampliada 2,7 veces no aguantaba a pantalla completa. Plan B si dice que no: ella hasta «expertos nativos» y el clip 50117 de Mixkit (un hombre con gafas explicando) en «que hablan tu idioma»; el 4868 no, una mujer de pie en la calle no se lee como profesora.
- **Fecha de caducidad.** En el mueble de detrás se ven un plato de Papá Noel y una vela roja: bien hacia el 1 de enero, raro si el anuncio corre semanas.
