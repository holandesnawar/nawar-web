// Ritmo de la plantilla "chat", calculado con la duración real de cada audio.
//
// Gancho (bass impact) → se abre el chat (whoosh) → mensajes:
//   ellos: "escribiendo…" → llega el mensaje (pop) → su voz → traducción
//   tú:    se teclea en la caja (keyboard typing) → se envía (pop) → voz → traducción
// En el mensaje clave: zoom (whoosh), se marca el trozo, subida metálica y la explicación.
import { VOL } from './sfx';
import type { SfxCue, VoiceCue } from './timeline';
import type { AudioMap, ChatSpec } from './types';

export type MsgTiming = {
  /** Empieza "escribiendo…" (ellos) o a teclear en la caja (tú). */
  typing: number;
  /** Aparece el mensaje. */
  appear: number;
  voiceAt: number;
  /** Sale la traducción. */
  trans: number;
};

export type ChatTimeline = {
  duration: number;
  hookVoiceAt: number;
  hookOut: number;
  chatIn: number;
  messages: MsgTiming[];
  reveal: { zoom: number; mark: number; card: number; voiceAt: number; out: number };
  quiz: { in: number; options: number[]; ticks: number[]; answer: number; out: number };
  flashes: number[];
  outro: number;
  ctaIn: number;
  cardIn: number;
  tap: number;
  voices: VoiceCue[];
  sfx: SfxCue[];
};

const HOOK_VOICE_AT = 0.03;
const DOTS = 0.45; // "escribiendo…"
const READ = 0.6; // tiempo para leer la traducción

export const chatTimeline = (spec: ChatSpec, audio: AudioMap): ChatTimeline => {
  const speech = (key: string) => audio[key]?.speechEnd ?? 1;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const flashes: number[] = [];
  const messages: MsgTiming[] = [];
  const say = (key: string, at: number) => voices.push({ key, at, end: at + speech(key) });

  sfx.push({ name: 'bass-impact', at: 0, volume: VOL.bass * 0.7 });
  say('hook', HOOK_VOICE_AT);
  const hookOut = HOOK_VOICE_AT + speech('hook') + 0.12;
  sfx.push({ name: 'swish-whoosh', at: hookOut - 0.05, volume: VOL.whoosh });
  const chatIn = hookOut;

  let t = chatIn + 0.3;
  let reveal = { zoom: 0, mark: 0, card: 0, voiceAt: 0, out: 0 };
  let quiz = { in: 0, options: [] as number[], ticks: [] as number[], answer: 0, out: 0 };
  spec.messages.forEach((m, i) => {
    const typing = t;
    let appear: number;
    if (m.from === 'them') {
      appear = typing + DOTS;
    } else {
      const dur = Math.min(0.9, Math.max(0.4, m.nl.length * 0.02));
      sfx.push({ name: 'keyboard-typing', at: typing, volume: VOL.typing, maxDuration: dur });
      appear = typing + dur + 0.1;
    }
    sfx.push({ name: 'pop', at: appear, volume: VOL.pop * 1.4 });
    const voiceAt = appear + 0.08;
    say(`msg-${i}`, voiceAt);
    let trans = voiceAt + 0.1;
    t = Math.max(voiceAt + speech(`msg-${i}`) + 0.2, trans + READ);

    if (spec.quiz && i === spec.quiz.message) {
      // Quiz: opciones, cuenta atrás 3-2-1 con subida metálica y respuesta.
      const qIn = voiceAt + speech(`msg-${i}`) + 0.15;
      sfx.push({ name: 'swish-whoosh', at: qIn, volume: VOL.whoosh });
      const options = spec.quiz.options.map((_, k) => qIn + 0.2 + k * 0.12);
      options.forEach((o) => sfx.push({ name: 'pop', at: o, volume: VOL.pop }));
      const cd = options[options.length - 1] + 0.3;
      const ticks = [cd, cd + 0.55, cd + 1.1];
      ticks.forEach((k) => sfx.push({ name: 'pop', at: k, volume: VOL.pop * 1.3 }));
      sfx.push({ name: 'metallic-riser', at: cd, volume: VOL.riser, maxDuration: 1.65 });
      const answer = cd + 1.65;
      sfx.push({ name: 'camera-flash', at: answer - 0.04, volume: VOL.flash * 0.7 });
      say('quiz', answer + 0.15);
      const out = answer + 0.15 + speech('quiz') + 0.6;
      sfx.push({ name: 'swish-whoosh', at: out, volume: VOL.whoosh });
      quiz = { in: qIn, options, ticks, answer, out };
      trans = answer; // la traducción no se ve hasta la respuesta
      t = out + 0.3;
    }
    messages.push({ typing, appear, voiceAt, trans });

    if (spec.reveal && i === spec.reveal.message) {
      const zoom = t + 0.1;
      sfx.push({ name: 'swish-whoosh', at: zoom, volume: VOL.whoosh });
      const mark = zoom + 0.35;
      sfx.push({ name: 'metallic-riser', at: mark, volume: VOL.riser, maxDuration: 1.0 });
      const card = mark + 0.95;
      sfx.push({ name: 'camera-flash', at: card - 0.04, volume: VOL.flash * 0.7 });
      const voiceAt2 = card + 0.2;
      say('reveal', voiceAt2);
      const out = voiceAt2 + speech('reveal') + 1.0;
      sfx.push({ name: 'swish-whoosh', at: out, volume: VOL.whoosh });
      reveal = { zoom, mark, card, voiceAt: voiceAt2, out };
      t = out + 0.3;
    }
  });

  const outro = t + 0.3;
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

  return { duration, hookVoiceAt: HOOK_VOICE_AT, hookOut, chatIn, messages, reveal, quiz, flashes, outro, ctaIn, cardIn, tap, voices, sfx };
};
