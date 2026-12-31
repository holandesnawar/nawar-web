// Ritmo de la plantilla "errores", calculado con la duración real de cada audio.
//
// Por cada error:  flash + lo que quieres decir (voz en español, pop)
//                → ❌ el error (pop, voz) y se tacha
//                → subida metálica → ✅ cómo se dice (voz)
//                → el truco se teclea (keyboard typing) y un momento para leerlo.
import { VOL } from './sfx';
import type { SfxCue, VoiceCue } from './timeline';
import type { AudioMap, ErroresSpec } from './types';

export type ErrorTiming = {
  start: number;
  wrongIn: number;
  strike: number;
  rightIn: number;
  tipIn: number;
  typing: number;
  end: number;
};

export type ErroresTimeline = {
  duration: number;
  hookVoiceAt: number;
  hookOut: number;
  items: ErrorTiming[];
  flashes: number[];
  outro: number;
  ctaIn: number;
  cardIn: number;
  tap: number;
  voices: VoiceCue[];
  sfx: SfxCue[];
};

const HOOK_VOICE_AT = 0.05;
const RISER = 0.9;
const READ_TIP = 1.7;

export const erroresTimeline = (spec: ErroresSpec, audio: AudioMap): ErroresTimeline => {
  const speech = (key: string) => audio[key]?.speechEnd ?? 1;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const flashes: number[] = [];
  const items: ErrorTiming[] = [];
  const say = (key: string, at: number) => voices.push({ key, at, end: at + speech(key) });

  sfx.push({ name: 'bass-impact', at: 0, volume: VOL.bass });
  say('hook', HOOK_VOICE_AT);
  const hookOut = HOOK_VOICE_AT + speech('hook') + 0.25;

  let t = hookOut;
  spec.items.forEach((it, i) => {
    const start = t;
    if (i === 0) sfx.push({ name: 'swish-whoosh', at: start - 0.08, volume: VOL.whoosh });
    else {
      sfx.push({ name: 'camera-flash', at: start - 0.05, volume: VOL.flash });
      flashes.push(start);
    }
    sfx.push({ name: 'pop', at: start + 0.1, volume: VOL.pop });
    say(`item-${i}-es`, start + 0.2);

    const wrongIn = start + 0.2 + speech(`item-${i}-es`) + 0.15;
    sfx.push({ name: 'pop', at: wrongIn, volume: VOL.pop });
    say(`item-${i}-wrong`, wrongIn + 0.12);
    const strike = wrongIn + 0.12 + speech(`item-${i}-wrong`) + 0.12;
    sfx.push({ name: 'swish-whoosh', at: strike, volume: VOL.whoosh });

    sfx.push({ name: 'metallic-riser', at: strike, volume: VOL.riser, maxDuration: RISER + 0.05 });
    const rightIn = strike + RISER;
    sfx.push({ name: 'pop', at: rightIn, volume: VOL.pop });
    say(`item-${i}-right`, rightIn + 0.08);

    const tipIn = rightIn + 0.08 + speech(`item-${i}-right`) + 0.2;
    const typing = Math.min(1.0, Math.max(0.4, it.tip.length * 0.018));
    sfx.push({ name: 'keyboard-typing', at: tipIn, volume: VOL.typing, maxDuration: typing + 0.05 });
    const end = tipIn + typing + READ_TIP;
    items.push({ start, wrongIn, strike, rightIn, tipIn, typing, end });
    t = end;
  });

  const outro = t + 0.1;
  flashes.push(outro);
  sfx.push({ name: 'camera-flash', at: outro - 0.05, volume: VOL.flash });
  const ctaIn = outro + 0.25;
  sfx.push({ name: 'pop', at: ctaIn, volume: VOL.pop }, { name: 'pop', at: ctaIn + 0.12, volume: VOL.pop });
  const cardIn = outro + 0.5;
  const ctaVoice = outro + 0.3;
  say('cta', ctaVoice);
  const follow = audio.cta?.words?.find((w) => /^s[ií]gu/i.test(w.w));
  const tap = Math.max(cardIn + 0.9, ctaVoice + (follow ? follow.start : speech('cta') * 0.6));
  sfx.push({ name: 'bell-ding', at: tap, volume: VOL.bell });
  const duration = Math.max(tap + 1.8, ctaVoice + speech('cta') + 0.8);

  return { duration, hookVoiceAt: HOOK_VOICE_AT, hookOut, items, flashes, outro, ctaIn, cardIn, tap, voices, sfx };
};
