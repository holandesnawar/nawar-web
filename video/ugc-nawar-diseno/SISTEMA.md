# Sistema gráfico de los anuncios: dos propuestas (25-12-2026)

Pendiente de que el cliente elija. Rechazado antes: burbujas, chat falso, listas gordas, botón naranja («de niño pequeño, muy IA»). Referencias: udia.es y la web de Nawar.

## Propuesta A

CONCEPT: "La línea". Two-tone type set directly on the picture. One thin blue line runs only under the words being spoken, at the pace of the voice. No cards, bubbles, icons or boxes over the footage.

GRID (1080x1920)
- Left margin x72, measure 936px (72 to 1008).
- Only two verticals: x72 for labels, headlines and list; x244 for row text that has a label.
- Rows start at y150 (list y142); headline line box at y156. All type ends above the heads. No graphics or text at y<142 or y>1620. The list box starts at y142, but its letters start at about y170.

COLOURS
- Navy #1D0084.
- Sky #4DA3FF: button and navy panel.
- Light sky #9AD8FF: accent over footage.
- White. No orange.

COMPONENTS
1) HEADLINE (scenes 1, 5)
- Poppins 600 96px/1.08, -0.035em, x72 y156.
- Line 1 white, line 2 #9AD8FF. No rule, no line.
- Copy: «Hablas español. / Vives en Holanda.» and «Tu neerlandés / sigue igual.»

2) ROW (scenes 2, 3, 4)
- Height 112px (104px in the list).
- Text: Poppins 600 56px, -0.03em.
- Label: Inter 600 36px, 172px column, on the same baseline.
- Hairline 2px white 45%; active line 4px #9AD8FF.
- Active = white text with sky label; quiet = 72% white, no blue line.
- Copy: Ellos «Haal jij de kinderen op?» / Tú «Ja… ja…»; Piensas «Tengo una idea.» / Dices «Nada.»
- The list has no numerals and starts at x72.

3) PAYOFF (scene 7)
- Question: Inter 600 40px, white 80%, y154.
- Answer: «Ja, ik haal ze op.» in the headline style, white, y220.
- Line: full width at y362.

4) BRAND PANEL (scene 6 only)
- Flat #1D0084, no gradient or glow.
- White logo 96px high at x72 y156.
- Labels «Tú» y332 and «Ellos» y566: Inter 600 40px, white 80%.
- Dutch «Ik wil graag een…»: Poppins 600 80px on one line, y390. Its line at y502 stops dead at the ellipsis (x715); the rest is a hairline at 25% white.
- English «Shall we / speak / English?»: Poppins 600 180px/0.96, -0.05em, #4DA3FF, y626. Full line at y1192.

5) BUTTON (scene 8 only)
- 680x120px, x200 to 880, y1448, radius 24px, flat #4DA3FF, no shadow.
- Navy Poppins 600 50px, 20px gap, 46px down arrow with a stroke of about 4px.

LINE RULE: one blue line on screen at most, under what is being said. Scene 6 is the only exception.

CAPTION: Poppins 600 62px, capitals at 700, white, centred at y1340. Shadow: 0 0 2px .55, 0 2px 6px .50, 0 4px 22px .38, all rgb(16,16,20). No shadow on the navy panel.

SHADE: neutral rgb(16,16,20), 46% from y0 to 300, eased to 0 at y780; 25% maximum in scene 4. The CTA has none.

PICTURES
- Scenes 3 and 4 were re-cut from the original 4K stock.
- Scene 3: /home/user/nawar-web/video/ugc-nawar-6/.raw/stock/mixkit-4788.mp4 at 3.97s, crop 1080:1920:1640:0, native size.
- Scene 4: /home/user/nawar-web/video/ugc-nawar-6/.raw/stock/mixkit-4794b.mp4 at 0.47s, crop 760:1351:1872:0, enlarged 1.42x.
- Scene 2: the frame is scaled 1.04 from the top left corner.

SOURCE: A/kit.css and A/build.js. Run `node build.js` with NODE_PATH set to the global node_modules; it renders the 8 stills and board.png.

### Movimiento

Proposed only; these are stills. Ease-out throughout, no bounce, no scaling of objects.
Headline: scene 1 is on screen from frame 0 with no entrance. In scene 5, line 1 rises 12px and fades in over 0.25s, and line 2 follows on «años». Leaves with a 0.2s fade.
Rows: the hairline draws left to right in 0.35s, then label and text rise 12px and fade in over 0.25s. The blue line fills for exactly as long as the phrase is spoken. Leaves on the cut.
List: all three rows are present from the start at 72%. Each turns solid white on its word, and the blue line moves down to it while the previous row goes quiet.
Quiet reply (scenes 3, 4): «Ja… ja…» and «Nada.» appear half a beat late, at 72%, with no blue line. Nothing else moves.
School: opens on the mother and child shot (v1_colegio) for about 1s with no graphic, then cuts to the group with the rows.
Brand panel: hard cut in and out. The Dutch appears word by word and its line stops dead at the ellipsis. Two frames later the English arrives all at once and its line fills in 0.4s.
Payoff: the question is already there. The answer rises 12px on «neerlandés» and the line fills to the end.
Button: rises 16px and fades in over 0.3s on «botón», then stays still. The arrow may dip 6px once.
Shade: fades in and out with the type, 0.2s, so the cut to the clean CTA does not jump.

### Puntos débiles

WHERE I DEPARTED FROM THE CRITIQUE
1) Scene 6: the critic asked for English at 134px on two lines, about 1.7x the Dutch. I used 180px on three lines, 2.25x. The Dutch moved up about 30px to make room.
2) Scene 2: the critic's first option was to light 03 when the third finger goes up. I sampled this passage in both edited ads and she never clearly raises a third finger, only two and then a blurred hand. So I took the second option and removed the numerals. The cost is that this list loses udia's 01/02/03 signature.
3) Scene 3: a softer 1.6x crop or shortened hairlines were not needed. The 4K original is in the ad 6 folder, so the crop is at native size and both hairlines run full width. The speaking man is at about x 610, not 540, to keep the silent listener in frame.
4) Scene 4: the frame is from a different take of the same shoot, not one of the frames supplied. v1_reunion was not used because of the lettering on the wall.
5) Scene 7: the question and the line sit a few pixels off the critic's numbers, because the gap between question and answer looked cramped.

WHAT IS STILL WEAK
1) It is the quiet option. It depends on the line moving in time with the voice; badly timed, it will look plain.
2) Scenes 3 and 7 are in Dutch with no translation. The labels and captions carry the meaning, but a beginner may not literally read «Ja, ik haal ze op.»
3) The usable moments are short. In scene 4 her lips stay pressed for roughly half a second before she speaks, so the shot needs slowing down or an early cut to her. In scene 3 the blonde woman enters from the right soon after this frame.
4) The school group shot is a mirrored studio, not a school. It only reads as school if the mother and child shot comes first.
5) A light neutral shade remains at the top of scenes 1 to 5 and 7. It is much cleaner than the violet one, but it is still a tint; without it white type is hard to read on that wall.
6) White captions on the cream cardigan are still the lowest contrast in the set, although sharper than before.

## Propuesta B

FICHAS v2. The ad now has a rhythm: three white fichas (1, 2, 7), three navy pages (3, 4, 6), one clean shot (5) and the button (8). One grammar throughout: small Spanish key plus a solid line of type. Solid means said or active; muted means unsaid or past. No icons, bubbles, checks, emoji, glow or outlines.

SOURCE: B/index.html and sys.css. `bash go.sh` in that folder re-renders the 8 stills and board.png. The first version is kept in B/v1.

COLOURS: navy #1D0084 (text on white, ground of 3, 4 and 6), blue #025DC7 (accent on white), sky #4DA3FF (accent on navy, button), ice #9AD8FF (keys on navy), white. Muted: #8580AB on white, #8E80C2 on navy. Hairlines are 2px: #DFE3F0 on white, rgba(255,255,255,.18) on navy.

TYPE: Poppins 600, tracking -0.03em (-0.035em from 72px up). Inter 500 38px for keys, Inter 600 36px for the photo label. Apart from the logo, nothing is under 36px. Poppins 700 only for CAPITALS in captions.

1) FICHA (white, over her full-frame shots). x 60, width 960, radius 32, side padding 44 (text starts at x 104), shadow 0 12px 32px -12px rgba(20,8,70,.18) only.
 - Sentence (1 and 7, identical box): y 160-376, two lines at 72/82, first navy, second blue. Scene 1: «Para hispanohablantes / en Holanda», with the full horizontal logo (logo-principal-claro) 56px high, right edge x 976, beside the second line. Scene 7: «Een betere toekomst / voor je hele gezin.», no logo.
 - List (2): y 156-436, three 84px rows, text 50px, past rows muted, active row navy, 4px blue progress line on the last hairline.

2) ROWS ON NAVY (3 and 4). x 60-1020, y 170-422, two 124px rows, hairlines top, middle and bottom, key column 246px, value 54px. School: Preguntan / Wie kan er helpen? (white), Tú / Ja… (muted). Work: Piensas / Ik heb een beter idee. (white), Tú dices / Nada (muted).

3) PHOTO CARD (3, 4 and 6). x 60, width 960, radius 44, no border or shadow. In 3 and 4: y 462-1600, white label pill 72px high, 32px from top and right. Scrim over the bottom 560px, transparent to rgba(10,6,40,.66), to carry the caption. Footage at width 960, left 0: v1_colegio top -80, v1_reunion top -300 with brightness(1.2).

4) THE DESIGNED MOMENT (6). Type straight on navy, left edge x 60. Photo card y 152-742, footage at width 960, top -399: hair, chin and some neck all inside. Key «Tú empiezas» y 768. «Ik wil graag een» white and «afspraak maken.» muted, 88/92 from y 828. Hairline y 1038. Key «Te responden» y 1060. «English is fine.» 112px sky, y 1112-1245. No logo.

5) BUTTON (8). y 1444-1580, height 136, radius 24, padding 52, hugs its text (684px), centred, flat sky, navy Poppins 600 52px, thin down arrow (54px box, stroke 1.75, gap 28). No shadow, picture untouched.

CAPTIONS: white Poppins 600 62px centred on y 1340, key words in CAPITALS 700. Shadow 0 0 2px + 0 2px 10px at rgba(12,4,48,.55), and 0 4px 36px at .45. No shadow on flat navy.

### Movimiento

General: one ease-out curve (cubic-bezier .22,1,.36,1). No bounce, scale pops or typing effect.
Ficha (1, 2, 7): enters in 400 ms, opacity plus 24px upward travel; the second line follows the first by 80 ms (opacity + 10px). Leaves in 200 ms, opacity only, or on the cut. In scene 1 it should be on screen from the first frame, so the hook label is never missing.
List (2): all rows start muted; each row turns navy in 200 ms when she says it, and the blue line runs left to right under that row while she speaks.
Navy pages (3, 4): hard cut, photo already moving; hairlines draw left to right in 350 ms; first row in, then «Ja…» / «Nada» lands on the key word of the caption. Leaves on a hard cut. 3 to 4 keeps the same layout, so only the words and the photo change.
Years (5): nothing enters; at most a very slow 3% push-in on the shot.
Moment (6): her full-frame shot shrinks into the photo card in 500 ms and reveals the navy ground; «Ik wil graag een» appears, the second half arrives already muted, the hairline draws, and «English is fine.» lands on «INGLÉS» (250 ms, opacity + 16px).
Final (7): same entrance as scene 1; the second line lands on «NEERLANDÉS».
Button (8): opacity + 20px upward travel in 350 ms, then still; only the arrow moves 6px down once every 2 s.

### Puntos débiles

All of the critique is applied, with these differences:
- Scene 6 crop: the critic's values (width 1000, top -414, card 560) cut her chin by about 10px. I used width 960, top -399 and a 590px card starting at y 152. The type below moved to fit, and «English is fine.» ends at about y 1245.
- Scene 2: text is 50px instead of 54px, because 54 looked cramped in 84px rows.
- Scene 8: the critic's arrow size is applied, but the drawn arrow is still only about 36px high. Going larger starts to look like an icon.

What is still weak:
1) Moving footage is untested; I only had still frames. If her head rises, check the gap above her hair in 7 (about 65px) and 2 (about 55px). Scene 6 also has only about 45px above the hair and 40px below the chin.
2) Scenes 3 and 4 now use footage from the other ad (v1). If version 2 has to keep its own clips, the school group and the hand-on-nose shot come back with the problems the critic listed.
3) The meeting footage is dark and flat, with handwritten months visible on the glass and a colleague cut off by the original frame. I raised brightness 20%; it needs a proper colour grade.
4) The Dutch lines are correct, but a complete beginner will not understand them. In 7 there is no Spanish help on screen except the caption. That is the idea of the ad, but the owner should confirm it.
5) Scene 6 shows only the switch to English; «someone translates for you» is left to the voice.
6) White captions on the cream cardigan are better but still not high contrast, because the colour is fixed by the client.
7) In 6 the centred caption sits just under left-aligned type, and the lower 500px are empty navy. The fixed caption height forces this; the platform's own interface will cover part of it.

## Decisión del cliente (25-12-2026)

Elegida la **propuesta A** para los dos anuncios, **sin la pantalla azul** de «Shall we speak English?»: ese momento va también
sobre la imagen real, con letra y línea. En el vídeo 1 el final contesta «Wat vind jij?» con «Ik zie het anders.» (la pregunta que el
propio anuncio hace); «Haal jij de kinderen op?» se queda en el vídeo 2. Nada de pantallas de color a página completa.
