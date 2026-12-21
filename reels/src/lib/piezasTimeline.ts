// Ritmo de "Holandés por piezas" (unos 4 s por palabra, sale de la duración real de la voz):
//   caen las piezas (pop, pop) → Yair dice la traducción literal → un instante para adivinar
//   → las piezas encajan (clic de marca) y la voz nativa dice la palabra → se revela qué es
//   (Yair) → el emoji vuela a su hueco del álbum.
import { VOL } from './sfx';
import type { SfxCue, VoiceCue } from './timeline';
import type { AudioMap, PiezasSpec } from './types';

export type PiezasTiming = {
  start: number;
  drops: number[];
  literal: number;
  snap: number;
  reveal: number;
  collect: number;
  end: number;
};

export type PiezasTimeline = {
  duration: number;
  hookVoiceAt: number;
  hookOut: number;
  /** Cuándo sale la frase del gancho bajo el título (tras la pausa). */
  hookSubAt: number;
  items: PiezasTiming[];
  /** Mensaje a la comunidad (si lo hay): entra y sale. */
  message?: { in: number; out: number };
  flashes: number[];
  outro: number;
  ctaIn: number;
  cardIn: number;
  tap: number;
  voices: VoiceCue[];
  sfx: SfxCue[];
};

const HOOK_VOICE_AT = 0.03;
/** Tiempo para adivinar antes de que encajen las piezas. */
const GUESS = 0.7;
/** Con las dos piezas y el "+" en pantalla, un segundo antes de hablar. */
const LOOK = 1.0;
/** Tiempo mínimo con la traducción en pantalla para leerla. */
const READ = 2.4;

export const piezasTimeline = (spec: PiezasSpec, audio: AudioMap): PiezasTimeline => {
  const speech = (key: string) => audio[key]?.speechEnd ?? 1;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const flashes: number[] = [];
  const items: PiezasTiming[] = [];
  const say = (key: string, at: number) => voices.push({ key, at, end: at + speech(key) });

  sfx.push({ name: 'bass-impact', at: 0, volume: VOL.bass });
  say('hook', HOOK_VOICE_AT);
  const hookOut = HOOK_VOICE_AT + speech('hook') + 0.4;
  // La frase sale cuando Yair la empieza, tras la pausa del título ("Kerst por piezas…").
  const hw = audio.hook?.words ?? [];
  const pauseAt = hw.findIndex((w, k) => k > 0 && w.start - hw[k - 1].end > 0.25);
  const hookSubAt = HOOK_VOICE_AT + (pauseAt > 0 ? hw[pauseAt].start : 0.8);
  sfx.push({ name: 'swish-whoosh', at: hookOut - 0.08, volume: VOL.whoosh });

  let t = hookOut;
  spec.items.forEach((it, i) => {
    const start = t;
    const drops = it.pieces.map((_, k) => start + 0.1 + k * 0.25);
    drops.forEach((d) => sfx.push({ name: 'pop', at: d, volume: VOL.pop }));
    const literal = drops[drops.length - 1] + LOOK;
    say(`item-${i}-a`, literal);
    const snap = literal + speech(`item-${i}-a`) + GUESS;
    sfx.push({ name: 'snap', at: snap, volume: VOL.snap });
    say(`item-${i}-nl`, snap + 0.1);
    const reveal = snap + 0.1 + speech(`item-${i}-nl`) + 0.35;
    sfx.push({ name: 'pop', at: reveal, volume: VOL.pop * 1.2 });
    say(`item-${i}-b`, reveal + 0.05);
    const collect = reveal + Math.max(READ, speech(`item-${i}-b`) + 1.2);
    sfx.push({ name: 'swish-whoosh', at: collect, volume: VOL.whoosh * 0.7 });
    const end = collect + 0.3;
    items.push({ start, drops, literal, snap, reveal, collect, end });
    t = end;
  });

  let message: PiezasTimeline['message'];
  if (spec.message) {
    const mIn = t + 0.15;
    sfx.push({ name: 'metallic-riser', at: mIn - 0.4, volume: VOL.riser * 0.8 });
    say('message', mIn + 0.35);
    const out = mIn + 0.35 + speech('message') + 0.6;
    message = { in: mIn, out };
    t = out;
  }

  const outro = t + 0.15;
  flashes.push(outro);
  sfx.push({ name: 'camera-flash', at: outro - 0.05, volume: VOL.flash });
  const ctaIn = outro + 0.25;
  sfx.push({ name: 'pop', at: ctaIn, volume: VOL.pop });
  const cardIn = outro + 0.5;
  const ctaVoice = outro + 0.3;
  say('cta', ctaVoice);
  const follow = audio.cta?.words?.find((w) => /^s[ií]gu/i.test(w.w));
  const tap = Math.max(cardIn + 0.9, ctaVoice + (follow ? follow.start : speech('cta') * 0.7));
  sfx.push({ name: 'bell-ding', at: tap, volume: VOL.bell });
  const duration = Math.max(tap + 1.8, ctaVoice + speech('cta') + 0.8);

  return { duration, hookVoiceAt: HOOK_VOICE_AT, hookOut, hookSubAt, items, message, flashes, outro, ctaIn, cardIn, tap, voices, sfx };
};
