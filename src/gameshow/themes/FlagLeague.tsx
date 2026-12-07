// THEME D — FLAG LEAGUE: Sport-Broadcast / Turnier. Aggressive Diagonalen, Match-Scoreboard mit Spieluhr,
// riesige Turniernummer im Hintergrund, Flaggen fahren aus entgegengesetzten Richtungen ein + VS-Schlag,
// Reveal als Replay-Wischer mit „CORRECT!“-Banner, Level = Turnierphase. Keine Verbands-/Senderlogos.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {F, Flag, Logo, clamp01, ease, springAt, type FrameState} from '../engine';

const C = {black: '#14171B', black2: '#1D2127', white: '#F4F4EF', orange: '#FF582D', blue: '#2455D6', silver: '#BBC3CD', grey: '#777D86'};
const PHASE: Record<string, string> = {EASY: 'GROUP STAGE', MEDIUM: 'QUARTER-FINAL', HARD: 'SEMI-FINAL', EXPERT: 'THE FINAL', LEGEND: 'CHAMPIONSHIP'};
const LVL_NO: Record<string, number> = {EASY: 1, MEDIUM: 2, HARD: 3, EXPERT: 4, LEGEND: 5};

/** Arena: Diagonalbänder + Riesen-Rundennummer (nur Kontur) */
const Arena: React.FC<{w: number; h: number; s: FrameState}> = ({w, h, s}) => {
  const slide = (s.frame * 3) % 160;
  return (
    <AbsoluteFill style={{background: `linear-gradient(160deg, ${C.black2} 0%, ${C.black} 60%)`, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: -w * 0.3, top: h * 0.18, width: w * 1.8, height: h * 0.16, background: C.blue, transform: 'rotate(-18deg)', opacity: 0.9}} />
      <div style={{position: 'absolute', left: -w * 0.3, top: h * 0.36, width: w * 1.8, height: h * 0.03, background: C.orange, transform: 'rotate(-18deg)'}} />
      <div style={{position: 'absolute', left: -w * 0.3, top: h * 0.74, width: w * 1.8, height: h * 0.08, background: C.orange, transform: 'rotate(-18deg)', opacity: 0.85}} />
      {/* laufende Speed-Linien */}
      <div style={{position: 'absolute', inset: -200, backgroundImage: `repeating-linear-gradient(-18deg, rgba(255,255,255,0.035) 0 4px, transparent 4px 80px)`, transform: `translateX(${-slide}px)`}} />
      <div
        style={{
          position: 'absolute',
          right: -w * 0.04,
          bottom: h * 0.08,
          fontFamily: F.teko,
          fontWeight: 700,
          fontSize: Math.min(w, h) * 0.95,
          lineHeight: 0.8,
          color: 'transparent',
          WebkitTextStroke: `6px rgba(244,244,239,0.10)`,
          transform: 'skewX(-12deg)',
        }}
      >
        {String(s.r.round).padStart(2, '0')}
      </div>
    </AbsoluteFill>
  );
};

/** schräge Broadcast-Box (Inhalt bleibt gerade) */
const Skew: React.FC<{bg: string; children: React.ReactNode; style?: React.CSSProperties; shadow?: string}> = ({bg, children, style, shadow = C.black}) => (
  <div style={{transform: 'skewX(-14deg)', background: bg, boxShadow: `8px 8px 0 ${shadow}`, ...style}}>
    <div style={{transform: 'skewX(14deg)', height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{children}</div>
  </div>
);

/** Match-Scoreboard: Runde | Spieluhr | Turnierphase */
const Scoreboard: React.FC<{s: FrameState; w: number; scale?: number}> = ({s, w, scale = 1}) => {
  const rev = s.phase === 'reveal';
  const secs = rev ? 0 : s.count;
  const warn = !rev && s.timer < 0.34;
  const h = 96 * scale;
  return (
    <div style={{display: 'flex', width: w, height: h, gap: 10 * scale}}>
      <Skew bg={C.blue} style={{width: w * 0.3, height: h}}>
        <div style={{fontFamily: F.teko, fontWeight: 700, fontSize: 64 * scale, color: C.white, lineHeight: 1}}>
          RD <span style={{color: C.white}}>{s.r.round}</span>
          <span style={{color: C.silver}}>/{s.r.total}</span>
        </div>
      </Skew>
      <Skew bg={warn ? C.orange : C.white} style={{width: w * 0.26, height: h}}>
        <div style={{fontFamily: F.teko, fontWeight: 700, fontSize: 78 * scale, color: C.black, lineHeight: 1, letterSpacing: 2}}>0:0{secs}</div>
      </Skew>
      <Skew bg={C.black} style={{flex: 1, height: h, border: `4px solid ${C.silver}`}}>
        <div style={{fontFamily: F.barlow, fontWeight: 800, fontSize: 38 * scale, color: C.white, letterSpacing: 2, whiteSpace: 'nowrap'}}>
          <span style={{color: C.orange}}>LV{LVL_NO[s.r.level]}</span> {PHASE[s.r.level]}
        </div>
      </Skew>
    </div>
  );
};

/** Schuss-Uhr: diagonaler Balken */
const ShotClock: React.FC<{s: FrameState; w: number}> = ({s, w}) => {
  const v = s.phase === 'reveal' ? 0 : s.timer;
  return (
    <div style={{width: w, height: 34, transform: 'skewX(-14deg)', background: 'rgba(244,244,239,0.14)', overflow: 'hidden', border: `4px solid ${C.white}`}}>
      <div style={{width: `${v * 100}%`, height: '100%', background: v < 0.34 ? C.orange : C.white}} />
    </div>
  );
};

/** Flagge im Broadcast-Rahmen, fährt von links/rechts ein */
const FlagPanel: React.FC<{s: FrameState; code: string; w: number; from: -1 | 1; win: boolean; lose: boolean; label?: string; labelPos?: 'top' | 'bottom'; delay?: number}> = ({s, code, w, from, win, lose, label, labelPos = 'top', delay = 0}) => {
  const p = ease(clamp01(s.enter * 1.4 - delay));
  const h = (w * 3) / 4;
  const wipe = s.phase === 'reveal' ? clamp01(s.reveal * 1.6) : 0;
  return (
    <div style={{position: 'relative', transform: `translateX(${(1 - p) * from * 1100}px)`}}>
      <div style={{position: 'relative', padding: 12, background: win ? C.orange : C.white, boxShadow: `14px 14px 0 ${win ? C.blue : C.black}`}}>
        <div style={{filter: lose ? `grayscale(${s.reveal})` : undefined}}>
          <Flag code={code} w={w} font={F.teko} dim={lose ? 0.4 * s.reveal : 0} />
        </div>
        {/* Replay-Wischer */}
        {win && wipe < 1 ? <div style={{position: 'absolute', top: -20, bottom: -20, width: w * 0.35, left: -w * 0.4 + wipe * w * 1.6, background: C.orange, transform: 'skewX(-18deg)'}} /> : null}
        {win && s.phase === 'reveal' ? (
          <div style={{position: 'absolute', left: 24, top: 24, display: 'flex', alignItems: 'center', gap: 10, background: C.black, padding: '4px 14px', fontFamily: F.barlow, fontWeight: 800, fontSize: 30, color: C.white, letterSpacing: 2}}>
            <div style={{width: 16, height: 16, borderRadius: '50%', background: C.orange}} /> REPLAY
          </div>
        ) : null}
      </div>
      {label ? (
        <div style={{position: 'absolute', [labelPos === 'top' ? 'top' : 'bottom']: -62, [from < 0 ? 'left' : 'right']: -6}}>
          <Skew bg={lose ? C.grey : win ? C.orange : C.blue} style={{padding: '4px 34px', height: 72}}>
            <div style={{fontFamily: F.teko, fontWeight: 700, fontSize: 62, color: C.white, lineHeight: 1}}>{label}</div>
          </Skew>
        </div>
      ) : null}
    </div>
  );
};

const VS: React.FC<{s: FrameState; size: number}> = ({s, size}) => {
  const k = springAt(Math.round((s.enter - 0.55) * 20), 30, 9, 220);
  return (
    <div style={{transform: `scale(${0.4 + 0.6 * k}) rotate(-12deg)`, opacity: k > 0.01 ? 1 : 0}}>
      <div style={{fontFamily: F.teko, fontWeight: 700, fontSize: size, lineHeight: 0.85, color: C.white, background: C.orange, padding: `${size * 0.06}px ${size * 0.2}px 0`, boxShadow: `10px 10px 0 ${C.black}`, transform: 'skewX(-12deg)'}}>VS</div>
    </div>
  );
};

const Question: React.FC<{s: FrameState; big: number; align?: 'left' | 'center'}> = ({s, big, align = 'left'}) => {
  const p = ease(clamp01(s.enter * 2.2));
  return (
    <div style={{transform: `translateX(${(1 - p) * -120}px) skewX(-8deg)`, opacity: p, textAlign: align}}>
      <div style={{display: 'inline-block', background: C.white, padding: '4px 22px', fontFamily: F.barlow, fontWeight: 800, fontSize: big * 0.3, color: C.black, letterSpacing: 3}}>{s.r.target ? s.r.question : 'NAME THE FLAG'}</div>
      <div style={{fontFamily: F.teko, fontWeight: 700, fontSize: s.r.target ? big : big * 0.72, lineHeight: 0.92, color: C.white, textShadow: `8px 8px 0 ${C.blue}`, marginTop: 10}}>
        {s.r.target ? (
          <>
            <span style={{color: C.orange}}>{s.r.target}</span>?
          </>
        ) : (
          s.r.question
        )}
      </div>
    </div>
  );
};

const Option: React.FC<{letter: string; text: string; w: number; h?: number; state: 'idle' | 'win' | 'lose'; i: number; s: FrameState}> = ({letter, text, w, h = 100, state, i, s}) => {
  const p = ease(clamp01(s.enter * 1.6 - 0.25 - i * 0.08));
  return (
    <div style={{display: 'flex', width: w, height: h, transform: `translateX(${(1 - p) * 900}px) skewX(-14deg)`, boxShadow: `8px 8px 0 ${C.black}`, opacity: state === 'lose' ? 0.45 : 1}}>
      <div style={{width: h, background: state === 'win' ? C.white : C.orange, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{transform: 'skewX(14deg)', fontFamily: F.teko, fontWeight: 700, fontSize: h * 0.7, color: state === 'win' ? C.orange : C.white, lineHeight: 1}}>{letter}</div>
      </div>
      <div style={{flex: 1, background: state === 'win' ? C.orange : C.white, display: 'flex', alignItems: 'center', paddingLeft: 30}}>
        <div style={{transform: 'skewX(14deg)', fontFamily: F.teko, fontWeight: 700, fontSize: h * 0.62, color: state === 'win' ? C.white : C.black, lineHeight: 1, letterSpacing: 1}}>{text}</div>
      </div>
    </div>
  );
};

const Banner: React.FC<{s: FrameState; w: number}> = ({s, w}) => {
  if (s.phase !== 'reveal') return null;
  const k = s.reveal;
  return (
    <div style={{width: w, transform: `translateX(${(1 - k) * -w}px)`}}>
      <Skew bg={C.blue} style={{height: 110}} shadow={C.orange}>
        <div style={{fontFamily: F.teko, fontWeight: 700, fontSize: 104, color: C.white, lineHeight: 1, letterSpacing: 3}}>CORRECT!</div>
      </Skew>
      {s.r.fact ? (
        <div style={{marginTop: 18, marginLeft: 30, display: 'inline-block', background: C.white, padding: '8px 20px', transform: 'skewX(-14deg)'}}>
          <div style={{transform: 'skewX(14deg)', fontFamily: F.barlow, fontWeight: 800, fontSize: 40, color: C.black}}>{s.r.fact}</div>
        </div>
      ) : null}
    </div>
  );
};

const exitT = (s: FrameState): React.CSSProperties => (s.exit > 0 ? {transform: `translateX(${-s.exit * 1400}px) skewX(${-s.exit * 20}deg)`} : {});

// ============================ SHORT 1080×1920 ============================
export const Short: React.FC<{s: FrameState}> = ({s}) => {
  const duel = s.r.mode === 'duel';
  const rev = s.phase === 'reveal';
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <Arena w={1080} h={1920} s={s} />
      <AbsoluteFill style={exitT(s)}>
        <div style={{position: 'absolute', top: 50, left: 60}}>
          <Logo size={64} font={F.teko} />
        </div>
        <div style={{position: 'absolute', top: 160, left: 70}}>
          <Scoreboard s={s} w={830} />
        </div>
        <div style={{position: 'absolute', top: 300, left: 70, width: 840}}>
          <Question s={s} big={duel ? 200 : 150} />
        </div>
        {duel ? (
          <>
            <div style={{position: 'absolute', top: 640, left: 70}}>
              <FlagPanel s={s} code={s.r.flags[0]} w={420} from={-1} label="LEFT" labelPos="top" win={rev && s.r.correct === 0} lose={rev && s.r.correct !== 0} />
            </div>
            <div style={{position: 'absolute', top: 995, left: 456}}>
              <FlagPanel s={s} code={s.r.flags[1]} w={420} from={1} delay={0.1} label="RIGHT" labelPos="bottom" win={rev && s.r.correct === 1} lose={rev && s.r.correct !== 1} />
            </div>
            <div style={{position: 'absolute', top: 1060, left: 120}}>{!rev ? <VS s={s} size={150} /> : null}</div>
            <div style={{position: 'absolute', top: rev ? 1405 : 1440, left: 70, width: 830}}>{rev ? <Banner s={s} w={830} /> : <ShotClock s={s} w={830} />}</div>
          </>
        ) : (
          <>
            <div style={{position: 'absolute', top: 640, left: 100}}>
              <FlagPanel s={s} code={s.r.flags[0]} w={560} from={-1} win={rev} lose={false} />
            </div>
            <div style={{position: 'absolute', top: 1110, left: 70, display: 'flex', flexDirection: 'column', gap: 20}}>
              {(s.r.options ?? []).map((o, i) => (
                <Option key={i} i={i} s={s} letter={'ABCD'[i]} text={o} w={820} h={92} state={rev ? (i === s.r.correct ? 'win' : 'lose') : 'idle'} />
              ))}
            </div>
            <div style={{position: 'absolute', top: 1560 - 40, left: 70, width: 830}}>{rev ? null : <ShotClock s={s} w={830} />}</div>
          </>
        )}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ============================ LONG 1920×1080 ============================
export const Long: React.FC<{s: FrameState}> = ({s}) => {
  const duel = s.r.mode === 'duel';
  const rev = s.phase === 'reveal';
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <Arena w={1920} h={1080} s={s} />
      {/* Ticker-Leiste unten */}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 64, background: C.white, display: 'flex', alignItems: 'center', overflow: 'hidden'}}>
        <div style={{position: 'relative', zIndex: 2, background: C.orange, height: '100%', padding: '0 30px', display: 'flex', alignItems: 'center', fontFamily: F.teko, fontWeight: 700, fontSize: 48, color: C.white}}>LIVE</div>
        <div style={{whiteSpace: 'nowrap', fontFamily: F.barlow, fontWeight: 800, fontSize: 34, color: C.black, letterSpacing: 2, transform: `translateX(${-((s.frame * 4) % 900)}px)`, paddingLeft: 40}}>
          {Array.from({length: 4}, () => `KEEP TRACK OF YOUR SCORE  ●  ${PHASE[s.r.level]}  ●  CAN YOU REACH THE CHAMPIONSHIP?  ●  `).join('')}
        </div>
      </div>
      <AbsoluteFill style={exitT(s)}>
        <div style={{position: 'absolute', top: 34, left: 50}}>
          <Logo size={74} font={F.teko} />
        </div>
        <div style={{position: 'absolute', top: 44, left: 760}}>
          <Scoreboard s={s} w={1100} scale={0.9} />
        </div>
        {duel ? (
          <>
            <div style={{position: 'absolute', top: 180, left: 0, right: 0}}>
              <Question s={s} big={150} align="center" />
            </div>
            <div style={{position: 'absolute', top: 470, left: 150}}>
              <FlagPanel s={s} code={s.r.flags[0]} w={540} from={-1} label="LEFT" labelPos="bottom" win={rev && s.r.correct === 0} lose={rev && s.r.correct !== 0} />
            </div>
            <div style={{position: 'absolute', top: 430, right: 170}}>
              <FlagPanel s={s} code={s.r.flags[1]} w={540} from={1} delay={0.1} label="RIGHT" labelPos="bottom" win={rev && s.r.correct === 1} lose={rev && s.r.correct !== 1} />
            </div>
            <div style={{position: 'absolute', top: 560, left: 860}}>{!rev ? <VS s={s} size={170} /> : null}</div>
            <div style={{position: 'absolute', top: 900, left: 660, width: 600}}>{rev ? null : <ShotClock s={s} w={600} />}</div>
          </>
        ) : (
          <>
            <div style={{position: 'absolute', top: 190, left: 80, width: 900}}>
              <Question s={s} big={120} />
            </div>
            <div style={{position: 'absolute', top: 420, left: 110}}>
              <FlagPanel s={s} code={s.r.flags[0]} w={640} from={-1} win={rev} lose={false} />
            </div>
            <div style={{position: 'absolute', top: 230, left: 1060, display: 'flex', flexDirection: 'column', gap: 28}}>
              {(s.r.options ?? []).map((o, i) => (
                <Option key={i} i={i} s={s} letter={'ABCD'[i]} text={o} w={760} h={110} state={rev ? (i === s.r.correct ? 'win' : 'lose') : 'idle'} />
              ))}
            </div>
            <div style={{position: 'absolute', top: 820, left: 1080, width: 720}}>{rev ? <Banner s={s} w={720} /> : <ShotClock s={s} w={720} />}</div>
          </>
        )}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
