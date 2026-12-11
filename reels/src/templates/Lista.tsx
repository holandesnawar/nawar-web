// Plantilla "lista numerada" (10 expresiones con je, Ik ben aan het, sinónimos...).
//
//  1. Gancho: el texto entra palabra a palabra al ritmo de la voz (bass impact).
//  2. Lista: título arriba, barra de progreso y filas que esperan borrosas. Cada frase se
//     enfoca (whoosh), se ilumina palabra a palabra mientras suena y se teclea la traducción.
//  3. Cambio de página con subida metálica, brillo y flash.
//  4. Cierre con las cintas y la tarjeta del perfil: un dedo pulsa "Seguir" (bell ding).
import React from 'react';
import {
  AbsoluteFill,
  Img,
  interpolate,
  interpolateColors,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import { Background, Flash, Outro, SoundTrack } from '../components/Scene';
import { Emoji, Rich } from '../components/Text';
import { C, FONT } from '../lib/brand';
import { splitEmoji } from '../lib/emoji';
import { loadFonts } from '../lib/fonts';
import type { ItemTiming, ListaTimeline } from '../lib/timeline';
import type { AudioMap, ListaSpec, WordTime } from '../lib/types';

loadFonts();

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const easeOut = (x: number) => 1 - Math.pow(1 - x, 3);

const TITLE_TOP = 230;
const ROW_TOP = 520;
const ROW_H = 156;
const ROW_GAP = 32;
const ROW_W = 840;
const ROW_LEFT = (1080 - ROW_W) / 2;

/** Reparte los tiempos de las palabras dichas entre las palabras que se ven. */
const mapWords = (shown: number, spoken: WordTime[] | undefined, fallbackLen: number) =>
  Array.from({ length: shown }, (_, i) => {
    if (spoken?.length) return spoken[Math.min(spoken.length - 1, Math.floor((i * spoken.length) / shown))];
    const step = fallbackLen / Math.max(1, shown);
    return { w: '', start: i * step, end: (i + 1) * step };
  });

const clean = (w: string) => w.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');

// ───────────────────────────── 1. Gancho ─────────────────────────────

type HookWord = { text: string; strong: boolean };

/** "10 preguntas con *“je”* ... Holanda 🇳🇱" → palabras, con las *marcadas* resaltadas. */
const parseHook = (show: string): HookWord[] => {
  const out: HookWord[] = [];
  let strong = false;
  for (const raw of show.split(/\s+/).filter(Boolean)) {
    const opens = raw.startsWith('*');
    const closes = raw.endsWith('*') && raw.length > 1;
    if (opens) strong = true;
    const text = raw.replace(/\*/g, '');
    const onlyEmoji = splitEmoji(text).every((c) => c.type === 'emoji');
    if (onlyEmoji && out.length) out[out.length - 1].text += ` ${text}`;
    else out.push({ text, strong });
    if (closes) strong = false;
  }
  return out;
};

const Hook: React.FC<{ show: string; words?: WordTime[]; voiceAt: number; out: number; speech: number }> = ({
  show,
  words,
  voiceAt,
  out,
  speech,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  if (t > out + 0.4) return null;
  const list = parseHook(show);
  const times = mapWords(list.length, words, speech);
  const exit = interpolate(t, [out - 0.05, out + 0.3], [0, 1], clamp);
  // Temblor del golpe de bajo
  const shake = interpolate(frame, [0, 10], [1, 0], clamp);
  const logo = spring({ frame, fps, config: { damping: 12, stiffness: 160 } });

  return (
    <AbsoluteFill
      style={{
        transform: `translate(${Math.sin(frame * 2.1) * 14 * shake}px, ${Math.cos(frame * 2.7) * 10 * shake}px) scale(${1 + exit * 0.5})`,
        filter: `blur(${exit * 22}px)`,
        opacity: 1 - exit,
      }}
    >
      <Img
        src={staticFile('brand/logo-nawar.webp')}
        style={{
          position: 'absolute',
          top: 300,
          left: (1080 - 260) / 2,
          width: 260,
          transform: `scale(${logo})`,
          filter:
            'drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff) drop-shadow(0 12px 20px rgba(0,0,0,.25))',
        }}
      />
      <div
        style={{
          position: 'absolute',
          top: 560,
          left: 70,
          right: 70,
          height: 900,
          display: 'flex',
          flexWrap: 'wrap',
          justifyContent: 'center',
          alignContent: 'center',
          gap: '10px 24px',
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 104,
          lineHeight: 1.08,
          letterSpacing: -2,
          color: '#fff',
          textAlign: 'center',
        }}
      >
        {list.map((w, i) => {
          const at = voiceAt + times[i].start - 0.1;
          const s = spring({ frame: frame - at * fps, fps, config: { damping: 11, stiffness: 210, mass: 0.6 } });
          if (frame < at * fps) return <span key={i} style={{ opacity: 0 }}><Rich text={w.text} /></span>;
          return (
            <span
              key={i}
              style={{
                display: 'inline-block',
                transform: `translateY(${(1 - s) * 50}px) scale(${0.5 + 0.5 * s}) rotate(${w.strong ? -3 : 0}deg)`,
                opacity: Math.min(1, s * 2),
                textShadow: w.strong ? 'none' : '0 8px 28px rgba(0,10,60,.35)',
                ...(w.strong
                  ? {
                      background: C.celeste,
                      color: C.marino,
                      borderRadius: 24,
                      padding: '0 22px 10px',
                      boxShadow: '0 16px 34px rgba(0,20,80,.35)',
                    }
                  : {}),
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

// ───────────────────────────── 2. Lista ─────────────────────────────

const Header: React.FC<{ text: string; at: number; done: number; total: number }> = ({ text, at, done, total }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - at * fps, fps, config: { damping: 13, stiffness: 150 } });
  return (
    <>
      <div
        style={{
          position: 'absolute',
          top: TITLE_TOP,
          left: 0,
          right: 0,
          display: 'flex',
          justifyContent: 'center',
          transform: `translateY(${(1 - s) * -260}px) scale(${0.8 + 0.2 * s})`,
          opacity: Math.min(1, s * 2),
        }}
      >
        <div
          style={{
            background: C.crema,
            color: C.marino,
            fontFamily: FONT,
            fontWeight: 900,
            fontSize: 58,
            lineHeight: 1.16,
            letterSpacing: -0.8,
            textAlign: 'center',
            padding: '22px 38px 24px',
            borderRadius: 30,
            maxWidth: 940,
            boxShadow: '0 22px 50px rgba(3,15,70,.35), inset 0 -4px 0 rgba(27,35,126,.08)',
          }}
        >
          <Rich text={text} />
        </div>
      </div>
      <div
        style={{
          position: 'absolute',
          top: 448,
          left: ROW_LEFT + 10,
          width: ROW_W - 20,
          display: 'flex',
          alignItems: 'center',
          gap: 20,
          opacity: interpolate(s, [0.4, 1], [0, 1], clamp),
          fontFamily: FONT,
        }}
      >
        <div style={{ flex: 1, height: 12, borderRadius: 6, background: 'rgba(255,255,255,.22)', overflow: 'hidden' }}>
          <div
            style={{
              width: `${(done / total) * 100}%`,
              height: '100%',
              borderRadius: 6,
              background: `linear-gradient(90deg, ${C.celeste}, #fff)`,
              boxShadow: '0 0 18px rgba(154,216,255,.8)',
            }}
          />
        </div>
        <div style={{ color: '#fff', fontWeight: 800, fontSize: 36, minWidth: 92, textAlign: 'right', letterSpacing: -0.5 }}>
          {Math.min(total, Math.floor(done + 0.001))}/{total}
        </div>
      </div>
    </>
  );
};

const Row: React.FC<{
  n: number;
  nl: string;
  es: string;
  bullet: string;
  highlight?: string;
  words?: WordTime[];
  speech: number;
  timing: ItemTiming;
  page: { start: number; end: number };
  riser: number;
}> = ({ n, nl, es, bullet, highlight, words, speech, timing, page, riser }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const f = (t: number) => frame - t * fps;

  const enter = spring({ frame: f(timing.appear), fps, config: { damping: 14, stiffness: 160 } });
  // Salida "atravesando" la pantalla al cambiar de página
  const exit = interpolate(f(page.end), [-9, 0], [0, 1], { ...clamp, easing: (x) => x * x });

  const on = spring({ frame: f(timing.active), fps, config: { damping: 13, stiffness: 190 } });
  const off = spring({ frame: f(timing.inactive), fps, config: { damping: 200 } });
  const hi = Math.max(0, on - off);
  const focus = interpolate(f(timing.active), [0, 0.3 * fps], [0, 1], { ...clamp, easing: easeOut });

  const typed = interpolate(f(timing.reveal), [0, timing.typing * fps], [0, es.length], clamp);
  const revealed = f(timing.reveal) >= 0;
  const caret = revealed && typed < es.length && Math.floor(frame / 4) % 2 === 0;
  const bulletPop = spring({ frame: f(timing.reveal), fps, config: { damping: 9, stiffness: 220 } });

  const GLASS = 'rgba(120,185,255,0.30)';
  const bg = off > 0.001 ? interpolateColors(off, [0, 1], [C.crema, GLASS]) : interpolateColors(on, [0, 1], [GLASS, C.crema]);
  const upcoming = 1 - focus;
  // Texto: blanco esperando, azul oscuro mientras le toca y blanco otra vez al terminar.
  const ink = interpolateColors(hi, [0, 1], ['#FFFFFF', C.marino]);
  const past = off > 0.5;
  const top = ROW_TOP + timing.slot * (ROW_H + ROW_GAP);

  const nlWords = nl.split(' ');
  const wt = mapWords(nlWords.length, words, speech);
  // Brillo que recorre las filas durante la subida metálica
  const shine = riser > 0 && riser < 1 ? riser * 1.6 - 0.3 - timing.slot * 0.08 : -1;

  return (
    <div
      style={{
        position: 'absolute',
        top,
        left: ROW_LEFT,
        width: ROW_W,
        height: ROW_H,
        borderRadius: 34,
        background: bg,
        border: `2px solid rgba(255,255,255,${0.35 * (1 - hi)})`,
        backdropFilter: hi < 0.99 ? 'blur(6px)' : undefined,
        transform: `translateY(${(1 - enter) * 80}px) scale(${(0.9 + 0.1 * enter) * (1 + 0.05 * hi) * (1 + exit * 0.35)})`,
        opacity: Math.min(enter, 1 - exit),
        filter: exit > 0 ? `blur(${exit * 14}px)` : undefined,
        boxShadow:
          hi > 0.01
            ? `0 ${16 + 20 * hi}px ${36 + 40 * hi}px rgba(3,15,70,${0.2 + 0.25 * hi}), 0 0 0 ${5 * hi}px rgba(255,255,255,.55)`
            : `0 10px 26px rgba(3,15,70,${past ? 0.12 : 0})`,
        display: 'flex',
        alignItems: 'center',
        fontFamily: FONT,
        color: ink,
        zIndex: hi > 0.01 ? 2 : 1,
        overflow: 'hidden',
      }}
    >
      <div style={{ width: 150, display: 'flex', justifyContent: 'center' }}>
        <div
          style={{
            width: 96,
            height: 96,
            borderRadius: '50%',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            fontSize: 60,
            fontWeight: 900,
            letterSpacing: -1,
            background: hi > 0.01 ? `rgba(27,35,126,${hi})` : 'transparent',
            color: hi > 0.5 ? '#fff' : ink,
            transform: `scale(${1 + 0.08 * hi})`,
          }}
        >
          {n}
        </div>
      </div>
      <div style={{ width: 4, alignSelf: 'stretch', margin: '22px 0', background: ink, opacity: 0.35, borderRadius: 2 }} />
      <div
        style={{
          paddingLeft: 34,
          display: 'flex',
          flexDirection: 'column',
          gap: 6,
          filter: upcoming > 0.01 ? `blur(${upcoming * 11}px)` : undefined,
          opacity: 1 - 0.35 * upcoming,
        }}
      >
        <div style={{ fontSize: 54, fontWeight: hi > 0.5 ? 800 : 700, letterSpacing: -0.6, display: 'flex', gap: 14 }}>
          {nlWords.map((w, k) => {
            const said = f(timing.voiceAt + wt[k].start) >= 0;
            const pop = spring({ frame: f(timing.voiceAt + wt[k].start), fps, config: { damping: 10, stiffness: 240 } });
            const isKey = !!highlight && clean(w) === clean(highlight);
            const active = hi > 0.5 && off < 0.5;
            const dim = active && !said ? 0.3 : 1;
            return (
              <span
                key={k}
                style={{
                  display: 'inline-block',
                  opacity: dim,
                  transform: active && said ? `translateY(${(1 - pop) * -8}px)` : undefined,
                  ...(isKey && said
                    ? active
                      ? {
                          background: C.azul,
                          color: '#fff',
                          borderRadius: 14,
                          padding: '0 12px 4px',
                          margin: '0 -4px',
                          transform: `scale(${0.8 + 0.2 * pop}) rotate(-2deg)`,
                        }
                      : { color: C.celeste }
                    : {}),
                }}
              >
                {w}
              </span>
            );
          })}
        </div>
        <div
          style={{
            fontSize: 42,
            fontWeight: 600,
            height: 52,
            display: 'flex',
            alignItems: 'center',
            gap: 12,
            letterSpacing: -0.3,
            opacity: past ? 0.92 : 1,
          }}
        >
          {revealed && (
            <span style={{ display: 'inline-block', transform: `scale(${bulletPop})` }}>
              <Emoji char={bullet} size={44} style={{ verticalAlign: 'middle' }} />
            </span>
          )}
          <span>
            {revealed ? es.slice(0, Math.floor(typed)) : ''}
            <span style={{ opacity: caret ? 1 : 0, fontWeight: 400 }}>|</span>
          </span>
        </div>
      </div>
      {shine > -0.5 && shine < 1.5 && (
        <div
          style={{
            position: 'absolute',
            top: -40,
            bottom: -40,
            width: 160,
            left: `${shine * 100}%`,
            background: 'linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.55), rgba(255,255,255,0))',
            transform: 'skewX(-20deg)',
          }}
        />
      )}
    </div>
  );
};

// ───────────────────────────── Composición ─────────────────────────────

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
  const inList = t >= timeline.hookOut - 0.1 && !inOutro;

  // Progreso: cada frase cuenta cuando se termina de escribir su traducción.
  const done = timeline.items.reduce(
    (acc, it) => acc + interpolate(t, [it.reveal, it.reveal + it.typing], [0, 1], clamp),
    0,
  );

  // Cámara: se acerca un poco a la fila activa.
  const activeIdx = timeline.items.findIndex((it) => t >= it.active && t < it.inactive);
  const active = activeIdx >= 0 ? timeline.items[activeIdx] : null;
  const cam = active ? spring({ frame: frame - active.active * fps, fps, config: { damping: 20, stiffness: 90 } }) : 0;
  const camY = active ? ROW_TOP + active.slot * (ROW_H + ROW_GAP) + ROW_H / 2 : 960;

  // Subida metálica antes de cada cambio de página (0 → 1).
  const pg = timeline.pages[currentPage];
  const riser = currentPage < timeline.pages.length - 1 ? interpolate(t, [pg.end - 1.2, pg.end], [0, 1], clamp) : 0;

  return (
    <AbsoluteFill style={{ backgroundColor: C.azul }}>
      <Background theme={spec.theme} punchAt={[0, timeline.hookOut, ...timeline.flashes]} />
      <Hook
        show={spec.hook.show ?? spec.hook.say}
        words={audio.hook?.words}
        voiceAt={timeline.hookVoiceAt}
        out={timeline.hookOut}
        speech={audio.hook?.speechEnd ?? 3}
      />
      {inList && (
        <AbsoluteFill
          style={{
            transform: `scale(${1 + 0.025 * cam + 0.03 * riser})`,
            transformOrigin: `540px ${camY}px`,
          }}
        >
          <Header text={spec.title} at={timeline.hookOut - 0.05} done={done} total={spec.items.length} />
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
                highlight={spec.highlight}
                words={audio[`item-${i}`]?.words}
                speech={audio[`item-${i}`]?.speechEnd ?? 1}
                timing={tm}
                page={timeline.pages[tm.page]}
                riser={riser}
              />
            );
          })}
          <div
            style={{
              position: 'absolute',
              top: ROW_TOP + 5 * (ROW_H + ROW_GAP) + 6,
              width: '100%',
              textAlign: 'center',
              fontFamily: FONT,
              fontWeight: 600,
              fontSize: 32,
              color: 'rgba(255,255,255,.6)',
              letterSpacing: 0.3,
            }}
          >
            @holandes.nawar
          </div>
        </AbsoluteFill>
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
