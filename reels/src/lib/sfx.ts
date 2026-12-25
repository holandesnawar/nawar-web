// Volumen de cada efecto. Calculado con el pico medido de cada archivo para que quede
// 12-16 dB por debajo de la voz (que va a unos -22 dB): se nota, pero nunca compite con ella.
//   bass-impact -2 dB → -33 · pop -13 → -38 · whoosh -9,5 → -37 · typing -20 → -38
//   riser -14 → -38 · flash -18 → -38 · bell -15 → -34
export const VOL = {
  bass: 0.028,
  pop: 0.058,
  whoosh: 0.042,
  typing: 0.13,
  riser: 0.06,
  flash: 0.098,
  bell: 0.11,
  // Clic de "Holandés por piezas" (pico -25 dB → -34): el sonido de marca, algo más presente.
  snap: 0.34,
};
