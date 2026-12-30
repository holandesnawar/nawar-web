// Ritmo de "Propósitos": sale el propósito en español y Yair lo dice → tiempo para pensar cómo
// se dice → sale en neerlandés (clic) y Yair lo dice despacio → debajo, palabra por palabra →
// (en el primero, Yair explica la regla) → tiempo para leer → el emoji pasa a la lista.
import { VOL } from './sfx';
import type { SfxCue, VoiceCue } from './timeline';
import type { AudioMap, PropositosSpec } from './types';

export type PropositoTiming = {
  start: number; esIn: number; snap: number; nlEnd: number; gloss: number; rule?: number;
  /** Tras la regla, Yair repite la frase entera (solo en el primero). */
  repeat?: { at: number; end: number };
  collect: number; end: number;
};

export type PropositosTimeline = {
  duration: number;
  hookOut: number;
  hookSubAt: number;
  items: PropositoTiming[];
  ruleIn: number;
  message?: { in: number; out: number };
  voices: VoiceCue[];
  sfx: SfxCue[];
};

const HOOK_VOICE_AT = 0.03;
/** Tiempo para pensar cómo se dice antes de que salga en neerlandés. */
const THINK = 1.5;
/** Tiempo para leer el palabra por palabra tras la voz (sin tiempos muertos). */
const READ = 1.7;

export const propositosTimeline = (spec: PropositosSpec, audio: AudioMap): PropositosTimeline => {
  const speech = (key: string) => audio[key]?.speechEnd ?? 1;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const say = (key: string, at: number) => voices.push({ key, at, end: at + speech(key) });

  sfx.push({ name: 'bass-impact', at: 0, volume: VOL.bass });
  sfx.push({ name: 'swish-whoosh', at: 0, volume: VOL.whoosh });
  say('hook', HOOK_VOICE_AT);
  const hookOut = HOOK_VOICE_AT + speech('hook') + 0.4;
  const hw = audio.hook?.words ?? [];
  const pauseAt = hw.findIndex((w, k) => k > 0 && /[….!?]$/.test(hw[k - 1].w));
  const hookSubAt = HOOK_VOICE_AT + (pauseAt > 0 ? hw[pauseAt].start : 0.8);
  sfx.push({ name: 'swish-whoosh', at: hookOut - 0.08, volume: VOL.whoosh });

  const items: PropositoTiming[] = [];
  let ruleIn = 1e9;
  let t = hookOut;
  spec.items.forEach((_, i) => {
    const start = t;
    const esIn = start + 0.1;
    sfx.push({ name: 'pop', at: esIn, volume: VOL.pop });
    say(`item-${i}-es`, esIn + 0.1);
    const snap = esIn + 0.1 + speech(`item-${i}-es`) + THINK;
    sfx.push({ name: 'snap', at: snap, volume: VOL.snap });
    say(`item-${i}-nl`, snap + 0.1);
    const nlEnd = snap + 0.1 + speech(`item-${i}-nl`);
    const gloss = nlEnd + 0.4;
    let readUntil = gloss + READ;
    let rule: number | undefined;
    let repeat: PropositoTiming['repeat'];
    if (i === 0) {
      rule = gloss + 0.6;
      ruleIn = rule;
      sfx.push({ name: 'pop', at: rule, volume: VOL.pop });
      say('rule', rule + 0.1);
      // Tras la explicación, Yair repite la frase entera antes de pasar a la siguiente.
      const at = rule + 0.1 + speech('rule') + 0.5;
      say(`item-${i}-nl`, at);
      repeat = { at, end: at + speech(`item-${i}-nl`) };
      readUntil = Math.max(readUntil, repeat.end + 0.9);
    }
    const collect = readUntil;
    sfx.push({ name: 'swish-whoosh', at: collect, volume: VOL.whoosh * 0.7 });
    const end = collect + 0.3;
    items.push({ start, esIn, snap, nlEnd, gloss, rule, repeat, collect, end });
    t = end;
  });

  let message: PropositosTimeline['message'];
  if (spec.message) {
    const mIn = t + 0.15;
    say('message', mIn + 0.35);
    let m = mIn + 0.35 + speech('message');
    if (audio['message-nl']) {
      say('message-nl', m + 0.3);
      m += 0.3 + speech('message-nl');
    }
    message = { in: mIn, out: m + 1.8 };
    t = message.out;
  }
  return { duration: t, hookOut, hookSubAt, items, ruleIn, message, voices, sfx };
};
