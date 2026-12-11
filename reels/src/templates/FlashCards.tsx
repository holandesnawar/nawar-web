// Plantilla "flash": falsos amigos con calma y en contexto.
// Cada palabra: la palabra grande → nota de voz de un holandés con una frase real (voz nativa)
// → Yair lo explica: lo que crees sale y se tacha, y sale lo que significa de verdad.
// Al final, la traducción de la frase. Solo el gancho va rápido.
import React from 'react';
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { TitleHook } from '../components/Hook';
import { Background, Flash, Outro, SoundTrack } from '../components/Scene';
import { Emoji, Rich } from '../components/Text';
import { C, FONT } from '../lib/brand';
import { splitEmoji } from '../lib/emoji';
import type { FlashTimeline, FlashTiming } from '../lib/flashTimeline';
import { loadFonts } from '../lib/fonts';
import type { AudioMap, FlashItem, FlashSpec } from '../lib/types';

loadFonts();

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const ROJO = '#FF453A';
const SOFT = { damping: 18, stiffness: 160, mass: 0.8 };

/** "🍳 sartén" → emoji y texto por separado. */
const split = (s: string) => {
  const parts = splitEmoji(s);
  const emoji = parts.find((p) => p.type === 'emoji')?.value;
  const text = parts
    .filter((p) => p.type === 'text')
    .map((p) => p.value)
    .join('')
    .trim();
  return { emoji, text };
};

const norm = (s: string) =>
  s
    .toLowerCase()
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9]/g, '');

/** Frase con la palabra clave resaltada. */
const Highlight: React.FC<{ text: string; word: string; color: string; bg: string }> = ({ text, word, color, bg }) => (
  <>
    {text.split(' ').map((w, i) => {
      const hit = norm(w) === norm(word);
      // La puntuación de alrededor («, ?, ») queda fuera del resaltado.
      const [, pre, core, post] = w.match(/^([^\p{L}\d]*)(.*?)([^\p{L}\d]*)$/u) ?? ['', '', w, ''];
      return (
        <React.Fragment key={i}>
          {i > 0 && ' '}
          {hit ? (
            <>
              {pre}
              <span style={{ color, background: bg, borderRadius: 12, padding: bg === 'transparent' ? 0 : '0 10px', fontWeight: 800 }}>{core}</span>
              {post}
            </>
          ) : (
            w
          )}
        </React.Fragment>
      );
    })}
  </>
);

/** Nota de voz estilo WhatsApp/iMessage; las barras avanzan mientras suena. */
const VoiceNote: React.FC<{ tm: FlashTiming }> = ({ tm }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const playing = t >= tm.noteAt && t < tm.noteEnd;
  const progress = interpolate(t, [tm.noteAt, tm.noteEnd], [0, 1], clamp);
  const secs = Math.max(1, Math.round(tm.noteEnd - tm.noteAt));
  const BARS = 30;
  return (
    <div
      style={{
        display: 'flex',
        alignItems: 'center',
        gap: 22,
        background: '#fff',
        borderRadius: 48,
        padding: '22px 34px 22px 22px',
        width: 780,
        boxShadow: '0 24px 50px rgba(0,8,50,.3)',
      }}
    >
      <div
        style={{
          width: 92,
          height: 92,
          borderRadius: 46,
          background: '#F2F4F8',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          flexShrink: 0,
        }}
      >
        <Emoji char="🇳🇱" size={58} style={{ verticalAlign: 'middle' }} />
      </div>
      <div
        style={{
          width: 58,
          height: 58,
          borderRadius: 29,
          background: C.azul,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          flexShrink: 0,
        }}
      >
        {playing ? (
          <div style={{ display: 'flex', gap: 7 }}>
            <div style={{ width: 8, height: 24, background: '#fff', borderRadius: 2 }} />
            <div style={{ width: 8, height: 24, background: '#fff', borderRadius: 2 }} />
          </div>
        ) : (
          <div
            style={{
              width: 0,
              height: 0,
              marginLeft: 6,
              borderTop: '13px solid transparent',
              borderBottom: '13px solid transparent',
              borderLeft: '21px solid #fff',
            }}
          />
        )}
      </div>
      <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 6, height: 70 }}>
        {Array.from({ length: BARS }, (_, k) => {
          const base = 0.3 + 0.7 * Math.abs(Math.sin(k * 1.7) * Math.cos(k * 0.6 + 1));
          const played = k / BARS < progress;
          const live = playing && Math.abs(k / BARS - progress) < 0.08 ? 1 + 0.25 * Math.sin(frame * 1.3 + k) : 1;
          return (
            <div
              key={k}
              style={{
                flex: 1,
                height: `${Math.min(100, base * 100 * live)}%`,
                borderRadius: 4,
                background: played ? C.azul : '#C9D3E6',
              }}
            />
          );
        })}
      </div>
      <div style={{ fontFamily: FONT, fontSize: 30, fontWeight: 600, color: '#8A93A6', flexShrink: 0 }}>0:0{secs}</div>
    </div>
  );
};

const Card: React.FC<{ item: FlashItem; tm: FlashTiming; title: string; n: number; total: number; exit: number }> = ({
  item,
  tm,
  title,
  n,
  total,
  exit,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const f = (s: number) => frame - s * fps;
  const enter = spring({ frame: f(tm.start), fps, config: SOFT });
  const note = spring({ frame: f(tm.noteAt - 0.25), fps, config: SOFT });
  const trap = spring({ frame: f(tm.trap), fps, config: { damping: 14, stiffness: 220 } });
  const strike = interpolate(f(tm.strike), [0, 6], [0, 1], clamp);
  const revealed = t >= tm.reveal;
  const reveal = spring({ frame: f(tm.reveal), fps, config: { damping: 13, stiffness: 200, mass: 0.7 } });
  const trans = spring({ frame: f(tm.trans), fps, config: SOFT });
  const tr = split(item.trap);
  const me = split(item.means);
  const out = interpolate(exit, [0, 1], [0, 1], clamp);

  return (
    <AbsoluteFill style={{ fontFamily: FONT, opacity: 1 - out, transform: `translateX(${-80 * out}px)` }}>
      {/* Cabecera */}
      <div style={{ position: 'absolute', top: 250, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 16 }}>
        <div style={{ background: 'rgba(255,255,255,.16)', color: '#fff', fontWeight: 800, fontSize: 42, padding: '12px 28px 14px', borderRadius: 20 }}>
          <Rich text={title} />
        </div>
        <div style={{ background: C.celeste, color: C.marino, fontWeight: 900, fontSize: 42, padding: '12px 22px 14px', borderRadius: 20 }}>
          {n}/{total}
        </div>
      </div>

      {/* Palabra */}
      <div
        style={{
          position: 'absolute',
          top: 420,
          left: 0,
          right: 0,
          textAlign: 'center',
          color: '#fff',
          opacity: enter,
          transform: `translateY(${40 * (1 - enter)}px)`,
        }}
      >
        <div style={{ fontSize: 210, fontWeight: 900, letterSpacing: -6, lineHeight: 1 }}>
          {item.art && <span style={{ fontSize: 80, fontWeight: 700, opacity: 0.7, letterSpacing: -1, marginRight: 20 }}>{item.art}</span>}
          {item.nl}
        </div>
      </div>

      {/* Nota de voz + frase */}
      <div
        style={{
          position: 'absolute',
          top: 730,
          left: 0,
          right: 0,
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          opacity: note,
          transform: `translateY(${30 * (1 - note)}px)`,
        }}
      >
        <div style={{ color: 'rgba(255,255,255,.8)', fontSize: 36, fontWeight: 600, marginBottom: 18 }}>Un holandés te dice:</div>
        <VoiceNote tm={tm} />
        <div
          style={{
            marginTop: 30,
            width: 900,
            textAlign: 'center',
            color: '#fff',
            fontSize: 60,
            fontWeight: 800,
            lineHeight: 1.2,
          }}
        >
          <Highlight text={`«${item.note}»`} word={item.nl} color={C.marino} bg={C.celeste} />
        </div>
        <div
          style={{
            marginTop: 14,
            width: 900,
            textAlign: 'center',
            color: 'rgba(255,255,255,.85)',
            fontSize: 44,
            fontWeight: 600,
            lineHeight: 1.25,
            opacity: trans,
            transform: `translateY(${16 * (1 - trans)}px)`,
          }}
        >
          <Highlight text={item.noteEs} word={me.text} color={C.celeste} bg="transparent" />
        </div>
      </div>

      {/* Lo que crees (se tacha) */}
      {!revealed && t >= tm.trap && (
        <div
          style={{
            position: 'absolute',
            top: 1260,
            left: 0,
            right: 0,
            display: 'flex',
            justifyContent: 'center',
            transform: `scale(${0.7 + 0.3 * trap})`,
            opacity: Math.min(1, trap * 2),
          }}
        >
          <div
            style={{
              position: 'relative',
              background: 'rgba(255,255,255,.95)',
              color: C.marino,
              borderRadius: 36,
              padding: '20px 42px',
              fontSize: 72,
              fontWeight: 800,
              display: 'flex',
              alignItems: 'center',
              gap: 20,
              boxShadow: '0 20px 44px rgba(0,8,50,.3)',
            }}
          >
            {tr.emoji && <Emoji char={tr.emoji} size={84} style={{ verticalAlign: 'middle' }} />}¿{tr.text}?
            <div
              style={{
                position: 'absolute',
                left: 20,
                right: 20,
                top: '50%',
                height: 10,
                borderRadius: 5,
                background: ROJO,
                transform: `scaleX(${strike}) rotate(-4deg)`,
                transformOrigin: 'left center',
              }}
            />
            {strike > 0 && (
              <div style={{ position: 'absolute', right: -44, top: -44, transform: `scale(${strike}) rotate(12deg)` }}>
                <Emoji char="❌" size={90} style={{ verticalAlign: 'top' }} />
              </div>
            )}
          </div>
        </div>
      )}

      {/* Lo que significa de verdad */}
      {revealed && (
        <div
          style={{
            position: 'absolute',
            top: 1230,
            left: 0,
            right: 0,
            display: 'flex',
            justifyContent: 'center',
            transform: `scale(${0.8 + 0.2 * reveal})`,
            opacity: Math.min(1, reveal * 2),
          }}
        >
          <div
            style={{
              background: C.celeste,
              color: C.marino,
              borderRadius: 44,
              padding: '22px 50px 22px 34px',
              fontSize: 104,
              fontWeight: 900,
              letterSpacing: -3,
              display: 'flex',
              alignItems: 'center',
              gap: 22,
              boxShadow: '0 24px 50px rgba(0,8,50,.35)',
            }}
          >
            {me.emoji && <Emoji char={me.emoji} size={130} style={{ verticalAlign: 'middle' }} />}
            {me.text}
            <Emoji char="✅" size={76} style={{ verticalAlign: 'middle' }} />
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};

export const FlashCards: React.FC<{ spec: FlashSpec; audio: AudioMap; timeline: FlashTimeline }> = ({ spec, audio, timeline }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const inOutro = t >= timeline.outro;
  const items = timeline.items;
  const idx = items.findIndex((it, i) => t >= it.start - 0.03 && (i === items.length - 1 || t < items[i + 1].start - 0.03));
  const next = idx >= 0 ? (items[idx + 1]?.start ?? timeline.outro) : 0;
  const exit = idx >= 0 ? interpolate(t, [next - 0.25, next], [0, 1], clamp) : 0;

  return (
    <AbsoluteFill style={{ backgroundColor: C.azul }}>
      <Background theme="azul" punchAt={[0]} />
      <TitleHook
        show={spec.hook.show ?? spec.hook.say}
        words={audio.hook?.words}
        voiceAt={timeline.hookVoiceAt}
        out={timeline.hookOut}
        speech={audio.hook?.speechEnd ?? 3}
        emoji={spec.hook.emoji}
      />
      {idx >= 0 && t >= timeline.hookOut && !inOutro && (
        <Card key={idx} item={spec.items[idx]} tm={items[idx]} title={spec.title} n={idx + 1} total={spec.items.length} exit={exit} />
      )}
      {!inOutro && t >= timeline.hookOut && (
        <div
          style={{
            position: 'absolute',
            top: 1500,
            width: '100%',
            textAlign: 'center',
            fontFamily: FONT,
            fontWeight: 600,
            fontSize: 32,
            color: 'rgba(255,255,255,.6)',
          }}
        >
          @holandes.nawar
        </div>
      )}
      {inOutro && (
        <Outro at={timeline.outro} ctaIn={timeline.ctaIn} cardIn={timeline.cardIn} tap={timeline.tap} top={spec.cta.top} bottom={spec.cta.bottom} theme="azul" />
      )}
      <Flash at={timeline.flashes} />
      <SoundTrack voices={timeline.voices} sfx={timeline.sfx} audio={audio} music={spec.music} />
    </AbsoluteFill>
  );
};
