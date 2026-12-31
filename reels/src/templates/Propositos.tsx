// "Propósitos": sale un propósito en español y Yair lo dice → "¿Cómo se dice?" → sale en
// neerlandés (clic) y Yair lo dice despacio → debajo, palabra por palabra → el emoji pasa a la
// lista de abajo. Con el primero sale la regla (ga + verbo al final) y se queda.
// Movimiento tranquilo: entradas suaves sin rebote, nada tiembla ni gira.
import React from 'react';
import { AbsoluteFill, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { Background, SoundTrack } from '../components/Scene';
import { Emoji, Rich } from '../components/Text';
import { C, FONT } from '../lib/brand';
import { splitEmoji } from '../lib/emoji';
import { loadFonts } from '../lib/fonts';
import type { PropositosTimeline, PropositoTiming } from '../lib/propositosTimeline';
import type { AudioMap, PropositoItem, PropositosSpec } from '../lib/types';
import { Header, Message } from './Piezas';
import { LOGO_SHADOW, logoSrc } from '../lib/logo';

loadFonts();

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const easeOut = (x: number) => 1 - (1 - x) ** 3;
const ease = (frame: number, fps: number, at: number, dur = 0.35) =>
  interpolate(frame - at * fps, [0, dur * fps], [0, 1], { ...clamp, easing: easeOut });

/** Cristal claro (el de los huecos del álbum). */
const GLASS: React.CSSProperties = {
  background: 'linear-gradient(145deg, rgba(255,255,255,0.32) 0%, rgba(255,255,255,0.14) 55%, rgba(255,255,255,0.22) 100%)',
  backdropFilter: 'blur(20px) saturate(120%)',
  WebkitBackdropFilter: 'blur(20px) saturate(120%)',
  border: '1.5px solid rgba(255,255,255,0.55)',
  boxShadow: 'inset 0 1.5px 0 rgba(255,255,255,0.7), inset 0 -1px 0 rgba(255,255,255,0.15)',
  boxSizing: 'border-box',
};

const split = (s: string) => {
  const parts = splitEmoji(s);
  return {
    emoji: parts.find((p) => p.type === 'emoji')?.value,
    text: parts.filter((p) => p.type === 'text').map((p) => p.value).join('').trim(),
  };
};

/** "*ga* + verbo al final": lo marcado, en cápsula celeste. */
const Pills: React.FC<{ text: string }> = ({ text }) => (
  <>
    {text.split('*').map((seg, i) =>
      i % 2 ? (
        <span key={i} style={{ background: C.celeste, color: C.marino, fontWeight: 900, padding: '0 14px 4px', borderRadius: 14 }}>
          {seg}
        </span>
      ) : (
        <Rich key={i} text={seg} />
      ),
    )}
  </>
);

// Lista de propósitos, abajo: un hueco por propósito.
const SLOT = 96;
const GAP = 14;
const slotX = (i: number, n: number) => (1080 - (n * SLOT + (n - 1) * GAP)) / 2 + i * (SLOT + GAP);
// Mismo hueco (unos 90 px) entre la cabecera y la frase que entre la regla y la lista.
const RULE_TOP = 975;
const RULE_H = 194;
const SLOT_TOP = RULE_TOP + RULE_H + 90;
const LOGO_TOP = SLOT_TOP + SLOT + 60;
const BLOCK_TOP = 590;
const BLOCK_H = 330;

const List: React.FC<{ items: PropositoItem[]; tms: PropositoTiming[] }> = ({ items, tms }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  return (
    <>
      {items.map((it, i) => {
        const land = ease(frame, fps, tms[i].collect, 0.35);
        const landed = t >= tms[i].collect;
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              top: SLOT_TOP,
              left: slotX(i, items.length),
              width: SLOT,
              height: SLOT,
              borderRadius: 28,
              ...GLASS,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              color: '#fff',
              fontFamily: FONT,
              fontWeight: 900,
              fontSize: 44,
            }}
          >
            {/* El hueco se vuelve blanco con el emoji del propósito */}
            <div style={{ position: 'absolute', inset: -1.5, borderRadius: 28, background: '#fff', opacity: land }} />
            <span style={{ position: 'relative', opacity: landed ? land : 1 }}>
              {landed ? <Emoji char={split(it.es).emoji ?? '⭐'} size={64} style={{ verticalAlign: 'middle' }} /> : '?'}
            </span>
          </div>
        );
      })}
    </>
  );
};

const Card: React.FC<{ item: PropositoItem; tm: PropositoTiming }> = ({ item, tm }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const es = split(item.es);
  const esIn = ease(frame, fps, tm.esIn, 0.35);
  const think = ease(frame, fps, tm.esIn + 0.5, 0.35);
  const snapped = t >= tm.snap;
  const word = ease(frame, fps, tm.snap, 0.25);
  const gloss = ease(frame, fps, tm.gloss, 0.4);
  const exit = interpolate(t, [tm.collect, tm.collect + 0.3], [0, 1], clamp);
  const playing = (t >= tm.snap + 0.1 && t < tm.nlEnd) || (!!tm.repeat && t >= tm.repeat.at && t < tm.repeat.end);

  const words = item.gloss;
  const len = item.nl.length;
  const fs = Math.min(96, Math.floor(860 / (len * 0.56)));
  const last = words.length - 1;

  return (
    <AbsoluteFill style={{ fontFamily: FONT, opacity: 1 - exit }}>
      {/* El propósito en español */}
      <div style={{ position: 'absolute', top: 420, left: 0, right: 0, display: 'flex', justifyContent: 'center' }}>
        <div
          style={{
            background: '#fff',
            color: C.marino,
            fontWeight: 800,
            fontSize: es.text.length > 24 ? 52 : 58,
            padding: '24px 42px 26px',
            borderRadius: 32,
            opacity: esIn,
            transform: `translateY(${24 * (1 - esIn)}px)`,
            whiteSpace: 'nowrap',
          }}
        >
          {es.text} {es.emoji && <Emoji char={es.emoji} size={64} style={{ verticalAlign: 'middle' }} />}
        </div>
      </div>

      {/* Antes de salir: "¿Cómo se dice?" en cristal */}
      {!snapped && (
        <div
          style={{
            position: 'absolute',
            top: BLOCK_TOP,
            left: 36,
            right: 36,
            height: BLOCK_H,
            borderRadius: 48,
            ...GLASS,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            gap: 18,
            color: '#fff',
            fontSize: 64,
            fontWeight: 800,
            opacity: think,
          }}
        >
          ¿Cómo se dice? <Emoji char="🤔" size={70} style={{ verticalAlign: 'middle' }} />
        </div>
      )}

      {/* En neerlandés, con lo que significa cada palabra debajo */}
      {snapped && (
        <div
          style={{
            position: 'absolute',
            top: BLOCK_TOP,
            left: 36,
            right: 36,
            height: BLOCK_H,
            borderRadius: 48,
            background: C.marino,
            border: '5px solid #fff',
            boxSizing: 'border-box',
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            gap: 18,
            opacity: word,
            transform: `scale(${0.96 + 0.04 * word})`,
          }}
        >
          {/* Altavoz: se enciende mientras suena */}
          <svg width={52} height={44} viewBox="0 0 52 44" style={{ opacity: playing ? 1 : 0.4 }}>
            <path d="M4 15h9l12-10v34L13 29H4z" fill={C.celeste} />
            <path d="M33 14a11 11 0 0 1 0 16M39 8a19 19 0 0 1 0 28" stroke={C.celeste} strokeWidth={4.5} strokeLinecap="round" fill="none" />
          </svg>
          <div style={{ display: 'flex', alignItems: 'flex-start', gap: Math.round(fs * 0.3) }}>
            {words.map(([nl, gl], k) => {
              const ga = k === 1;
              return (
                <div key={k} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
                  <span
                    style={{
                      fontSize: fs,
                      fontWeight: 900,
                      letterSpacing: -2,
                      lineHeight: 1.1,
                      color: ga ? C.marino : k === last ? C.celeste : '#fff',
                      background: ga ? C.celeste : undefined,
                      borderRadius: ga ? fs * 0.22 : undefined,
                      padding: ga ? `0 ${fs * 0.16}px ${fs * 0.04}px` : undefined,
                    }}
                  >
                    {nl}
                    {k === last ? '.' : ''}
                  </span>
                  <span
                    style={{
                      marginTop: 12,
                      fontSize: 38,
                      fontWeight: 700,
                      color: ga || k === last ? C.celeste : 'rgba(255,255,255,.85)',
                      opacity: gloss,
                      whiteSpace: 'nowrap',
                    }}
                  >
                    {gl}
                  </span>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};

/** Fondo de Nochevieja que se mueve: la foto desenfocada en gris y, encima, chispas de bengala
 * y luces desenfocadas que suben despacio y titilan; todo bajo el azul de la marca. */
const SparkleBackground: React.FC<{ src: string }> = ({ src }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const bokeh = Array.from({ length: 34 }, (_, i) => {
    const r = (k: string) => random(`b${i}${k}`);
    const size = 30 + r('s') * 90;
    const speed = 14 + r('v') * 26; // px/s hacia arriba
    const y = (((r('y') * 2200 - t * speed) % 2200) + 2200) % 2200 - 140;
    const x = r('x') * 1080 + Math.sin(t * 0.35 + r('p') * 6) * 18;
    const tw = 0.45 + 0.55 * (0.5 + 0.5 * Math.sin(t * (0.8 + r('f') * 1.4) + r('q') * 6));
    return { x, y, size, o: (0.45 + r('o') * 0.45) * tw, blur: 6 + r('b') * 10 };
  });
  const sparks = Array.from({ length: 55 }, (_, i) => {
    const r = (k: string) => random(`s${i}${k}`);
    const speed = 30 + r('v') * 50;
    const y = (((r('y') * 2100 - t * speed) % 2100) + 2100) % 2100 - 90;
    const x = r('x') * 1080 + Math.sin(t * 0.6 + r('p') * 6) * 10;
    const tw = Math.max(0, Math.sin(t * (2 + r('f') * 3) + r('q') * 6));
    return { x, y, size: 3 + r('s') * 5, o: tw * (0.35 + r('o') * 0.4) };
  });
  return (
    <AbsoluteFill>
      <Img src={staticFile(src)} style={{ width: '100%', height: '100%', objectFit: 'cover', filter: 'grayscale(1) contrast(1.5) brightness(1.3)' }} />
      {bokeh.map((b, i) => (
        <div
          key={`b${i}`}
          style={{
            position: 'absolute',
            left: b.x - b.size / 2,
            top: b.y - b.size / 2,
            width: b.size,
            height: b.size,
            borderRadius: '50%',
            background: 'radial-gradient(circle, rgba(255,255,255,.95) 0%, rgba(255,255,255,.5) 55%, rgba(255,255,255,0) 72%)',
            opacity: b.o,
            filter: `blur(${b.blur}px)`,
          }}
        />
      ))}
      <AbsoluteFill
        style={{ background: 'linear-gradient(180deg, rgba(48,112,218,.72) 0%, rgba(42,70,184,.72) 50%, rgba(36,28,150,.74) 100%)' }}
      />
      {/* Chispas por encima del azul, para que se vea que el fondo se mueve */}
      {sparks.map((p, i) => (
        <div
          key={`s${i}`}
          style={{
            position: 'absolute',
            left: p.x,
            top: p.y,
            width: p.size,
            height: p.size,
            borderRadius: '50%',
            background: '#fff',
            opacity: p.o,
            boxShadow: `0 0 ${p.size * 2.5}px ${p.size}px rgba(255,255,255,.7)`,
          }}
        />
      ))}
    </AbsoluteFill>
  );
};


/** Aurora: degradado azul de la marca con grandes manchas de luz celeste que se mueven muy despacio. */
export const AuroraBackground: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const blobs = [
    { x: 250, y: 380, r: 520, c: 'rgba(154,216,255,.55)', ax: 160, ay: 120, f: 0.11, p: 0 },
    { x: 860, y: 820, r: 600, c: 'rgba(77,161,255,.55)', ax: 140, ay: 180, f: 0.08, p: 2 },
    { x: 300, y: 1450, r: 620, c: 'rgba(120,140,255,.45)', ax: 180, ay: 110, f: 0.09, p: 4 },
    { x: 900, y: 1750, r: 480, c: 'rgba(154,216,255,.35)', ax: 120, ay: 140, f: 0.12, p: 1 },
  ];
  return (
    <AbsoluteFill style={{ background: 'linear-gradient(180deg, #1F5FCF 0%, #1A3FA8 45%, #1B237E 100%)', overflow: 'hidden' }}>
      {blobs.map((b, i) => {
        const x = b.x + Math.sin(t * b.f * 2 * Math.PI + b.p) * b.ax;
        const y = b.y + Math.cos(t * b.f * 1.6 * Math.PI + b.p) * b.ay;
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: x - b.r,
              top: y - b.r,
              width: b.r * 2,
              height: b.r * 2,
              borderRadius: '50%',
              background: `radial-gradient(circle, ${b.c} 0%, rgba(0,0,0,0) 65%)`,
              filter: 'blur(40px)',
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

/** Foto desenfocada con el azul de la marca encima y un zoom muy lento. */
const BlurPhotoBackground: React.FC<{ src: string }> = ({ src }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(frame, [0, durationInFrames], [1.12, 1.22]);
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Img
        src={staticFile(src)}
        style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: '40% 50%', filter: 'blur(9px) saturate(.95)', transform: `scale(${z})` }}
      />
      <AbsoluteFill style={{ background: 'linear-gradient(170deg, rgba(25,80,200,.70) 0%, rgba(13,60,170,.80) 45%, rgba(20,30,150,.90) 100%)' }} />
    </AbsoluteFill>
  );
};

/** Confeti suave: puntos y tiras cortas en blanco, celeste y crema que caen despacio (sin girar). */
export const ConfettiBackground: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const cols = ['#FFFFFF', C.celeste, C.crema];
  const bits = Array.from({ length: 60 }, (_, i) => {
    const r = (k: string) => random(`c${i}${k}`);
    const speed = 45 + r('v') * 55;
    const y = ((r('y') * 2100 + t * speed) % 2100) - 90;
    const x = r('x') * 1080 + Math.sin(t * (0.5 + r('f')) + r('p') * 6) * 22;
    const strip = r('k') > 0.55;
    const s = 10 + r('s') * 12;
    return { x, y, w: strip ? s * 0.55 : s, h: strip ? s * 1.9 : s, c: cols[Math.floor(r('c') * 3)], o: 0.5 + r('o') * 0.4, a: (r('a') - 0.5) * 50 };
  });
  return (
    <AbsoluteFill style={{ background: 'linear-gradient(180deg, #1F5FCF 0%, #1A3FA8 45%, #1B237E 100%)' }}>
      {bits.map((b, i) => (
        <div
          key={i}
          style={{
            position: 'absolute',
            left: b.x,
            top: b.y,
            width: b.w,
            height: b.h,
            borderRadius: b.w / 2,
            background: b.c,
            opacity: b.o,
            transform: `rotate(${b.a}deg)`,
          }}
        />
      ))}
    </AbsoluteFill>
  );
};

/** La regla: sale con el primer propósito y se queda. */
const Rule: React.FC<{ rule: PropositosSpec['rule']; at: number }> = ({ rule, at }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = ease(frame, fps, at, 0.4);
  if (a <= 0) return null;
  return (
    <div
      style={{
        position: 'absolute',
        top: RULE_TOP,
        left: 90,
        right: 90,
        height: RULE_H,
        borderRadius: 36,
        ...GLASS,
        padding: '30px 40px 32px',
        textAlign: 'center',
        color: '#fff',
        fontFamily: FONT,
        opacity: a,
        transform: `translateY(${20 * (1 - a)}px)`,
      }}
    >
      <div style={{ fontWeight: 800, fontSize: 54, lineHeight: 1.25 }}>
        <Pills text={rule.top} />
      </div>
      <div style={{ fontWeight: 600, fontSize: 42, marginTop: 10 }}>
        <Rich text={rule.bottom} />
      </div>
    </div>
  );
};

export const Propositos: React.FC<{ spec: PropositosSpec; audio: AudioMap; timeline: PropositosTimeline }> = ({ spec, audio, timeline }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const msg = timeline.message;
  const inMessage = !!msg && t >= msg.in;
  const items = timeline.items;
  const idx = items.findIndex((it, i) => t >= it.start && (i === items.length - 1 || t < items[i + 1].start));
  const listIn = ease(frame, fps, 0.15, 0.4);

  return (
    <AbsoluteFill style={{ backgroundColor: C.azul }}>
      {/* Zoom de entrada (con whoosh) para enganchar desde el primer fotograma */}
      <AbsoluteFill style={{ transform: `scale(${interpolate(frame, [0, 0.45 * fps], [1.3, 1], { ...clamp, easing: easeOut })})` }}>
        {spec.bg === 'aurora' ? (
          <AuroraBackground />
        ) : spec.bg === 'confeti' ? (
          <ConfettiBackground />
        ) : spec.bg === 'foto' && spec.bgPhoto ? (
          <BlurPhotoBackground src={spec.bgPhoto} />
        ) : spec.bgPhoto ? (
          <SparkleBackground src={spec.bgPhoto} />
        ) : (
          <Background theme="azul" />
        )}
        {!inMessage && (
          <Header
            title={spec.title}
            show={spec.hook.show ?? spec.hook.say}
            subAt={timeline.hookSubAt}
            out={timeline.hookOut}
            n={Math.max(0, idx) + 1}
            total={spec.items.length}
          />
        )}
        {inMessage && spec.message && msg && <Message m={spec.message} at={msg.in} out={msg.out} />}
        {!inMessage && (
          <>
            {idx >= 0 && t >= timeline.hookOut && <Card key={idx} item={spec.items[idx]} tm={items[idx]} />}
            <Rule rule={spec.rule} at={timeline.ruleIn} />
            <AbsoluteFill style={{ opacity: listIn, transform: `translateY(${40 * (1 - listIn)}px)` }}>
              <List items={spec.items} tms={items} />
            </AbsoluteFill>
            <Img
              src={staticFile(logoSrc('azul'))}
              style={{
                position: 'absolute',
                top: LOGO_TOP,
                left: (1080 - 320) / 2,
                width: 320,
                opacity: listIn,
                filter: LOGO_SHADOW,
              }}
      />
          </>
        )}
      </AbsoluteFill>
      <SoundTrack voices={timeline.voices} sfx={timeline.sfx} audio={audio} music={spec.music} musicLevel={spec.musicLevel} />
    </AbsoluteFill>
  );
};
