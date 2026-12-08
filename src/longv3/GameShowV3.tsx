// Long V3 – Gameshow-Format, 1920×1080, 30 fps. Look: Broadcast-Paket nach Besitzer-Referenz (06.12.), Maße in ./design.ts.
// Mechaniken (datengetrieben, je Frage "mech"): single (1 Flagge + 3 Antworten), pair (2 Flaggen), grid (2×2), zoom (Ausschnitt + 4 Länder).
// Segmente: question | level (Übergang) | checkpoint (Selbst-Zählung) | end (Endstand). Zeiten setzt autopilot/longv3/voice.py.
// Musik selbst erzeugt (scripts/longv3_music.py), Klänge CC0 (public/sfx/cc0/SOURCES.md), Flaggen flag-icons (MIT), Schriften OFL (public/fonts/longv3).
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {ANIM, COL, FONT_HEAD, FONT_TEXT, LAYOUT as L, LEVELS, fitSize, loadLocalFonts} from './design';
import {WORLD_DOTS} from './worldDots';
import {Globe3D, geoCode, geoOf, lerpLon} from '../components/Globe3D';

loadLocalFonts();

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
  /** Sonder-Etikett, z. B. BONUS ROUND / FINAL QUESTION */
  tag?: string;
  /** Land für die 3D-Globus-Linse nach der Auflösung (ISO-Alpha-2). Fehlt es, wird es aus realFlag/Flaggen abgeleitet; "none" = keine Linse */
  geo?: string;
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
const out = Easing.out(Easing.cubic);
const LETTERS = ['A', 'B', 'C', 'D'];
const flagSrc = (f: string) => staticFile(`flags/${f}.svg`);
const plain = (s: string) => s.replace(/\*\*/g, '');
/** 0→1 über n Frames ab Zeitpunkt at (Sekunden) */
const ramp = (t: number, at: number, frames: number, fps: number) => interpolate(t, [at, at + frames / fps], [0, 1], {...clamp, easing: out});

/** Schräges Feld (Parallelogramm) als SVG: Fläche + Kontur, Inhalt mittig darüber */
const Slant: React.FC<{x: number; y: number; w: number; h: number; s?: number; fill: string; stroke?: string; sw?: number; children?: React.ReactNode; style?: React.CSSProperties}> = ({x, y, w, h, s = 26, fill, stroke, sw = 4, children, style}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, ...style}}>
    <svg width={w} height={h} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
      <polygon points={`${s},${sw / 2} ${w - sw / 2},${sw / 2} ${w - s},${h - sw / 2} ${sw / 2},${h - sw / 2}`} fill={fill} stroke={stroke ?? 'none'} strokeWidth={stroke ? sw : 0} strokeLinejoin="round" />
    </svg>
    <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{children}</div>
  </div>
);

const Backdrop: React.FC<{t: number}> = ({t}) => {
  const drift = Math.sin(t * 0.15) * 14;
  return (
    <AbsoluteFill style={{background: `linear-gradient(160deg, ${COL.bg} 0%, #05352A 55%, ${COL.dark} 100%)`}}>
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <polygon points={`${-200 + drift},1080 ${520 + drift},0 ${900 + drift},0 ${180 + drift},1080`} fill={COL.green2} opacity={0.22} />
        <polygon points={`${1280 - drift},1080 ${1820 - drift},0 ${1960 - drift},0 ${1420 - drift},1080`} fill={COL.green2} opacity={0.16} />
        <polygon points={`${980 + drift},1080 ${1500 + drift},0 ${1560 + drift},0 ${1040 + drift},1080`} fill={COL.dark} opacity={0.35} />
        {WORLD_DOTS.map(([lon, lat], i) => (
          <circle key={i} cx={((lon + 180) / 360) * 1920} cy={130 + ((80 - lat) / 138) * 820} r={4.2} fill={COL.cream} opacity={0.07 + 0.03 * Math.sin(t * 0.8 + lon * 0.05)} />
        ))}
      </svg>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 60%, rgba(0,20,14,0.55) 100%)'}} />
    </AbsoluteFill>
  );
};

const Globe: React.FC<{d: number}> = ({d}) => (
  <svg width={d} height={d} viewBox="0 0 60 60">
    <circle cx={30} cy={30} r={26} fill={COL.dark} stroke={COL.gold} strokeWidth={4} />
    <ellipse cx={30} cy={30} rx={11} ry={26} fill="none" stroke={COL.gold} strokeWidth={3} />
    <line x1={4} y1={30} x2={56} y2={30} stroke={COL.gold} strokeWidth={3} />
    <path d="M9 17 H51 M9 43 H51" stroke={COL.gold} strokeWidth={3} fill="none" />
    <line x1={30} y1={4} x2={30} y2={56} stroke={COL.gold} strokeWidth={3} />
  </svg>
);

const Logo: React.FC = () => (
  <div style={{position: 'absolute', left: L.logo.x, top: L.logo.y, width: L.logo.w, height: L.logo.h, transform: 'rotate(-6deg)'}}>
    <Slant x={0} y={10} w={L.logo.w - 40} h={L.logo.h - 20} s={30} fill={COL.dark} stroke={COL.gold} sw={5}>
      <div style={{fontFamily: FONT_HEAD, lineHeight: 0.92, textAlign: 'left', marginRight: 30}}>
        <div style={{fontSize: 40, color: COL.cream}}>COULD YOU</div>
        <div style={{fontSize: 64, color: COL.gold}}>PASS?</div>
      </div>
    </Slant>
    <div style={{position: 'absolute', right: 0, top: 28}}>
      <Globe d={86} />
    </div>
  </div>
);

const Hud: React.FC<{level: string; levelName: string; index: number; total: number; inP: number}> = ({level, levelName, index, total, inP}) => (
  <>
    <Logo />
    <Slant x={L.level.x} y={L.level.y} w={L.level.w} h={L.level.h} fill={COL.dark} stroke={COL.gold} style={{opacity: inP}}>
      <div style={{fontFamily: FONT_HEAD, fontSize: L.level.size, color: COL.cream, letterSpacing: 1}}>
        {level.replace('LEVEL', 'LEVEL')} – <span style={{color: COL.gold}}>{levelName}</span>
      </div>
    </Slant>
    <Slant x={L.round.x} y={L.round.y} w={L.round.w} h={L.round.h} s={22} fill={COL.dark} stroke={COL.gold} style={{opacity: inP}}>
      <div style={{fontFamily: FONT_HEAD, fontSize: L.round.size, color: COL.cream, letterSpacing: 1}}>
        ROUND {index} / {total}
      </div>
    </Slant>
  </>
);

const Banner: React.FC<{text: string; p: number; tag?: string}> = ({text, p, tag}) => {
  const b = L.banner;
  const txt = plain(text).toUpperCase();
  const inner = b.w - 200;
  let size = fitSize(txt, inner, b.size, b.minOneLine, 0.74);
  let lines = 1;
  if (txt.length * 0.74 * b.minOneLine > inner) {
    lines = 2;
    size = Math.min(b.twoLine, fitSize(txt.slice(0, Math.ceil(txt.length / 2) + 4), inner, b.twoLine, 40, 0.74));
  }
  return (
    <div style={{position: 'absolute', left: b.x, top: b.y, width: b.w, height: b.h, opacity: p, transform: `translateX(${(1 - p) * -60}px)`}}>
      <svg width={b.w} height={b.h} style={{position: 'absolute', inset: 0}}>
        <polygon points={`0,${b.h} 44,0 76,0 32,${b.h}`} fill={COL.gold} />
        <polygon points={`52,${b.h} 96,0 ${b.w - 52},0 ${b.w - 96},${b.h}`} fill={COL.cream} />
        <polygon points={`${b.w - 76},${b.h} ${b.w - 32},0 ${b.w},0 ${b.w - 44},${b.h}`} fill={COL.gold} />
      </svg>
      <div style={{position: 'absolute', left: 110, right: 110, top: 0, bottom: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', fontFamily: FONT_HEAD, fontSize: size, lineHeight: 1.04, color: COL.black, letterSpacing: 0.5}}>
        <span style={{display: '-webkit-box', WebkitLineClamp: lines, WebkitBoxOrient: 'vertical', overflow: 'hidden'}}>{txt}</span>
      </div>
      {tag ? (
        <div style={{position: 'absolute', right: 140, top: -26, fontFamily: FONT_TEXT, fontWeight: 900, fontSize: 26, letterSpacing: 3, color: COL.black, background: COL.gold, padding: '6px 18px', borderRadius: 8, border: `3px solid ${COL.dark}`}}>{tag}</div>
      ) : null}
    </div>
  );
};

const Check: React.FC<{d: number; p: number; ok?: boolean}> = ({d, p, ok = true}) => (
  <div style={{width: d, height: d, borderRadius: d / 2, background: ok ? COL.gold : '#B3261E', border: `5px solid ${COL.dark}`, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: p, transform: `scale(${0.6 + 0.4 * p})`}}>
    <svg width={d * 0.55} height={d * 0.55} viewBox="0 0 58 58">
      {ok ? <path d="M8 30 L23 45 L51 12" stroke={COL.dark} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" /> : <path d="M12 12 L46 46 M46 12 L12 46" stroke="#fff" strokeWidth={10} strokeLinecap="round" />}
    </svg>
  </div>
);

/** Flaggenbild (4:3, contain) mit optionaler Korrektur-Wischblende und Goldring am Symbol */
const FlagImg: React.FC<{flag: string; w: number; h: number; fixTo?: string; fixP?: number; focus?: [number, number]; ringP?: number}> = ({flag, w, h, fixTo, fixP = 0, focus, ringP = 0}) => (
  <div style={{position: 'relative', width: w, height: h, overflow: 'hidden', background: COL.placeholder}}>
    <Img src={flagSrc(flag)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'contain'}} />
    {fixTo ? <Img src={flagSrc(fixTo)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'contain', clipPath: `inset(0 ${100 - fixP * 100}% 0 0)`}} /> : null}
    {fixTo && fixP > 0 && fixP < 1 ? <div style={{position: 'absolute', top: 0, bottom: 0, left: `${fixP * 100}%`, width: 8, marginLeft: -4, background: COL.gold}} /> : null}
    {focus && ringP > 0 ? (
      <div style={{position: 'absolute', left: (focus[0] / 640) * w - w * 0.11, top: (focus[1] / 480) * h - w * 0.11, width: w * 0.22, height: w * 0.22, borderRadius: '50%', border: `${Math.max(6, w * 0.012)}px solid ${COL.gold}`, boxShadow: `0 0 0 4px ${COL.dark}`, opacity: ringP, transform: `scale(${1.25 - 0.25 * ringP})`}} />
    ) : null}
  </div>
);

/** Karte mit Cremerahmen (Rand 8, Radius 24) */
const Frame: React.FC<{w: number; h: number; children: React.ReactNode; ring?: number; style?: React.CSSProperties}> = ({w, h, children, ring = 0, style}) => (
  <div style={{width: w, height: h, background: COL.cream, borderRadius: L.flag.radius, padding: L.flag.border, boxSizing: 'border-box', boxShadow: `0 0 0 ${ring}px ${COL.gold}, 10px 12px 0 rgba(0,20,14,0.45)`, ...style}}>
    <div style={{width: '100%', height: '100%', borderRadius: L.flag.radius - L.flag.border, overflow: 'hidden', display: 'flex', alignItems: 'center', justifyContent: 'center', background: COL.cream}}>{children}</div>
  </div>
);

const LetterTab: React.FC<{l: string; size: number}> = ({l, size}) => (
  <div style={{width: size * 0.9, height: size * 0.9, background: COL.gold, color: COL.black, fontFamily: FONT_HEAD, fontSize: size * 0.56, display: 'flex', alignItems: 'center', justifyContent: 'center', borderRadius: 12, border: `4px solid ${COL.dark}`}}>{l}</div>
);

type St = 'idle' | 'right' | 'wrong';
const Answer: React.FC<{x: number; y: number; w: number; h: number; l: string; text: string; st: St; rp: number; wp: number; ck: number; e: number; letterSize: number; textSize: number}> = ({x, y, w, h, l, text, st, rp, wp, ck, e, letterSize, textSize}) => {
  const on = st === 'right';
  const fill = on ? COL.right : COL.dark;
  const textW = w - L.answers.badge - 70;
  const size = fitSize(text, textW, textSize, 30, 0.68);
  const badge = L.answers.badge * (h / L.answers.h);
  return (
    <div style={{position: 'absolute', left: x, top: y, width: w, height: h, opacity: e * (st === 'wrong' ? 1 - 0.65 * wp : 1), transform: `translateX(${(1 - e) * 70}px)`}}>
      <div style={{position: 'absolute', inset: 0, borderRadius: L.answers.radius, border: `4px solid ${COL.cream}`, background: on ? `linear-gradient(90deg, ${fill} ${rp * 100}%, ${COL.dark} ${rp * 100}%)` : COL.dark, overflow: 'hidden', boxShadow: '8px 10px 0 rgba(0,20,14,0.45)'}}>
        <div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: badge, background: on && rp > 0.5 ? COL.dark : COL.gold, clipPath: 'polygon(0 0, 100% 0, 78% 100%, 0 100%)', display: 'flex', alignItems: 'center', paddingLeft: badge * 0.2}}>
          <span style={{fontFamily: FONT_HEAD, fontSize: letterSize, color: on && rp > 0.5 ? COL.gold : COL.black, lineHeight: 1}}>{l}</span>
        </div>
        <div style={{position: 'absolute', left: badge + 26, right: 20, top: 0, bottom: 0, display: 'flex', alignItems: 'center', fontFamily: FONT_TEXT, fontWeight: 900, fontSize: size, color: on && rp > 0.5 ? COL.black : COL.white, whiteSpace: 'nowrap', letterSpacing: 0.5}}>{text}</div>
      </div>
      {on ? (
        <div style={{position: 'absolute', right: -22, top: -22}}>
          <Check d={64} p={ck} />
        </div>
      ) : null}
    </div>
  );
};

const Timer: React.FC<{t: number; q: Q; total: number; fps: number}> = ({t, q, total, fps}) => {
  const p = interpolate(t, [q.thinkStart, q.reveal], [1, 0], clamp);
  const vis = 1 - ramp(t, q.reveal, ANIM.wrongFade, fps);
  const secs = t < q.thinkStart ? Math.round(q.think) : Math.max(0, Math.ceil(q.reveal - t));
  const {x, y, d} = L.timer;
  const r = d / 2 - 8;
  const c = 2 * Math.PI * r;
  const pr = L.progress;
  const seg = (pr.w - pr.gap * (total - 1) - 8) / total;
  return (
    <div style={{opacity: vis}}>
      <div style={{position: 'absolute', left: x, top: y, width: d, height: d}}>
        <svg width={d} height={d} style={{position: 'absolute', inset: 0}}>
          <circle cx={d / 2} cy={d / 2} r={d / 2 - 2} fill={COL.dark} />
          <circle cx={d / 2} cy={d / 2} r={r} fill="none" stroke={COL.green2} strokeWidth={10} />
          <circle cx={d / 2} cy={d / 2} r={r} fill="none" stroke={COL.gold} strokeWidth={10} strokeDasharray={c} strokeDashoffset={c * (1 - p)} transform={`rotate(-90 ${d / 2} ${d / 2})`} strokeLinecap="butt" />
        </svg>
        <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT_HEAD, fontSize: 52, color: COL.white}}>{secs}</div>
      </div>
      <div style={{position: 'absolute', left: pr.x, top: pr.y, width: pr.w, height: pr.h, background: COL.dark, border: `3px solid ${COL.cream}`, borderRadius: 8, boxSizing: 'border-box', padding: 3, display: 'flex', gap: pr.gap}}>
        {Array.from({length: total}).map((_, i) => (
          <div key={i} style={{width: seg, height: '100%', borderRadius: 2, background: i + 1 < q.index ? COL.gold : i + 1 === q.index ? COL.cream : COL.green2}} />
        ))}
      </div>
    </div>
  );
};

const Fact: React.FC<{text: string; p: number}> = ({text, p}) => {
  const f = L.fact;
  const size = fitSize(text, f.w - 210, 36, 22, 0.55);
  return (
    <div style={{position: 'absolute', left: f.x, top: f.y, width: f.w, height: f.h, opacity: p, transform: `translateY(${(1 - p) * 20}px)`, background: COL.cream, borderRadius: 16, border: `4px solid ${COL.gold}`, boxSizing: 'border-box', display: 'flex', alignItems: 'center', gap: 18, padding: '0 22px', boxShadow: '8px 10px 0 rgba(0,20,14,0.45)'}}>
      <div style={{flexShrink: 0, background: COL.gold, color: COL.black, fontFamily: FONT_TEXT, fontWeight: 900, fontSize: 22, letterSpacing: 2, padding: '8px 12px', borderRadius: 8}}>FUN FACT</div>
      <div style={{fontFamily: FONT_TEXT, fontWeight: 800, fontSize: size, color: COL.black, lineHeight: 1.15}}>{text}</div>
    </div>
  );
};

/** Land einer Frage für den Globus: geo > echte Flagge > richtige Flagge (pair) > einzige Flagge */
export const questionGeo = (q: Q): string | undefined => {
  if (q.geo === 'none') return undefined;
  if (q.geo) return geoCode(q.geo);
  if (q.realFlag) return geoCode(q.realFlag);
  if (q.mech === 'pair') return geoCode(q.flags[q.correct]);
  if (q.mech === 'single' || q.mech === 'zoom') return geoCode(q.flags[0]);
  return undefined;
};
const regionName = (code: string) => {
  try {
    return (new Intl.DisplayNames(['en'], {type: 'region'}).of(code.toUpperCase()) ?? code).toUpperCase();
  } catch {
    return code.toUpperCase();
  }
};

/** „WHERE IS IT?“ – runde Linse mit 3D-Globus: fliegt vom Land der vorigen Frage zum aktuellen, Gold-Fläche + Ring */
const GlobeLens: React.FC<{code: string; prev?: string; t: number; at: number; end: number; x: number; y: number; d: number; fps: number}> = ({code, prev, t, at, end, x, y, d, fps}) => {
  if (t < at - 0.05) return null;
  const b = geoOf(code)!;
  const a = geoOf(prev) ?? {lon: b.lon - 70, lat: 15};
  const lt = t - at;
  const inP = ramp(t, at, 9, fps);
  const outP = interpolate(t, [end - 6 / fps, end], [0, 1], clamp);
  const fly = interpolate(lt, [0.0, 0.8], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const bigness = Math.sqrt(Math.max(b.area, 1e-6));
  const near = interpolate(bigness, [0.01, 0.25], [1.75, 2.6], clamp);
  const dist = 3.0 + Math.sin(fly * Math.PI) * 0.7 - interpolate(lt, [0.6, 1.2], [0, 3.0 - near], {...clamp, easing: out});
  const hi = interpolate(lt, [0.65, 0.95], [0, 1], clamp);
  const pin = interpolate(lt, [0.75, 1.1], [0, 1], {...clamp, easing: Easing.out(Easing.back(2))});
  const s = inP * (1 - outP);
  return (
    <div style={{position: 'absolute', left: x, top: y, width: d, height: d + 60, opacity: s, transform: `scale(${0.6 + 0.4 * s})`, transformOrigin: '50% 50%'}}>
      <div style={{width: d, height: d, borderRadius: '50%', overflow: 'hidden', border: `7px solid ${COL.gold}`, boxShadow: '0 14px 40px rgba(0,0,0,0.55)', background: `radial-gradient(circle at 50% 45%, #0A4A38 0%, ${COL.dark} 75%)`}}>
        <div style={{marginLeft: -7, marginTop: -7}}>
          <Globe3D size={d} lon={lerpLon(a.lon, b.lon, fly)} lat={a.lat + (b.lat - a.lat) * fly} dist={dist} target={code} highlight={hi} pin={pin} t={lt} />
        </div>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: d - 26, display: 'flex', justifyContent: 'center', opacity: pin}}>
        <div style={{fontFamily: FONT_TEXT, fontWeight: 900, fontSize: 26, letterSpacing: 2, color: COL.black, background: COL.gold, padding: '7px 18px', borderRadius: 10, border: `3px solid ${COL.cream}`, whiteSpace: 'nowrap'}}>📍 {regionName(code)}</div>
      </div>
    </div>
  );
};

const QuestionView: React.FC<{q: Q; t: number; fps: number; total: number; prevGeo?: string}> = ({q, t, fps, total, prevGeo}) => {
  const rvT = t - q.reveal;
  const revealed = rvT >= 0;
  const st = (i: number): St => (!revealed ? 'idle' : i === q.correct ? 'right' : 'wrong');
  const rp = ramp(t, q.reveal, ANIM.correct, fps);
  const wp = ramp(t, q.reveal, ANIM.wrongFade, fps);
  const ck = ramp(t, q.reveal + 4 / fps, ANIM.check, fps);
  const bannerP = ramp(t, q.start, ANIM.question, fps);
  const flagP = ramp(t, q.start + 2 / fps, ANIM.flag, fps);
  const ansP = (k: number) => ramp(t, q.start + (4 + ANIM.stagger * k) / fps, ANIM.answer, fps);
  const exit = interpolate(t, [q.end - 6 / fps, q.end], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
  const fixP = interpolate(t, [q.reveal + 0.3, q.reveal + 0.9], [0, 1], {...clamp, easing: out});
  const ringP = ramp(t, q.reveal + 0.9, 8, fps);
  const factP = q.fact ? ramp(t, q.reveal + 0.5, 8, fps) : 0;
  // Globus-Linse erst nach Korrektur + Ring (≈ 0,9 s) und nur, wenn danach noch ≥ 1,6 s bleiben
  const lensAt = q.reveal + 0.9;
  const lensCode = q.end - lensAt >= 1.6 ? questionGeo(q) : undefined;

  let body: React.ReactNode = null;
  const F = L.flag;
  const innerW = F.w - 2 * F.border;
  const innerH = F.h - 2 * F.border;
  if (q.mech === 'single' || q.mech === 'zoom') {
    const four = (q.options ?? []).length > 3;
    const A = L.answers;
    const ys = four ? L.answers4.ys : A.ys;
    const h = four ? L.answers4.h : A.h;
    let media: React.ReactNode;
    if (q.mech === 'single') {
      media = <FlagImg flag={q.flags[0]} w={innerW} h={(innerW * 3) / 4} fixTo={revealed ? q.realFlag : undefined} fixP={fixP} focus={q.focus} ringP={ringP} />;
    } else {
      const [fx, fy] = q.focus ?? [320, 240];
      const z0 = q.zoom ?? 5;
      const z = !revealed ? interpolate(t, [q.start, q.reveal], [z0, z0 * 0.85], clamp) : interpolate(rvT, [0.1, 1.3], [z0 * 0.85, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
      const s = innerW / 640;
      const cx = interpolate(z, [1, z0], [320, fx], clamp);
      const cy = interpolate(z, [1, z0], [240, fy], clamp);
      media = (
        <div style={{width: innerW, height: innerH, position: 'relative', overflow: 'hidden', background: COL.placeholder}}>
          <Img src={flagSrc(q.flags[0])} style={{position: 'absolute', width: 640 * s, height: 480 * s, left: 0, top: 0, transformOrigin: '0 0', transform: `translate(${innerW / 2 - cx * s * z}px, ${innerH / 2 - cy * s * z}px) scale(${z})`}} />
        </div>
      );
    }
    body = (
      <>
        <div style={{position: 'absolute', left: F.x, top: F.y, opacity: flagP, transform: `translateY(${(1 - flagP) * 40}px)`}}>
          <Frame w={F.w} h={F.h}>{media}</Frame>
        </div>
        {(q.options ?? []).map((o, i) => (
          <Answer key={i} x={A.x} y={ys[i]} w={A.w} h={h} l={LETTERS[i]} text={o} st={st(i)} rp={rp} wp={wp} ck={ck} e={ansP(i)} letterSize={four ? L.answers4.letter : A.letter} textSize={four ? L.answers4.text : A.text} />
        ))}
      </>
    );
  } else if (q.mech === 'pair') {
    const P = L.pair;
    const h = (P.w * 3) / 4;
    const x0 = (1920 - 2 * P.w - P.gap) / 2;
    body = (
      <>
        {q.flags.map((f, i) => {
          const s = st(i);
          const e = ansP(i);
          return (
            <div key={i} style={{position: 'absolute', left: x0 + i * (P.w + P.gap), top: P.y, opacity: e * (s === 'wrong' ? 1 - 0.65 * wp : 1), transform: `translateY(${(1 - e) * 40}px)`}}>
              <Frame w={P.w} h={h} ring={s === 'right' ? 8 * rp : 0}>
                <FlagImg flag={f} w={P.w - 16} h={h - 16} focus={s === 'right' ? q.focus : undefined} ringP={ringP} />
              </Frame>
              <div style={{position: 'absolute', left: -18, top: -18}}>
                <LetterTab l={LETTERS[i]} size={86} />
              </div>
              {s === 'right' ? (
                <div style={{position: 'absolute', right: -24, top: -24}}>
                  <Check d={74} p={ck} />
                </div>
              ) : null}
              {revealed && q.names?.[i] ? (
                <div style={{position: 'absolute', left: 0, right: 0, bottom: 26, display: 'flex', justifyContent: 'center', opacity: rp}}>
                  <div style={{fontFamily: FONT_TEXT, fontWeight: 900, fontSize: 30, letterSpacing: 2, color: s === 'right' ? COL.black : COL.cream, background: s === 'right' ? COL.gold : COL.dark, padding: '8px 20px', borderRadius: 10, border: `3px solid ${COL.cream}`}}>{q.names[i]}</div>
                </div>
              ) : null}
            </div>
          );
        })}
      </>
    );
  } else {
    const G = L.grid;
    const h = (G.w * 3) / 4;
    const x0 = (1920 - 2 * G.w - G.gapX) / 2;
    body = (
      <>
        {q.flags.map((f, i) => {
          const isFake = i === q.correct;
          const e = ansP(i);
          const label = isFake ? (fixP > 0.5 ? `REAL ${q.names?.[i] ?? ''}` : `FAKE ${q.names?.[i] ?? ''}`) : q.names?.[i];
          return (
            <div key={i} style={{position: 'absolute', left: x0 + (i % 2) * (G.w + G.gapX), top: G.y + Math.floor(i / 2) * (h + G.gapY), opacity: e * (revealed && !isFake ? 1 - 0.65 * wp : 1), transform: `translateY(${(1 - e) * 30}px)`}}>
              <Frame w={G.w} h={h} ring={revealed && isFake ? 7 * rp : 0}>
                <FlagImg flag={f} w={G.w - 16} h={h - 16} fixTo={revealed && isFake ? q.realFlag : undefined} fixP={fixP} focus={isFake ? q.focus : undefined} ringP={ringP} />
              </Frame>
              <div style={{position: 'absolute', left: -16, top: -16}}>
                <LetterTab l={LETTERS[i]} size={66} />
              </div>
              {revealed && isFake ? (
                <div style={{position: 'absolute', right: -20, top: -20}}>
                  <Check d={60} p={ck} />
                </div>
              ) : null}
              {revealed && label ? (
                <div style={{position: 'absolute', left: 0, right: 0, bottom: 16, display: 'flex', justifyContent: 'center', opacity: rp}}>
                  <div style={{fontFamily: FONT_TEXT, fontWeight: 900, fontSize: 22, letterSpacing: 1.5, color: isFake ? COL.black : COL.cream, background: isFake ? COL.gold : COL.dark, padding: '5px 14px', borderRadius: 8, border: `3px solid ${COL.cream}`}}>{label.trim()}</div>
                </div>
              ) : null}
            </div>
          );
        })}
      </>
    );
  }
  return (
    <AbsoluteFill style={{opacity: 1 - exit}}>
      <Banner text={q.prompt} p={bannerP} tag={q.tag} />
      {body}
      <Timer t={t} q={q} total={total} fps={fps} />
      {q.fact ? <Fact text={q.fact} p={factP} /> : null}
      {lensCode && (q.mech === 'single' || q.mech === 'zoom') ? <GlobeLens code={lensCode} prev={prevGeo} t={t} at={lensAt} end={q.end} x={L.flag.x + L.flag.w - 330} y={L.flag.y + L.flag.h - 360} d={300} fps={fps} /> : null}
      {lensCode && q.mech === 'pair' ? <GlobeLens code={lensCode} prev={prevGeo} t={t} at={lensAt} end={q.end} x={70} y={842} d={200} fps={fps} /> : null}
    </AbsoluteFill>
  );
};

const LevelDots: React.FC<{current: number; size?: number}> = ({current, size = 30}) => (
  <div style={{display: 'flex', gap: 14, justifyContent: 'center'}}>
    {LEVELS.map((n, i) => (
      <div key={n} style={{fontFamily: FONT_TEXT, fontWeight: 900, fontSize: size, letterSpacing: 2, padding: '10px 22px', borderRadius: 10, border: `3px solid ${i <= current ? COL.gold : COL.green2}`, background: i === current ? COL.gold : i < current ? COL.dark : 'transparent', color: i === current ? COL.black : i < current ? COL.gold : '#5E8C7A'}}>{n}</div>
    ))}
  </div>
);

/** Level-Ansage: Gold-Wischblende (12 Frames), riesiger Schwierigkeitsname, Fortschritt über 5 Level */
const LevelCard: React.FC<{s: S; t: number; fps: number}> = ({s, t, fps}) => {
  const inP = ramp(t, s.start, ANIM.wipe, fps);
  const outP = interpolate(t, [s.end - ANIM.wipe / fps, s.end], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
  const idx = Math.max(0, LEVELS.indexOf(s.levelName ?? ''));
  const textP = ramp(t, s.start + 6 / fps, 8, fps) * (1 - outP);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: -400, top: 0, width: 2800, height: 1080, background: COL.dark, transform: `translateX(${(inP - 1) * 2800 + outP * 2800}px) skewX(-14deg)`}} />
      {/* 3D-Planet geht hinter der Level-Ansage auf (Musterbruch alle 10 Fragen) */}
      <div style={{position: 'absolute', left: 960 - 850, top: 1080 - 560 * textP - 80, opacity: textP}}>
        <Globe3D size={1700} lon={-20 + (t - s.start) * 14 + idx * 72} lat={18} dist={2.75} tilt={-12} />
      </div>
      <div style={{position: 'absolute', left: -400, top: 690, width: 2800, height: 18, background: COL.gold, transform: `translateX(${(inP - 1) * 2900 + outP * 2900}px) skewX(-14deg)`}} />
      <div style={{position: 'absolute', left: -400, top: 290, width: 2800, height: 10, background: COL.gold, transform: `translateX(${(1 - inP) * 2900 - outP * 2900}px) skewX(-14deg)`}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 330, textAlign: 'center', opacity: textP}}>
        <div style={{fontFamily: FONT_HEAD, fontSize: 56, color: COL.gold, letterSpacing: 8}}>{s.level}</div>
        <div style={{fontFamily: FONT_HEAD, fontSize: 250, color: COL.cream, lineHeight: 1.05}}>{s.levelName}</div>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 760, opacity: textP}}>
        <LevelDots current={idx} />
      </div>
    </AbsoluteFill>
  );
};

/** Zwischenstand: Zuschauer zählen selbst */
const Checkpoint: React.FC<{s: S; t: number; fps: number; done: number}> = ({s, t, fps, done}) => {
  const e = (k: number) => ramp(t, s.start + (3 * k) / fps, 8, fps);
  const outP = interpolate(t, [s.end - 6 / fps, s.end], [0, 1], clamp);
  const tiers = s.tiers ?? [];
  return (
    <AbsoluteFill style={{opacity: 1 - outP}}>
      <Logo />
      <div style={{position: 'absolute', left: 0, right: 0, top: 230, textAlign: 'center', opacity: e(0), transform: `translateY(${(1 - e(0)) * 30}px)`}}>
        <div style={{fontFamily: FONT_HEAD, fontSize: 110, color: COL.cream, lineHeight: 1}}>HOW MANY SO FAR?</div>
        <div style={{display: 'inline-block', marginTop: 26, fontFamily: FONT_HEAD, fontSize: 58, color: COL.black, background: COL.gold, padding: '8px 34px', borderRadius: 12, transform: 'rotate(-2deg)'}}>WRITE IT DOWN!</div>
      </div>
      <div style={{position: 'absolute', left: 160, right: 160, top: 620, display: 'flex', gap: 20}}>
        {tiers.map(([range, name], i) => {
          const top = i === tiers.length - 1;
          return (
            <div key={i} style={{flex: 1, opacity: e(i + 2), transform: `translateY(${(1 - e(i + 2)) * 40}px)`, background: top ? COL.gold : COL.dark, border: `4px solid ${top ? COL.gold : COL.cream}`, borderRadius: 18, padding: '22px 0', textAlign: 'center', boxShadow: '8px 10px 0 rgba(0,20,14,0.45)'}}>
              <div style={{fontFamily: FONT_HEAD, fontSize: 72, color: top ? COL.black : COL.cream}}>{range}</div>
              <div style={{fontFamily: FONT_TEXT, fontWeight: 900, fontSize: 30, letterSpacing: 3, color: top ? COL.black : COL.gold, marginTop: 4}}>{name}</div>
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 890, textAlign: 'center', fontFamily: FONT_TEXT, fontWeight: 900, fontSize: 34, letterSpacing: 4, color: COL.cream, opacity: e(6)}}>
        {done} OF 50 ROUNDS PLAYED
      </div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{s: S; t: number; fps: number}> = ({s, t, fps}) => {
  const e = (k: number) => ramp(t, s.start + (3 * k) / fps, 8, fps);
  const tiers = s.tiers ?? [];
  const leftW = 1920 * (1 - L.endReserve);
  return (
    <AbsoluteFill>
      <Logo />
      <div style={{position: 'absolute', left: 110, top: 230, width: leftW - 170}}>
        <div style={{fontFamily: FONT_TEXT, fontWeight: 900, fontSize: 30, letterSpacing: 6, color: COL.gold, opacity: e(0)}}>ALL 50 ROUNDS DONE</div>
        <div style={{fontFamily: FONT_HEAD, fontSize: 96, color: COL.cream, lineHeight: 1.0, margin: '12px 0 34px', opacity: e(0)}}>
          WHAT'S YOUR <span style={{color: COL.gold}}>FINAL SCORE?</span>
        </div>
        <div style={{display: 'flex', flexDirection: 'column', gap: 14}}>
          {tiers.map(([range, name], i) => {
            const top = i === tiers.length - 1;
            return (
              <div key={i} style={{display: 'flex', alignItems: 'center', gap: 24, opacity: e(i + 1), transform: `translateX(${(1 - e(i + 1)) * -50}px)`}}>
                <div style={{width: 210, fontFamily: FONT_HEAD, fontSize: 46, textAlign: 'center', padding: '6px 0', borderRadius: 12, color: top ? COL.black : COL.cream, background: top ? COL.gold : COL.dark, border: `4px solid ${top ? COL.gold : COL.cream}`}}>{range}</div>
                <div style={{fontFamily: FONT_TEXT, fontWeight: 900, fontSize: 40, letterSpacing: 4, color: top ? COL.gold : COL.cream}}>{name}</div>
              </div>
            );
          })}
        </div>
        <div style={{display: 'inline-block', marginTop: 40, fontFamily: FONT_HEAD, fontSize: 44, color: COL.black, background: COL.gold, padding: '10px 30px', borderRadius: 12, opacity: e(6)}}>COMMENT YOUR SCORE</div>
      </div>
      <div style={{position: 'absolute', left: leftW, top: 140, bottom: 140, width: 4, background: COL.green2, opacity: 0.6 * e(5)}} />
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
    <AbsoluteFill style={{background: COL.bg, overflow: 'hidden'}}>
      <Backdrop t={t} />
      {seg.kind === 'question' ? <Hud level={hudQ.level} levelName={hudQ.levelName} index={hudQ.index} total={story.totalQuestions} inP={1} /> : null}
      {seg.kind === 'question' ? <QuestionView q={seg} t={t} fps={fps} total={story.totalQuestions} prevGeo={prevQ ? questionGeo(prevQ) : undefined} /> : null}
      {seg.kind === 'checkpoint' ? <Checkpoint s={seg} t={t} fps={fps} done={done} /> : null}
      {seg.kind === 'level' ? <LevelCard s={seg} t={t} fps={fps} /> : null}
      {seg.kind === 'end' ? <EndCard s={seg} t={t} fps={fps} /> : null}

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
