// Plantilla "flash": palabras a toda velocidad (falsos amigos).
// Cada palabra entra de golpe sobre azul, lo que crees que significa se tacha y,
// con un corte de color a celeste, sale lo que significa de verdad.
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

const Card: React.FC<{ item: FlashItem; tm: FlashTiming; title: string; n: number; total: number }> = ({
  item,
  tm,
  title,
  n,
  total,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const f = (s: number) => frame - s * fps;
  const slam = spring({ frame: f(tm.start), fps, config: { damping: 13, stiffness: 300, mass: 0.6 } });
  const shake = interpolate(f(tm.start), [0, 7], [1, 0], clamp);
  const trap = spring({ frame: f(tm.trap), fps, config: { damping: 12, stiffness: 280 } });
  const strike = interpolate(f(tm.strike), [0, 5], [0, 1], clamp);
  const revealed = t >= tm.reveal;
  const reveal = spring({ frame: f(tm.reveal), fps, config: { damping: 11, stiffness: 260, mass: 0.6 } });
  const zoom = interpolate(t, [tm.start, tm.end], [1, 1.06], clamp);
  const ink = revealed ? C.marino : '#fff';
  const tr = split(item.trap);
  const me = split(item.means);

  return (
    <AbsoluteFill
      style={{
        background: revealed ? C.celeste : 'transparent',
        fontFamily: FONT,
        transform: `translate(${Math.sin(frame * 2.4) * 12 * shake}px, ${Math.cos(frame * 3.1) * 10 * shake}px)`,
      }}
    >
      {/* Cabecera */}
      <div style={{ position: 'absolute', top: 250, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 16 }}>
        <div
          style={{
            background: revealed ? C.marino : 'rgba(255,255,255,.16)',
            color: '#fff',
            fontWeight: 800,
            fontSize: 44,
            padding: '12px 28px 14px',
            borderRadius: 20,
          }}
        >
          <Rich text={title} />
        </div>
        <div
          style={{
            background: revealed ? '#fff' : C.celeste,
            color: C.marino,
            fontWeight: 900,
            fontSize: 44,
            padding: '12px 22px 14px',
            borderRadius: 20,
          }}
        >
          {n}/{total}
        </div>
      </div>

      <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
        {/* Palabra en neerlandés */}
        <div
          style={{
            position: 'absolute',
            top: 470,
            left: 0,
            right: 0,
            textAlign: 'center',
            color: ink,
            transform: `scale(${revealed ? 0.62 + 0.0 * reveal : 1.5 - 0.5 * slam}) translateY(${revealed ? -120 : 0}px)`,
            transformOrigin: '50% 0%',
            opacity: Math.min(1, slam * 2),
          }}
        >
          <div style={{ fontSize: 46, fontWeight: 700, opacity: 0.75 }}>
            {item.art ? `${item.art} ` : ''}
            <span style={{ fontSize: 40 }}>· en neerlandés</span>
          </div>
          <div style={{ fontSize: 250, fontWeight: 900, letterSpacing: -8, lineHeight: 1 }}>{item.nl}</div>
        </div>

        {/* Lo que crees (se tacha) */}
        {!revealed && t >= tm.trap && (
          <div
            style={{
              position: 'absolute',
              top: 960,
              left: 0,
              right: 0,
              display: 'flex',
              justifyContent: 'center',
              transform: `scale(${0.5 + 0.5 * trap}) rotate(${-2 * strike}deg)`,
              opacity: Math.min(1, trap * 2),
            }}
          >
            <div
              style={{
                position: 'relative',
                background: '#fff',
                color: C.marino,
                borderRadius: 40,
                padding: '24px 46px',
                fontSize: 84,
                fontWeight: 800,
                display: 'flex',
                alignItems: 'center',
                gap: 22,
                boxShadow: '0 24px 50px rgba(0,8,50,.35)',
              }}
            >
              {tr.emoji && <Emoji char={tr.emoji} size={96} style={{ verticalAlign: 'middle' }} />}¿{tr.text}?
              <div
                style={{
                  position: 'absolute',
                  left: 20,
                  right: 20,
                  top: '50%',
                  height: 12,
                  borderRadius: 6,
                  background: ROJO,
                  transform: `scaleX(${strike}) rotate(-4deg)`,
                  transformOrigin: 'left center',
                }}
              />
              {strike > 0 && (
                <div style={{ position: 'absolute', right: -50, top: -50, transform: `scale(${strike}) rotate(12deg)` }}>
                  <Emoji char="❌" size={110} style={{ verticalAlign: 'top' }} />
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
              top: 780,
              left: 0,
              right: 0,
              display: 'flex',
              flexDirection: 'column',
              alignItems: 'center',
              transform: `scale(${1.4 - 0.4 * reveal})`,
              opacity: Math.min(1, reveal * 2),
            }}
          >
            {me.emoji && <Emoji char={me.emoji} size={260} style={{ verticalAlign: 'top', filter: 'drop-shadow(0 20px 30px rgba(0,8,50,.25))' }} />}
            <div
              style={{
                marginTop: 10,
                color: C.marino,
                fontSize: 150,
                fontWeight: 900,
                letterSpacing: -5,
                lineHeight: 1,
                display: 'flex',
                alignItems: 'center',
                gap: 20,
              }}
            >
              {me.text}
              <Emoji char="✅" size={100} style={{ verticalAlign: 'middle' }} />
            </div>
          </div>
        )}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const FlashCards: React.FC<{ spec: FlashSpec; audio: AudioMap; timeline: FlashTimeline }> = ({ spec, audio, timeline }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const inOutro = t >= timeline.outro;
  const idx = timeline.items.findIndex((it, i) => t >= it.start - 0.03 && (i === timeline.items.length - 1 || t < timeline.items[i + 1].start - 0.03));

  return (
    <AbsoluteFill style={{ backgroundColor: C.azul }}>
      <Background theme="azul" punchAt={[0, ...timeline.items.map((it) => it.start)]} />
      <TitleHook
        show={spec.hook.show ?? spec.hook.say}
        words={audio.hook?.words}
        voiceAt={timeline.hookVoiceAt}
        out={timeline.hookOut}
        speech={audio.hook?.speechEnd ?? 3}
        emoji={spec.hook.emoji}
      />
      {idx >= 0 && t >= timeline.hookOut - 0.03 && !inOutro && (
        <Card key={idx} item={spec.items[idx]} tm={timeline.items[idx]} title={spec.title} n={idx + 1} total={spec.items.length} />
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
            color: idx >= 0 && t >= timeline.items[idx].reveal ? 'rgba(27,35,126,.6)' : 'rgba(255,255,255,.6)',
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
