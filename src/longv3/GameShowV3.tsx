// Long V3 – Gameshow-Format (Entwicklung, Branch longform-v3). 1920×1080, 30 fps.
// Mechaniken: "pair" (2 Flaggen, eine echt), "grid" (2×2, eine falsche Farbe), "zoom" (Ausschnitt → Land wählen).
// Level-Übergänge als Vollbild-Blenden, sichtbarer Fortschritt, Timer-Balken, Fakt-Chip nach jeder Auflösung.
// Musik + Klänge selbst erzeugt bzw. CC0, Flaggen flag-icons (MIT). Zeiten setzt autopilot/longv3/voice.py.
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont as loadInter} from '@remotion/google-fonts/Inter';
import {loadFont as loadArchivo} from '@remotion/google-fonts/ArchivoBlack';

const INTER = loadInter('normal', {weights: ['600', '700', '800', '900'], subsets: ['latin']}).fontFamily;
const HEAD = loadArchivo('normal', {weights: ['400'], subsets: ['latin']}).fontFamily;

const C = {
  bg0: '#0A0F1F',
  bg1: '#141C38',
  ink: '#0F172A',
  white: '#FFFFFF',
  mute: '#94A3B8',
  gold: '#F4B940',
  green: '#22A55E',
  red: '#E5484D',
  card: '#FFFFFF',
};
const LEVEL_COL: Record<string, string> = {'LEVEL 1': '#2BB3A3', 'LEVEL 2': '#4C7DF0', 'LEVEL 3': '#F08A3C', 'LEVEL 4': '#B65CF0', FINAL: '#E5484D'};

type Q = {
  kind: 'question';
  mech: 'pair' | 'grid' | 'zoom';
  level: string;
  levelName: string;
  prompt: string;
  flags: string[];
  names?: string[];
  options?: string[];
  focus?: [number, number];
  zoom?: number;
  correct: number;
  think: number;
  fact?: string;
  index: number;
  start: number;
  qAt: number;
  thinkStart: number;
  reveal: number;
  aAt: number;
  end: number;
  qAudio: string;
  aAudio: string;
};
type L = {kind: 'level' | 'end'; level?: string; levelName?: string; line: string; start: number; lineAt: number; end: number; lineAudio: string};
export type GameShowStory = {id: string; brand: string; totalQuestions: number; segments: (Q | L)[]; durationInSeconds: number};

const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const LETTERS = ['A', 'B', 'C', 'D'];

/** "One flag has a **wrong color**" → Schlüsselwort in Gold */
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
  <AbsoluteFill style={{background: `radial-gradient(120% 90% at 50% 0%, ${C.bg1} 0%, ${C.bg0} 70%)`}}>
    {/* zwei weiche Bühnenlichter, langsam schwenkend */}
    {[0, 1].map((k) => {
      const a = (k ? 1 : -1) * (14 + Math.sin(t * 0.35 + k * 2) * 6);
      return (
        <div key={k} style={{position: 'absolute', left: k ? 1240 : 280, top: -260, width: 420, height: 1500, transformOrigin: '50% 0%', transform: `rotate(${a}deg)`, background: 'linear-gradient(rgba(255,255,255,0.075), rgba(255,255,255,0))', filter: 'blur(28px)', clipPath: 'polygon(42% 0, 58% 0, 100% 100%, 0 100%)'}} />
      );
    })}
    {/* Bühnenboden */}
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 260, background: `linear-gradient(rgba(0,0,0,0), ${accent}22)`}} />
    <div style={{position: 'absolute', left: 160, right: 160, bottom: 118, height: 2, background: `linear-gradient(90deg, transparent, ${accent}55, transparent)`}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)'}} />
  </AbsoluteFill>
);

const Hud: React.FC<{brand: string; level: string; levelName: string; index: number; total: number; t: number}> = ({brand, level, levelName, index, total}) => {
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
          QUESTION <span style={{color: C.white}}>{index}</span> / {total}
        </div>
        <div style={{display: 'flex', gap: 6, marginTop: 10}}>
          {Array.from({length: total}).map((_, i) => (
            <div key={i} style={{flex: 1, height: 8, borderRadius: 4, background: i < index - 1 ? C.gold : i === index - 1 ? C.white : 'rgba(255,255,255,0.16)'}} />
          ))}
        </div>
      </div>
    </>
  );
};

const Timer: React.FC<{t: number; q: Q}> = ({t, q}) => {
  const active = t >= q.thinkStart && t < q.reveal;
  const p = interpolate(t, [q.thinkStart, q.reveal], [1, 0], clamp);
  const show = interpolate(t, [q.thinkStart - 0.3, q.thinkStart, q.reveal, q.reveal + 0.3], [0, 1, 1, 0], clamp);
  const secs = Math.max(1, Math.ceil(q.reveal - t));
  const col = p > 0.34 ? C.gold : C.red;
  const beat = active ? 1 + 0.12 * Math.max(0, 1 - ((t - q.thinkStart) % 1) * 5) : 1;
  return (
    <div style={{position: 'absolute', left: 460, right: 460, top: 990, opacity: show, display: 'flex', alignItems: 'center', gap: 22}}>
      <div style={{width: 64, height: 64, borderRadius: 32, background: col, color: C.ink, fontFamily: HEAD, fontSize: 36, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${beat})`}}>{secs}</div>
      <div style={{flex: 1, height: 16, borderRadius: 8, background: 'rgba(255,255,255,0.14)', overflow: 'hidden'}}>
        <div style={{width: `${p * 100}%`, height: '100%', borderRadius: 8, background: col}} />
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

const Letter: React.FC<{l: string; col?: string}> = ({l, col}) => (
  <div style={{width: 58, height: 58, borderRadius: 14, background: col ?? C.ink, color: C.white, fontFamily: HEAD, fontSize: 32, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 4px 10px rgba(0,0,0,0.3)'}}>{l}</div>
);

/** Flaggenkarte: weißer Rahmen, Buchstabe, nach Auflösung grün/rot */
const FlagCard: React.FC<{flag: string; w: number; letter: string; state: 'idle' | 'right' | 'wrong' | 'dim'; rv: number; label?: string; swapTo?: string; swapP?: number; inner?: boolean}> = ({flag, w, letter, state, rv, label, swapTo, swapP = 0, inner}) => {
  const h = (w * 3) / 4;
  const ring = state === 'right' ? C.green : state === 'wrong' ? C.red : 'transparent';
  const showRing = state === 'right' || state === 'wrong';
  return (
    <div style={{position: 'relative', width: w + 28, opacity: state === 'wrong' ? interpolate(rv, [0, 1], [1, 0.38]) : state === 'dim' ? interpolate(rv, [0, 1], [1, 0.55]) : 1}}>
      <div style={{background: C.card, padding: 14, borderRadius: 22, boxShadow: `0 18px 40px rgba(0,0,0,0.45), 0 0 0 ${showRing ? 7 * rv : 0}px ${ring}`}}>
        <div style={{position: 'relative', width: w, height: h, borderRadius: 10, overflow: 'hidden'}}>
          <Img src={staticFile(`flags/${flag}.svg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill'}} />
          {swapTo ? <Img src={staticFile(`flags/${swapTo}.svg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill', clipPath: `inset(0 ${100 - swapP * 100}% 0 0)`}} /> : null}
          <div style={{position: 'absolute', inset: 0, boxShadow: 'inset 0 0 0 1px rgba(0,0,0,0.12)', borderRadius: 10}} />
        </div>
      </div>
      <div style={{position: 'absolute', left: -14, top: -14}}>
        <Letter l={letter} col={state === 'right' && rv > 0 ? C.green : undefined} />
      </div>
      {showRing ? (
        <div style={{position: 'absolute', right: -18, top: -22}}>
          <Badge ok={state === 'right'} s={Math.min(1, rv * 1.3)} />
        </div>
      ) : null}
      {label ? (
        <div style={{position: 'absolute', left: 0, right: 0, bottom: inner ? 26 : -58, display: 'flex', justifyContent: 'center', opacity: rv}}>
          <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 26, letterSpacing: 2, color: C.white, background: state === 'right' ? C.green : inner ? 'rgba(15,23,42,0.85)' : 'rgba(255,255,255,0.12)', padding: '6px 18px', borderRadius: 20}}>{label}</div>
        </div>
      ) : null}
    </div>
  );
};

const FactChip: React.FC<{text: string; p: number}> = ({text, p}) => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 992, display: 'flex', justifyContent: 'center', opacity: p, transform: `translateY(${(1 - p) * 24}px)`}}>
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
  // Auftritt: Frage 1 steht ab Bild 0 (Hook), danach Karten mit Feder
  const enter = (k: number) => (first ? interpolate(local, [0, 0.4], [1.04, 1], {...clamp, easing: ease}) : spring({frame: Math.round((local - 0.06 * k) * fps), fps, config: {damping: 15, stiffness: 170}}));
  const exit = interpolate(t, [q.end - 0.3, q.end], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
  // Kamera: langsames Heranfahren während der Denkzeit, nach der Auflösung zurück
  const push = interpolate(t, [q.thinkStart, q.reveal, q.reveal + 0.6], [1, 1.035, 1], {...clamp, easing: Easing.inOut(Easing.quad)});
  const state = (i: number): 'idle' | 'right' | 'wrong' => (rvT < 0 ? 'idle' : i === q.correct ? 'right' : 'wrong');
  const factP = q.fact ? interpolate(t, [q.reveal + 0.9, q.reveal + 1.3], [0, 1], clamp) : 0;
  const promptIn = first ? 1 : interpolate(local, [0, 0.35], [0, 1], {...clamp, easing: ease});

  let body: React.ReactNode = null;
  if (q.mech === 'pair') {
    body = (
      <div style={{position: 'absolute', left: 0, right: 0, top: 300, display: 'flex', justifyContent: 'center', gap: 120}}>
        {q.flags.map((f, i) => (
          <div key={i} style={{transform: `scale(${enter(i) * (state(i) === 'right' ? 1 + 0.04 * Math.sin(Math.min(1, rvT / 0.5) * Math.PI) : 1)})`}}>
            <FlagCard flag={f} w={700} letter={LETTERS[i]} state={state(i)} rv={rv} label={q.names?.[i] === 'FAKE' ? 'FAKE' : `REAL ${q.names?.[i] ?? ''}`} />
          </div>
        ))}
      </div>
    );
  } else if (q.mech === 'grid') {
    const swapP = interpolate(t, [q.reveal + 1.6, q.reveal + 2.3], [0, 1], {...clamp, easing: ease});
    body = (
      <div style={{position: 'absolute', left: 0, right: 0, top: 236, display: 'grid', gridTemplateColumns: 'repeat(2, 408px)', columnGap: 120, rowGap: 46, justifyContent: 'center'}}>
        {q.flags.map((f, i) => {
          const isFake = i === q.correct;
          const label = isFake ? (swapP > 0.5 ? `REAL ${q.names?.[i]}` : `FAKE ${q.names?.[i]}`) : q.names?.[i];
          return (
            <div key={i} style={{transform: `scale(${enter(i)})`}}>
              <FlagCard flag={f} w={380} letter={LETTERS[i]} state={rvT < 0 ? 'idle' : isFake ? 'right' : 'dim'} rv={rv} label={label} inner swapTo={isFake ? f.replace(/^fake\//, '').replace(/-[a-z]+$/, '') : undefined} swapP={isFake ? swapP : 0} />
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
    // Ausschnitt zentriert auf focus; bei z=1 ganze Flagge
    const cx = interpolate(z, [1, z0], [320, fx], clamp);
    const cy = interpolate(z, [1, z0], [240, fy], clamp);
    body = (
      <div style={{position: 'absolute', left: 140, right: 140, top: 250, display: 'flex', alignItems: 'center', gap: 80}}>
        <div style={{transform: `scale(${enter(0)})`, background: C.card, padding: 14, borderRadius: 22, boxShadow: '0 18px 40px rgba(0,0,0,0.45)'}}>
          <div style={{width: VW, height: VH, overflow: 'hidden', borderRadius: 10, position: 'relative', background: '#222'}}>
            <Img src={staticFile(`flags/${q.flags[0]}.svg`)} style={{position: 'absolute', width: 640 * s, height: 480 * s, left: 0, top: 0, transformOrigin: '0 0', transform: `translate(${VW / 2 - cx * s * z}px, ${VH / 2 - cy * s * z}px) scale(${z})`}} />
            {rvT < 0 ? <div style={{position: 'absolute', left: 18, top: 18, fontFamily: INTER, fontWeight: 900, fontSize: 22, letterSpacing: 2, color: C.white, background: 'rgba(15,23,42,0.75)', padding: '6px 14px', borderRadius: 14}}>ZOOM {Math.round(z * 10) / 10}×</div> : null}
          </div>
        </div>
        <div style={{display: 'flex', flexDirection: 'column', gap: 22, flex: 1}}>
          {(q.options ?? []).map((o, i) => {
            const st = state(i);
            const e = enter(i + 1);
            return (
              <div key={i} style={{display: 'flex', alignItems: 'center', gap: 18, background: st === 'right' && rv > 0 ? C.green : C.white, borderRadius: 18, padding: '14px 22px', opacity: st === 'wrong' ? interpolate(rv, [0, 1], [1, 0.35]) : 1, transform: `translateX(${(1 - e) * 80}px)`, boxShadow: '0 10px 24px rgba(0,0,0,0.35)'}}>
                <Letter l={LETTERS[i]} col={st === 'right' && rv > 0 ? '#14532D' : undefined} />
                <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 40, color: st === 'right' && rv > 0 ? C.white : C.ink, letterSpacing: 1}}>{o}</div>
              </div>
            );
          })}
        </div>
      </div>
    );
  }
  return (
    <AbsoluteFill style={{transform: `translateX(${-exit * 160}px) scale(${push})`, opacity: 1 - exit, transformOrigin: '50% 55%'}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 128, textAlign: 'center', fontFamily: HEAD, fontSize: 68, letterSpacing: 0.5, opacity: promptIn, transform: `translateY(${(1 - promptIn) * 20}px)`, textShadow: '0 6px 24px rgba(0,0,0,0.5)'}}>
        <Rich text={q.prompt} />
      </div>
      {body}
      <Timer t={t} q={q} />
      {q.fact ? <FactChip text={q.fact} p={factP} /> : null}
    </AbsoluteFill>
  );
};

/** Level-Übergang: zwei Klingen schieben sich ins Bild, großer Titel */
const LevelCard: React.FC<{s: L; t: number}> = ({s, t}) => {
  const col = LEVEL_COL[s.level ?? ''] ?? C.gold;
  const inP = interpolate(t, [s.start, s.start + 0.4], [0, 1], {...clamp, easing: ease});
  const outP = interpolate(t, [s.end - 0.35, s.end], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
  const p = inP * (1 - outP);
  const title = s.level === 'FINAL' ? 'FINAL' : s.level ?? '';
  const textIn = interpolate(t, [s.start + 0.2, s.start + 0.6], [0, 1], {...clamp, easing: ease});
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', left: -200, top: -100, width: 1400, height: 1300, background: col, transform: `translateX(${(p - 1) * 1500}px) skewX(-14deg)`}} />
      <div style={{position: 'absolute', right: -200, top: -100, width: 1400, height: 1300, background: C.bg0, transform: `translateX(${(1 - p) * 1500}px) skewX(-14deg)`}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 360, textAlign: 'center', opacity: textIn * (1 - outP), transform: `scale(${0.9 + 0.1 * textIn})`}}>
        <div style={{fontFamily: HEAD, fontSize: 190, color: C.white, lineHeight: 1, textShadow: '0 10px 40px rgba(0,0,0,0.35)'}}>{title}</div>
        <div style={{display: 'inline-block', marginTop: 28, fontFamily: INTER, fontWeight: 900, fontSize: 48, letterSpacing: 8, color: C.ink, background: C.white, padding: '10px 36px', borderRadius: 40}}>{s.levelName}</div>
      </div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{s: L; t: number; brand: string; fps: number}> = ({s, t, brand, fps}) => {
  const e = spring({frame: Math.round((t - s.start) * fps), fps, config: {damping: 14}});
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', flexDirection: 'column', opacity: Math.min(1, (t - s.start) / 0.3)}}>
      <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 40, letterSpacing: 6, color: C.mute}}>3 OUT OF 3?</div>
      <div style={{fontFamily: HEAD, fontSize: 120, color: C.white, transform: `scale(${e})`, margin: '18px 0 30px', textAlign: 'center', lineHeight: 1.05}}>
        YOU MIGHT <span style={{color: C.gold}}>PASS.</span>
      </div>
      <div style={{display: 'flex', gap: 18, opacity: interpolate(t, [s.start + 0.8, s.start + 1.2], [0, 1], clamp)}}>
        <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 30, color: C.ink, background: C.white, padding: '12px 28px', borderRadius: 30}}>COMMENT YOUR SCORE</div>
        <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 30, color: C.white, background: '#CC0000', padding: '12px 28px', borderRadius: 30}}>SUBSCRIBE</div>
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
  // HUD folgt der letzten/aktuellen Frage bzw. dem kommenden Level
  const qs = segs.filter((s): s is Q => s.kind === 'question');
  const curQ = (seg.kind === 'question' ? seg : segs.slice(si).find((s) => s.kind === 'question')) as Q | undefined;
  const hudQ = curQ ?? qs[qs.length - 1];
  const accent = LEVEL_COL[hudQ.level] ?? C.gold;
  const finalStart = (segs.find((s) => s.kind === 'level' && s.level === 'FINAL') ?? {start: 1e9}).start;
  const musicSwitch = finalStart + 0.3;
  const dur = story.durationInSeconds;
  const f = (x: number) => Math.round(x * fps);

  return (
    <AbsoluteFill style={{background: C.bg0, overflow: 'hidden'}}>
      <Backdrop t={t} accent={accent} />
      {seg.kind !== 'end' ? <Hud brand={story.brand} level={hudQ.level} levelName={hudQ.levelName} index={hudQ.index} total={story.totalQuestions} t={t} /> : null}
      {seg.kind === 'question' ? <QuestionView q={seg} t={t} fps={fps} /> : null}
      {seg.kind === 'level' ? <LevelCard s={seg} t={t} /> : null}
      {seg.kind === 'end' ? <EndCard s={seg} t={t} brand={story.brand} fps={fps} /> : null}

      {/* Musik: Groove bis zum Finale, dann Spannungs-Bett; leise unter der Stimme */}
      <Sequence from={0} durationInFrames={f(Math.min(dur, musicSwitch + 0.6))}>
        <Audio src={staticFile('longv3/bed.wav')} loop volume={(fr) => 0.16 * interpolate(fr / fps, [musicSwitch - 0.4, musicSwitch + 0.6], [1, 0], clamp)} />
      </Sequence>
      {finalStart < 1e8 ? (
        <Sequence from={f(musicSwitch - 0.2)}>
          <Audio src={staticFile('longv3/final.wav')} loop volume={(fr) => 0.17 * interpolate(fr / fps, [0, 0.6], [0, 1], clamp) * interpolate(fr / fps + musicSwitch - 0.2, [dur - 1.5, dur], [1, 0], clamp)} />
        </Sequence>
      ) : null}

      {segs.map((s, i) => {
        if (s.kind === 'question') {
          const isFinal = s.level === 'FINAL';
          return (
            <React.Fragment key={i}>
              {i > 0 ? (
                <Sequence from={Math.max(0, f(s.start) - 4)} durationInFrames={f(0.6)}>
                  <Audio src={staticFile('sfx/cc0/whoosh-2.wav')} volume={0.3} />
                </Sequence>
              ) : null}
              <Sequence from={f(s.qAt)}>
                <Audio src={staticFile(s.qAudio)} />
              </Sequence>
              {isFinal
                ? Array.from({length: Math.ceil(s.think / 1.2)}).map((_, k) => (
                    <Sequence key={k} from={f(s.thinkStart + k * 1.2)} durationInFrames={f(1.25)}>
                      <Audio src={staticFile('sfx/cc0/drumroll-3.wav')} volume={0.32} />
                    </Sequence>
                  ))
                : Array.from({length: Math.round(s.think)}).map((_, k) => (
                    <Sequence key={k} from={f(s.thinkStart + k)} durationInFrames={f(0.5)}>
                      <Audio src={staticFile('sfx/cc0/tick-2.wav')} volume={0.45} />
                    </Sequence>
                  ))}
              <Sequence from={f(s.reveal)} durationInFrames={f(1.6)}>
                <Audio src={staticFile('sfx/cc0/correct-1.wav')} volume={0.5} />
              </Sequence>
              <Sequence from={f(s.aAt)}>
                <Audio src={staticFile(s.aAudio)} />
              </Sequence>
            </React.Fragment>
          );
        }
        return (
          <React.Fragment key={i}>
            <Sequence from={f(s.start)} durationInFrames={f(0.6)}>
              <Audio src={staticFile('sfx/cc0/whoosh-1.wav')} volume={0.35} />
            </Sequence>
            {s.kind === 'end' ? (
              <Sequence from={f(s.start + 0.2)} durationInFrames={f(1)}>
                <Audio src={staticFile('sfx/cc0/cheer-2.wav')} volume={0.3} />
              </Sequence>
            ) : null}
            <Sequence from={f(s.lineAt)}>
              <Audio src={staticFile(s.lineAudio)} />
            </Sequence>
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};
