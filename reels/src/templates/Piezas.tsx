// "Holandés por piezas": palabras compuestas que se montan como piezas.
// Aparecen las piezas con su emoji → Yair dice la traducción literal → encajan con un clic y
// Yair dice la palabra en neerlandés → se revela qué es → el emoji vuela a su hueco del álbum.
// Movimiento tranquilo: entradas suaves sin rebote, nada tiembla ni gira.
import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Background, Flash, Outro, SoundTrack } from "../components/Scene";
import { Emoji, Rich } from "../components/Text";
import { C, FONT } from "../lib/brand";
import { splitEmoji } from "../lib/emoji";
import { loadFonts } from "../lib/fonts";
import type { PiezasTimeline, PiezasTiming } from "../lib/piezasTimeline";
import type { AudioMap, PiezasItem, PiezasSpec } from "../lib/types";

loadFonts();

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
/** Entradas suaves, sin rebote: lo que se mueve llega y se queda quieto. */
const easeOut = (x: number) => 1 - (1 - x) ** 3;
const ease = (frame: number, fps: number, at: number, dur = 0.35) =>
  interpolate(frame - at * fps, [0, dur * fps], [0, 1], {
    ...clamp,
    easing: easeOut,
  });
/** Color de cada pieza dentro de la palabra montada (sobre la tarjeta marino). */
const INK = ["#fff", C.celeste];

const split = (s: string) => {
  const parts = splitEmoji(s);
  return {
    emoji: parts.find((p) => p.type === "emoji")?.value,
    text: parts
      .filter((p) => p.type === "text")
      .map((p) => p.value)
      .join("")
      .trim(),
  };
};

/** "Y mi favorito: bichito del buen Dios…" → "bichito del buen Dios". */
const literalText = (s: string) => {
  const t = s
    .replace(/^.*?:\s*/, "")
    .replace(/[….]+$/, "")
    .trim();
  return t.charAt(0).toLowerCase() + t.slice(1);
};

/** Píldora de/het. */
const Art: React.FC<{ art: string; size: number }> = ({ art, size }) => (
  <span
    style={{
      display: "inline-block",
      background: C.celeste,
      color: C.marino,
      fontSize: size,
      fontWeight: 900,
      lineHeight: 1,
      padding: `${size * 0.18}px ${size * 0.42}px ${size * 0.22}px`,
      borderRadius: size * 0.4,
    }}
  >
    {art}
  </span>
);

// Álbum: un hueco por palabra, abajo.
const SLOT = 96;
const GAP = 14;
const slotX = (i: number, n: number) =>
  (1080 - (n * SLOT + (n - 1) * GAP)) / 2 + i * (SLOT + GAP);
const SLOT_TOP = 1330;
const BIG_TOP = 930;
const BIG = 210;

// Piezas: dos fichas con hueco amplio en medio para el "+".
const TILE_W = 380;
const TILE_H = 360;
const TILE_TOP = 470;
const TILE_GAP = 180;
const tileX = (k: number) =>
  (1080 - 2 * TILE_W - TILE_GAP) / 2 + k * (TILE_W + TILE_GAP);
const PLUS = 104;

const Album: React.FC<{ items: PiezasItem[]; tms: PiezasTiming[] }> = ({
  items,
  tms,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  return (
    <>
      {items.map((it, i) => {
        const tm = tms[i];
        const landed = t >= tm.collect + 0.3;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              top: SLOT_TOP,
              left: slotX(i, items.length),
              width: SLOT,
              height: SLOT,
              borderRadius: 28,
              // Hueco vacío: cristal claro (blanco translúcido con desenfoque, borde y filo de luz
              // arriba), sin capa oscura para que no se vea gris. Sin sombra exterior.
              ...(landed
                ? { background: "#fff" }
                : {
                    background:
                      "linear-gradient(145deg, rgba(255,255,255,0.32) 0%, rgba(255,255,255,0.14) 55%, rgba(255,255,255,0.22) 100%)",
                    backdropFilter: "blur(20px) saturate(120%)",
                    WebkitBackdropFilter: "blur(20px) saturate(120%)",
                    border: "1.5px solid rgba(255,255,255,0.55)",
                    boxShadow: "inset 0 1.5px 0 rgba(255,255,255,0.7), inset 0 -1px 0 rgba(255,255,255,0.15)",
                  }),
              boxSizing: "border-box",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              color: "#fff",
              fontFamily: FONT,
              fontWeight: 900,
              fontSize: 44,
            }}
          >
            {landed ? (
              <Emoji
                char={split(it.means).emoji ?? "⭐"}
                size={66}
                style={{ verticalAlign: "middle" }}
              />
            ) : (
              "?"
            )}
          </div>
        );
      })}
    </>
  );
};

const Tile: React.FC<{
  p: { nl: string; es: string; emoji: string; art?: string };
  at: number;
  x: number;
  merge: number;
}> = ({ p, at, x, merge }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame < at * fps) return null;
  const inP = ease(frame, fps, at, 0.3);
  const fs = Math.min(
    76,
    Math.floor((p.art ? 230 : 320) / (p.nl.length * 0.6)),
  );
  return (
    <div
      style={{
        position: "absolute",
        top: TILE_TOP,
        left: x,
        width: TILE_W,
        height: TILE_H,
        borderRadius: 44,
        background: "#fff",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        fontFamily: FONT,
        transform: `translateY(${30 * (1 - inP)}px)`,
        opacity: inP * (1 - merge),
      }}
    >
      <Emoji char={p.emoji} size={140} style={{ verticalAlign: "top" }} />
      <div
        style={{ display: "flex", alignItems: "center", gap: 14, marginTop: 8 }}
      >
        {p.art && <Art art={p.art} size={40} />}
        <span
          style={{
            color: C.marino,
            fontSize: fs,
            fontWeight: 900,
            letterSpacing: -1.5,
          }}
        >
          {p.nl}
        </span>
      </div>
      <div
        style={{
          color: "#5B6B8C",
          fontSize: 38,
          fontWeight: 600,
          marginTop: 4,
        }}
      >
        {p.es}
      </div>
    </div>
  );
};

const Plus: React.FC<{ at: number }> = ({ at }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = ease(frame, fps, at, 0.25);
  return (
    <div
      style={{
        position: "absolute",
        top: TILE_TOP + (TILE_H - PLUS) / 2,
        left: (1080 - PLUS) / 2,
        width: PLUS,
        height: PLUS,
        borderRadius: PLUS / 2,
        background: C.celeste,
        opacity: o,
      }}
    >
      {/* "+" dibujado, para que quede centrado al píxel */}
      <svg
        width={PLUS}
        height={PLUS}
        viewBox="0 0 100 100"
        style={{ display: "block" }}
      >
        <rect x="45" y="27" width="10" height="46" rx="5" fill={C.marino} />
        <rect x="27" y="45" width="46" height="10" rx="5" fill={C.marino} />
      </svg>
    </div>
  );
};

const Card: React.FC<{
  item: PiezasItem;
  tm: PiezasTiming;
  n: number;
  total: number;
  nlEnd: number;
}> = ({ item, tm, n, total, nlEnd }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const snapped = t >= tm.snap;
  const merge = interpolate(frame - tm.snap * fps, [0, 3], [0, 1], clamp);
  const word = ease(frame, fps, tm.snap + 0.08, 0.25);
  const lit = ease(frame, fps, tm.literal, 0.35);
  const revealed = t >= tm.reveal;
  const reveal = ease(frame, fps, tm.reveal, 0.35);
  const exit = interpolate(t, [tm.collect, tm.collect + 0.25], [0, 1], clamp);
  const me = split(item.means);
  const norm = (x: string) =>
    x
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .replace(/^(el|la|los|las|un|una)\s+/, "")
      .replace(/[^a-z ]/g, "")
      .trim();
  const sameAsMeaning = norm(literalText(item.literal)) === norm(me.text);

  // Palabra montada: cada pieza con su color.
  let pos = 0;
  const chunks = item.pieces.map((p, k) => {
    const len = p.nl.length;
    const text =
      k === item.pieces.length - 1
        ? item.word.slice(pos)
        : item.word.slice(pos, pos + len);
    pos += len;
    return { text, color: INK[k % INK.length] };
  });
  const wfs = Math.min(140, Math.floor(860 / (item.word.length * 0.58)));
  const playing = t >= tm.snap + 0.1 && t < nlEnd;

  // El emoji grande vuela a su hueco del álbum.
  const fly = interpolate(t, [tm.collect, tm.collect + 0.35], [0, 1], {
    ...clamp,
    easing: (x) => 1 - (1 - x) ** 3,
  });
  const fromX = 540 - BIG / 2;
  const toX = slotX(n - 1, total) + (SLOT - BIG) / 2;
  const toY = SLOT_TOP + (SLOT - BIG) / 2;

  return (
    <AbsoluteFill style={{ fontFamily: FONT }}>
      <AbsoluteFill style={{ opacity: 1 - exit }}>
        {/* Piezas */}
        {item.pieces.length === 2 && (
          <>
            <Tile
              p={item.pieces[0]}
              at={tm.drops[0]}
              x={tileX(0)}
              merge={merge}
            />
            <Tile
              p={item.pieces[1]}
              at={tm.drops[1]}
              x={tileX(1)}
              merge={merge}
            />
            {!snapped && t >= tm.drops[1] && <Plus at={tm.drops[1]} />}
          </>
        )}

        {/* Palabra montada */}
        {snapped && (
          <div
            style={{
              position: "absolute",
              top: 470,
              left: 36,
              right: 36,
              height: 300,
              borderRadius: 48,
              background: C.marino,
              border: "5px solid #fff",
              boxSizing: "border-box",
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "center",
              gap: 10,
              opacity: word,
              transform: `scale(${0.96 + 0.04 * word})`,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
              {item.art && <Art art={item.art} size={44} />}
              {/* Altavoz: se enciende mientras suena la palabra */}
              <svg
                width={52}
                height={44}
                viewBox="0 0 52 44"
                style={{ opacity: playing ? 1 : 0.4 }}
              >
                <path d="M4 15h9l12-10v34L13 29H4z" fill={C.celeste} />
                <path
                  d="M33 14a11 11 0 0 1 0 16M39 8a19 19 0 0 1 0 28"
                  stroke={C.celeste}
                  strokeWidth={4.5}
                  strokeLinecap="round"
                  fill="none"
                />
              </svg>
            </div>
            <div
              style={{
                fontSize: wfs,
                fontWeight: 900,
                letterSpacing: -4,
                lineHeight: 1.05,
              }}
            >
              {chunks.map((c, k) => (
                <span key={k} style={{ color: c.color }}>
                  {c.text}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* Traducción literal (solo en pantalla); si dice lo mismo que el significado, se va al revelarlo */}
        {t >= tm.literal && !(sameAsMeaning && t >= tm.reveal + 0.3) && (
          <div
            style={{
              position: "absolute",
              top: snapped ? 840 : 890,
              left: 40,
              right: 40,
              textAlign: "center",
              color: C.celeste,
              fontSize: snapped ? 48 : 60,
              fontWeight: 800,
              opacity: lit * (sameAsMeaning ? 1 - reveal : 1),
              textShadow: "0 6px 20px rgba(0,10,60,.4)",
            }}
          >
            «{literalText(item.literal)}»
          </div>
        )}

        {/* Qué es */}
        {revealed && (
          <div
            style={{
              position: "absolute",
              top: 1170,
              left: 0,
              right: 0,
              display: "flex",
              justifyContent: "center",
              alignItems: "center",
              gap: 18,
              color: "#fff",
              fontSize: me.text.length > 14 ? 80 : 96,
              fontWeight: 900,
              letterSpacing: -3,
              opacity: reveal,
              transform: `translateY(${16 * (1 - reveal)}px)`,
              textShadow: "0 10px 30px rgba(0,10,60,.45)",
            }}
          >
            {me.text}
            <Emoji char="✅" size={70} style={{ verticalAlign: "middle" }} />
          </div>
        )}
      </AbsoluteFill>

      {revealed && me.emoji && (
        <div
          style={{
            position: "absolute",
            left: interpolate(fly, [0, 1], [fromX, toX]),
            top: interpolate(fly, [0, 1], [BIG_TOP, toY]),
            width: BIG,
            height: BIG,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            transform: `scale(${(0.92 + 0.08 * reveal) * interpolate(fly, [0, 1], [1, 66 / BIG])})`,
            opacity: t >= tm.collect + 0.3 ? 0 : reveal,
            filter: "drop-shadow(0 18px 30px rgba(0,8,50,.35))",
          }}
        >
          <Emoji char={me.emoji} size={BIG} style={{ verticalAlign: "top" }} />
        </div>
      )}
    </AbsoluteFill>
  );
};

/** Foto desenfocada con el azul de la marca encima (como los reels con foto de fondo). Quieta. */
export const PhotoBackground: React.FC<{ src: string }> = ({ src }) => (
  <AbsoluteFill>
    {/* En gris y más clara para que, bajo el azul, se vean las formas (como en tus reels con foto) */}
    <Img
      src={staticFile(src)}
      style={{ width: '100%', height: '100%', objectFit: 'cover', filter: 'grayscale(1) contrast(1.5) brightness(1.3)' }}
    />
    <AbsoluteFill
      style={{
        background:
          'linear-gradient(180deg, rgba(48,112,218,.72) 0%, rgba(42,70,184,.72) 50%, rgba(36,28,150,.74) 100%)',
      }}
    />
  </AbsoluteFill>
);

/** "Hoy es *eerste kerstdag*…" → lo marcado en celeste. */
export const Marked: React.FC<{ text: string }> = ({ text }) => (
  <>
    {text.split("\n").map((line, li) => (
      <div key={li} style={{ marginTop: li ? 26 : 0 }}>
        {line.split("*").map((seg, i) =>
          i % 2 ? (
            <span
              key={i}
              style={{
                background: C.celeste,
                color: C.marino,
                fontWeight: 900,
                padding: "0 12px 4px",
                borderRadius: 12,
                whiteSpace: "nowrap",
              }}
            >
              {seg}
            </span>
          ) : (
            <Rich key={i} text={seg} />
          ),
        )}
      </div>
    ))}
  </>
);

export const Message: React.FC<{
  m: NonNullable<PiezasSpec["message"]>;
  at: number;
  out: number;
}> = ({ m, at, out }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = ease(frame, fps, at, 0.45);
  const b = ease(frame, fps, at + 0.25, 0.45);
  const { durationInFrames } = useVideoConfig();
  // Si el vídeo acaba en el mensaje, no se va.
  const o = out >= durationInFrames / fps - 0.05 ? 1 : 1 - interpolate(frame / fps, [out - 0.2, out], [0, 1], clamp);
  return (
    <AbsoluteFill
      style={{ fontFamily: FONT, opacity: o, alignItems: "center" }}
    >
      <div
        style={{
          position: "absolute",
          top: 520,
          width: 900,
          borderRadius: 56,
          background: C.crema,
          padding: "70px 64px 64px",
          boxSizing: "border-box",
          textAlign: "center",
          color: C.marino,
          opacity: a,
          transform: `translateY(${24 * (1 - a)}px)`,
        }}
      >
        <div
          style={{
            fontSize: 74,
            fontWeight: 900,
            letterSpacing: -2,
            lineHeight: 1.05,
            whiteSpace: "nowrap",
          }}
        >
          <Rich text={m.title} />
        </div>
        <div
          style={{
            marginTop: 40,
            fontSize: 44,
            fontWeight: 600,
            lineHeight: 1.35,
            opacity: b,
          }}
        >
          <Marked text={m.text} />
        </div>
        <div
          style={{ marginTop: 44, fontSize: 40, fontWeight: 800, opacity: b }}
        >
          {m.sign ?? "— Toda la familia Nawar"}{" "}
          <Emoji char="❤️" size={40} style={{ verticalAlign: "middle" }} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

/** Intro sin portada: la primera pantalla ya es la del juego. El título sale grande con un
 * mini zoom mientras Yair lo dice, debajo la frase del gancho; luego el título sube a su sitio
 * de cabecera y aparece el contador. */
export const Header: React.FC<{
  title: string;
  show: string;
  subAt: number;
  out: number;
  n: number;
  total: number;
}> = ({ title, show, subAt, out, n, total }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = 1; // el zoom de entrada lo hace toda la pantalla
  const appear = interpolate(frame, [0, 0.12 * fps], [0, 1], clamp);
  const p = ease(frame, fps, out, 0.45);
  const sub = ease(frame, fps, subAt, 0.3);
  const subOut = interpolate(frame / fps, [out - 0.3, out], [1, 0], clamp);
  return (
    <>
      <div
        style={{
          position: "absolute",
          top: interpolate(p, [0, 1], [620, 250]),
          left: 0,
          right: 0,
          display: "flex",
          justifyContent: "center",
          gap: 16,
          fontFamily: FONT,
          transform: `scale(${zoom * interpolate(p, [0, 1], [1.9, 1])})`,
          transformOrigin: "50% 0",
          opacity: appear,
        }}
      >
        <div
          style={{
            background: C.crema,
            color: C.marino,
            fontWeight: 900,
            fontSize: 46,
            padding: "12px 28px 14px",
            borderRadius: 18,
          }}
        >
          <Rich text={title} />
        </div>
        {p > 0 && (
          <div
            style={{
              background: C.celeste,
              color: C.marino,
              fontWeight: 900,
              fontSize: 46,
              padding: "12px 22px 14px",
              borderRadius: 18,
              opacity: p,
            }}
          >
            {n}/{total}
          </div>
        )}
      </div>
      {subOut > 0 && (
        <div
          style={{
            position: "absolute",
            top: 850,
            left: 80,
            right: 80,
            textAlign: "center",
            fontFamily: FONT,
            color: "#fff",
            fontSize: 74,
            fontWeight: 900,
            letterSpacing: -2,
            lineHeight: 1.12,
            opacity: sub * subOut,
            transform: `translateY(${20 * (1 - sub)}px)`,
            textShadow: "0 10px 30px rgba(0,10,60,.45)",
          }}
        >
          {show.split("*").map((seg, i) => (
            <span key={i} style={{ color: i % 2 ? C.celeste : "#fff" }}>
              <Rich text={seg} />
            </span>
          ))}
        </div>
      )}
    </>
  );
};

export const Piezas: React.FC<{
  spec: PiezasSpec;
  audio: AudioMap;
  timeline: PiezasTimeline;
}> = ({ spec, audio, timeline }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const inOutro = t >= timeline.outro;
  const msg = timeline.message;
  const inMessage = !!msg && t >= msg.in && !inOutro;
  const items = timeline.items;
  const idx = items.findIndex(
    (it, i) =>
      t >= it.start && (i === items.length - 1 || t < items[i + 1].start),
  );
  const albumIn = ease(frame, fps, 0.15, 0.4);

  return (
    <AbsoluteFill style={{ backgroundColor: C.azul }}>
      {/* Zoom de entrada (con whoosh) para enganchar desde el primer fotograma */}
      <AbsoluteFill
        style={{
          transform: `scale(${interpolate(frame, [0, 0.45 * fps], [1.3, 1], { ...clamp, easing: easeOut })})`,
        }}
      >
        {spec.bgPhoto ? <PhotoBackground src={spec.bgPhoto} /> : <Background theme="azul" />}
        {!inOutro && !inMessage && (
          <Header
            title={spec.title}
            show={spec.hook.show ?? spec.hook.say}
            subAt={timeline.hookSubAt}
            out={timeline.hookOut}
            n={Math.max(0, idx) + 1}
            total={spec.items.length}
          />
        )}
        {inMessage && spec.message && msg && (
          <Message m={spec.message} at={msg.in} out={msg.out} />
        )}
        {!inOutro && !inMessage && (
          <>
            {idx >= 0 && t >= timeline.hookOut && (
              <Card
                key={idx}
                item={spec.items[idx]}
                tm={items[idx]}
                n={idx + 1}
                total={spec.items.length}
                nlEnd={
                  items[idx].snap +
                  0.1 +
                  (audio[`item-${idx}-nl`]?.speechEnd ?? 0.8)
                }
              />
            )}
            <AbsoluteFill
              style={{
                opacity: albumIn,
                transform: `translateY(${40 * (1 - albumIn)}px)`,
              }}
            >
              <Album items={spec.items} tms={items} />
            </AbsoluteFill>
            {/* Logo de la escuela, con el mismo borde blanco que en el resto de reels */}
            <Img
              src={staticFile("brand/logo-nawar.webp")}
              style={{
                position: "absolute",
                top: 1490,
                left: (1080 - 170) / 2,
                width: 170,
                opacity: albumIn,
                filter:
                  "drop-shadow(3px 0 0 #fff) drop-shadow(-3px 0 0 #fff) drop-shadow(0 3px 0 #fff) drop-shadow(0 -3px 0 #fff) drop-shadow(0 10px 18px rgba(0,0,0,.25))",
              }}
            />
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
            theme="azul"
          />
        )}
      </AbsoluteFill>
      <Flash at={timeline.flashes} />
      <SoundTrack
        voices={timeline.voices}
        sfx={timeline.sfx}
        audio={audio}
        music={spec.music} musicLevel={spec.musicLevel}
      />
    </AbsoluteFill>
  );
};
