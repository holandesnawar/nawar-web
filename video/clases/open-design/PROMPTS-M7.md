# Módulo 7: prompts para Open Design (L2–L6)

Todo lo que necesitas para hacer en Open Design los decks de M7 L2–L6. Cada bloque sale del vídeo de Margreet (transcrito y revisado), así que el deck sigue lo que ella dice, en su orden, con sus errores ya corregidos.

## Cómo usarlo (una vez por lección)

1. Open Design → **proyecto nuevo** → sistema de diseño **«Holandés Nawar — Lecciones»**. Si no lo tienes al día, antes vuelve a pegar `open-design/DESIGN.md` (lleva las reglas nuevas de los emojis).
2. Adjunta la **PPTX de Margreet** de esa lección. Si quieres, añade como ejemplo el HTML de una lección ya aprobada (por ejemplo, M6 L4).
3. Pega el **prompt común** de abajo y, debajo, el **bloque de la lección**. Ese bloque manda sobre la PPTX: si la PPTX trae algo que Margreet no dice en el vídeo, se quita.
4. Revisa el deck con la lista final y **Exportar → HTML**. Pásamelo y monto el vídeo.

---

## Prompt común (pégalo siempre)

> Crea la presentación de la lección grabada que te indico abajo a partir de la PPTX de la profe que te adjunto, siguiendo al pie de la letra el sistema de diseño «Holandés Nawar — Lecciones».
>
> - **Contenido:** sigue el bloque de la lección de abajo, que dice qué diapositivas hacer, en qué orden y con qué texto. Manda sobre la PPTX. No añadas ejercicios, ejemplos ni diapositivas que no estén en el bloque. Usa las imágenes de la PPTX (ppt/media).
> - **Siempre:** portada §5.4, «Wat ga je leren?», «Wat heb je geleerd?» y el cierre «👋 Tot ziens!». Hueco de cámara vacío arriba a la izquierda en todas, menos la portada y el cierre. Ritmo 3 azules / 2 blancas.
> - **Bilingüe:** neerlandés y, debajo, el español natural y de «tú» que pone el bloque (no traduzcas palabra por palabra).
> - **`data-hl="clave"`** en cada tarjeta, fila, objetivo, ejemplo o respuesta que el bloque marca con [hl: …]. Claves cortas, en minúsculas y sin repetir dentro de la diapositiva.
> - **Ejercicios:** la diapositiva del ejercicio **sin las respuestas**. Las respuestas van en otra diapositiva «Nakijken», con un `data-hl` por respuesta. Pon la píldora «Pauzeer de video» solo donde el bloque lo diga (cuando la profe pide pausa).
> - **Fotos:** cada foto debe corresponder a la frase que lleva debajo (quién, qué hace, qué objeto), en el orden en que la profe las corrige. Que el encuadre deje ver lo que importa: `object-fit: contain` si hace falta, nunca recortar el objeto.
> - **Emojis:** el emoji de los micro-títulos de las tarjetas (✅ NORMAAL, 👂…) va en su propio `<span style="margin-right:10px">` o como imagen, nunca pegado al texto en mayúsculas.
> - **Filas con texto y palabras destacadas:** si una fila es `display:flex`, mete todo el texto que va detrás del número en **un solo** `<span>`. Si no, se pierden los espacios («Het huis islelijk»).
> - Un solo archivo HTML, una `<section>` de 1920×1080 por diapositiva, estilos en línea, sin JavaScript. Nombre del archivo: el que pone el bloque.
> - Antes de terminar, repasa el checklist §8 del sistema de diseño y la lista «Antes de exportar» de abajo.

---

## M7 L2 · Ik heb pijn

**Archivo**: Modulo 7 - Leccion 2 - Ik heb pijn.html

### Diapositivas, en el orden en que habla Margreet

1. **Portada** · «Ik heb pijn» · Módulo 7 · Les 2 · subtítulo: «Cómo decir que te duele algo».
2. **Objetivos** · «Wat ga je leren?» · (1) «Entender y usar frases como "Ik heb pijn aan/in…", "Ik heb last van…" y "Mijn… doet/doen pijn".» (2) «Entender expresiones breves sobre molestias físicas e indicar dónde te duele con frases sencillas.» [hl: obj1, obj2]
3. **Ejercicio ⏸** · «Herhaling: Ik heb pijn aan mijn…» · cabecera: «Repaso de la clase anterior. Termina la frase con la parte del cuerpo de la foto.» · 3 fotos (schouder, knie, enkel) con la palabra oculta. Sin respuestas.
4. **Nakijken** · «Ik heb pijn aan mijn…» · «Ik heb pijn aan mijn schouder» — hombro · «Ik heb pijn aan mijn knie» — rodilla · «Ik heb pijn aan mijn enkel» — tobillo. [hl: schouder, knie, enkel]
5. **Ejercicio ⏸** · «Herhaling: Ik heb pijn in mijn…» · cabecera: «Termina la frase cuatro veces.» · 4 fotos (hoofd, rug, buik, longen), palabra oculta. Sin respuestas.
6. **Nakijken** · «Ik heb pijn in mijn…» · «Ik heb pijn in mijn hoofd» — cabeza · «… rug» — espalda · «… buik» — barriga · «… longen» — pulmones. [hl: hoofd, rug, buik, longen]
7. **Explicación (2 columnas)** · «Pijn aan of pijn in?» · intro: «La expresión "pijn hebben" lleva dos preposiciones: aan e in.» · Columna **pijn aan**: «Normalmente: dolor en una extremidad o en algo que se ve (p. ej. una herida).» Ejemplos: «Ik heb pijn aan mijn been / arm / voet.» (glosa pequeña: pierna, brazo, pie) · Columna **pijn in**: «Se suele usar para un órgano o algo interno que otra persona no ve.» Ejemplos: «Ik heb pijn in mijn hart / maag / hoofd.» (glosa pequeña: corazón, estómago, cabeza) · nota abajo: «Los holandeses no son muy estrictos con esta regla: te van a entender igual.» [hl: aan, been, arm, voet, in, hart, maag, hoofd, nota]
8. **Ejercicio ⏸** · «Ik heb last van mijn…» · cabecera: «"Ik heb last van…" también indica dolor, pero se traduce más bien por "me molesta…". Termina la frase con la parte del cuerpo.» · 3 fotos (oog, kies, teen), palabra oculta. [hl: uitleg]
9. **Nakijken** · «Ik heb last van mijn…» · «Ik heb last van mijn oog» — ojo · «… kies» — muela · «… teen» — dedo del pie. [hl: oog, kies, teen]
10. **Explicación** · «Ik … mijn …» · Las tres frases: «Ik heb pijn aan mijn…», «Ik heb pijn in mijn…», «Ik heb last van mijn…» · regla: «En cada frase usas el sujeto **ik** y el posesivo **mijn**. En español no se usa el posesivo: "me duele **la** pierna".» (ik y mijn resaltados) · «Traducción literal»: «Ik heb pijn aan mijn been.» → «(lit.) Yo tengo dolor a mi pierna.» · «Hij heeft last van zijn rug.» → «(lit.) Él tiene molestias de su espalda.» [hl: aan, in, last, ik, mijn, lit1, lit2]
11. **Tabla** · «Mijn … doet / doen pijn» · regla: «Se parece al español "me duele la cabeza": la parte del cuerpo es el sujeto. **mijn + parte del cuerpo + doet pijn**.» · Fila enkelvoud (**doet** resaltado): «Mijn hoofd doet pijn.» — Me duele la cabeza. · «Mijn schouder doet pijn.» — Me duele el hombro. · Fila meervoud (**doen** resaltado): «Si el sujeto es plural: doen pijn.» «Mijn ogen doen pijn.» — Me duelen los ojos. · «Mijn longen doen pijn.» — Me duelen los pulmones. · nota pequeña opcional: «lit. "mi cabeza hace dolor"». [hl: estructura, hoofd, schouder, plural, ogen, longen]
12. **Explicación** · «Bij de dokter» · «Waar heb je pijn?» — ¿Qué te duele? (lit. ¿Dónde tienes dolor?) · «Waar heb je last van?» — ¿Qué te molesta? / ¿Qué te pasa? · nota pequeña: «En "Waar heb je last van?", waar… van = ¿de qué?, no "¿dónde?".» [hl: pijn, last]
13. **Ejercicio ⏸** · «Welke foto past?» · instrucción: «El médico pregunta y el paciente responde. ¿Qué foto corresponde a la respuesta?» · Dokter: «Waar heb je last van? Waar heb je pijn?» · Patiënt: «Ik ben misselijk. Ik heb pijn in mijn buik. Ik heb last van mijn darmen en mijn maag doet pijn.» · fotos de la PPTX (una correcta: buik). Sin marcar la correcta. [hl: dokter, patient]
14. **Nakijken** · «Welke foto past?» · foto **buik** resaltada (las demás atenuadas) · «Ik ben misselijk» = tengo náuseas · «de darmen» = los intestinos · «de maag» = el estómago. [hl: buik, misselijk, darmen, maag]
15. **Ejercicio ⏸** · «Welke foto's passen?» · instrucción: «Esta vez hay varias fotos correctas. ¿Puedes encontrarlas todas?» · Dokter: «Waar heb je last van? Waar heb je pijn?» · Patiënt: «Ik ben verkouden. Ik heb last van mijn keel en pijn in mijn borst, want ik moet hoesten. Ik heb pijn aan mijn neus en ik moet veel niezen. Mijn oren doen ook pijn.» · 6 fotos: keel, borst, neus, oren + knie y rug **a la derecha**. Sin marcar. [hl: dokter, patient]
16. **Nakijken** · «Welke foto's passen?» · «Goed gedaan!» · correctas: de keel, de borst, de neus, de oren · las de la derecha (knie, rug) atenuadas con «✗ niet correct». · glosas pequeñas opcionales: verkouden = resfriado/a, hoesten = toser, niezen = estornudar. [hl: keel, borst, neus, oren, fout]
17. **Ejercicio ⏸** · «Waar heb je last van? Waar heb je pijn?» · «Escribe o di una frase por foto. Pausa el vídeo.» · 5 fotos en este orden: knie, maag, pols (rótulo «enkelvoud») | voeten, spieren (rótulo «meervoud») · a la derecha, recuadro recordatorio: «Ik heb pijn aan mijn… / Ik heb pijn in mijn… / Ik heb last van mijn… / Mijn … doet/doen pijn». Sin respuestas. [hl: enkelvoud, meervoud, recordatorio]
18. **Nakijken (enkelvoud)** · cada foto con sus 3 frases: knie (rodilla): «Ik heb pijn aan mijn knie. Ik heb last van mijn knie. Mijn knie doet pijn.» · maag (estómago): «Ik heb pijn in mijn maag. Ik heb last van mijn maag. Mijn maag doet pijn.» · pols (muñeca): «Ik heb pijn aan mijn pols. Ik heb last van mijn pols. Mijn pols doet pijn.» [hl: knie, maag, pols]
19. **Nakijken (meervoud)** · nota: «En plural: doen pijn, no doet pijn.» · voeten (pies): «Ik heb pijn aan mijn voeten. Ik heb last van mijn voeten. Mijn voeten doen pijn.» · spieren (músculos): «Ik heb pijn in mijn spieren. Ik heb last van mijn spieren. Mijn spieren doen pijn.» (doen resaltado) [hl: nota, voeten, spieren]
20. **Resumen** · «Wat heb je geleerd?» · arriba: «Goed gedaan!» · (1) «Has aprendido a entender y usar frases como "Ik heb pijn aan/in…", "Ik heb last van…" y "Mijn… doet/doen pijn".» (2) «Has entendido expresiones breves sobre molestias físicas y has indicado dónde te duele con frases sencillas.» · pie: «No olvides repasar lo aprendido y practicar más.» [hl: goed, obj1, obj2]
21. **Cierre** · «👋 Tot ziens!» · *Doei!*: ¡Chao! [hl: doei]

Si la PPTX trae diapositivas, ejercicios, palabras o fotos que ella no dice (p. ej. compuestos tipo hoofdpijn/buikpijn, más ejemplos o más preguntas), quítalos. Si las respuestas del ejercicio 3 vienen en una sola diapositiva en la PPTX, sepáralas en enkelvoud y meervoud como arriba.

### Corrige al escribirlo

- Ella dice «ik ben misselijk = está mareado» → en el deck: «Ik ben misselijk = tengo náuseas» («mareado» es duizelig).
- Ella dice «Mi cabeza duele», «Mi hombro duele», «Mis ojos duelen», «Mis pulmones duelen» → en el deck: «Me duele la cabeza / el hombro», «Me duelen los ojos / los pulmones» (como mucho, «lit.» en pequeño).
- Ella dice «el verbo "pijn hebben"» → en el deck: «la expresión "pijn hebben"».
- Ella da la regla aan = extremidad / visible, in = órgano / interno → en el deck, siempre con «normalmente» / «se suele» y la nota «los holandeses no son estrictos»; nunca como regla absoluta (los nativos dicen mucho «pijn in mijn rug / arm / knie»).
- Ella dice «mijn doet/doen pijn» (resumen) → en el deck: «Mijn… doet/doen pijn».
- Ella dice «nos vemos en otra les» → no se escribe; el cierre es «👋 Tot ziens!».
- Español oral, si se escribe algo parecido: «a qué se refiere la imagen» → «a la que se refiere la imagen»; «se traduce más bien a» → «se traduce más bien por»; «literalmente traducido a» → «traducido literalmente como»; «En el español… / En el holandés…» → «En español… / En holandés…»; «Las primeras tres son en singular» → «Las tres primeras están en singular»; «dos diferentes preposiciones» → «dos preposiciones diferentes»; «No son correctas estas fotos a la derecha» → «Las fotos de la derecha no son correctas».
- No traduzcas «Waar heb je last van?» como «¿Dónde tienes molestia?»: es «¿Qué te molesta? / ¿Qué te pasa?».

### Imágenes

- Usa la foto de la PPTX (o la de M7 L1 si es la misma parte del cuerpo). Cada foto debe mostrar exactamente lo que dice la frase de debajo (singular o plural).
- Dias. 3–4: schouder, knie, enkel. Dias. 5–6: hoofd, rug, buik, longen (m7l1_long: que se vean los dos pulmones).
- Dias. 8–9: oog, kies, teen.
- Dias. 13–14: las fotos de la PPTX; la correcta es **buik** (las demás no las nombra: déjalas como vengan en la PPTX).
- Dias. 15–16: keel, borst, neus, oren (m7l1_oor, pero que se vean las dos orejas) y, **a la derecha**, knie y rug (las incorrectas).
- Dias. 17–19: knie, maag, pols | voeten, spieren, en ese orden. Plural de verdad: dos pies y varios músculos (de la PPTX si los trae; m7l1_voet / m7l1_spier solo si muestran plural).
- Dias. 7, 10, 11, 12: sin fotos; no se refiere a ninguna imagen.

---

## M7 L3 · Zich voelen

**Archivo**: `Modulo 7 - Leccion 3 - Zich voelen.html`

### Diapositivas, en el orden en que habla Margreet

1. **portada**: «Zich voelen». Subtítulo: «Hoe gaat het met je? · ¿Cómo estás y cómo te sientes?». Module 7 · Les 3.
2. **objetivos**: «Wat ga je leren?» [hl: obj1, obj2, obj3]
   - obj1: «Preguntar cómo está alguien con quien estás hablando, de forma informal y formal.»
   - obj2: «Entender y usar adjetivos para expresar emociones, sentimientos y molestias físicas.»
   - obj3: «Entender y usar las estructuras *ik voel me* y *het gaat*.»
3. **explicación**: «Informeel» (entre amigos y conocidos). Tres tarjetas [hl: gaat, is, voel, haakjes, voorbeeld]
   - gaat: *Hoe gaat het (met je / jou)?*: ¿Cómo estás? / ¿Qué tal te va?
   - is: *Hoe is het (met je / jou)?*: ¿Qué tal? / ¿Cómo estás?
   - voel: *Hoe voel je je?*: ¿Cómo te encuentras? Nota pequeña: «Se pregunta si la persona estaba enferma o lo ha pasado mal; no se usa como saludo.»
   - haakjes: «Lo que va entre paréntesis es opcional. Sirve para especificar de quién quieres saber cómo está: *Hoe gaat het met jou?* (y no *Hoe gaat het met María?*). *Jou* es más explícito que *je*.»
   - voorbeeld: *Ik voel me goed, maar hoe gaat het met jou?*: «Yo estoy bien, pero ¿y tú qué tal?»
   - (Si la PPTX pone las 7 frases sueltas, agrúpalas así con paréntesis: ella las lee en ese orden, *gaat* → *is* → *voel*.)
4. **explicación**: «Formeel» (*u* = usted) [hl: gaat, is, voelt, regel]
   - gaat: *Hoe gaat het met u?*: ¿Cómo está usted?
   - is: *Hoe is het met u?*: ¿Qué tal está usted?
   - voelt: *Hoe voelt u zich?*: ¿Cómo se encuentra usted? (misma nota: no es un saludo)
   - regel: «Si añades *met …*, con usted siempre es *met u* (nunca *met je / jou*). *Hoe gaat het?* a secas vale en los dos registros.»
5. **explicación**: «Ik ben … / Ik voel me …»: «Para expresar una emoción: *ik ben* (yo estoy) o *ik voel me* (yo me siento) + la emoción.» 12 tarjetas con foto; si no caben, 2 diapositivas de 6 (blij → verward / moe → ontspannen) [hl: structuur, blij, verdrietig, boos, bang, verbaasd, verward, moe, ziek, misselijk, verliefd, beschaamd, ontspannen]
   - blij: feliz, alegre · verdrietig: triste · boos: enfadado/a · bang: asustado/a · verbaasd: sorprendido/a · verward: confundido/a · moe: cansado/a · ziek: enfermo/a · misselijk: con náuseas · verliefd: enamorado/a · beschaamd: avergonzado/a · ontspannen: relajado/a
6. **tabla**: «Zich voelen = sentirse»: «Verbo reflexivo, al igual que en español: cambian el verbo y el pronombre reflexivo según el sujeto.» 8 filas [hl: ik, jij, hij, zij, u, wij, jullie, zijmv]
   - ik voel me: yo me siento · jij voelt je: tú te sientes · hij voelt zich: él se siente · zij voelt zich: ella se siente · u voelt zich: usted se siente · wij voelen ons: nosotros/as nos sentimos · jullie voelen je: vosotros/as os sentís · zij voelen zich: ellos/as se sienten
7. **ejercicio ⏸**: título de la PPTX (si no trae, «Oefening»). Consigna: «Mira las imágenes y el sujeto. Completa la frase con la forma correcta de *zich voelen* y la emoción que encaja mejor.» Tres tarjetas con foto y hueco, sin respuestas [hl: ik, zij, zijmv]
   - ik: *Ik ___ ___ .* · zij (ella): *Zij ___ ___ .* · zij (ellos): *Zij ___ ___ .*
8. **Nakijken**: mismas tres fotos, con las respuestas [hl: ik, zij, zijmv, nota]
   - ik: *Ik voel me moe.*: Me siento cansado/a (el género según la foto).
   - zij: *Zij voelt zich boos.*: Ella se siente enfadada.
   - zijmv: *Zij voelen zich verliefd.*: Ellos se sienten enamorados. Nota pequeña: «Más natural: *Zij zijn verliefd.*»
   - nota: «*Zij* puede referirse a «ella» (singular) o a «ellos/as» (plural), y cada uno lleva una forma distinta del verbo: *zij voelt zich* (singular) · *zij voelen zich* (plural).»
9. **explicación (escala)**: «Het gaat …». Arriba: «Además de *ik ben* / *ik voel me*, es muy frecuente *het gaat …* (≈ «las cosas me van …»). Después del adjetivo puedes añadir *met me* o, más explícito, *met mij*: *Het gaat goed met me.*» Debajo, una línea vertical de lo más positivo (arriba) a lo más negativo (abajo), con 12 niveles [hl: metme, geweldig, fantastisch, super, heelgoed, goed, wel, redelijk, nietslecht, kanslechter, nietgoed, slecht, heelslecht, verschrikkelijk]
   - Het gaat geweldig: fenomenal · fantastisch: fantástico · super: súper · heel goed: muy bien · goed: bien · wel: regular, voy tirando · redelijk: bastante bien · niet slecht: no me va mal · niet goed: no me va bien · slecht: mal · heel slecht: muy mal · verschrikkelijk: fatal, terrible
   - kanslechter (añadido al lado, a la altura de *niet slecht*): *Het gaat.*: Ahí vamos. · *Het kan slechter.*: Podría ir peor.
   - Respeta el orden de la PPTX (*wel* encima de *redelijk*), pero con estas glosas.
10. **explicación**: «En met jou? / En met u?»: «Si te lo han preguntado primero, devuelve la pregunta.» [hl: jou, u]
    - jou: informal: *En met jou?*: ¿Y tú?
    - u: formal: *En met u?*: ¿Y usted?
11. **resumen**: «Wat heb je geleerd?» [hl: obj1, obj2, obj3, pie]: los tres objetivos, como ella los dice al final:
    - obj1: «Has aprendido a preguntar cómo está alguien con quien estás hablando, de forma informal y formal.»
    - obj2: «Has aprendido a entender y usar adjetivos para expresar emociones, sentimientos y molestias físicas.»
    - obj3: «Ahora entiendes y sabes usar las estructuras *ik voel me* y *het gaat*.»
    - pie: «Practica estas palabras y estructuras en los ejercicios y en la vida real.»
12. **cierre**: «👋 Tot ziens!» [hl: doei, totsnel]: *Doei!*: ¡Chao! · *Tot snel!*: ¡Hasta pronto!

Si la PPTX trae más emociones, más niveles en la escala, más ejercicios o diapositivas que ella no dice, quítalos.

### Corrige al escribirlo

- Ella dice «aquí no son opcionales las palabras *met u*» → en el deck: «Si añades *met …*, con usted siempre es *met u* (nunca *met je / jou*). *Hoe gaat het?* a secas vale en los dos registros.»
- Ella presenta *Hoe voel je je?* / *Hoe voelt u zich?* como otra forma de decir «¿qué tal?» → en el deck: «¿Cómo te encuentras? / ¿Cómo se encuentra?»; se pregunta si la persona estaba enferma o lo ha pasado mal, no es un saludo.
- Ella dice *misselijk* = «mareado» → en el deck: «con náuseas» («mareado» es *duizelig*).
- Ella dice solo el masculino (enfadado, cansado…) → en el deck: -o/-a (enfadado/a…), salvo en el Nakijken, que va según la foto.
- Ella dice «*ik ben* o *ik voel me* + la emoción», como si valieran igual para todas, y da *Zij voelen zich verliefd* → en el Nakijken, nota: «Más natural: *Zij zijn verliefd.*»
- Ella dice «el verbo es, tanto como en el español, reflexivo» → en el deck: «al igual que en español».
- Ella dice «la emoción que cabe mejor» → en el deck: «que encaja mejor».
- Ella dice «*zij* puede referir a ella… llevan otra forma del verbo» → en el deck: «puede referirse a… llevan una forma distinta del verbo».
- Ella dice «se traduce a yo estoy / a las cosas van / a fenomenal» → en el deck: «se traduce como».
- Ella dice «en un contexto informal se suele decir *het gaat*» → en el deck: no pongas «solo informal» (*Het gaat goed* también es formal).
- Ella traduce *wel / redelijk / niet slecht* como «bastante bien, regular, no estoy mal» → en el deck: *wel* = «regular, voy tirando», *redelijk* = «bastante bien», *niet slecht* = «no me va mal».
- Ella dice *niet goed* = «no estoy bien» → en el deck: «no me va bien».
- Ella dice *het kan slechter* = «puede estar peor» → en el deck: «podría ir peor».
- Ella dice «para especificar qué quieres saber de la persona con quien estás hablando cómo está» → en el deck: «para especificar de quién quieres saber cómo está».
- Ella dice «por ahora: *Doei*; y para luego: *Tot snel*» → en el deck: *Doei* = «¡Chao!», *Tot snel* = «¡Hasta pronto!».

### Imágenes

- Diapositiva 5: una foto por emoción, sacada de la PPTX. Cada foto tiene que mostrar la palabra que lleva debajo: *misselijk* = alguien con náuseas o el estómago revuelto (no la cabeza dando vueltas), *verbaasd* = sorpresa, *verward* = confusión, *beschaamd* = vergüenza, *ontspannen* = relax.
- Diapositivas 7 y 8: las tres fotos del ejercicio, con su sujeto: *ik* + una persona cansada, *zij* (ella) + una mujer enfadada, *zij* (ellos) + una pareja enamorada. Son las mismas fotos en el ejercicio y en el Nakijken, en el mismo orden.
- Diapositiva 9: sin fotos, solo la línea vertical (de verde arriba a rojo abajo).
- Resto: sin fotos (no menciona ninguna).

---

## M7 L4 · Sinds

**Archivo**: `Modulo 7 - Leccion 4 - Sinds.html`

### Diapositivas, en el orden en que habla Margreet

1. **portada**: «Sinds». Subtítulo: «¿Desde cuándo te duele? · La palabra *sinds* en el médico». Module 7 · Les 4.
2. **objetivos**: «Wat ga je leren?». Cabecera: «Después de esta clase vas a:» [hl: obj1, obj2, obj3, obj4]
   - obj1: «Entender qué significa la palabra *sinds* y cuándo se usa.»
   - obj2: «Comprender referencias temporales en el ámbito de la salud.»
   - obj3: «Indicar desde hace cuánto tiempo te duele algo.»
   - obj4: «Formar frases simples con *sinds*.»
3. **explicación (2 columnas)**: «Bij de dokter». Columna **el momento**: *Sinds wanneer heb je last van je …?* / *Sinds wanneer heeft u last van uw …?*: «¿Desde cuándo te/le duele(n) el/la…?». Columna **la duración**: *Hoe lang heb je al last van je …?* / *Hoe lang heeft u al last van uw …?*: «¿Desde hace cuánto (tiempo) te/le duele(n) el/la…?». Nota: «*je* = tú · *u* = usted (formal)». Regla abajo: «En español usamos «desde» en las dos preguntas. En holandés: *sinds wanneer* para el momento y *hoe lang … al* para la duración.» [hl: wanneerje, wanneeru, formeel, hoelangje, hoelangu, regla]
4. **explicación**: «Sinds». Ejemplo: *Sinds wanneer heb je pijn aan je schouder?*: «¿Desde cuándo te duele el hombro?». Tarjeta de pronunciación: «Se dice «sints» (la *d* final suena *t*). Muchos holandeses no pronuncian la *d* y dicen «sins». Las dos pronunciaciones se entienden.» [hl: voorbeeld, uitspraak]
5. **explicación**: «Sinds = desde». Regla: «*Sinds* = desde un momento del pasado hasta ahora: el dolor empezó en ese momento y sigue.» Tres ejemplos [hl: regla, zondag, jaar2024, maart]
   - zondag: *Sinds zondag.*: Desde el domingo. · jaar2024: *Sinds 2024.*: Desde 2024. · maart: *Sinds maart.*: Desde marzo.
6. **tabla**: «Sinds + dag». Regla: «Después de *sinds* va un momento, por ejemplo un día de la semana. A diferencia del español, sin artículo: *sinds maandag* = desde **el** lunes.» 3 columnas (*Sinds …* · palabra · español), 7 filas [hl: regla, maandag, dinsdag, woensdag, donderdag, vrijdag, zaterdag, zondag]
   - *Sinds maandag.* · maandag · Desde el lunes / dinsdag: Desde el martes / woensdag: Desde el miércoles / donderdag: Desde el jueves / vrijdag: Desde el viernes / zaterdag: Desde el sábado / zondag: Desde el domingo
7. **tabla**: «Sinds + maand». «*Sinds* también va con un mes del año.» Mismas 3 columnas, 12 filas; si no caben, 2 diapositivas de 6 (januari → juni / juli → december) [hl: januari, februari, maart, april, mei, juni, juli, augustus, september, oktober, november, december]
   - Desde enero / febrero / marzo / abril / mayo / junio / julio / agosto / septiembre / octubre / noviembre / diciembre (todas con «Desde»).
8. **tabla**: «Sinds + …». «*Sinds* también va con otras referencias temporales.» Mismas 3 columnas, 9 filas [hl: vandaag, vanochtend, vannacht, gisteren, eergisteren, weekend, vorigeweek, vorigemaand, vorigjaar]
   - *Sinds vandaag.*: Desde hoy · *vanochtend*: Desde esta mañana · *vannacht*: Desde anoche · *gisteren*: Desde ayer · *eergisteren*: Desde anteayer · *het weekend*: Desde el fin de semana · *vorige week*: Desde la semana pasada · *vorige maand*: Desde el mes pasado · *vorig jaar*: Desde el año pasado
9. **explicación**: «Hoe lang? → *al*». Regla: «Para la duración se usa *al* + duración. *Al* se traduce como «ya» o «desde hace».» Ejemplos y frase completa [hl: al, driedagen, tweeweken, buik]
   - driedagen: *Al drie dagen.*: Desde hace tres días. · tweeweken: *Al twee weken.*: Desde hace dos semanas.
   - buik: «Me duele la barriga desde hace dos años.» → *Ik heb al twee jaar last van mijn buik.*
   - Sin ✗, sin «incorrecto» y sin *geleden* (ver «Corrige al escribirlo»).
10. **tabla**: «Al + duur». «Después de *al* viene una duración.» 3 columnas (*Al …* · duración · español), 9 filas [hl: uur, dag, week, maand, jaar, tweedagen, drieweken, heellang, paar]
    - *Al een uur.* · een uur · una hora / *een dag*: un día / *een week*: una semana / *een maand*: un mes / *een jaar*: un año / *twee dagen*: dos días / *drie weken*: tres semanas / *heel lang*: mucho tiempo / *een paar / een aantal uur, dagen, weken, maanden, jaar*: unas horas, unos días, unas semanas, unos meses, unos años
11. **explicación (ejemplo)**: «Opdracht». Consigna: «Contesta a las dos preguntas. Primero completa la pregunta con la parte del cuerpo o el órgano de la imagen.» Pregunta 1: *Sinds wanneer heb je last van je …?*: «¿Desde cuándo te duele el/la…?» · Pregunta 2: *Hoe lang heb je al last van je …?*: «¿Desde hace cuánto tiempo te duele el/la…?». Ejemplo con foto de *rug* (espalda) y su línea de tiempo [hl: vraag1, vraag2, rug, antw1, antw2]
    - rug: *de rug*: la espalda
    - antw1: *Sinds wanneer heb je last van je rug?* → *Sinds maandag.*
    - antw2: *Hoe lang heb je al last van je rug?* → *Al twee dagen.* (nu = woensdag)
12. **ejercicio ⏸**: título de la PPTX (si no trae, «Nu jij!»). Consigna: «Haz las dos preguntas y contéstalas para cada imagen. Pon el vídeo en pausa para escribir o decir las frases.» Cuatro tarjetas: foto + línea de tiempo + las dos preguntas con hueco (*Sinds wanneer heb je last van je ___?* / *Hoe lang heb je al last van je ___?*), sin la parte del cuerpo escrita y sin respuestas [hl: opdracht, pauze]
13. **Nakijken**: las mismas cuatro tarjetas, en el mismo orden, con preguntas completas y respuestas [hl: borst1, borst2, arm1, arm2, bil1, bil2, hart1, hart2]
    - borst (el pecho): *Sinds wanneer heb je last van je borst?* → *Sinds dinsdag.* · *Hoe lang heb je al last van je borst?* → *Al vier dagen.*
    - arm (el brazo / los brazos): *Sinds wanneer heb je last van je arm(en)?* → *Sinds vorige week.* · *Hoe lang heb je al last van je arm(en)?* → *Al een week.*
    - bil (la nalga / las nalgas): *Sinds wanneer heb je last van je bil(len)?* → *Sinds februari.* · *Hoe lang heb je al last van je bil(len)?* → *Al vier maanden.*
    - hart (el corazón): *Sinds wanneer heb je last van je hart?* → *Sinds 2022.* · *Hoe lang heb je al last van je hart?* → *Al vier jaar.* (nu = 2026)
14. **resumen**: «Wat heb je geleerd?» [hl: obj1, obj2, obj3, obj4]: los mismos cuatro objetivos, como ella los dice al final: «Ahora entiendes qué significa la palabra *sinds* y cuándo se usa.» · «Comprendes referencias temporales en el ámbito de la salud.» · «Has indicado desde hace cuánto tiempo te duele algo.» · «Has formado frases simples con *sinds*.»
15. **cierre**: «👋 Tot ziens!» [hl: goed, oefenen, dankjewel, volgende], en el orden en que lo dice: *Heel goed gedaan!*: ¡Muy bien hecho! · «Haz los ejercicios adicionales y practica en la vida real.» · *Dank je wel voor je aandacht.*: Gracias por tu atención. · *Tot de volgende les.*: Hasta la próxima clase.

Si la PPTX trae diapositivas, ejemplos, ejercicios o imágenes que ella no dice (más preguntas, *Sinds hoe lang…?*, una diapositiva de *geleden* o de frases ✗), quítalos.

### Corrige al escribirlo

- Ella dice que *sinds drie dagen* / *sinds twee weken* / *Ik heb sinds twee jaar last van mijn buik* son incorrectas y que *sinds* «no se puede usar» para la duración → en el deck: ni ✗ ni «incorrecto»; solo la regla positiva «para la duración: *al* + duración».
- Ella da *sinds drie dagen geleden*, *sinds twee weken geleden*, *Ik heb sinds twee jaar geleden last van mijn buik*, *sinds twee dagen geleden* y, en el Nakijken, *sinds vier dagen / een week / vier maanden / zes jaar geleden* como forma correcta → en el deck: no lo escribas; solo la versión con *al* (*al drie dagen*, *al vier dagen*…).
- Ella dice *Sinds 2022* → *Al zes jaar* → en el deck: *Al vier jaar* (con «nu» = 2026 en la línea de tiempo). Rida: comprueba la línea de tiempo de la PPTX; tiene que poner 2022 → 2026.
- Ella dice «después de la palabra *sinds* siempre es una referencia temporal» → en el deck: «Después de *sinds* va un momento: un día, un mes, un año…» (sin «siempre»).
- Ella dice «el dolor empezó en este momento y sigue habiendo» → en el deck: «empezó en ese momento y sigue».
- Ella dice «otros dicen sins» (dos veces la misma variante) → en el deck: «sints» (estándar) y «sins» (sin la *d*).
- Ella traduce *Sinds november* = «Noviembre» y *Sinds december* = «Diciembre» → en el deck: «Desde noviembre», «Desde diciembre».
- Ella dice «se traduce a: ¿Desde cuándo…?», «se traduce a ya», «se traduce a hace» → en el deck: «se traduce como».
- Ella dice «en el español… en el holandés…» → en el deck: «en español… en holandés…».
- Ella dice «vas a comprender…, a indicar… y a formar…» → en el deck: los objetivos en lista limpia, como arriba.

### Imágenes

- Usa las fotos de la PPTX (o las de M7 L1: espalda, pecho, brazo, nalga, corazón). Cada foto tiene que mostrar la parte del cuerpo que va escrita debajo.
- Diapositiva 11: *rug* (espalda) + línea de tiempo: el dolor empieza el lunes (*maandag*, a la izquierda) y «nu» = *woensdag*; 2 días.
- Diapositivas 12 y 13: las cuatro tarjetas en este orden, con las mismas fotos en el ejercicio y en el Nakijken, y cada línea de tiempo cuadrando con su respuesta:
  - *borst* (pecho): *dinsdag* → nu = *zaterdag* (4 días).
  - *arm(en)* (brazos): *vorige week* → nu (1 semana).
  - *bil(len)* (nalgas): *februari* → nu = *juni* (4 meses).
  - *hart* (corazón): *2022* → nu = *2026* (4 años).
- Resto: sin fotos (no se refiere a ninguna).

---

## M7 L5 · Bij de dokter

**Archivo**: `Modulo 7 - Leccion 5 - Bij de dokter.html`

### Diapositivas, en el orden en que habla Margreet

1. **portada**: «Bij de dokter». Subtítulo: «Een bezoek aan de huisarts · Una visita al médico». Module 7 · Les 5.
2. **objetivos**: «Wat ga je leren?» [hl: obj1, obj2, obj3]
   - obj1: «Vas a conocer vocabulario básico para una visita médica.»
   - obj2: «Vas a entender preguntas habituales relacionadas con una visita médica.»
   - obj3: «Vas a saber responder de forma sencilla durante una visita médica.»
3. **explicación (vocabulario 1/2)**: «Woordenschat». Cabecera: «Palabras básicas para una visita médica. Escucha cada palabra dos veces, imita la pronunciación y después mira la traducción.» Seis tarjetas con foto, con artículo [hl: uitleg, dokter, huisarts, receptionist, receptie, patient, afspraak]
   - dokter: *de dokter*: el médico / la médica
   - huisarts: *de huisarts*: el médico / la médica de cabecera
   - receptionist: *de receptionist*: el / la recepcionista (nota pequeña opcional: «en la consulta del *huisarts* suele ser *de doktersassistent(e)*»)
   - receptie: una sola tarjeta: *de receptie* / *de balie*: la recepción, el mostrador
   - patient: *de patiënt*: el / la paciente
   - afspraak: *de afspraak*: la cita
4. **explicación (vocabulario 2/2)**: «Woordenschat». Seis tarjetas con foto [hl: wachtkamer, spreekkamer, klacht, allergie, medicijn, recept]
   - wachtkamer: *de wachtkamer*: la sala de espera
   - spreekkamer: *de spreekkamer*: la consulta
   - klacht: *de klacht*: la molestia
   - allergie: *de allergie*: la alergia
   - medicijn: *het medicijn*: el medicamento
   - recept: *het recept*: la receta (médica)
5. **explicación**: «Het gesprek». «Vamos a leer una conversación de una visita médica, en varias fases.» Dos pasos [hl: fases, stappen]
   - fases: «Leo la conversación entera de cada fase.»
   - stappen: «Después repito las frases subrayadas: repítelas tú en voz alta. Luego te doy la traducción.»
6. **explicación (diálogo)**: «Fase 1 · Bij de receptie». Arriba: «*de receptie* / *de balie*: ¿te acuerdas de qué es?» y, al revelar, «la recepción, adonde llegas para tu cita». Debajo, chat de dos voces (Receptionist a la izquierda, Patiënt a la derecha), con lo subrayado en **negrita subrayada** [hl: vraag, antwoord, r1, p1, r2, p2, r3, p3, r4, p4, r5, p5]
   - r1: Goedemorgen. **Waar kan ik u mee helpen?**
   - p1: Goedemorgen. **Ik heb een afspraak.**
   - r2: Wat is uw **naam**?
   - p2: Ik ben Sam de Vries.
   - r3: En uw **geboortedatum**?
   - p3: 1 januari 2000.
   - r4: Dank u. **Een moment, alstublieft.**
   - p4: Natuurlijk.
   - r5: **Neemt u plaats in de wachtkamer. De dokter komt u zo halen.**
   - p5: Dank u wel.
7. **tabla**: «Bij de receptie · Herhaal». Frase subrayada + traducción (la traducción aparece cuando ella la dice) [hl: helpen, afspraak, naam, geboortedatum, moment, plaats, halen]
   - helpen: *Waar kan ik u mee helpen?*: ¿Cómo le puedo ayudar?
   - afspraak: *Ik heb een afspraak.*: Tengo una cita.
   - naam: *de naam*: el nombre
   - geboortedatum: *de geboortedatum*: la fecha de nacimiento
   - moment: *Een moment, alstublieft.*: Espere un momento, por favor.
   - plaats: *Neemt u plaats in de wachtkamer.*: Siéntese en la sala de espera.
   - halen: *De dokter komt u zo halen.*: El médico vendrá a buscarle en un momento.
8. **explicación (diálogo)**: «Fase 2 · In de wachtkamer». Arriba: «En la sala de espera no solemos hablar con los otros pacientes: saltamos hasta que el médico esté listo para atendernos.» Chat Dokter / Patiënt [hl: intro, d1, p1, d2, p2, d3, p3, d4, p4]
   - d1: Meneer De Vries?
   - p1: Ja, dat ben ik.
   - d2: Goedemorgen. **Komt u maar mee.**
   - p2: Goedemorgen.
   - d3: **Loopt u maar naar de spreekkamer.**
   - p3: Natuurlijk.
   - d4: **Gaat u zitten, alstublieft.**
   - p4: Dank u wel.
9. **tabla**: «In de wachtkamer · Herhaal» [hl: mee, spreekkamer, zitten]
   - mee: *Komt u maar mee.*: Acompáñeme.
   - spreekkamer: *Loopt u maar naar de spreekkamer.*: Pase a la consulta, por favor.
   - zitten: *Gaat u zitten, alstublieft.*: Siéntese, por favor.
10. **explicación (diálogo)**: «Fase 3 · In de spreekkamer (1)». Subtítulo: «Los síntomas». Chat Dokter / Patiënt [hl: d1, p1, d2, p2, d3, p3, d4, p4, d5, p5, d6, p6, moeten]
    - d1: Waar kan ik u mee helpen?
    - p1: Ik voel me niet zo goed.
    - d2: **Waar heeft u last van?**
    - p2: Ik heb last van mijn keel en ik hoest.
    - d3: **Hoe lang heeft u al klachten?**
    - p3: Drie dagen.
    - d4: En moet u ook niezen?
    - p4: Ja, **een beetje.**
    - d5: **Gebruikt u medicijnen?**
    - p5: Nee, **helemaal niet.**
    - d6: En **heeft u allergieën?**
    - p6: Ik ben **allergisch voor** honden.
    - moeten (nota pequeña junto a d4, se muestra con d4): «*moeten* = no poder evitarlo (no "tener que"): *Moet u ook niezen?* = ¿También estornuda?»
11. **tabla**: «In de spreekkamer (1) · Herhaal» [hl: last, klachten, beetje, medicijnen, helemaalniet, allergieen, allergisch]
    - last: *Waar heeft u last van?*: ¿Qué le pasa?
    - klachten: *Hoe lang heeft u al klachten?*: ¿Desde hace cuánto tiempo tiene estas molestias?
    - beetje: *een beetje*: un poco
    - medicijnen: *Gebruikt u medicijnen?*: ¿Toma medicamentos?
    - helemaalniet: *helemaal niet*: para nada
    - allergieen: *Heeft u allergieën?*: ¿Tiene alergias?
    - allergisch: *allergisch voor*: alérgico/a a
12. **explicación (diálogo)**: «Fase 3 · In de spreekkamer (2)». Subtítulo: «El diagnóstico y el tratamiento». Chat Dokter / Patiënt [hl: d1, p1, d2, p2, d3, p3, d4, p4, d5]
    - d1: U heeft **waarschijnlijk** een verkoudheid.
    - p1: **Heb ik medicijnen nodig?**
    - d2: Nee, **dat is niet nodig. Rust veel** en **neem veel water of thee.**
    - p2: Oké.
    - d3: En **u kunt** een paracetamol **nemen als u pijn heeft.**
    - p3: **Heb ik daar een recept voor nodig?**
    - d4: Nee, u kunt het gewoon bij de winkel kopen.
    - p4: Dank u wel.
    - d5: Graag gedaan. **Beterschap.**
13. **tabla**: «In de spreekkamer (2) · Herhaal» [hl: waarschijnlijk, nodig, nietnodig, rust, neem, pijn, recept, beterschap]
    - waarschijnlijk: *waarschijnlijk*: probablemente
    - nodig: *Heb ik medicijnen nodig?*: ¿Necesito medicamentos?
    - nietnodig: *Dat is niet nodig.*: No hace falta.
    - rust: *Rust veel.*: Descanse mucho.
    - neem: *Neem veel water of thee.*: Beba mucha agua o té. (letra pequeña opcional: «también: *Drink veel water.*»)
    - pijn: *U kunt ___ nemen als u pijn heeft.*: Puede tomar ___ si tiene dolor. (con el hueco, como en la frase subrayada)
    - recept: *Heb ik daar een recept voor nodig?*: ¿Necesito una receta para eso?
    - beterschap: *Beterschap!*: ¡Que se mejore!
14. **tabla**: «Zinnen om te begrijpen». Cabecera: «Frases para entender: te las dirán el recepcionista o el médico.» Solo holandés, sin traducción, en dos columnas [hl: intro, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14]
    - b1: Waar kan ik u mee helpen? · b2: Wat is uw naam en geboortedatum? · b3: Een moment, alstublieft. · b4: Neemt u plaats in de wachtkamer. · b5: De dokter komt u zo halen. · b6: Komt u maar mee. · b7: Loopt u maar naar de spreekkamer. · b8: Gaat u zitten, alstublieft. · b9: Waar heeft u last van? · b10: Hoe lang heeft u al klachten? · b11: Gebruikt u medicijnen? · b12: Heeft u allergieën? · b13: U heeft waarschijnlijk… · b14: Beterschap.
15. **tabla**: «Zinnen om te gebruiken». Cabecera: «Frases para usar: imita mi pronunciación.» Solo holandés [hl: intro, g1, g2, g3, g4, g5, g6, g7, g8, g9, g10]
    - g1: Ik heb een afspraak. · g2: Ik voel me… · g3: Ik heb last van mijn… · g4: Ik heb pijn aan / in mijn… · g5: Ik moet veel hoesten / niezen / overgeven. (una sola fila) · g6: Een beetje. · g7: Helemaal niet. · g8: Ik ben allergisch voor… · g9: Heb ik medicijnen nodig? · g10: Heb ik daar een recept voor nodig?
    - Letra pequeña opcional al pie: «hoesten = toser · niezen = estornudar · overgeven = vomitar · een verkoudheid = un resfriado · *Ik moet veel hoesten* = toso mucho (no "tengo que toser")».
16. **resumen**: «Wat heb je geleerd?» [hl: obj1, obj2, obj3, pie]
    - obj1: «Ahora conoces vocabulario básico para una visita médica.»
    - obj2: «Entiendes preguntas habituales relacionadas con una visita médica.»
    - obj3: «Sabes responder de forma sencilla durante una visita médica.»
    - pie: «Goed gedaan! Espero que ahora te sientas más seguro/a en una consulta médica. No olvides repasar todo lo que has aprendido en esta clase.»
17. **cierre**: «👋 Tot ziens!» [hl: doei, totsnel]: *Doei!*: ¡Chao! · *Tot snel!*: ¡Hasta pronto!

No hay ejercicios ni Nakijken: la práctica es repetir en voz alta. Si la PPTX trae ejercicios, más palabras, más frases, otra fase de la conversación o diapositivas que ella no dice, quítalos. Si la PPTX une diálogo y frases subrayadas en una diapositiva, sepáralos como arriba.

### Corrige al escribirlo

- Ella dice *geboortedatum* = «día de nacimiento» → en el deck: «la fecha de nacimiento».
- Ella dice *Rust veel* = «Descansa mucho» y *Neem veel water of thee* = «Bebe mucha agua o té» → en el deck, de usted como el resto: «Descanse mucho», «Beba mucha agua o té». El holandés se deja igual.
- Ella dice «Usted puede tomar si tiene dolor» → en el deck: *U kunt ___ nemen als u pijn heeft.* = «Puede tomar ___ si tiene dolor.»
- Ella dice «Alérgico a, alérgica a» → en el deck: «alérgico/a a».
- Ella dice «el médico, la médica», «el, la paciente» → en el deck: «el médico / la médica», «el / la paciente».
- Transcripción «Meneer de Vries?» → en el deck: «Meneer De Vries?» (sin nombre de pila, «De» en mayúscula; pero «Sam de Vries»).
- Ella dice «Een moment alstublieft» con y sin pausa → en el deck, siempre: «Een moment, alstublieft.»
- Ella dice «vandaag gaan we het hebben over bij de dokter» → en la portada solo el título «Bij de dokter»; no escribas esa frase.
- Español oral → en el deck: «hasta que el médico está listo» → «esté listo»; «la discusión de los síntomas» → «los síntomas»; «el diagnóstico y la cura» → «el diagnóstico y el tratamiento»; «tomamos un momento para repasarlas» → «vamos a repasarlas»; «en la fase indicada» → «de cada fase»; «No olvides de repasar» → «No olvides repasar»; «Nos vemos en otra les» → no se escribe.
- No corrijas (no son errores): «Neem veel water of thee», «bij de winkel kopen», «Drie dagen», «Nee, helemaal niet», «¿Cómo le puedo ayudar?».

### Imágenes

- Diapositivas 3–4: una foto por palabra, de la PPTX. Cada foto debe mostrar la palabra de debajo: *huisarts* = médico de cabecera en su consulta (no hospital); *receptionist* = persona detrás del mostrador; *de receptie / de balie* = el mostrador de recepción; *afspraak* = una cita (agenda, calendario o tarjeta de cita); *wachtkamer* = sala de espera con sillas; *spreekkamer* = despacho del médico con mesa; *klacht* = alguien con una molestia (p. ej. la mano en la garganta); *allergie* = reacción alérgica (estornudos, ojos llorosos); *medicijn* = pastillas o un frasco de medicamento; *recept* = una receta médica en papel, **no una receta de cocina**.
- Diapositivas 6, 8, 10 y 12: sin fotos; si acaso, un icono pequeño por voz (recepcionista / médico / paciente).
- Resto: sin fotos (ella no menciona ninguna imagen).

En el vídeo quizá se corten «Día de nacimiento» y «en otra les»: el deck no los escribe.

---

## M7 L6 · Uitspraak 's' & 'z'

**Archivo**: `Modulo 7 - Leccion 6 - Uitspraak s en z.html`

### Diapositivas, en el orden en que habla Margreet

1. **portada**: «Uitspraak: s en z». Subtítulo: «De letters S en Z · Las letras S y Z». Module 7 · Les 6.
2. **objetivos**: «Wat ga je leren?» [hl: obj1, obj2, obj3]
   - obj1: «Vas a entender la diferencia en la pronunciación de las letras S y Z.»
   - obj2: «Vas a entender cuándo la S cambia a una Z en diferentes palabras.»
   - obj3: «Vas a pronunciar algunas palabras y frases con las letras S y Z en holandés.»
3. **explicación**: «De letter S». Regla: «En español y en holandés, el sonido S se escribe con S. Puede ir al inicio, en el medio o al final de la palabra.» Debajo: «En estas palabras, la S va en el mismo lugar en holandés y en español.» Tres tarjetas con foto, la S en color en las dos palabras [hl: regla, lugar, stoel, televisie, dokters]
   - stoel: *stoel*: silla (S al inicio)
   - televisie: *televisie*: televisión (S en el medio). Nota pequeña: «👀 Aquí la s, entre vocales, suena casi como z (lo verás más adelante).»
   - dokters: *dokters*: médicos (S al final)
4. **explicación**: «De S aan het eind». [hl: dialectos, nl]
   - dialectos: «No todos los dialectos del español pronuncian siempre la S, sobre todo al final de la palabra: dicen *médico* en vez de *médicos* y *palabra* en vez de *palabras*.»
   - nl: «En holandés, la S se pronuncia claramente: *dokters*.»
5. **tabla**: «Meervoud: -s of -en». Arriba: «En los dos idiomas, la S marca el plural de muchos sustantivos.» Bloque español: *médico → médicos · paciente → pacientes · habitación → habitaciones · casa → casas*. Regla: «En holandés, la mayoría de los sustantivos forma el plural con *-en*, pero algunos lo forman con *-s*.» Tabla español | holandés, con la terminación en color (*-s* / *-en*) [hl: es, regla, dokter, patient, kamer, huis]
   - dokter: médico, médicos | *dokter, dokters* (-s)
   - patient: paciente, pacientes | *patiënt, patiënten* (-en)
   - kamer: habitación, habitaciones | *kamer, kamers* (-s)
   - huis: casa, casas | *huis, huizen* (-en)
6. **explicación**: «De Z in het Spaans». [hl: regla, espana, america, c, s]
   - regla: «La Z no se pronuncia igual en español y en holandés. En español, la Z suena como la C en España o como la S en América.»
   - espana: 🇪🇸 *zapato, caza, pez* (pronunciación de España)
   - america: 🌎 *zapato, caza, pez* (pronunciación de América)
   - c: «El sonido de la C de España no existe en holandés: a los holandeses les suele costar cuando aprenden español o inglés.»
   - s: «El sonido de la S de América, en holandés, casi siempre se escribe con S (y con c delante de e o i: *centrum*).»
7. **explicación**: «De Z in het Nederlands». [hl: regla, sorda, s, z, abeja]
   - regla: «En holandés, la Z es la variante sonora de la S.»
   - sorda: «La S es sorda: las cuerdas vocales no vibran. Si te tocas el cuello, no notas ninguna vibración.»
   - s: tarjeta *Sss*: «no vibra»
   - z: tarjeta *Zzz*: «sí vibra»
   - abeja: «El sonido Z no existe en español, salvo cuando imitamos a una abeja: *Bzzz*.»
8. **tabla**: «Waar staat de Z?». Dos bloques [hl: regla, ziek, zwak, gezond, huizen, final, quiz, jazz, showbiz]
   - regla: «En holandés, la Z va sobre todo al inicio y en el medio de la palabra.»
   - ziek: *ziek*: enfermo · zwak: *zwak*: débil · gezond: *gezond*: sano · huizen: *huizen*: casas
   - final: «Al final de la palabra, casi solo en palabras de origen extranjero, sobre todo del inglés. Se escribe z, pero al final suena casi como s.»
   - quiz: *quiz*: concurso de preguntas · jazz: *jazz*: jazz · showbiz: *showbiz*: el mundo del espectáculo
9. **tabla**: «S of Z?». Arriba: «En estas palabras, el significado cambia según se pronuncie S o Z.» Dos columnas, S | Z, cada palabra con su traducción [hl: intro, saai, zaai, sein, zijn, sus, zus, sien, zien, set, zet]
   - saai: *saai*: aburrido | zaai: *ik zaai*: yo siembro
   - sein: *sein*: señal | zijn: *zijn*: ser o estar
   - sus: *ik sus*: yo calmo | zus: *zus*: hermana
   - sien: *Sien*: nombre de mujer holandés | zien: *zien*: ver
   - set: *set*: juego o set | zet: *zet*: empujón o jugada
10. **explicación**: «Van S naar Z · zelfstandige naamwoorden». [hl: regla, uitleg, neus, kies, huis]
    - regla: «A veces la S cambia a Z: cuando queda entre dos vocales, después de vocal larga o diptongo (*eu, ie, ui, ee, oo, ij*).»
    - uitleg: «Sustantivos: el plural se forma con *-en*. Si la palabra termina en vocal + s, en plural la S queda entre dos vocales y cambia a Z, al escribir y al pronunciar.»
    - neus: *neus → neuzen*: nariz · kies: *kies → kiezen*: muela · huis: *huis → huizen*: casa
    - Letra pequeña opcional: «Tras vocal corta, la s se duplica y no cambia: *bus → bussen*.»
11. **tabla**: «Van S naar Z · werkwoorden». [hl: uitleg, nies, genees, lees]
    - uitleg: «Verbos: pasa también en plural, porque también se añade *-en*.»
    - nies: *ik nies → wij niezen*: estornudar · genees: *ik genees → wij genezen*: curar, curarse · lees: *ik lees → wij lezen*: leer
12. **tabla**: «Van S naar Z · bijvoeglijke naamwoorden». [hl: uitleg, grijs, boos, vies]
    - uitleg: «Adjetivos: el cambio aparece en la forma que termina en *-e*.»
    - grijs: *een grijs huis → het grijze ziekenhuis*: gris · boos: *een boos kind → een boze patiënt*: enfadado · vies: *een vies verband → een vieze wond*: sucio
13. **explicación**: «👀 Let op!». Regla: «Si la S no está entre dos vocales, no cambia: ni al escribir ni al pronunciar.» La consonante junto a la S marcada [hl: regla, arts, hoest, borst]
    - arts: *arts → artsen*: médico · hoest: *ik hoest → wij hoesten*: toser · borst: *borst → borsten*: pecho, seno
14. **explicación (práctica)**: «Spreek de zinnen uit». Arriba: «Para terminar, pronuncia estas frases. La última es un verdadero reto (¡también para mí!).» Solo holandés, sin traducción, con las S y Z en color; cada palabra se marca cuando ella la dice [hl: intro, z1, ziek, zus, gezond, z2, zegt, stoel, zitten, z3, nies, soms, niezen, z4, is, saai, ziekenhuis, zijn]
    - z1: *Ik ben ziek, maar mijn zus is gezond.*
    - z2: *De dokter zegt dat ik op de stoel moet zitten.*
    - z3: *Ik nies veel. Moet jij soms ook niezen?*
    - z4: *Het is saai om in het ziekenhuis te zijn.*
15. **explicación**: «🎯 De uitdaging». Subtítulo: «Y ahora, el verdadero reto». Trabalenguas grande, solo holandés, S y Z en color [hl: reto, jij]
    - reto: *Het zal me ook een zorg zijn, zei mijn zus, toen ze zondagavond sinaasappels zat te schillen en de zon onder de zee zag zakken.*
    - jij: «¿Puedes decirlo tú?»
16. **resumen**: «Wat heb je geleerd?» [hl: obj1, obj2, obj3]
    - obj1: «Ahora entiendes la diferencia en la pronunciación de las letras S y Z.»
    - obj2: «Sabes cuándo la S cambia a una Z en diferentes palabras.»
    - obj3: «Has practicado la pronunciación diciendo algunas palabras y frases con las dos letras.»
17. **cierre**: «👋 Tot ziens!» [hl: goedzo, fin, succes]: *Goed zo!*: ¡Muy bien! · fin: «Terminamos esta clase y el módulo 7. Espero que hayas aprendido mucho. Sigue aprendiendo, repasando y practicando.» · *Veel succes!*: ¡Mucha suerte!

No hay ejercicios ni Nakijken: la práctica es repetir en voz alta. Si la PPTX trae ejercicios, más palabras, más pares, más frases, traducciones de las frases o del reto, o diapositivas que ella no dice, quítalos.

### Corrige al escribirlo

- Ella pone *televisie* como S que suena igual que en español → en el deck: la palabra se queda, con la nota «aquí la s, entre vocales, suena casi como z». No la marques como «S igual que en español».
- Ella dice «la mayoría de los sustantivos termina en *en*, pero hay algunas que terminan en S» → en el deck: «la mayoría forma el plural con *-en*, pero algunos lo forman con *-s*».
- Ella dice «el sonido de la S de las Américas **solo** se usa en holandés cuando se escribe una S» → en el deck: «casi siempre se escribe con S (y con c delante de e o i: *centrum*)».
- Ella dice «la variante sonora **o vibrante** de la S» → en el deck: «la variante sonora».
- Ella dice «tus cuerdas vocales **no mueven**» → en el deck: «no vibran».
- Ella dice «En cambio, con la **C**, sí» → en el deck: tarjeta *Zzz* «sí vibra» (es la Z, no la C).
- Ella da *quiz, jazz, showbiz* como Z al final → en el deck: «se escribe z, pero al final suena casi como s». *Quiz* = «concurso» → «concurso de preguntas»; *showbiz* = «entretenimiento o espectáculo» → «el mundo del espectáculo».
- Ella dice «el significado es diferente **basado en** la pronunciación» → en el deck: «el significado cambia según se pronuncie S o Z».
- Ella dice «Es un nombre femenino en holandés» → en el deck: *Sien*: «nombre de mujer holandés».
- Transcripción «Ik zus» (6:00) y «Zien» (6:15) → en el deck: *ik sus* (con S, de *sussen*) y *Sien* (con S y mayúscula).
- Transcripción «zapato, casa, pez» (pronunciación de América) → en el deck: *zapato, caza, pez* (la misma palabra que en la de España).
- Ella dice «la S cambia **en** una Z» → en el deck: «cambia a una Z».
- Ella dice que la S cambia «cuando se encuentra entre vocales: A, E, I, O, U» → en el deck: «entre dos vocales, después de vocal larga o diptongo» (todos sus ejemplos son así: *neus, kies, huis, nies, genees, lees, grijs, boos, vies*).
- Ella dice *Hoest, hoesten*: «Toser» → en el deck: *ik hoest → wij hoesten*: toser (como los verbos de la diapositiva 11).
- Ella dice «Y es lógico que también vayamos a pronunciar…» → en el deck: «Vas a pronunciar algunas palabras y frases con las letras S y Z en holandés.»
- Ella dice «¿Lo puedes hacer tú?» → en el deck: «¿Puedes decirlo tú?»
- Transcripción «Holandés Nowar» → si se escribe la marca, «Holandés Nawar».
- No corrijas (no son errores): *zet* = «empujón o jugada», *ik sus* = «yo calmo», *zijn* = «ser o estar», *set* = «juego o set», ni la frase «el sonido Z no existe en español».

### Imágenes

- Diapositiva 3: una foto por palabra; cada una debe mostrar la palabra de debajo: *stoel* = una silla; *televisie* = un televisor; *dokters* = **dos o más** médicos (es plural).
- Diapositiva 7: una persona con la mano en el cuello (para notar la vibración), junto a las tarjetas *Sss* / *Zzz*; y una abeja con «Bzzz» junto a la frase de la abeja.
- Diapositiva 9: si la PPTX trae dibujos de los pares, que cada uno cuadre con su palabra: *saai* = alguien aburrido; *ik zaai* = alguien sembrando; *sein* = una señal; *ik sus* = alguien calmando a un bebé; *zus* = dos hermanas; *Sien* = una chica con su nombre; *zien* = un ojo o alguien mirando; *set* = un partido de tenis; *zet* = un empujón o una jugada de ajedrez. *Zijn* sin foto. Si no los trae, sin fotos.
- Resto: sin fotos (ella no menciona ninguna otra imagen).

En el vídeo quizá se corte 4:01 «En cambio, con la C, sí»: el deck pone igualmente la tarjeta *Zzz* «sí vibra».

---

## Antes de exportar (lista de comprobación)

- [ ] Cada diapositiva del bloque está, en ese orden; nada de la PPTX que la profe no dice.
- [ ] Los errores de «Corrige al escribirlo» están escritos bien. En L4, nada de *sinds … geleden* ni ✗ en *sinds drie dagen*.
- [ ] Las diapositivas de ejercicio no muestran las respuestas, y cada Nakijken tiene un `data-hl` por respuesta.
- [ ] Cada foto corresponde a la frase que lleva debajo, en el orden en que la profe corrige, y se ve entera.
- [ ] Los emojis de los micro-títulos tienen su espacio y las filas no pierden espacios («is lelijk», no «islelijk»).
- [ ] El hueco de cámara está vacío arriba a la izquierda y la portada tiene el panel blanco.
- [ ] Hay `data-hl` en cada [hl: …] del bloque.
- [ ] El archivo se llama como dice el bloque: «Modulo 7 - Leccion N - Tema.html».
