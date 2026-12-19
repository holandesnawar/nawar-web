// Plantilla "errores": errores típicos de los hispanohablantes en neerlandés.
//
//  1. Gancho rápido: frases cortas enormes al ritmo de la voz (bass impact).
//  2. Por cada error: lo que quieres decir → ❌ "así no" (se tacha) → subida metálica →
//     ✅ "así sí" → el truco de un profe del equipo, con su foto, tecleado.
//  3. Cierre con las cintas y la tarjeta del perfil.
import React from 'react';
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { KineticHook } from '../components/Hook';
import { Background, Flash, Outro, SoundTrack } from '../components/Scene';
import { Emoji, Rich } from '../components/Text';
import { C, FONT } from '../lib/brand';
import type { ErroresTimeline, ErrorTiming } from '../lib/erroresTimeline';
import { loadFonts } from '../lib/fonts';
import type { AudioMap, ErrorItem, ErroresSpec } from '../lib/types';

loadFonts();

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const ROJO = '#FF453A'; // rojo de iOS, solo para tachar el error
const LEFT = 90;
const WIDTH = 900;

const Header: React.FC<{ title: string; at: number; n: number; total: number }> = ({ title, at, n, total }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - at * fps, fps, config: { damping: 13, stiffness: 150 } });
  return (
    <div
      style={{
        position: 'absolute',
        top: 250,
        left: 0,
        right: 0,
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
        gap: 18,
        fontFamily: FONT,
        transform: `translateY(${(1 - s) * -220}px)`,
        opacity: Math.min(1, s * 2),
      }}
    >
      <div
        style={{
          background: C.marino,
          color: '#fff',
          fontWeight: 900,
          fontSize: 54,
          letterSpacing: -0.8,
          padding: '14px 32px 18px',
          borderRadius: 22,
          boxShadow: '0 16px 36px rgba(0,8,50,.35)',
        }}
      >
        <Rich text={title} />
      </div>
      <div
        style={{
          background: C.celeste,
          color: C.marino,
          fontWeight: 900,
          fontSize: 44,
          padding: '14px 24px 16px',
          borderRadius: 22,
          minWidth: 60,
          textAlign: 'center',
        }}
      >
        {n}/{total}
      </div>
    </div>
  );
};

const Card: React.FC<{
  item: ErrorItem;
  tm: ErrorTiming;
  teacher?: ErroresSpec['teacher'];
}> = ({ item, tm, teacher }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const f = (s: number) => frame - s * fps;
  const sp = (s: number, config = { damping: 12, stiffness: 200 }) => spring({ frame: f(s), fps, config });

  // Entrada desde la derecha y salida con zoom
  const enter = sp(tm.start, { damping: 16, stiffness: 170 });
  const exit = interpolate(t, [tm.end - 0.18, tm.end + 0.05], [0, 1], { ...clamp, easing: (x) => x * x });

  const es = sp(tm.start + 0.1);
  const wrong = sp(tm.wrongIn);
  const strike = interpolate(f(tm.strike), [0, 7], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) });
  const right = sp(tm.rightIn, { damping: 10, stiffness: 190 });
  const waiting = t >= tm.strike && t < tm.rightIn;
  const tip = sp(tm.tipIn - 0.1, { damping: 15, stiffness: 160 });
  const typed = interpolate(f(tm.tipIn), [0, tm.typing * fps], [0, item.tip.length], clamp);
  const caret = t >= tm.tipIn && typed < item.tip.length && Math.floor(frame / 4) % 2 === 0;
  const shine = interpolate(f(tm.rightIn), [2, 16], [-0.4, 1.4], clamp);

  return (
    <AbsoluteFill
      style={{
        fontFamily: FONT,
        transform: `translateX(${(1 - enter) * 700}px) scale(${1 + exit * 0.3})`,
        opacity: Math.min(enter * 1.5, 1 - exit),
        filter: exit > 0 ? `blur(${exit * 16}px)` : undefined,
      }}
    >
      {/* Lo que quieres decir */}
      <div
        style={{
          position: 'absolute',
          top: 470,
          left: LEFT,
          width: WIDTH,
          textAlign: 'center',
          transform: `scale(${0.7 + 0.3 * es})`,
          opacity: Math.min(1, es * 2),
        }}
      >
        <div style={{ color: 'rgba(255,255,255,.7)', fontSize: 38, fontWeight: 600, letterSpacing: 0.2 }}>Quieres decir…</div>
        <div
          style={{
            marginTop: 6,
            color: '#fff',
            fontSize: 88,
            fontWeight: 900,
            letterSpacing: -2,
            lineHeight: 1.05,
            textShadow: '0 10px 30px rgba(0,10,60,.35)',
          }}
        >
          <Rich text={`${item.es}${item.emoji ? ` ${item.emoji}` : ''}`} />
        </div>
      </div>

      {/* ❌ Así no */}
      <div
        style={{
          position: 'absolute',
          top: 760,
          left: LEFT,
          width: WIDTH,
          height: 180,
          borderRadius: 38,
          background: '#fff',
          boxShadow: '0 18px 40px rgba(0,8,50,.28)',
          display: 'flex',
          alignItems: 'center',
          gap: 28,
          padding: '0 40px',
          boxSizing: 'border-box',
          transform: `translateY(${(1 - wrong) * 60}px) scale(${(0.85 + 0.15 * wrong) * (1 - 0.04 * strike)}) rotate(${-1.2 * strike}deg)`,
          opacity: Math.min(1, wrong * 2) * (1 - 0.25 * strike),
        }}
      >
        <Emoji char="❌" size={78} style={{ verticalAlign: 'middle', flexShrink: 0 }} />
        <div>
          <div style={{ color: ROJO, fontSize: 30, fontWeight: 800, letterSpacing: 1.5, textTransform: 'uppercase' }}>Así no</div>
          <div style={{ position: 'relative', display: 'inline-block', color: C.marino, fontSize: 62, fontWeight: 700, letterSpacing: -1 }}>
            {item.wrong}
            <div
              style={{
                position: 'absolute',
                left: -6,
                right: -6,
                top: '52%',
                height: 9,
                borderRadius: 5,
                background: ROJO,
                transform: `scaleX(${strike}) rotate(-2deg)`,
                transformOrigin: 'left center',
              }}
            />
          </div>
        </div>
      </div>

      {/* ✅ Así sí (con hueco de suspense mientras sube el riser) */}
      {waiting && (
        <div
          style={{
            position: 'absolute',
            top: 985,
            left: LEFT,
            width: WIDTH,
            height: 200,
            borderRadius: 38,
            border: '4px dashed rgba(255,255,255,.55)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            color: '#fff',
            fontSize: 56,
            fontWeight: 800,
            opacity: 0.6 + 0.4 * Math.sin(frame / 2.5),
            transform: `scale(${1 + 0.03 * Math.sin(frame / 2)})`,
          }}
        >
          ¿Cómo se dice?
        </div>
      )}
      {t >= tm.rightIn && (
        <div
          style={{
            position: 'absolute',
            top: 985,
            left: LEFT,
            width: WIDTH,
            height: 200,
            borderRadius: 38,
            background: C.celeste,
            border: '5px solid #fff',
            boxShadow: `0 24px 60px rgba(0,8,50,.35), 0 0 ${40 * right}px rgba(154,216,255,.8)`,
            display: 'flex',
            alignItems: 'center',
            gap: 28,
            padding: '0 40px',
            boxSizing: 'border-box',
            overflow: 'hidden',
            transform: `scale(${0.6 + 0.4 * right})`,
            opacity: Math.min(1, right * 2),
          }}
        >
          <Emoji char="✅" size={84} style={{ verticalAlign: 'middle', flexShrink: 0 }} />
          <div>
            <div style={{ color: C.marino, fontSize: 30, fontWeight: 800, letterSpacing: 1.5, textTransform: 'uppercase', opacity: 0.75 }}>
              Así sí
            </div>
            <div style={{ color: C.marino, fontSize: 68, fontWeight: 900, letterSpacing: -1.2 }}>{item.right}</div>
          </div>
          <div
            style={{
              position: 'absolute',
              top: -40,
              bottom: -40,
              width: 180,
              left: `${shine * 100}%`,
              background: 'linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.7), rgba(255,255,255,0))',
              transform: 'skewX(-20deg)',
            }}
          />
        </div>
      )}

      {/* 💡 El truco del profe */}
      {t >= tm.tipIn - 0.1 && (
        <div
          style={{
            position: 'absolute',
            top: 1235,
            left: LEFT,
            width: WIDTH,
            borderRadius: 34,
            background: 'rgba(8,28,110,.55)',
            border: '2px solid rgba(255,255,255,.25)',
            backdropFilter: 'blur(10px)',
            padding: '28px 34px 30px',
            boxSizing: 'border-box',
            display: 'flex',
            gap: 26,
            alignItems: 'flex-start',
            transform: `translateY(${(1 - tip) * 50}px)`,
            opacity: Math.min(1, tip * 2),
          }}
        >
          {teacher && (
            <Img
              src={staticFile(teacher.photo)}
              style={{
                width: 112,
                height: 112,
                borderRadius: '50%',
                objectFit: 'cover',
                objectPosition: '50% 20%',
                border: '4px solid #fff',
                flexShrink: 0,
              }}
            />
          )}
          <div>
            <div style={{ color: C.celeste, fontSize: 32, fontWeight: 800 }}>
              <Rich text={`💡 ${teacher ? `El truco de ${teacher.name}` : 'El truco'}`} />
            </div>
            <div style={{ marginTop: 6, color: '#fff', fontSize: 40, fontWeight: 600, lineHeight: 1.25, letterSpacing: -0.3 }}>
              {item.tip.slice(0, Math.floor(typed))}
              <span style={{ opacity: caret ? 1 : 0, fontWeight: 400 }}>|</span>
            </div>
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};

export const Errores: React.FC<{ spec: ErroresSpec; audio: AudioMap; timeline: ErroresTimeline }> = ({
  spec,
  audio,
  timeline,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const inOutro = t >= timeline.outro;
  const idx = timeline.items.findIndex((it) => t >= it.start - 0.05 && t < it.end + 0.1);

  return (
    <AbsoluteFill style={{ backgroundColor: C.azul }}>
      <Background
        theme={spec.theme}
        punchAt={[0, timeline.hookOut, ...timeline.items.map((it) => it.rightIn), ...timeline.flashes]}
      />
      <KineticHook
        show={spec.hook.show ?? spec.hook.say}
        words={audio.hook?.words}
        voiceAt={timeline.hookVoiceAt}
        out={timeline.hookOut}
        speech={audio.hook?.speechEnd ?? 3}
        emoji={spec.hook.emoji}
      />
      {t >= timeline.hookOut - 0.1 && !inOutro && (
        <>
          <Header title={spec.title} at={timeline.hookOut - 0.05} n={Math.max(1, idx + 1)} total={spec.items.length} />
          {idx >= 0 && <Card key={idx} item={spec.items[idx]} tm={timeline.items[idx]} teacher={spec.teacher} />}
          <div
            style={{
              position: 'absolute',
              top: 1505,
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
        </>
      )}
      {inOutro && (
        <Outro
          at={timeline.outro}
          ctaIn={timeline.ctaIn}
          cardIn={timeline.cardIn}
          tap={timeline.tap}
          top={spec.cta.top}
          bottom={spec.cta.bottom}
          theme={spec.theme}
        />
      )}
      <Flash at={timeline.flashes} />
      <SoundTrack voices={timeline.voices} sfx={timeline.sfx} audio={audio} music={spec.music} />
    </AbsoluteFill>
  );
};
