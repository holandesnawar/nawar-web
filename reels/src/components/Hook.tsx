// Gancho rápido estilo subtítulos de TikTok/Reels: frases cortas de 1 a 3 palabras, enormes,
// que cambian al ritmo exacto de la voz. Las palabras *entre asteriscos* salen en celeste.
import React from 'react';
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT } from '../lib/brand';
import { splitEmoji } from '../lib/emoji';
import type { WordTime } from '../lib/types';
import { Emoji, Rich } from './Text';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

type Word = { text: string; strong: boolean; start: number; end: number };

const parse = (show: string) => {
  const out: { text: string; strong: boolean }[] = [];
  let strong = false;
  for (const raw of show.split(/\s+/).filter(Boolean)) {
    if (raw.startsWith('*')) strong = true;
    const text = raw.replace(/\*/g, '');
    const onlyEmoji = splitEmoji(text).every((c) => c.type === 'emoji');
    if (onlyEmoji && out.length) out[out.length - 1].text += ` ${text}`;
    else out.push({ text, strong });
    if (raw.endsWith('*') && raw.length > 1) strong = false;
  }
  return out;
};

/** Agrupa en frases cortas: corta en la puntuación o cada 3 palabras. */
const chunk = (words: Word[]) => {
  const chunks: Word[][] = [];
  let cur: Word[] = [];
  for (const w of words) {
    cur.push(w);
    if (cur.length === 3 || /[.,!?…:]$/.test(w.text.replace(/\s*\p{Extended_Pictographic}.*$/u, ''))) {
      chunks.push(cur);
      cur = [];
    }
  }
  if (cur.length) chunks.push(cur);
  return chunks;
};

export const KineticHook: React.FC<{
  show: string;
  words?: WordTime[];
  voiceAt: number;
  out: number;
  speech: number;
  emoji?: string;
}> = ({ show, words, voiceAt, out, speech, emoji }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  if (t > out + 0.35) return null;

  const shown = parse(show);
  const timed: Word[] = shown.map((w, i) => {
    const sp = words?.length ? words[Math.min(words.length - 1, Math.floor((i * words.length) / shown.length))] : null;
    const step = speech / shown.length;
    return { ...w, start: voiceAt + (sp ? sp.start : i * step), end: voiceAt + (sp ? sp.end : (i + 1) * step) };
  });
  const chunks = chunk(timed);
  const idx = Math.max(
    0,
    chunks.findIndex((c, i) => t >= c[0].start - 0.06 && (i === chunks.length - 1 || t < chunks[i + 1][0].start - 0.06)),
  );
  const current = chunks[idx];
  const cin = spring({ frame: frame - (current[0].start - 0.06) * fps, fps, config: { damping: 14, stiffness: 320, mass: 0.5 } });
  const exit = interpolate(t, [out - 0.05, out + 0.25], [0, 1], clamp);
  const shake = interpolate(frame, [0, 9], [1, 0], clamp);
  const sticker = spring({ frame: frame - 2, fps, config: { damping: 8, stiffness: 180 } });

  return (
    <AbsoluteFill
      style={{
        transform: `translate(${Math.sin(frame * 2.3) * 16 * shake}px, ${Math.cos(frame * 2.9) * 12 * shake}px) scale(${1 + exit * 0.6})`,
        filter: exit > 0 ? `blur(${exit * 24}px)` : undefined,
        opacity: 1 - exit,
      }}
    >
      <Img
        src={staticFile('brand/logo-nawar.webp')}
        style={{
          position: 'absolute',
          top: 290,
          left: (1080 - 220) / 2,
          width: 220,
          filter:
            'drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff) drop-shadow(0 12px 20px rgba(0,0,0,.25))',
        }}
      />
      {emoji && (
        <div
          style={{
            position: 'absolute',
            top: 520,
            left: 0,
            right: 0,
            display: 'flex',
            justifyContent: 'center',
            transform: `scale(${sticker}) rotate(${Math.sin(t * 3) * 6}deg)`,
          }}
        >
          <Emoji char={emoji} size={220} sticker style={{ verticalAlign: 'top' }} />
        </div>
      )}
      <div
        style={{
          position: 'absolute',
          top: 800,
          left: 60,
          right: 60,
          height: 520,
          display: 'flex',
          flexWrap: 'wrap',
          justifyContent: 'center',
          alignContent: 'center',
          gap: '0 28px',
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 132,
          lineHeight: 1.05,
          letterSpacing: -3,
          textAlign: 'center',
          transform: `scale(${1.25 - 0.25 * cin})`,
          opacity: Math.min(1, cin * 3),
        }}
      >
        {current.map((w, k) => {
          const said = t >= w.start - 0.04;
          return (
            <span
              key={`${idx}-${k}`}
              style={{
                display: 'inline-block',
                color: w.strong ? C.celeste : '#fff',
                opacity: said ? 1 : 0.35,
                textShadow: '0 10px 34px rgba(0,10,60,.45)',
              }}
            >
              <Rich text={w.text} />
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/**
 * Gancho con el título completo desde el primer fotograma: mini zoom de entrada (golpe suave),
 * acercamiento lento mientras habla la voz y la palabra que se está diciendo se ilumina.
 * Las palabras *entre asteriscos* van en celeste.
 */
export const TitleHook: React.FC<{
  show: string;
  words?: WordTime[];
  voiceAt: number;
  out: number;
  speech: number;
  emoji?: string;
}> = ({ show, words, voiceAt, out, speech, emoji }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  if (t > out + 0.3) return null;
  const shown = parse(show);
  const times = shown.map((_, i) => {
    const sp = words?.length ? words[Math.min(words.length - 1, Math.floor((i * words.length) / shown.length))] : null;
    const step = speech / shown.length;
    return voiceAt + (sp ? sp.start : i * step);
  });
  const punch = spring({ frame, fps, config: { damping: 16, stiffness: 260, mass: 0.6 } });
  const push = interpolate(t, [0, out], [0, 0.05], clamp);
  const exit = interpolate(t, [out - 0.04, out + 0.22], [0, 1], clamp);
  const sticker = spring({ frame: frame - 3, fps, config: { damping: 8, stiffness: 200 } });

  return (
    <AbsoluteFill
      style={{
        transform: `scale(${(1.14 - 0.14 * punch + push) * (1 + exit * 0.7)})`,
        filter: exit > 0 ? `blur(${exit * 26}px)` : undefined,
        opacity: 1 - exit,
      }}
    >
      <Img
        src={staticFile('brand/logo-nawar.webp')}
        style={{
          position: 'absolute',
          top: 300,
          left: (1080 - 200) / 2,
          width: 200,
          filter:
            'drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff) drop-shadow(0 12px 20px rgba(0,0,0,.25))',
        }}
      />
      {emoji && (
        <div
          style={{
            position: 'absolute',
            top: 500,
            left: 0,
            right: 0,
            display: 'flex',
            justifyContent: 'center',
            transform: `scale(${sticker}) rotate(${Math.sin(t * 4) * 7}deg)`,
          }}
        >
          <Emoji char={emoji} size={200} sticker style={{ verticalAlign: 'top' }} />
        </div>
      )}
      <div
        style={{
          position: 'absolute',
          top: 760,
          left: 60,
          right: 60,
          display: 'flex',
          flexWrap: 'wrap',
          justifyContent: 'center',
          gap: '0 24px',
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 112,
          lineHeight: 1.06,
          letterSpacing: -3,
          textAlign: 'center',
        }}
      >
        {shown.map((w, i) => {
          const said = t >= times[i] - 0.03;
          return (
            <span
              key={i}
              style={{
                display: 'inline-block',
                color: w.strong ? C.celeste : '#fff',
                textShadow: '0 10px 34px rgba(0,10,60,.4)',
                // Todo el título se ve desde el principio; lo que ya ha dicho la voz, a tope.
                opacity: said ? 1 : 0.72,
              }}
            >
              <Rich text={w.text} />
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
