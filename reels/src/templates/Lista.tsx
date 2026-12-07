// Plantilla "lista numerada": título arriba y filas que se resaltan una a una
// (10 expresiones con je, Ik ben aan het, sinónimos...).
import React from 'react';
import { AbsoluteFill, interpolate, interpolateColors, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { Background, Flash, Outro, SoundTrack } from '../components/Scene';
import { Emoji, Rich } from '../components/Text';
import { C, FONT } from '../lib/brand';
import { loadFonts } from '../lib/fonts';
import type { ListaTimeline } from '../lib/timeline';
import type { AudioMap, ListaSpec } from '../lib/types';

loadFonts();

const ROW_TOP = 608;
const ROW_H = 148;
const ROW_GAP = 45;
const ROW_W = 776;

const TitleBox: React.FC<{ text: string; theme: ListaSpec['theme'] }> = ({ text, theme }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 10, stiffness: 170, mass: 0.7 } });
  return (
    <div
      style={{
        position: 'absolute',
        top: 385,
        left: 0,
        right: 0,
        display: 'flex',
        justifyContent: 'center',
        transform: `scale(${interpolate(s, [0, 1], [0.55, 1])})`,
        opacity: interpolate(s, [0, 0.3], [0, 1], { extrapolateRight: 'clamp' }),
      }}
    >
      <div
        style={{
          background: theme === 'azul' ? C.crema : C.marino,
          color: theme === 'azul' ? C.marino : '#fff',
          fontFamily: FONT,
          fontWeight: 800,
          fontSize: 62,
          lineHeight: 1.2,
          letterSpacing: -0.5,
          textAlign: 'center',
          padding: '20px 30px',
          borderRadius: 14,
          maxWidth: 940,
          boxShadow: '0 10px 30px rgba(0,0,0,.18)',
        }}
      >
        <Rich text={text} />
      </div>
    </div>
  );
};

const Row: React.FC<{
  n: number;
  nl: string;
  es: string;
  bullet: string;
  slot: number;
  timing: ListaTimeline['items'][number];
  pageEnd: number;
}> = ({ n, nl, es, bullet, slot, timing, pageEnd }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const f = (t: number) => frame - t * fps;

  // Entrada en cascada
  const enter = spring({ frame: f(timing.appear), fps, config: { damping: 13, stiffness: 150 } });
  // Salida al cambiar de página (y antes del cierre)
  const exit = interpolate(f(pageEnd), [-8, 0], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });

  // Resaltado con zoom
  const on = spring({ frame: f(timing.active), fps, config: { damping: 12, stiffness: 180 } });
  const off = spring({ frame: f(timing.inactive), fps, config: { damping: 200 } });
  const hi = Math.max(0, on - off);

  // Traducción que se escribe
  const typed = interpolate(f(timing.reveal), [0, timing.typing * fps], [0, es.length], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const revealed = f(timing.reveal) >= 0;
  const caret = revealed && typed < es.length && Math.floor(frame / 4) % 2 === 0;
  const bulletPop = spring({ frame: f(timing.reveal), fps, config: { damping: 9, stiffness: 220 } });

  const bg = interpolateColors(hi, [0, 1], [C.filaAzul, C.crema]);
  const top = ROW_TOP + slot * (ROW_H + ROW_GAP);

  return (
    <div
      style={{
        position: 'absolute',
        top,
        left: (1080 - ROW_W) / 2,
        width: ROW_W,
        height: ROW_H,
        borderRadius: 32,
        background: bg,
        transform: `translateY(${(1 - enter) * 70 - exit * 40}px) scale(${(0.9 + 0.1 * enter) * (1 + 0.05 * hi)})`,
        opacity: Math.min(enter, 1 - exit),
        boxShadow: `0 ${8 + 14 * hi}px ${20 + 30 * hi}px rgba(5,20,80,${0.12 + 0.22 * hi})`,
        display: 'flex',
        alignItems: 'center',
        fontFamily: FONT,
        color: C.marino,
        zIndex: hi > 0.01 ? 2 : 1,
      }}
    >
      <div style={{ width: 145, textAlign: 'center', fontSize: 64, fontWeight: 800 }}>{n}</div>
      <div style={{ width: 4, alignSelf: 'stretch', margin: '14px 0', background: C.marino, borderRadius: 2 }} />
      <div style={{ paddingLeft: 36, display: 'flex', flexDirection: 'column', gap: 8 }}>
        <div style={{ fontSize: 49, fontWeight: 700, letterSpacing: -0.3 }}>{nl}</div>
        <div style={{ fontSize: 39, fontWeight: 600, height: 48, display: 'flex', alignItems: 'center', gap: 12 }}>
          {revealed && (
            <span style={{ display: 'inline-block', transform: `scale(${bulletPop})` }}>
              <Emoji char={bullet} size={40} style={{ verticalAlign: 'middle' }} />
            </span>
          )}
          <span>
            {es.slice(0, Math.floor(typed))}
            <span style={{ opacity: caret ? 1 : 0 }}>|</span>
          </span>
        </div>
      </div>
    </div>
  );
};

export const Lista: React.FC<{ spec: ListaSpec; audio: AudioMap; timeline: ListaTimeline }> = ({
  spec,
  audio,
  timeline,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const page = timeline.pages.findIndex((p) => t < p.end + 0.01);
  const currentPage = page === -1 ? timeline.pages.length - 1 : page;
  const inOutro = t >= timeline.outro;

  return (
    <AbsoluteFill style={{ backgroundColor: C.azul }}>
      <Background theme={spec.theme} />
      {!inOutro && (
        <>
          <TitleBox text={spec.title} theme={spec.theme} />
          {spec.items.map((item, i) => {
            const tm = timeline.items[i];
            if (tm.page !== currentPage) return null;
            return (
              <Row
                key={i}
                n={i + 1}
                nl={item.nl}
                es={item.es}
                bullet={spec.bullet ?? '👉🏻'}
                slot={tm.slot}
                timing={tm}
                pageEnd={timeline.pages[tm.page].end}
              />
            );
          })}
        </>
      )}
      {inOutro && (
        <Outro at={timeline.outro} ctaIn={timeline.ctaIn} top={spec.cta.top} bottom={spec.cta.bottom} theme={spec.theme} />
      )}
      <Flash at={timeline.flashes} />
      <SoundTrack voices={timeline.voices} sfx={timeline.sfx} audio={audio} music={spec.music} />
    </AbsoluteFill>
  );
};
