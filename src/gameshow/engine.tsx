// Gameshow Redesign V1 – gemeinsame Engine für alle 5 Themes (Flagcade, Grand Quiz, Passport Quest, Flag League,
// Flag Investigators). Jedes Theme liefert eigene Short- (1080×1920) und Long-Ansichten (1920×1080), die nur
// einen FrameState bekommen. Alles framebasiert/deterministisch (kein Math.random, keine CSS-Timer, kein Netz).
import React from 'react';
import {Img, continueRender, delayRender, interpolate, spring, staticFile} from 'remotion';

// ---------- Schriften (lokal, OFL – public/fonts/gameshow, Quelle: @fontsource) ----------
export const F = {
  pixel: 'GS Pixelify',
  barlow: 'GS Barlow Condensed',
  archivo: 'GS Archivo Black',
  sora: 'GS Sora',
  bowlby: 'GS Bowlby One SC',
  dmsans: 'GS DM Sans',
  teko: 'GS Teko',
  anton: 'GS Anton',
  mono: 'GS IBM Plex Mono',
};
const FONT_FILES: [string, string, string][] = [
  [F.pixel, 'pixelify-sans-700', '700'],
  [F.pixel, 'pixelify-sans-400', '400'],
  [F.barlow, 'barlow-condensed-800', '800'],
  [F.barlow, 'barlow-condensed-600', '600'],
  [F.archivo, 'archivo-black-400', '400'],
  [F.sora, 'sora-700', '700'],
  [F.sora, 'sora-800', '800'],
  [F.bowlby, 'bowlby-one-sc-400', '400'],
  [F.dmsans, 'dm-sans-700', '700'],
  [F.dmsans, 'dm-sans-900', '900'],
  [F.teko, 'teko-600', '600'],
  [F.teko, 'teko-700', '700'],
  [F.anton, 'anton-400', '400'],
  [F.mono, 'ibm-plex-mono-500', '500'],
  [F.mono, 'ibm-plex-mono-700', '700'],
];
let fontsAsked = false;
export const useGameshowFonts = () => {
  if (fontsAsked || typeof document === 'undefined') return;
  fontsAsked = true;
  const h = delayRender('gameshow fonts');
  Promise.all(
    FONT_FILES.map(([fam, file, w]) =>
      new FontFace(fam, `url(${staticFile(`fonts/gameshow/${file}.woff2`)}) format('woff2')`, {weight: w}).load().then((f) => document.fonts.add(f)),
    ),
  )
    .catch((e) => console.error('font load', e))
    .finally(() => continueRender(h));
};

// ---------- Datenmodell ----------
export type Level = 'EASY' | 'MEDIUM' | 'HARD' | 'EXPERT' | 'LEGEND';
export const LEVELS: Level[] = ['EASY', 'MEDIUM', 'HARD', 'EXPERT', 'LEGEND'];

export type RoundData = {
  /** duel = zwei Flaggen LEFT/RIGHT · choice = eine Flagge + 4 Antworten (nie beides gemischt) */
  mode: 'duel' | 'choice';
  /** obere Zeile, z. B. "WHICH IS THE REAL" / "WHICH FLAG IS THIS?" */
  question: string;
  /** Zielwort groß, z. B. "GERMANY" (bei choice leer lassen) */
  target?: string;
  /** Flaggenpfade relativ zu public/flags ohne .svg ("de", "fake/de-flip") oder "placeholder" */
  flags: string[];
  options?: string[];
  /** duel: 0 = links, 1 = rechts · choice: Index in options */
  correct: number;
  level: Level;
  round: number;
  total: number;
  /** kurze Auflösung, z. B. "Black on top, gold at the bottom." */
  fact?: string;
  /** Beweis-Markierung auf der FALSCHEN Flagge (normiert 0..1) – nur Flag Investigators, erst beim Reveal */
  mark?: {x: number; y: number; r: number};
  /** Fall-Nummer / Aktenzeichen (Investigators) */
  caseNo?: string;
};

export type Phase = 'ask' | 'reveal';
export type FrameState = {
  r: RoundData;
  phase: Phase;
  /** Sekunden seit Rundenbeginn */
  t: number;
  /** 0..1 Eingangsanimation (FlagEntrance/QuestionEntrance) */
  enter: number;
  /** verbleibende Denkzeit 1 → 0 */
  timer: number;
  /** ganze Sekunden Countdown (3,2,1) */
  count: number;
  /** 0..1 Reveal-Animation (AnswerReveal/CorrectAnswerHighlight) */
  reveal: number;
  /** 0..1 Ausgang (RoundTransition) */
  exit: number;
  fps: number;
  frame: number;
};

// ---------- Zeitplan ----------
export type Timing = {enter: number; think: number; reveal: number; out: number};
export const DEFAULT_TIMING: Timing = {enter: 0.5, think: 3.0, reveal: 1.6, out: 0.4};

export type TimedRound = RoundData & {start: number; thinkStart: number; revealAt: number; end: number; qAudio?: string; aAudio?: string};

/** baut den Zeitplan (Sekunden) – Voice-Längen können die Phasen verlängern */
export const buildTimeline = (rounds: (RoundData & {qDur?: number; aDur?: number})[], tm: Timing = DEFAULT_TIMING): TimedRound[] => {
  let t = 0;
  return rounds.map((r) => {
    const start = t;
    const thinkStart = start + Math.max(tm.enter, (r.qDur ?? 0) + 0.05);
    const revealAt = thinkStart + tm.think;
    const end = revealAt + Math.max(tm.reveal, (r.aDur ?? 0) + 0.3) + tm.out;
    t = end;
    return {...r, start, thinkStart, revealAt, end};
  });
};

/** FrameState aus absoluter Zeit (für Demos) */
export const stateAt = (rounds: TimedRound[], time: number, fps: number, frame: number, tm: Timing = DEFAULT_TIMING): FrameState => {
  const r = rounds.find((x) => time < x.end) ?? rounds[rounds.length - 1];
  const t = time - r.start;
  const enter = interpolate(time, [r.start, r.start + tm.enter], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const timer = interpolate(time, [r.thinkStart, r.revealAt], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const reveal = time < r.revealAt ? 0 : Math.min(1, spring({frame: Math.round((time - r.revealAt) * fps), fps, config: {damping: 14, stiffness: 150}}));
  const exit = interpolate(time, [r.end - tm.out, r.end], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return {r, phase: time >= r.revealAt ? 'reveal' : 'ask', t, enter, timer, count: Math.max(1, Math.ceil(timer * tm.think)), reveal, exit, fps, frame};
};

/** statischer Zustand für Style-Frames */
export const staticState = (r: RoundData, opts: Partial<FrameState> = {}): FrameState => ({
  r,
  phase: 'ask',
  t: 1.6,
  enter: 1,
  timer: 0.62,
  count: 2,
  reveal: 0,
  exit: 0,
  fps: 30,
  frame: 48,
  ...opts,
});

// ---------- Hilfen ----------
/** deterministischer Zufall (mulberry32) */
export const seeded = (seed: number) => {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
};
export const ease = (x: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
export const clamp01 = (x: number) => Math.min(1, Math.max(0, x));
export const springAt = (frame: number, fps: number, damping = 12, stiffness = 160) => spring({frame: Math.max(0, frame), fps, config: {damping, stiffness}});

/** Flagge in exakt 4:3, nie verzerrt. "placeholder" = graue Fläche mit FLAG (für Design-Vergleich) */
export const Flag: React.FC<{code: string; w: number; style?: React.CSSProperties; font?: string; dim?: number}> = ({code, w, style, font = F.archivo, dim = 0}) => {
  const h = Math.round((w * 3) / 4);
  return (
    <div style={{width: w, height: h, position: 'relative', overflow: 'hidden', flexShrink: 0, ...style}}>
      {code === 'placeholder' ? (
        <div style={{position: 'absolute', inset: 0, background: '#B8BBC2', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: font, fontSize: w * 0.16, color: '#5C6068', letterSpacing: 2}}>
          FLAG
        </div>
      ) : (
        <Img src={staticFile(`flags/${code}.svg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill'}} />
      )}
      {dim > 0 ? <div style={{position: 'absolute', inset: 0, background: `rgba(0,0,0,${dim})`}} /> : null}
    </div>
  );
};

/** Kanal-Logo (gelbes Fragezeichen-Quadrat + COULD YOU PASS?) – gleiche Marke wie in allen bisherigen Videos */
export const Logo: React.FC<{size?: number; text?: string; sub?: string; font?: string; dark?: boolean}> = ({size = 70, text = '#FFFFFF', sub = '#FFC400', font = F.archivo, dark = false}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: size * 0.2}}>
    <div
      style={{
        width: size,
        height: size,
        borderRadius: size * 0.22,
        background: '#FFC400',
        border: `${Math.max(3, size * 0.07)}px solid #0B1020`,
        boxShadow: `${size * 0.06}px ${size * 0.06}px 0 #0B1020`,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        fontFamily: F.archivo,
        fontSize: size * 0.72,
        color: '#0B1020',
        lineHeight: 1,
      }}
    >
      ?
    </div>
    <div style={{fontFamily: font, lineHeight: 0.95, fontSize: size * 0.4, color: dark ? '#0B1020' : text}}>
      COULD YOU
      <div style={{fontSize: size * 0.52, color: sub}}>PASS?</div>
    </div>
  </div>
);

/** Debug-Overlay Shorts-Safe-Zones (oben 150, unten 350, rechts 180, links 60) */
export const SafeZones: React.FC = () => (
  <div style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}>
    {[
      {left: 0, right: 0, top: 0, height: 150},
      {left: 0, right: 0, bottom: 0, height: 350},
      {right: 0, top: 0, bottom: 0, width: 180},
      {left: 0, top: 0, bottom: 0, width: 60},
    ].map((s, i) => (
      <div key={i} style={{position: 'absolute', background: 'rgba(255,0,80,0.22)', ...s}} />
    ))}
  </div>
);

export const SAFE = {top: 150, bottom: 350, right: 180, left: 60};
