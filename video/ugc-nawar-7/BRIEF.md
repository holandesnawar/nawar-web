# Anuncio UGC #7 «Propósito de año nuevo» (vídeo A de la grabación «Este año puede ser el tuyo»)

Gancho: «Si este año te has propuesto aprender neerlandés, escucha esto.» Se publica hacia el 1 de enero de 2027.
De la misma grabación sale el B (`../ugc-nawar-8`): tienen que parecer anuncios distintos (otro stock, otra música, otros gráficos, otras tomas) y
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

## Guion plano a plano (58,1 s)

| Tiempo | Voz | Imagen y letra |
|---|---|---|
| 0,0–3,8 | «Si este año te has propuesto aprender neerlandés, escucha esto.» | Ella + zoom de apertura. Lista desde el primer fotograma: Ir al gimnasio / Ahorrar más / **Aprender neerlandés** (en blanco desde el principio, las otras dos apagadas; la línea corre con sus palabras) |
| 3,8–6,0 | «Ya hiciste lo más difícil: dejar tu país» | Dos adultos entran con las maletas en un piso vacío. Limpio |
| 6,0–8,6 | «y empezar desde cero sin tu familia.» | Videollamada con alguien de la familia, sobre sus manos. Limpio |
| 8,6–12,4 | «Comparado con eso, el neerlandés está mucho más cerca de lo que crees.» | Ella, limpia |
| 12,4–19,7 | «A muchos les cuesta porque intentan aprenderlo a través del inglés, que es como si estuvieras aprendiendo dos idiomas a la vez.» | Ella, dos encuadres: **corte en 16,5, justo antes de «que es como si…»** (la letra sigue en su sitio). Empieza limpia; en «intentan aprenderlo» entra Español «Tengo hambre.» → Inglés «I’m hungry.» → Neerlandés «Ik heb honger.»: una sola línea que serpentea y tiene que rodear la fila del inglés para llegar |
| 19,7–23,7 | «Pero si te explican en español, todo empieza a tener mucho más sentido.» | Corte propio de la grabación, otro encuadre. El inglés desaparece, el neerlandés sube junto al español y basta **una** línea recta |
| 23,7–28,7 | «Y un día te pasa algo pequeño que lo cambia todo. Empiezas a hablar neerlandés» | Ella, limpia (entran bajo y batería) |
| 28,7–29,8 | «en la panadería» | El pan y la bolsa. Limpio |
| 29,8–32,7 | «con tu vecina y te contestan en neerlandés.» | Dos mujeres en el mostrador. Tú «Mag ik een bruin brood?» / Ellos «Anders nog iets?» (en «te contestan») |
| 32,7–33,7 | «Ese día por fin» | Ella, limpia: su sonrisa, a cámara |
| 33,7–35,8 | «sientes que vives aquí de verdad.» | Dos amigos pasean del brazo, muertos de risa. Limpio |
| 35,8–41,8 | «Nosotros te acompañamos hasta que ese día llegue con un equipo de expertos nativos que hablan tu idioma.» | Ella, limpia; cambia el encuadre en «Nosotros» (corte propio de la grabación) y en «con un equipo» |
| 41,8–45,1 | «Lecciones grabadas para que estudies cuando tú puedas,» | Una lección real de la academia en la tableta. Titular «Lecciones / grabadas», fuera en «cuando tú puedas» |
| 45,1–46,3 | «clases en directo» | Una alumna saluda a la pantalla. «Clases / en directo» |
| 46,3–49,7 | «y grupos de conversaciones para que pierdas el miedo a hablar.» | Grupo de adultos. «Grupos de / conversación», fuera en «pierdas el miedo» |
| 49,7–51,6 | «Este año puede ser tuyo.» | Ella, su sonrisa más grande. Titular «2027 / puede ser tuyo.», fuera antes del CTA |
| 51,6–58,1 | «Si estás listo para comenzar, haz clic en el botón de abajo, rellena un formulario y alguien de nuestro equipo te contactará.» | CTA: solo ella, subtítulos y botón |

## Decisiones de montaje

- **Gancho: toma 1 de 3.** Sonrisa, ojos a cámara y los dos índices arriba en el primer fotograma. La 2 empieza con los ojos cerrados; en la 3 una mano queda cortada por el borde.
- **«Ya hiciste…»: toma 2** (la de «sin tu familia»). **Producto: 2.ª toma** (sin contar con los dedos), toda bajo stock. Ella dice «grupos de conversaciones»; en pantalla va «Grupos de conversación».
- **«Este año puede ser tuyo» y CTA: 1.ª toma**, una sola grabación: no deja pausa entre las dos frases.
- **Pausas.** Las de más de 0,6 s entre frases se quedan en 0,3–0,45 s, siempre cortando en silencio; las suyas dentro de una frase no se tocan.
- **La grabación repite cinco fotogramas** (1, 405, 2290, 2954 y 3013 de la toma): `prep_media.py` los cambia por uno intermedio. No se añade ni se quita ninguno, así que los labios no se mueven.
- **La voz** venía a niveles distintos (hasta 7 dB entre «Y un día…» y «Este año puede ser tuyo»): cada tramo se corrige y todos quedan dentro de 1,2 dB.
- «Nosotros» suena 2 fotogramas antes del corte propio de la grabación (2289): el encuadre cambia justo en ese corte.
- **Encuadres.** Todos los suyos van anclados arriba y a partir de ×1,05: el techo queda libre para la letra (siempre 60 px o más por encima del pelo) y el colgante dorado, que a tamaño natural cae justo detrás de los subtítulos, queda por debajo.
- **«Tengo hambre» en vez del café.** Con «I’d like a coffee / Ik wil graag een koffie» el inglés se parecía más al neerlandés que el español y la pantalla le llevaba la
  contraria. En «tengo hambre / ik heb honger» los dos *tienen* hambre y solo el inglés se sale («I’m hungry»): al quitarlo se ve lo que ella dice. La frase no sale en 5, 6 ni 8.
- **CTA a ×1,13**, un paso adelante desde el ×1,05 de «Este año puede ser tuyo»: en «haz clic» el colgante queda detrás del botón, no apretado entre el subtítulo y el botón.
- **Los tres del producto son titulares de dos líneas, no filas:** a 1,3 s por plano es lo que da tiempo a leer, y así no se parecen a la lista del vídeo B.
- **Panadería.** Mixkit no tiene con licencia libre a nadie hablando con un panadero: el corte del pan al mostrador hace la panadería. A quien atiende no se le ve.
- **v2, segundo 18.** De 12,4 a 19,7 había un solo encuadre (7,2 s). Ahora corta en 16,5: de ×1,05 a ×1,18 y ella unos 115 px más a la izquierda, para que se lea como otro plano y no como
  un zoom. Las filas y la línea no se mueven; el pelo queda a 60 px de la tercera. «Comparado con eso…» pasa a ×1,14 para que los encuadres seguidos sean siempre distintos.
- **v2, segundo 36.** Eran 9 s de ella. Ahora 1 s de ella, el clip hasta el corte propio de la grabación (35,83) y dos encuadres de menos de 3 s (×1,05 y, en «con un equipo», ×1,18 a la izquierda).
- **«Vives aquí de verdad»: amigos riendo (42730), no Holanda.** El primer clip era París y se notaba. Los de Holanda de Mixkit (10985, 25131, 21296 en el parque con bicis, 14047 en bici por
  la calle) son «Restricted», solo uso personal; el único libre (4015, canal de Ámsterdam) es un time-lapse sin gente con los colores quemados. Este no dice qué país es: árboles, camisas de
  cuadros y risa de verdad. En el original son cuatro; el recorte coge a dos, con las dos caras enteras, y deja fuera al que lleva una marca en la camisa.
- **Videollamada:** desde el segundo 9,3 del original, cuando el nombre, el reloj y los botones de la aplicación ya se han ido; la chapa roja que quedaba se borra fotograma a fotograma.
- **Grupo:** el plano acaba con ella tranquila, antes del gesto serio que hacía justo antes de «Este año puede ser tuyo».
