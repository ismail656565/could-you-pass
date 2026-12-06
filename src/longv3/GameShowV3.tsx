// Long V3 – Gameshow-Format (Entwicklung, Branch longform-v3). 1920×1080, 30 fps. Shorts nutzen diese Datei NICHT.
// Mechaniken (datengetrieben, je Frage "mech"):
//   single – eine große Flagge + 3 Text-Antworten ("What's missing?"), Auflösung: echte Flagge wischt drüber, Ring am Symbol
//   pair   – zwei Flaggen, eine vollständig/echt
//   grid   – 2×2, eine Flagge manipuliert; Auflösung: Fake wird zur echten Flagge korrigiert
//   zoom   – Ausschnitt einer Flagge, 4 Länder zur Auswahl
// Segmente: question | checkpoint (Level geschafft, Selbst-Zählung) | level (Übergang) | end.
// Musik selbst erzeugt (scripts/longv3_music.py), Klänge CC0 (public/sfx/cc0/SOURCES.md), Flaggen flag-icons (MIT).
// Zeiten setzt autopilot/longv3/voice.py.
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont as loadInter} from '@remotion/google-fonts/Inter';
import {loadFont as loadArchivo} from '@remotion/google-fonts/ArchivoBlack';

const INTER = loadInter('normal', {weights: ['600', '700', '800', '900'], subsets: ['latin']}).fontFamily;
const HEAD = loadArchivo('normal', {weights: ['400'], subsets: ['latin']}).fontFamily;

const C = {
  bg0: '#0B1324',
  bg1: '#152443',
  ink: '#0F172A',
  white: '#FFFFFF',
  mute: '#94A3B8',
  gold: '#FACC15',
  green: '#22C55E',
  greenDark: '#15803D',
  red: '#EF4444',
};
const LEVEL_COL: Record<string, string> = {'LEVEL 1': '#14B8A6', 'LEVEL 2': '#3B82F6', 'LEVEL 3': '#F97316', 'LEVEL 4': '#A855F7', 'LEVEL 5': '#EF4444', FINAL: '#EF4444'};

type Base = {start: number; end: number};
export type Q = Base & {
  kind: 'question';
  mech: 'single' | 'pair' | 'grid' | 'zoom';
  level: string;
  levelName: string;
  prompt: string;
  flags: string[];
  /** echte Flagge zur Korrektur (single/grid) */
  realFlag?: string;
  names?: string[];
  options?: string[];
  /** Symbolposition im 640×480-Raster der Flagge (Ring bei der Auflösung bzw. Zoom-Mitte) */
  focus?: [number, number];
  zoom?: number;
  correct: number;
  think: number;
  fact?: string;
  /** Sonder-Etikett über der Frage, z. B. BONUS ROUND / FINAL QUESTION */
  tag?: string;
  index: number;
  qAt: number;
  thinkStart: number;
  reveal: number;
  aAt: number;
  qAudio: string;
  aAudio: string;
};
export type S = Base & {kind: 'level' | 'end' | 'checkpoint'; level?: string; levelName?: string; done?: number; tiers?: [string, string][]; line: string; lineAt: number; lineAudio: string};
export type GameShowStory = {id: string; brand: string; totalQuestions: number; segments: (Q | S)[]; durationInSeconds: number};

const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const LETTERS = ['A', 'B', 'C', 'D'];
const flagSrc = (f: string) => staticFile(`flags/${f}.svg`);

const Rich: React.FC<{text: string}> = ({text}) => (
  <>
    {text.split('**').map((p, i) => (
      <span key={i} style={{color: i % 2 ? C.gold : C.white}}>
        {p}
      </span>
    ))}
  </>
);

const Backdrop: React.FC<{t: number; accent: string}> = ({t, accent}) => (
  <AbsoluteFill style={{background: `radial-gradient(120% 90% at 50% 0%, ${C.bg1} 0%, ${C.bg0} 72%)`}}>
    {[0, 1].map((k) => {
      const a = (k ? 1 : -1) * (14 + Math.sin(t * 0.3 + k * 2) * 5);
      return <div key={k} style={{position: 'absolute', left: k ? 1240 : 280, top: -260, width: 420, height: 1500, transformOrigin: '50% 0%', transform: `rotate(${a}deg)`, background: 'linear-gradient(rgba(255,255,255,0.06), rgba(255,255,255,0))', filter: 'blur(30px)', clipPath: 'polygon(42% 0, 58% 0, 100% 100%, 0 100%)'}} />;
    })}
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 260, background: `linear-gradient(rgba(0,0,0,0), ${accent}1F)`}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.5) 100%)'}} />
  </AbsoluteFill>
);

const Hud: React.FC<{brand: string; level: string; levelName: string; index: number; total: number; done: number}> = ({brand, level, levelName, index, total, done}) => {
  const col = LEVEL_COL[level] ?? C.gold;
  return (
    <>
      <div style={{position: 'absolute', left: 64, top: 44, display: 'flex', alignItems: 'center', gap: 14}}>
        <div style={{width: 46, height: 46, borderRadius: 12, background: C.gold, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: 30, color: C.ink}}>?</div>
        <div style={{fontFamily: HEAD, fontSize: 30, color: C.white, letterSpacing: 0.5}}>{brand}</div>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 44, display: 'flex', justifyContent: 'center'}}>
        <div style={{display: 'flex', borderRadius: 40, overflow: 'hidden', boxShadow: '0 6px 20px rgba(0,0,0,0.35)'}}>
          <div style={{background: col, color: C.white, fontFamily: INTER, fontWeight: 900, fontSize: 26, padding: '10px 22px', letterSpacing: 1.5}}>{level}</div>
          <div style={{background: C.white, color: C.ink, fontFamily: INTER, fontWeight: 900, fontSize: 26, padding: '10px 22px', letterSpacing: 1.5}}>{levelName}</div>
        </div>
      </div>
      <div style={{position: 'absolute', right: 64, top: 40, width: 330}}>
        <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 22, color: C.mute, textAlign: 'right', letterSpacing: 2}}>
          ROUND <span style={{color: C.white}}>{index}</span> / {total}
        </div>
        <div style={{height: 8, borderRadius: 4, background: 'rgba(255,255,255,0.16)', marginTop: 10, overflow: 'hidden'}}>
          <div style={{width: `${(done / total) * 100}%`, height: '100%', background: C.gold, borderRadius: 4}} />
        </div>
      </div>
    </>
  );
};

const Timer: React.FC<{t: number; q: Q}> = ({t, q}) => {
  const active = t >= q.thinkStart && t < q.reveal;
  const p = interpolate(t, [q.thinkStart, q.reveal], [1, 0], clamp);
  const show = interpolate(t, [q.thinkStart - 0.3, q.thinkStart, q.reveal, q.reveal + 0.25], [0, 1, 1, 0], clamp);
  const secs = Math.max(1, Math.ceil(q.reveal - t));
  const col = p > 0.34 ? C.gold : C.red;
  const beat = active ? 1 + 0.12 * Math.max(0, 1 - ((t - q.thinkStart) % 1) * 5) : 1;
  return (
    <div style={{position: 'absolute', left: 460, right: 460, top: 994, opacity: show, display: 'flex', alignItems: 'center', gap: 22}}>
      <div style={{width: 62, height: 62, borderRadius: 31, background: col, color: C.ink, fontFamily: HEAD, fontSize: 34, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${beat})`}}>{secs}</div>
      <div style={{flex: 1, height: 14, borderRadius: 7, background: 'rgba(255,255,255,0.14)', overflow: 'hidden'}}>
        <div style={{width: `${p * 100}%`, height: '100%', borderRadius: 7, background: col}} />
      </div>
    </div>
  );
};

const Badge: React.FC<{ok: boolean; s: number}> = ({ok, s}) => (
  <div style={{width: 76, height: 76, borderRadius: 38, background: ok ? C.green : C.red, border: '5px solid #fff', display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${s})`, boxShadow: '0 8px 18px rgba(0,0,0,0.35)'}}>
    <svg width={40} height={40} viewBox="0 0 58 58">
      {ok ? <path d="M8 30 L23 45 L51 12" stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" /> : <path d="M12 12 L46 46 M46 12 L12 46" stroke="#fff" strokeWidth={10} strokeLinecap="round" />}
    </svg>
  </div>
);

const Letter: React.FC<{l: string; col?: string; size?: number}> = ({l, col, size = 58}) => (
  <div style={{width: size, height: size, borderRadius: 14, background: col ?? C.ink, color: C.white, fontFamily: HEAD, fontSize: size * 0.55, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 4px 10px rgba(0,0,0,0.3)', flexShrink: 0}}>{l}</div>
);

type CardState = 'idle' | 'right' | 'wrong' | 'dim';
/** Flaggenkarte mit optionaler Korrektur (echte Flagge wischt von links drüber) und Ring am Symbol */
const FlagCard: React.FC<{flag: string; w: number; letter?: string; state: CardState; rv: number; label?: string; fixTo?: string; fixP?: number; focus?: [number, number]; ringP?: number; labelInside?: boolean}> = ({flag, w, letter, state, rv, label, fixTo, fixP = 0, focus, ringP = 0, labelInside}) => {
  const h = (w * 3) / 4;
  const ring = state === 'right' ? C.green : C.red;
  const showRing = state === 'right' || state === 'wrong';
  const op = state === 'wrong' ? interpolate(rv, [0, 1], [1, 0.38]) : state === 'dim' ? interpolate(rv, [0, 1], [1, 0.5]) : 1;
  return (
    <div style={{position: 'relative', width: w + 28, opacity: op}}>
      <div style={{background: C.white, padding: 14, borderRadius: 22, boxShadow: `0 18px 40px rgba(0,0,0,0.45), 0 0 0 ${showRing ? 7 * rv : 0}px ${ring}`}}>
        <div style={{position: 'relative', width: w, height: h, borderRadius: 10, overflow: 'hidden'}}>
          <Img src={flagSrc(flag)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill'}} />
          {fixTo ? <Img src={flagSrc(fixTo)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill', clipPath: `inset(0 ${100 - fixP * 100}% 0 0)`}} /> : null}
          {fixTo && fixP > 0 && fixP < 1 ? <div style={{position: 'absolute', top: 0, bottom: 0, left: `${fixP * 100}%`, width: 6, marginLeft: -3, background: C.gold, boxShadow: `0 0 18px ${C.gold}`}} /> : null}
          {focus && ringP > 0 ? (
            <div style={{position: 'absolute', left: (focus[0] / 640) * w, top: (focus[1] / 480) * h, width: 0, height: 0}}>
              <div style={{position: 'absolute', left: -w * 0.11, top: -w * 0.11, width: w * 0.22, height: w * 0.22, borderRadius: '50%', border: `${Math.max(6, w * 0.012)}px solid ${C.gold}`, transform: `scale(${interpolate(ringP, [0, 0.4, 1], [1.8, 1, 1.06])})`, opacity: interpolate(ringP, [0, 0.25, 0.85, 1], [0, 1, 1, 0.9]), boxShadow: '0 0 0 4px rgba(15,23,42,0.6)'}} />
            </div>
          ) : null}
          <div style={{position: 'absolute', inset: 0, boxShadow: 'inset 0 0 0 1px rgba(0,0,0,0.12)', borderRadius: 10}} />
        </div>
      </div>
      {letter ? (
        <div style={{position: 'absolute', left: -14, top: -14}}>
          <Letter l={letter} col={state === 'right' && rv > 0 ? C.green : undefined} />
        </div>
      ) : null}
      {showRing ? (
        <div style={{position: 'absolute', right: -18, top: -22}}>
          <Badge ok={state === 'right'} s={Math.min(1, rv * 1.3)} />
        </div>
      ) : null}
      {label ? (
        <div style={{position: 'absolute', left: 0, right: 0, bottom: labelInside ? 26 : -58, display: 'flex', justifyContent: 'center', opacity: rv}}>
          <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 26, letterSpacing: 2, color: C.white, background: state === 'right' ? C.green : labelInside ? 'rgba(15,23,42,0.85)' : 'rgba(255,255,255,0.14)', padding: '6px 18px', borderRadius: 20}}>{label}</div>
        </div>
      ) : null}
    </div>
  );
};

const OptionRow: React.FC<{l: string; text: string; st: CardState; rv: number; e: number}> = ({l, text, st, rv, e}) => {
  const on = st === 'right' && rv > 0;
  return (
    <div style={{display: 'flex', alignItems: 'center', gap: 20, background: on ? C.green : C.white, borderRadius: 18, padding: '16px 24px', opacity: st === 'wrong' || st === 'dim' ? interpolate(rv, [0, 1], [1, 0.35]) : 1, transform: `translateX(${(1 - e) * 80}px) scale(${on ? 1 + 0.03 * Math.sin(Math.min(1, rv) * Math.PI) : 1})`, boxShadow: '0 10px 24px rgba(0,0,0,0.35)'}}>
      <Letter l={l} col={on ? C.greenDark : undefined} />
      <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 42, color: on ? C.white : C.ink, letterSpacing: 1}}>{text}</div>
    </div>
  );
};

const FactChip: React.FC<{text: string; p: number}> = ({text, p}) => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 994, display: 'flex', justifyContent: 'center', opacity: p, transform: `translateY(${(1 - p) * 24}px)`}}>
    <div style={{display: 'flex', alignItems: 'center', gap: 14, background: C.white, borderRadius: 40, padding: '12px 30px 12px 14px', boxShadow: '0 10px 30px rgba(0,0,0,0.4)'}}>
      <div style={{background: C.gold, color: C.ink, fontFamily: INTER, fontWeight: 900, fontSize: 20, padding: '6px 12px', borderRadius: 20, letterSpacing: 1.5}}>FUN FACT</div>
      <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 30, color: C.ink}}>{text}</div>
    </div>
  </div>
);

const QuestionView: React.FC<{q: Q; t: number; fps: number}> = ({q, t, fps}) => {
  const local = t - q.start;
  const rvT = t - q.reveal;
  const rv = rvT >= 0 ? Math.min(1, rvT / 0.3) : 0;
  const first = q.index === 1;
  const enter = (k: number) => (first ? interpolate(local, [0, 0.5], [1.03, 1], {...clamp, easing: ease}) : spring({frame: Math.round((local - 0.07 * k) * fps), fps, config: {damping: 15, stiffness: 170}}));
  const exit = interpolate(t, [q.end - 0.3, q.end], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
  const push = interpolate(t, [q.thinkStart, q.reveal, q.reveal + 0.6], [1, 1.03, 1], {...clamp, easing: Easing.inOut(Easing.quad)});
  const state = (i: number): CardState => (rvT < 0 ? 'idle' : i === q.correct ? 'right' : 'wrong');
  const factP = q.fact ? interpolate(t, [q.reveal + 1.0, q.reveal + 1.4], [0, 1], clamp) : 0;
  const fixP = interpolate(t, [q.reveal + 0.35, q.reveal + 1.0], [0, 1], {...clamp, easing: ease});
  const ringP = interpolate(t, [q.reveal + 0.9, q.reveal + 1.6], [0, 1], clamp);
  const promptIn = first ? 1 : interpolate(local, [0, 0.35], [0, 1], {...clamp, easing: ease});
  // ständige, ruhige Kamerafahrt (keine Standbilder > 2 s)
  const drift = interpolate(local, [0, q.end - q.start], [1, 1.035], clamp);
  const pan = Math.sin(local * 0.6) * 6;

  let body: React.ReactNode = null;
  if (q.mech === 'single') {
    body = (
      <div style={{position: 'absolute', left: 120, right: 120, top: 236, display: 'flex', alignItems: 'center', gap: 90}}>
        <div style={{transform: `scale(${enter(0)})`}}>
          <FlagCard flag={q.flags[0]} w={900} state="idle" rv={rv} fixTo={rvT >= 0 ? q.realFlag : undefined} fixP={fixP} focus={q.focus} ringP={ringP} />
        </div>
        <div style={{display: 'flex', flexDirection: 'column', gap: 26, flex: 1}}>
          {(q.options ?? []).map((o, i) => (
            <OptionRow key={i} l={LETTERS[i]} text={o} st={state(i) === 'wrong' ? 'dim' : state(i)} rv={rv} e={first ? 1 : enter(i + 1)} />
          ))}
        </div>
      </div>
    );
  } else if (q.mech === 'pair') {
    body = (
      <div style={{position: 'absolute', left: 0, right: 0, top: 270, display: 'flex', justifyContent: 'center', gap: 110}}>
        {q.flags.map((f, i) => (
          <div key={i} style={{transform: `scale(${enter(i) * (state(i) === 'right' ? 1 + 0.04 * Math.sin(Math.min(1, rvT / 0.5) * Math.PI) : 1)})`}}>
            <FlagCard flag={f} w={720} letter={LETTERS[i]} state={state(i)} rv={rv} label={q.names?.[i]} focus={i === q.correct ? q.focus : undefined} ringP={ringP} />
          </div>
        ))}
      </div>
    );
  } else if (q.mech === 'grid') {
    body = (
      <div style={{position: 'absolute', left: 0, right: 0, top: 236, display: 'grid', gridTemplateColumns: 'repeat(2, 448px)', columnGap: 110, rowGap: 40, justifyContent: 'center'}}>
        {q.flags.map((f, i) => {
          const isFake = i === q.correct;
          const label = isFake ? (fixP > 0.5 ? `REAL ${q.names?.[i]}` : `FAKE ${q.names?.[i]}`) : q.names?.[i];
          return (
            <div key={i} style={{transform: `scale(${enter(i)})`}}>
              <FlagCard flag={f} w={420} letter={LETTERS[i]} state={rvT < 0 ? 'idle' : isFake ? 'right' : 'dim'} rv={rv} label={label} labelInside fixTo={isFake && rvT >= 0 ? q.realFlag : undefined} fixP={fixP} focus={isFake ? q.focus : undefined} ringP={ringP} />
            </div>
          );
        })}
      </div>
    );
  } else {
    const [fx, fy] = q.focus ?? [320, 240];
    const z0 = q.zoom ?? 5;
    const z = rvT < 0 ? interpolate(t, [q.start, q.reveal], [z0, z0 * 0.82], clamp) : interpolate(rvT, [0.1, 1.4], [z0 * 0.82, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
    const VW = 920;
    const VH = 690;
    const s = VW / 640;
    const cx = interpolate(z, [1, z0], [320, fx], clamp);
    const cy = interpolate(z, [1, z0], [240, fy], clamp);
    body = (
      <div style={{position: 'absolute', left: 140, right: 140, top: 250, display: 'flex', alignItems: 'center', gap: 80}}>
        <div style={{transform: `scale(${enter(0)})`, background: C.white, padding: 14, borderRadius: 22, boxShadow: '0 18px 40px rgba(0,0,0,0.45)'}}>
          <div style={{width: VW, height: VH, overflow: 'hidden', borderRadius: 10, position: 'relative', background: '#222'}}>
            <Img src={flagSrc(q.flags[0])} style={{position: 'absolute', width: 640 * s, height: 480 * s, left: 0, top: 0, transformOrigin: '0 0', transform: `translate(${VW / 2 - cx * s * z}px, ${VH / 2 - cy * s * z}px) scale(${z})`}} />
          </div>
        </div>
        <div style={{display: 'flex', flexDirection: 'column', gap: 22, flex: 1}}>
          {(q.options ?? []).map((o, i) => (
            <OptionRow key={i} l={LETTERS[i]} text={o} st={state(i) === 'wrong' ? 'dim' : state(i)} rv={rv} e={enter(i + 1)} />
          ))}
        </div>
      </div>
    );
  }
  return (
    <AbsoluteFill style={{transform: `translateX(${-exit * 160 + pan}px) scale(${push * drift})`, opacity: 1 - exit, transformOrigin: '50% 55%'}}>
      {q.tag ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: 116, display: 'flex', justifyContent: 'center', opacity: promptIn}}>
          <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 22, letterSpacing: 4, color: q.tag.startsWith('FINAL') ? C.white : C.ink, background: q.tag.startsWith('FINAL') ? C.red : C.gold, padding: '5px 16px', borderRadius: 14}}>{q.tag}</div>
        </div>
      ) : null}
      <div style={{position: 'absolute', left: 0, right: 0, top: q.tag ? 156 : 128, textAlign: 'center', fontFamily: HEAD, fontSize: 66, letterSpacing: 0.5, opacity: promptIn, transform: `translateY(${(1 - promptIn) * 20}px)`, textShadow: '0 6px 24px rgba(0,0,0,0.5)'}}>
        <Rich text={q.prompt} />
      </div>
      {body}
      <Timer t={t} q={q} />
      {q.fact ? <FactChip text={q.fact} p={factP} /> : null}
    </AbsoluteFill>
  );
};

/** Level geschafft: Zuschauer zählen selbst (keine vorgetäuschte persönliche Punktzahl) */
const Checkpoint: React.FC<{s: S; t: number; fps: number}> = ({s, t, fps}) => {
  const e = (k: number) => spring({frame: Math.round((t - s.start - 0.12 * k) * fps), fps, config: {damping: 15, stiffness: 150}});
  const out = interpolate(t, [s.end - 0.3, s.end], [0, 1], clamp);
  const col = LEVEL_COL[s.level ?? ''] ?? C.gold;
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', flexDirection: 'column', opacity: 1 - out, transform: `scale(${interpolate(t, [s.start, s.end], [1, 1.06])})`}}>
      <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 34, letterSpacing: 6, color: col, transform: `scale(${e(0)})`}}>{s.level} COMPLETE</div>
      <div style={{fontFamily: HEAD, fontSize: 104, color: C.white, margin: '10px 0 40px', transform: `scale(${e(1)})`}}>
        WHAT'S YOUR <span style={{color: C.gold}}>SCORE?</span>
      </div>
      <div style={{display: 'flex', gap: 22}}>
        {(s.tiers ?? []).map(([range, name], i) => (
          <div key={i} style={{transform: `translateY(${(1 - e(i + 2)) * 60}px)`, opacity: e(i + 2), background: i === (s.tiers ?? []).length - 1 ? C.gold : 'rgba(255,255,255,0.1)', border: '2px solid rgba(255,255,255,0.18)', borderRadius: 24, padding: '24px 40px', minWidth: 270, textAlign: 'center'}}>
            <div style={{fontFamily: HEAD, fontSize: 64, color: i === (s.tiers ?? []).length - 1 ? C.ink : C.white}}>{range}</div>
            <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 26, letterSpacing: 3, color: i === (s.tiers ?? []).length - 1 ? C.ink : C.mute, marginTop: 6}}>{name}</div>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const LevelCard: React.FC<{s: S; t: number}> = ({s, t}) => {
  const col = LEVEL_COL[s.level ?? ''] ?? C.gold;
  const inP = interpolate(t, [s.start, s.start + 0.4], [0, 1], {...clamp, easing: ease});
  const outP = interpolate(t, [s.end - 0.35, s.end], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
  const p = inP * (1 - outP);
  const textIn = interpolate(t, [s.start + 0.2, s.start + 0.6], [0, 1], {...clamp, easing: ease});
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', left: -300, top: -100, width: 1500, height: 1300, background: col, transform: `translateX(${(p - 1) * 1700}px) skewX(-14deg)`}} />
      <div style={{position: 'absolute', right: -300, top: -100, width: 1500, height: 1300, background: C.bg0, transform: `translateX(${(1 - p) * 1700}px) skewX(-14deg)`}} />
      <div style={{position: 'absolute', left: -300, top: 760, width: 2600, height: 10, background: C.gold, transform: `translateX(${(p - 1) * 2600}px) skewX(-14deg)`}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 340, textAlign: 'center', opacity: textIn * (1 - outP), transform: `scale(${(0.9 + 0.1 * textIn) * interpolate(t, [s.start, s.end], [1, 1.07])})`}}>
        <div style={{fontFamily: HEAD, fontSize: 190, color: C.white, lineHeight: 1, textShadow: '0 10px 40px rgba(0,0,0,0.35)'}}>{s.level}</div>
        <div style={{display: 'inline-block', marginTop: 28, fontFamily: INTER, fontWeight: 900, fontSize: 48, letterSpacing: 8, color: C.ink, background: C.white, padding: '10px 36px', borderRadius: 40}}>{s.levelName}</div>
      </div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{s: S; t: number; brand: string; fps: number}> = ({s, t, brand, fps}) => {
  const e = (k: number) => spring({frame: Math.round((t - s.start - 0.12 * k) * fps), fps, config: {damping: 14}});
  const z = interpolate(t, [s.start, s.end], [1, 1.04]);
  if (s.tiers) {
    // Finale Auswertung links, rechts Platz für die YouTube-Endkarten (Video + Abo)
    return (
      <AbsoluteFill style={{opacity: Math.min(1, (t - s.start) / 0.3)}}>
        <div style={{position: 'absolute', left: 110, top: 150, width: 760, transform: `scale(${z})`, transformOrigin: '0 0'}}>
          <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 30, letterSpacing: 6, color: C.gold}}>ALL 50 ROUNDS DONE</div>
          <div style={{fontFamily: HEAD, fontSize: 92, color: C.white, lineHeight: 1.02, margin: '14px 0 36px', transform: `scale(${e(0)})`, transformOrigin: '0 50%'}}>
            WHAT'S YOUR <span style={{color: C.gold}}>FINAL SCORE?</span>
          </div>
          <div style={{display: 'flex', flexDirection: 'column', gap: 14}}>
            {s.tiers.map(([range, name], i) => (
              <div key={i} style={{display: 'flex', alignItems: 'center', gap: 22, opacity: e(i + 1), transform: `translateX(${(1 - e(i + 1)) * -60}px)`}}>
                <div style={{width: 190, fontFamily: HEAD, fontSize: 44, color: i === s.tiers!.length - 1 ? C.ink : C.white, background: i === s.tiers!.length - 1 ? C.gold : 'rgba(255,255,255,0.1)', borderRadius: 16, padding: '8px 0', textAlign: 'center'}}>{range}</div>
                <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 34, letterSpacing: 4, color: i === s.tiers!.length - 1 ? C.gold : C.mute}}>{name}</div>
              </div>
            ))}
          </div>
          <div style={{marginTop: 40, fontFamily: INTER, fontWeight: 800, fontSize: 30, color: C.white, opacity: e(6)}}>Comment your score 👇</div>
        </div>
        <div style={{position: 'absolute', right: 110, top: 300, width: 780, textAlign: 'center', opacity: e(5)}}>
          <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 32, letterSpacing: 6, color: C.mute}}>NEXT CHALLENGE</div>
        </div>
        <div style={{position: 'absolute', bottom: 50, left: 110, fontFamily: HEAD, fontSize: 26, color: C.mute}}>{brand}</div>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', flexDirection: 'column', opacity: Math.min(1, (t - s.start) / 0.3), transform: `scale(${interpolate(t, [s.start, s.end], [1, 1.08])})`}}>
      <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 36, letterSpacing: 6, color: C.mute}}>{s.levelName ?? 'NEXT UP'}</div>
      <div style={{fontFamily: HEAD, fontSize: 112, color: C.white, transform: `scale(${e(0)})`, margin: '18px 0 30px', textAlign: 'center', lineHeight: 1.05}}>
        <Rich text={s.level ?? 'COULD YOU **PASS?**'} />
      </div>
      <div style={{position: 'absolute', bottom: 60, fontFamily: HEAD, fontSize: 28, color: C.mute}}>{brand}</div>
    </AbsoluteFill>
  );
};

export const GameShowV3: React.FC<GameShowStory> = (story) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const segs = story.segments;
  let si = segs.findIndex((s) => t < s.end);
  if (si < 0) si = segs.length - 1;
  const seg = segs[si];
  const qs = segs.filter((s): s is Q => s.kind === 'question');
  // HUD: Frage selbst, beim Checkpoint die vorige, beim Level-Übergang die nächste
  const prevQ = [...segs.slice(0, si)].reverse().find((s) => s.kind === 'question') as Q | undefined;
  const nextQ = segs.slice(si).find((s) => s.kind === 'question') as Q | undefined;
  const hudQ = seg.kind === 'question' ? seg : seg.kind === 'checkpoint' ? prevQ ?? qs[0] : nextQ ?? prevQ ?? qs[0];
  const done = qs.filter((q) => t >= q.reveal).length;
  const accent = LEVEL_COL[hudQ.level] ?? C.gold;
  const finalStart = (segs.find((s) => s.kind === 'level' && (s.level === 'FINAL' || s.level === 'LEVEL 5')) ?? {start: 1e9}).start;
  const dur = story.durationInSeconds;
  const f = (x: number) => Math.round(x * fps);
  // Ducking: Musik leiser, solange gesprochen wird (Zeiten aus der Story, Länge der Sätze ≈ bis Denkzeit bzw. Rundenende)
  const speech: [number, number][] = [];
  segs.forEach((s) => {
    if (s.kind === 'question') {
      speech.push([s.qAt, s.thinkStart]);
      speech.push([s.aAt, s.end - 0.4]);
    } else speech.push([s.lineAt, s.end - 0.3]);
  });
  const duck = (time: number) => {
    let d = 1;
    for (const [a, b] of speech) d = Math.min(d, interpolate(time, [a - 0.15, a + 0.1, b, b + 0.3], [1, 0.45, 0.45, 1], clamp));
    return d;
  };
  // Musik: pro Level ein eigenes Bett, Wechsel beim Level-Übergang (Finale: Spannungs-Bett)
  const BEDS: Record<string, string> = {'LEVEL 1': 'longv3/bed.wav', 'LEVEL 2': 'longv3/bed2.wav', 'LEVEL 3': 'longv3/bed3.wav', 'LEVEL 4': 'longv3/bed4.wav', 'LEVEL 5': 'longv3/final.wav', FINAL: 'longv3/final.wav'};
  const marks = segs.filter((x) => x.kind === 'level').map((x) => ({at: x.start + 0.3, src: BEDS[x.level ?? ''] ?? 'longv3/bed.wav'}));
  const music = [{from: 0, src: 'longv3/bed.wav'}, ...marks.map((m) => ({from: m.at, src: m.src}))].map((m, k, arr) => ({...m, to: k < arr.length - 1 ? arr[k + 1].from : dur}));
  void finalStart;

  return (
    <AbsoluteFill style={{background: C.bg0, overflow: 'hidden'}}>
      <Backdrop t={t} accent={accent} />
      {seg.kind !== 'end' && seg.kind !== 'checkpoint' ? <Hud brand={story.brand} level={hudQ.level} levelName={hudQ.levelName} index={hudQ.index} total={story.totalQuestions} done={done} /> : null}
      {seg.kind === 'question' ? <QuestionView q={seg} t={t} fps={fps} /> : null}
      {seg.kind === 'checkpoint' ? <Checkpoint s={seg} t={t} fps={fps} /> : null}
      {seg.kind === 'level' ? <LevelCard s={seg} t={t} /> : null}
      {seg.kind === 'end' ? <EndCard s={seg} t={t} brand={story.brand} fps={fps} /> : null}

      {music.map((m, k) => (
        <Sequence key={k} from={f(Math.max(0, m.from - 0.2))} durationInFrames={f(Math.min(dur, m.to + 0.7) - Math.max(0, m.from - 0.2))}>
          <Audio
            src={staticFile(m.src)}
            loop
            volume={(fr) => {
              const tt = fr / fps + Math.max(0, m.from - 0.2);
              const fin = k === 0 ? 1 : interpolate(tt, [m.from - 0.2, m.from + 0.5], [0, 1], clamp);
              const fout = k === music.length - 1 ? interpolate(tt, [dur - 1.5, dur], [1, 0], clamp) : interpolate(tt, [m.to - 0.1, m.to + 0.6], [1, 0], clamp);
              return 0.2 * duck(tt) * fin * fout;
            }}
          />
        </Sequence>
      ))}

      {segs.map((s, i) => {
        if (s.kind === 'question') {
          const hard = s.level === 'LEVEL 5' || (s.tag ?? '').startsWith('FINAL');
          const tick = s.level === 'LEVEL 1' ? 'tick-2' : s.level === 'LEVEL 2' ? 'tick-1' : 'tick-3';
          const ding = ['correct-1', 'correct-2', 'correct-3'][s.index % 3];
          return (
            <React.Fragment key={i}>
              {i > 0 && segs[i - 1].kind === 'question' ? (
                <Sequence from={Math.max(0, f(s.start) - 4)} durationInFrames={f(0.6)}>
                  <Audio src={staticFile('sfx/cc0/whoosh-2.wav')} volume={0.28} />
                </Sequence>
              ) : null}
              <Sequence from={f(s.qAt)}>
                <Audio src={staticFile(s.qAudio)} />
              </Sequence>
              {hard
                ? Array.from({length: Math.ceil(s.think / 1.2)}).map((_, k) => (
                    <Sequence key={k} from={f(s.thinkStart + k * 1.2)} durationInFrames={f(1.25)}>
                      <Audio src={staticFile('sfx/cc0/drumroll-3.wav')} volume={0.3} />
                    </Sequence>
                  ))
                : Array.from({length: Math.round(s.think)}).map((_, k) => (
                    <Sequence key={k} from={f(s.thinkStart + k)} durationInFrames={f(0.5)}>
                      <Audio src={staticFile(`sfx/cc0/${k === Math.round(s.think) - 1 ? 'tick-3' : tick}.wav`)} volume={k === Math.round(s.think) - 1 ? 0.5 : 0.38} />
                    </Sequence>
                  ))}
              <Sequence from={f(s.reveal)} durationInFrames={f(1.6)}>
                <Audio src={staticFile(`sfx/cc0/${ding}.wav`)} volume={0.5} />
              </Sequence>
              {s.realFlag ? (
                <Sequence from={f(s.reveal + 0.35)} durationInFrames={f(0.6)}>
                  <Audio src={staticFile('sfx/cc0/whoosh-3.wav')} volume={0.25} />
                </Sequence>
              ) : null}
              <Sequence from={f(s.aAt)}>
                <Audio src={staticFile(s.aAudio)} />
              </Sequence>
            </React.Fragment>
          );
        }
        return (
          <React.Fragment key={i}>
            <Sequence from={f(s.start)} durationInFrames={f(1.2)}>
              <Audio src={staticFile(s.kind === 'checkpoint' ? 'sfx/cc0/cheer-1.wav' : s.kind === 'level' ? 'sfx/cc0/whoosh-1.wav' : 'sfx/cc0/pop-2.wav')} volume={s.kind === 'checkpoint' ? 0.22 : 0.35} />
            </Sequence>
            <Sequence from={f(s.lineAt)}>
              <Audio src={staticFile(s.lineAudio)} />
            </Sequence>
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};
