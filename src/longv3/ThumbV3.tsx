// Long V3 – Vorschaubilder 1280×720 im Broadcast-Look des Videos (Besitzer-Referenzen 06.12., ChatGPT).
// Varianten: missing (A „WHAT'S MISSING?“), score (B „CAN YOU GET 40/50?“), real (C „ONLY 1 IS REAL“).
// Nur echte Aufgaben aus dem Video zeigen; Flaggen aus public/flags (flag-icons, MIT). Ecke unten rechts frei (Videolänge).
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {COL, FONT_HEAD, FONT_TEXT, loadLocalFonts} from './design';
import {WORLD_DOTS} from './worldDots';

loadLocalFonts();

export type ThumbV3Props = {
  variant: 'missing' | 'score' | 'real';
  /** Hauptflagge (missing/score) bzw. Flagge A (real) */
  flag: string;
  /** Flagge B (real) */
  flagB?: string;
  /** Position der Lücke im 640×480-Raster */
  hole?: [number, number];
  /** Länder-Etikett unter/über der Flagge */
  label?: string;
  /** Überschrift (real) bzw. Kicker oben (real) */
  kicker?: string;
};

const SH = '8px 10px 0 rgba(0,20,14,0.55)';
const flagSrc = (f: string) => staticFile(`flags/${f}.svg`);

const Bg: React.FC = () => (
  <AbsoluteFill style={{background: `linear-gradient(160deg, ${COL.bg} 0%, #05352A 55%, ${COL.dark} 100%)`}}>
    <svg width={1280} height={720} style={{position: 'absolute', inset: 0}}>
      <polygon points="-120,720 300,0 520,0 100,720" fill={COL.green2} opacity={0.25} />
      <polygon points="900,720 1240,0 1330,0 990,720" fill={COL.green2} opacity={0.2} />
      <polygon points="1080,720 1400,0 1440,0 1120,720" fill={COL.dark} opacity={0.35} />
      {WORLD_DOTS.map(([lon, lat], i) => (
        <circle key={i} cx={330 + ((lon + 180) / 360) * 960} cy={20 + ((80 - lat) / 138) * 440} r={2.8} fill="#2FA866" opacity={0.42} />
      ))}
    </svg>
  </AbsoluteFill>
);

const Globe: React.FC<{d: number}> = ({d}) => (
  <svg width={d} height={d} viewBox="0 0 60 60">
    <circle cx={30} cy={30} r={26} fill={COL.dark} stroke={COL.gold} strokeWidth={4} />
    <ellipse cx={30} cy={30} rx={11} ry={26} fill="none" stroke={COL.gold} strokeWidth={3} />
    <path d="M4 30 H56 M9 17 H51 M9 43 H51 M30 4 V56" stroke={COL.gold} strokeWidth={3} fill="none" />
  </svg>
);

const Logo: React.FC = () => (
  <div style={{position: 'absolute', left: 30, top: 16, width: 340, height: 130, transform: 'rotate(-7deg)'}}>
    <div style={{position: 'absolute', left: 0, top: 8, width: 290, height: 112, background: COL.dark, border: `4px solid ${COL.cream}`, borderRadius: 18, transform: 'skewX(-10deg)', boxShadow: `0 0 0 4px ${COL.gold}, ${SH}`}} />
    <div style={{position: 'absolute', left: 22, top: 14, fontFamily: FONT_HEAD, lineHeight: 0.9}}>
      <div style={{fontSize: 34, color: COL.cream}}>COULD YOU</div>
      <div style={{fontSize: 62, color: COL.gold, marginLeft: 26}}>PASS?</div>
    </div>
    <div style={{position: 'absolute', left: 282, top: 26}}>
      <Globe d={74} />
    </div>
  </div>
);

/** Schräger Textkasten; Schrift etwas gestreckt (scaleY) wie in der Referenz */
const Box: React.FC<{x: number; y: number; w: number; h: number; text: string; size: number; bg: string; color: string; rot?: number; stretch?: number; slashes?: boolean}> = ({x, y, w, h, text, size, bg, color, rot = 0, stretch = 1.25, slashes}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, transform: `rotate(${rot}deg)`}}>
    {slashes ? (
      <>
        <div style={{position: 'absolute', left: -34, top: 6, width: 16, height: h - 12, background: COL.gold, transform: 'skewX(-18deg)'}} />
        <div style={{position: 'absolute', right: -34, top: 6, width: 16, height: h - 12, background: COL.gold, transform: 'skewX(-18deg)'}} />
      </>
    ) : null}
    <div style={{position: 'absolute', inset: 0, background: bg, borderRadius: 10, transform: 'skewX(-10deg)', boxShadow: SH}} />
    <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT_HEAD, fontSize: size, color, whiteSpace: 'nowrap', transform: `scaleY(${stretch})`, letterSpacing: -1}}>{text}</div>
  </div>
);

const Card: React.FC<{x: number; y: number; w: number; flag: string; rot?: number; hole?: [number, number]; holeD?: number; q?: boolean}> = ({x, y, w, flag, rot = 0, hole, holeD = 0.5, q = true}) => {
  const h = (w * 3) / 4;
  const d = w * holeD;
  return (
    <div style={{position: 'absolute', left: x, top: y, width: w + 20, height: h + 20, transform: `rotate(${rot}deg)`, background: COL.cream, borderRadius: 26, padding: 10, boxSizing: 'border-box', boxShadow: SH}}>
      <div style={{position: 'relative', width: w, height: h, borderRadius: 16, overflow: 'hidden'}}>
        <Img src={flagSrc(flag)} style={{width: '100%', height: '100%', objectFit: 'contain'}} />
        {hole ? (
          <div style={{position: 'absolute', left: (hole[0] / 640) * w - d / 2, top: (hole[1] / 480) * h - d / 2, width: d, height: d, borderRadius: '50%', border: `${Math.max(6, w * 0.014)}px dashed ${COL.gold}`, background: 'rgba(0,37,27,0.55)', boxShadow: `0 0 0 4px ${COL.dark}`, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
            {q ? <span style={{fontFamily: FONT_HEAD, fontSize: d * 0.62, color: COL.gold, textShadow: `5px 6px 0 ${COL.dark}`, WebkitTextStroke: `4px ${COL.dark}`}}>?</span> : null}
          </div>
        ) : null}
      </div>
    </div>
  );
};

const Chip: React.FC<{x: number; y: number; text: string; size?: number; rot?: number}> = ({x, y, text, size = 40, rot = 0}) => (
  <div style={{position: 'absolute', left: x, top: y, transform: `rotate(${rot}deg)`, fontFamily: FONT_HEAD, fontSize: size, color: COL.black, background: COL.cream, border: `5px solid ${COL.gold}`, borderRadius: 18, padding: '4px 24px', boxShadow: SH}}>{text}</div>
);

const Tab: React.FC<{x: number; y: number; l: string}> = ({x, y, l}) => (
  <div style={{position: 'absolute', left: x, top: y, width: 150, height: 76}}>
    <div style={{position: 'absolute', inset: 0, background: COL.gold, border: `4px solid ${COL.dark}`, borderRadius: 14, clipPath: 'polygon(14% 0, 86% 0, 100% 100%, 0 100%)'}} />
    <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT_HEAD, fontSize: 60, color: COL.black, paddingTop: 4}}>{l}</div>
  </div>
);

export const ThumbV3: React.FC<ThumbV3Props> = (p) => (
  <AbsoluteFill style={{overflow: 'hidden'}}>
    <Bg />
    {p.variant === 'missing' ? (
      <>
        <Card x={28} y={176} w={600} flag={p.flag} hole={p.hole} holeD={0.62} />
        {p.label ? <Chip x={200} y={600} text={p.label} size={42} /> : null}
        <Box x={690} y={128} w={540} h={160} text="WHAT'S" size={118} bg={COL.cream} color={COL.black} rot={-4} />
        <Box x={660} y={300} w={590} h={200} text="MISSING?" size={104} bg={COL.gold} color={COL.black} rot={-5} stretch={1.5} />
      </>
    ) : p.variant === 'score' ? (
      <>
        <Card x={780} y={100} w={450} flag={p.flag} rot={-5} hole={p.hole} holeD={0.26} />
        {p.label ? <Chip x={812} y={104} text={p.label} size={32} rot={-5} /> : null}
        <Box x={44} y={200} w={700} h={180} text="CAN YOU GET" size={92} bg={COL.cream} color={COL.black} rot={-4} stretch={1.45} />
        <Box x={36} y={392} w={760} h={292} text="40/50?" size={176} bg={COL.gold} color={COL.black} rot={-4} stretch={1.5} />
      </>
    ) : (
      <>
        <Box x={640} y={30} w={440} h={72} text={p.kicker ?? 'FLAG QUIZ'} size={52} bg={COL.cream} color={COL.black} rot={-2} stretch={1.15} slashes />
        <div style={{position: 'absolute', left: 50, top: 150, width: 1180, height: 148, transform: 'rotate(-2deg)'}}>
          <div style={{position: 'absolute', left: -36, top: 10, width: 18, height: 128, background: COL.gold, transform: 'skewX(-18deg)'}} />
          <div style={{position: 'absolute', right: -36, top: 10, width: 18, height: 128, background: COL.gold, transform: 'skewX(-18deg)'}} />
          <div style={{position: 'absolute', inset: 0, background: COL.cream, borderRadius: 12, transform: 'skewX(-10deg)', boxShadow: SH}} />
          <div style={{position: 'absolute', right: 14, top: 12, bottom: 12, width: 440, background: COL.dark, borderRadius: 12, transform: 'skewX(-10deg)'}} />
          <div style={{position: 'absolute', left: 40, top: 0, bottom: 0, width: 690, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT_HEAD, fontSize: 118, color: COL.black, transform: 'scaleY(1.2)', letterSpacing: -2, whiteSpace: 'nowrap'}}>ONLY 1 IS</div>
          <div style={{position: 'absolute', right: 14, top: 0, bottom: 0, width: 440, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT_HEAD, fontSize: 124, color: COL.gold, transform: 'scaleY(1.2) skewX(-8deg)', letterSpacing: -2}}>REAL</div>
        </div>
        <Card x={66} y={370} w={380} flag={p.flag} />
        <Card x={636} y={370} w={380} flag={p.flagB ?? p.flag} />
        <Tab x={181} y={318} l="A" />
        <Tab x={751} y={318} l="B" />
        <div style={{position: 'absolute', left: 452, top: 372, width: 190, textAlign: 'center', fontFamily: FONT_HEAD, fontSize: 250, color: COL.gold, textShadow: `8px 10px 0 ${COL.dark}`, transform: 'rotate(8deg)'}}>?</div>
      </>
    )}
    <Logo />
  </AbsoluteFill>
);
