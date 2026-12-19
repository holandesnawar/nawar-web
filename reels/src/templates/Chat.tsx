// Plantilla "chat": una conversación de mensajes en neerlandés, como en la pantalla del móvil.
//
//  1. Gancho rápido sobre el fondo de la marca (bass impact).
//  2. Se abre el chat (whoosh). Los mensajes llegan con "escribiendo…" o se teclean en la caja,
//     suenan con su voz (holandesa nativa / Yair) y debajo sale la traducción.
//  3. Giro: zoom al mensaje clave, se subraya el trozo con rotulador, subida metálica y
//     tarjeta con la explicación.
//  4. Cierre de la marca con la tarjeta del perfil.
import React from 'react';
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { TitleHook } from '../components/Hook';
import { Background, Flash, Outro, SoundTrack } from '../components/Scene';
import { Emoji, Rich } from '../components/Text';
import { C, FONT } from '../lib/brand';
import type { ChatTimeline } from '../lib/chatTimeline';
import { loadFonts } from '../lib/fonts';
import type { AudioMap, ChatMessage, ChatSpec } from '../lib/types';

loadFonts();

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

const IOS = {
  azul: '#0A84FF',
  gris: '#E9E9EB',
  texto: '#000000',
  secundario: '#8A8A8E',
  borde: '#D1D1D6',
  barra: '#F7F7F8',
  rotulador: '#FFE45C',
};

const CHAT_BOTTOM = 1415;
const INPUT_TOP = 1440;

// ───────────────────────────── Piezas de la pantalla ─────────────────────────────

const StatusBar: React.FC<{ time: string }> = ({ time }) => (
  <div
    style={{
      position: 'absolute',
      top: 34,
      left: 0,
      right: 0,
      height: 60,
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'space-between',
      padding: '0 80px 0 96px',
      fontFamily: FONT,
      fontWeight: 600,
      fontSize: 40,
      color: '#000',
    }}
  >
    <span>{time}</span>
    <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
      {/* cobertura */}
      <div style={{ display: 'flex', alignItems: 'flex-end', gap: 4, height: 26 }}>
        {[10, 15, 20, 26].map((h) => (
          <div key={h} style={{ width: 7, height: h, borderRadius: 2, background: '#000' }} />
        ))}
      </div>
      {/* wifi */}
      <svg width="38" height="28" viewBox="0 0 38 28">
        <path d="M19 26 L13 19 A9 9 0 0 1 25 19 Z" fill="#000" />
        <path d="M6.5 12.5 A18 18 0 0 1 31.5 12.5" stroke="#000" strokeWidth="4.5" fill="none" strokeLinecap="round" />
        <path d="M1.5 6.5 A26 26 0 0 1 36.5 6.5" stroke="#000" strokeWidth="4.5" fill="none" strokeLinecap="round" />
      </svg>
      {/* batería */}
      <div style={{ display: 'flex', alignItems: 'center', gap: 3 }}>
        <div style={{ width: 52, height: 26, borderRadius: 8, border: '2.5px solid rgba(0,0,0,.4)', padding: 3, boxSizing: 'border-box' }}>
          <div style={{ width: '78%', height: '100%', borderRadius: 4, background: '#000' }} />
        </div>
        <div style={{ width: 4, height: 9, borderRadius: 2, background: 'rgba(0,0,0,.4)' }} />
      </div>
    </div>
  </div>
);

const Header: React.FC<{ name: string; initials: string }> = ({ name, initials }) => (
  <div
    style={{
      position: 'absolute',
      top: 0,
      left: 0,
      right: 0,
      height: 360,
      background: IOS.barra,
      borderBottom: `2px solid ${IOS.borde}`,
      fontFamily: FONT,
    }}
  >
    <div style={{ position: 'absolute', top: 160, left: 44, color: IOS.azul, fontSize: 96, fontWeight: 500, lineHeight: 1 }}>‹</div>
    <div
      style={{
        position: 'absolute',
        top: 130,
        left: (1080 - 124) / 2,
        width: 124,
        height: 124,
        borderRadius: '50%',
        background: 'linear-gradient(180deg, #A9AEB8, #878C96)',
        color: '#fff',
        fontSize: 58,
        fontWeight: 600,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      {initials}
    </div>
    <div style={{ position: 'absolute', top: 270, left: 0, right: 0, textAlign: 'center', fontSize: 32, fontWeight: 500, color: '#000' }}>
      {name} <span style={{ color: IOS.secundario }}>›</span>
    </div>
  </div>
);

/** Texto del mensaje con el trozo clave marcado con rotulador (p de 0 a 1). */
const Marked: React.FC<{ text: string; mark?: string; p: number; sent: boolean }> = ({ text, mark, p, sent }) => {
  const i = mark ? text.indexOf(mark) : -1;
  if (i < 0 || p <= 0) return <Rich text={text} />;
  return (
    <>
      <Rich text={text.slice(0, i)} />
      <span
        style={{
          backgroundImage: `linear-gradient(${IOS.rotulador}, ${IOS.rotulador})`,
          backgroundRepeat: 'no-repeat',
          backgroundSize: `${p * 100}% 100%`,
          borderRadius: 10,
          padding: '0 8px',
          margin: '0 -4px',
          color: p > 0.4 ? C.marino : sent ? '#fff' : '#000',
          fontWeight: 700,
        }}
      >
        {mark}
      </span>
      <Rich text={text.slice(i + mark!.length)} />
    </>
  );
};

const Bubble: React.FC<{
  msg: ChatMessage;
  appear: number;
  trans: number;
  mark?: string;
  markP: number;
}> = ({ msg, appear, trans, mark, markP }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sent = msg.from === 'me';
  const s = spring({ frame: frame - appear * fps, fps, config: { damping: 14, stiffness: 260, mass: 0.6 } });
  const tr = interpolate(frame - trans * fps, [0, 8], [0, 1], clamp);
  return (
    // Crece desde 0 de alto para que el chat suba con suavidad
    <div style={{ maxHeight: s * 520, overflow: 'visible', flexShrink: 0 }}>
      <div
        style={{
          display: 'flex',
          flexDirection: 'column',
          alignItems: sent ? 'flex-end' : 'flex-start',
          padding: '0 40px',
          marginTop: 26,
        }}
      >
        <div
          style={{
            maxWidth: 760,
            background: sent ? IOS.azul : IOS.gris,
            color: sent ? '#fff' : IOS.texto,
            fontSize: 48,
            fontWeight: 500,
            lineHeight: 1.24,
            letterSpacing: -0.2,
            padding: '20px 32px 22px',
            borderRadius: 44,
            borderBottomRightRadius: sent ? 14 : 44,
            borderBottomLeftRadius: sent ? 44 : 14,
            transform: `scale(${0.6 + 0.4 * s})`,
            transformOrigin: sent ? 'bottom right' : 'bottom left',
            opacity: Math.min(1, s * 2),
          }}
        >
          <Marked text={msg.nl} mark={mark} p={markP} sent={sent} />
        </div>
        <div
          style={{
            marginTop: 8,
            padding: '0 14px',
            maxWidth: 760,
            textAlign: sent ? 'right' : 'left',
            fontSize: 34,
            fontWeight: 500,
            lineHeight: 1.25,
            color: '#6E6E73',
            opacity: tr,
            transform: `translateY(${(1 - tr) * 10}px)`,
          }}
        >
          {msg.es}
        </div>
      </div>
    </div>
  );
};

const TypingDots: React.FC<{ from: number }> = ({ from }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - from * fps, fps, config: { damping: 15, stiffness: 260 } });
  return (
    <div style={{ maxHeight: s * 160, flexShrink: 0 }}>
      <div style={{ padding: '0 40px', marginTop: 26 }}>
        <div
          style={{
            display: 'inline-flex',
            gap: 12,
            background: IOS.gris,
            borderRadius: 44,
            borderBottomLeftRadius: 14,
            padding: '30px 34px',
            transform: `scale(${s})`,
            transformOrigin: 'bottom left',
          }}
        >
          {[0, 1, 2].map((i) => (
            <div
              key={i}
              style={{
                width: 20,
                height: 20,
                borderRadius: '50%',
                background: '#8E8E93',
                opacity: 0.4 + 0.6 * Math.max(0, Math.sin((frame - i * 4) / 4)),
              }}
            />
          ))}
        </div>
      </div>
    </div>
  );
};

const InputBar: React.FC<{ text: string; caret: boolean }> = ({ text, caret }) => (
  <div
    style={{
      position: 'absolute',
      top: INPUT_TOP,
      left: 0,
      right: 0,
      height: 110,
      display: 'flex',
      alignItems: 'center',
      gap: 22,
      padding: '0 36px',
      fontFamily: FONT,
    }}
  >
    <div
      style={{
        width: 78,
        height: 78,
        borderRadius: '50%',
        background: '#EDEDF0',
        color: '#7C7C82',
        fontSize: 54,
        fontWeight: 400,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        flexShrink: 0,
      }}
    >
      +
    </div>
    <div
      style={{
        flex: 1,
        height: 88,
        borderRadius: 44,
        border: `2.5px solid ${IOS.borde}`,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        padding: '0 10px 0 30px',
        fontSize: 38,
        fontWeight: 500,
        color: text ? '#000' : '#B0B0B5',
        overflow: 'hidden',
        whiteSpace: 'nowrap',
      }}
    >
      <span>
        {text.length > 30 ? `…${text.slice(-29)}` : text || 'Mensaje'}
        {caret && <span style={{ color: IOS.azul, fontWeight: 400 }}>|</span>}
      </span>
      {text && (
        <div
          style={{
            width: 66,
            height: 66,
            borderRadius: '50%',
            background: IOS.azul,
            color: '#fff',
            fontSize: 40,
            fontWeight: 800,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            flexShrink: 0,
          }}
        >
          ↑
        </div>
      )}
    </div>
  </div>
);


// ───────────────────────────── Quiz ─────────────────────────────

const VERDE = '#34C759';

const Quiz: React.FC<{ quiz: NonNullable<ChatSpec['quiz']>; tm: ChatTimeline['quiz'] }> = ({ quiz, tm }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const f = (s: number) => frame - s * fps;
  const inP = interpolate(f(tm.in), [0, 6], [0, 1], clamp);
  const outP = interpolate(f(tm.out), [0, 7], [0, 1], clamp);
  const v = Math.min(inP, 1 - outP);
  const q = spring({ frame: f(tm.in), fps, config: { damping: 13, stiffness: 220 } });
  const answered = t >= tm.answer;
  const ans = spring({ frame: f(tm.answer), fps, config: { damping: 10, stiffness: 240 } });
  const tick = tm.ticks.filter((k) => t >= k).length; // 1, 2, 3
  const tickPop = tick ? spring({ frame: f(tm.ticks[tick - 1]), fps, config: { damping: 9, stiffness: 300 } }) : 0;
  const explain = spring({ frame: f(tm.answer + 0.15), fps, config: { damping: 14, stiffness: 180 } });

  return (
    <AbsoluteFill style={{ background: `rgba(0,10,40,${0.62 * v})`, fontFamily: FONT, opacity: v }}>
      <div
        style={{
          position: 'absolute',
          top: 400,
          left: 60,
          right: 60,
          textAlign: 'center',
          color: '#fff',
          fontSize: 72,
          fontWeight: 900,
          letterSpacing: -1.5,
          lineHeight: 1.08,
          transform: `scale(${0.7 + 0.3 * q})`,
        }}
      >
        <Rich text={quiz.question} />
      </div>
      {/* Cuenta atrás */}
      {!answered && tick > 0 && (
        <div
          style={{
            position: 'absolute',
            top: 540,
            left: (1080 - 150) / 2,
            width: 150,
            height: 150,
            borderRadius: '50%',
            background: C.celeste,
            color: C.marino,
            fontSize: 96,
            fontWeight: 900,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            transform: `scale(${0.6 + 0.4 * tickPop})`,
            boxShadow: '0 0 0 12px rgba(154,216,255,.25)',
          }}
        >
          {4 - tick}
        </div>
      )}
      {quiz.options.map((o, k) => {
        const s = spring({ frame: f(tm.options[k]), fps, config: { damping: 13, stiffness: 260 } });
        const ok = k === quiz.correct;
        const bg = answered && ok ? VERDE : '#fff';
        return (
          <div
            key={k}
            style={{
              position: 'absolute',
              top: 730 + k * 165,
              left: 90,
              width: 900,
              height: 140,
              borderRadius: 36,
              background: bg,
              boxShadow: '0 18px 40px rgba(0,0,0,.3)',
              display: 'flex',
              alignItems: 'center',
              gap: 28,
              padding: '0 34px',
              boxSizing: 'border-box',
              transform: `translateX(${(1 - s) * (k % 2 ? 700 : -700)}px) scale(${answered && ok ? 1 + 0.06 * ans : 1})`,
              opacity: answered && !ok ? 0.38 : 1,
            }}
          >
            <div
              style={{
                width: 84,
                height: 84,
                borderRadius: '50%',
                background: answered && ok ? '#fff' : C.marino,
                color: answered && ok ? VERDE : '#fff',
                fontSize: 48,
                fontWeight: 900,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                flexShrink: 0,
              }}
            >
              {'ABC'[k]}
            </div>
            <div style={{ flex: 1, fontSize: 50, fontWeight: 800, letterSpacing: -0.8, color: answered && ok ? '#fff' : C.marino }}>{o}</div>
            {answered && (
              <Emoji char={ok ? '✅' : '❌'} size={70} style={{ verticalAlign: 'middle', transform: `scale(${ans})` }} />
            )}
          </div>
        );
      })}
      {answered && (
        <div
          style={{
            position: 'absolute',
            top: 1240,
            left: 90,
            width: 900,
            borderRadius: 34,
            background: C.marino,
            color: '#fff',
            padding: '28px 36px 32px',
            boxSizing: 'border-box',
            fontSize: 42,
            fontWeight: 600,
            lineHeight: 1.28,
            transform: `translateY(${(1 - explain) * 60}px)`,
            opacity: explain,
          }}
        >
          <Rich text={`💡 ${quiz.explain}`} />
        </div>
      )}
    </AbsoluteFill>
  );
};

// ───────────────────────────── Composición ─────────────────────────────

export const Chat: React.FC<{ spec: ChatSpec; audio: AudioMap; timeline: ChatTimeline }> = ({ spec, audio, timeline }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const inOutro = t >= timeline.outro;
  const rv = timeline.reveal;

  // El chat sube como al abrir la app
  const open = spring({ frame: frame - timeline.chatIn * fps, fps, config: { damping: 18, stiffness: 120 } });
  // Zoom al mensaje clave y vuelta
  const zoomIn = spring({ frame: frame - rv.zoom * fps, fps, config: { damping: 18, stiffness: 120 } });
  const zoomOut = spring({ frame: frame - rv.out * fps, fps, config: { damping: 200 } });
  const zoom = Math.max(0, zoomIn - zoomOut);
  const markP = interpolate(t, [rv.mark, rv.mark + 0.35], [0, 1], clamp);
  const card = spring({ frame: frame - rv.card * fps, fps, config: { damping: 12, stiffness: 160 } });
  const cardOut = interpolate(t, [rv.out - 0.05, rv.out + 0.2], [0, 1], clamp);
  const cardV = Math.max(0, Math.min(card, 1 - cardOut));

  // Lo que se está tecleando en la caja
  const typingMsg = spec.messages.findIndex((m, i) => m.from === 'me' && t >= timeline.messages[i].typing && t < timeline.messages[i].appear);
  let boxText = '';
  if (typingMsg >= 0) {
    const m = timeline.messages[typingMsg];
    const dur = m.appear - 0.15 - m.typing;
    const n = Math.floor(interpolate(t, [m.typing, m.typing + dur], [0, spec.messages[typingMsg].nl.length], clamp));
    boxText = spec.messages[typingMsg].nl.slice(0, n);
  }
  const dotsFor = spec.messages.findIndex(
    (m, i) => m.from === 'them' && t >= timeline.messages[i].typing && t < timeline.messages[i].appear,
  );

  return (
    <AbsoluteFill style={{ backgroundColor: C.azul }}>
      <Background theme="azul" punchAt={[0, rv.card, ...timeline.flashes]} />
      <TitleHook
        show={spec.hook.show ?? spec.hook.say}
        words={audio.hook?.words}
        voiceAt={timeline.hookVoiceAt}
        out={timeline.hookOut}
        speech={audio.hook?.speechEnd ?? 3}
        emoji={spec.hook.emoji}
      />
      {t >= timeline.chatIn && !inOutro && (
        <AbsoluteFill
          style={{
            transform: `translateY(${(1 - open) * 1900}px) scale(${0.92 + 0.08 * open})`,
            borderRadius: 70 * (1 - open),
            overflow: 'hidden',
            background: '#fff',
            fontFamily: FONT,
            boxShadow: '0 -30px 80px rgba(0,0,0,.3)',
          }}
        >
          <AbsoluteFill style={{ transform: `scale(${1 + 0.1 * zoom})`, transformOrigin: '540px 1250px' }}>
            {/* Mensajes, pegados abajo: los nuevos empujan a los anteriores hacia arriba */}
            <div
              style={{
                position: 'absolute',
                left: 0,
                right: 0,
                top: 360,
                height: CHAT_BOTTOM - 360,
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'flex-end',
                overflow: 'hidden',
              }}
            >
              <div style={{ textAlign: 'center', fontSize: 28, fontWeight: 500, color: IOS.secundario, marginBottom: 6 }}>
                Hoy {spec.time}
              </div>
              {spec.messages.map((m, i) =>
                t >= timeline.messages[i].appear ? (
                  <Bubble
                    key={i}
                    msg={m}
                    appear={timeline.messages[i].appear}
                    trans={timeline.messages[i].trans}
                    mark={spec.reveal && i === spec.reveal.message ? spec.reveal.mark : undefined}
                    markP={spec.reveal && i === spec.reveal.message ? markP : 0}
                  />
                ) : null,
              )}
              {dotsFor >= 0 && <TypingDots from={timeline.messages[dotsFor].typing} />}
            </div>
            <Header name={spec.contact.name} initials={spec.contact.initials} />
            <StatusBar time={spec.time} />
            <InputBar text={boxText} caret={typingMsg >= 0 && Math.floor(frame / 4) % 2 === 0} />
            <div
              style={{
                position: 'absolute',
                top: 1575,
                width: '100%',
                textAlign: 'center',
                fontSize: 28,
                fontWeight: 600,
                color: '#B5B5BA',
              }}
            >
              @holandes.nawar
            </div>
          </AbsoluteFill>
          {/* Explicación del giro */}
          {spec.reveal && cardV > 0.001 && (
            <AbsoluteFill style={{ background: `rgba(0,10,40,${0.45 * cardV})` }}>
              <div
                style={{
                  position: 'absolute',
                  top: 520,
                  left: 80,
                  width: 920,
                  borderRadius: 48,
                  background: C.marino,
                  boxShadow: '0 40px 90px rgba(0,0,0,.45)',
                  padding: '46px 50px 52px',
                  boxSizing: 'border-box',
                  color: '#fff',
                  transform: `translateY(${(1 - cardV) * 120}px) scale(${0.85 + 0.15 * cardV})`,
                  opacity: Math.min(1, cardV * 1.6),
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
                  <Img
                    src={staticFile('brand/avatar-nawar.png')}
                    style={{ width: 64, height: 64, borderRadius: '50%', border: '3px solid #fff' }}
                  />
                  <div style={{ fontSize: 32, fontWeight: 700, color: C.celeste }}>
                    <Rich text="💡 Ojo con esto" />
                  </div>
                </div>
                <div style={{ marginTop: 22, fontSize: 82, fontWeight: 900, letterSpacing: -2, lineHeight: 1.05 }}>
                  <Rich text={spec.reveal!.title} />
                </div>
                <div style={{ marginTop: 18, fontSize: 42, fontWeight: 600, lineHeight: 1.3, color: 'rgba(255,255,255,.92)' }}>
                  {spec.reveal!.text}
                </div>
              </div>
            </AbsoluteFill>
          )}
        </AbsoluteFill>
      )}
      {spec.quiz && t >= timeline.quiz.in && t < timeline.quiz.out + 0.3 && !inOutro && (
        <Quiz quiz={spec.quiz} tm={timeline.quiz} />
      )}
      {inOutro && (
        <Outro
          at={timeline.outro}
          ctaIn={timeline.ctaIn}
          cardIn={timeline.cardIn}
          tap={timeline.tap}
          top={spec.cta.top}
          bottom={spec.cta.bottom}
          theme="azul"
        />
      )}
      <Flash at={timeline.flashes} />
      <SoundTrack voices={timeline.voices} sfx={timeline.sfx} audio={audio} music={spec.music} />
    </AbsoluteFill>
  );
};

// ───────────────────────────── Portada ─────────────────────────────

/** Portada: fondo de la marca, título y un trozo del chat con el giro marcado. */
export const ChatPortada: React.FC<{ spec: ChatSpec }> = ({ spec }) => {
  if (!spec.cover) return null;
  const cover = spec.cover;
  const i = spec.reveal?.message ?? spec.quiz?.message ?? 1;
  const pair = [spec.messages[i - 1], spec.messages[i]].filter(Boolean);
  return (
    <AbsoluteFill style={{ backgroundColor: C.azul, fontFamily: FONT }}>
      <Img src={staticFile('brand/bg-azul.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      <AbsoluteFill
        style={{
          background:
            'radial-gradient(ellipse 70% 45% at 50% 45%, rgba(120,190,255,.30), rgba(0,0,0,0) 70%), radial-gradient(ellipse 90% 75% at 50% 45%, rgba(0,0,0,0) 55%, rgba(4,14,60,.5) 100%)',
        }}
      />
      <Img
        src={staticFile('brand/logo-nawar.webp')}
        style={{
          position: 'absolute',
          top: 360,
          left: (1080 - 230) / 2,
          width: 230,
          filter: 'drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff)',
        }}
      />
      <div style={{ position: 'absolute', top: 540, left: 0, right: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 22 }}>
        <div style={{ color: '#fff', fontSize: 80, fontWeight: 800, letterSpacing: -1.5, lineHeight: 1.1, textAlign: 'center' }}>
          <Rich text={cover.title} />
        </div>
        <div style={{ background: C.celeste, color: C.marino, fontSize: 62, fontWeight: 800, padding: '6px 28px 12px', borderRadius: 20 }}>
          {cover.pill}
        </div>
      </div>
      <div
        style={{
          position: 'absolute',
          top: 905,
          left: 90,
          width: 900,
          borderRadius: 56,
          background: '#fff',
          boxShadow: '0 30px 70px rgba(0,8,50,.4)',
          padding: '14px 0 38px',
        }}
      >
        {pair.map((m, k) => {
          const sent = m.from === 'me';
          return (
            <div key={k} style={{ display: 'flex', justifyContent: sent ? 'flex-end' : 'flex-start', padding: '24px 34px 0' }}>
              <div
                style={{
                  maxWidth: 740,
                  background: sent ? IOS.azul : IOS.gris,
                  color: sent ? '#fff' : '#000',
                  fontSize: 44,
                  fontWeight: 500,
                  lineHeight: 1.26,
                  padding: '20px 32px 22px',
                  borderRadius: 44,
                  borderBottomRightRadius: sent ? 14 : 44,
                  borderBottomLeftRadius: sent ? 44 : 14,
                }}
              >
                <Marked text={m.nl} mark={k === pair.length - 1 ? spec.reveal?.mark : undefined} p={1} sent={sent} />
              </div>
            </div>
          );
        })}
      </div>
      {cover.emoji && (
        <div style={{ position: 'absolute', left: 860, top: 820, transform: 'rotate(10deg)' }}>
          <Emoji char={cover.emoji} size={150} sticker style={{ verticalAlign: 'top' }} />
        </div>
      )}
      <div style={{ position: 'absolute', top: 1500, left: 0, right: 0, display: 'flex', justifyContent: 'center' }}>
        <div
          style={{
            border: '3px solid rgba(255,255,255,.85)',
            color: '#fff',
            borderRadius: 60,
            padding: '12px 46px 16px',
            fontSize: 42,
            fontWeight: 500,
          }}
        >
          @holandes.nawar
        </div>
      </div>
    </AbsoluteFill>
  );
};
