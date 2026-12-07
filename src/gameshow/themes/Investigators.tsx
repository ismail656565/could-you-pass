// THEME E – FLAG INVESTIGATORS: Ermittlungsakte. Dunkler Schreibtisch, aufgeklappter Aktenordner mit Fallnummer,
// Beweisfotos (Exhibit A/B) mit Büroklammer, Schreibmaschinen-Text, eine Lupe gleitet über die Beweise.
// Reveal: rote Markierung auf dem Fehler der Fälschung, Stempel FAKE (rot) / VERIFIED (grün), Befund getippt.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {F, Flag, Logo, clamp01, ease, type FrameState} from '../engine';

const C = {paper: '#E5D5AE', paper2: '#D8C595', char: '#292B29', desk: '#1E201E', red: '#A63830', yellow: '#E6B932', green: '#52675D', grey: '#A4A39E', ink: '#1A1A18', white: '#F6EFDD'};

/** Schreibmaschinen-Text: zeigt `p`-Anteil der Zeichen (AnimatedTypography) */
const Typed: React.FC<{text: string; p: number; size: number; color?: string; cursor?: boolean}> = ({text, p, size, color = C.ink, cursor}) => {
  const n = Math.round(text.length * clamp01(p));
  return (
    <span style={{fontFamily: F.mono, fontWeight: 700, fontSize: size, color, whiteSpace: 'pre-wrap'}}>
      {text.slice(0, n)}
      {cursor && n < text.length ? '▌' : ''}
    </span>
  );
};

const Stamp: React.FC<{text: string; color: string; p: number; size: number; rot: number}> = ({text, color, p, size, rot}) => {
  if (p <= 0) return null;
  const sc = 1.8 - 0.8 * ease(clamp01(p * 2.2));
  return (
    <div
      style={{
        position: 'absolute',
        left: '50%',
        top: '50%',
        transform: `translate(-50%, -50%) rotate(${rot}deg) scale(${sc})`,
        border: `${size * 0.1}px solid ${color}`,
        borderRadius: size * 0.12,
        padding: `${size * 0.04}px ${size * 0.22}px`,
        fontFamily: F.anton,
        fontSize: size,
        color,
        letterSpacing: size * 0.06,
        opacity: clamp01(p * 3) * 0.92,
        background: 'rgba(246,239,221,0.55)',
        whiteSpace: 'nowrap',
      }}
    >
      {text}
    </div>
  );
};

/** Beweisfoto mit Büroklammer, fällt auf den Tisch (FlagEntrance), Reveal-Markierung + Stempel */
const Exhibit: React.FC<{code: string; label: string; w: number; drop: number; tilt: number; verdict: 'none' | 'real' | 'fake'; p: number; mark?: {x: number; y: number; r: number}; frame: number}> = ({
  code,
  label,
  w,
  drop,
  tilt,
  verdict,
  p,
  mark,
}) => {
  const h = (w * 3) / 4;
  const pad = w * 0.05;
  const circ = mark ? 2 * Math.PI * mark.r * w : 0;
  return (
    <div style={{position: 'relative', transform: `translateY(${(1 - drop) * -900}px) rotate(${tilt * drop + (1 - drop) * tilt * 3}deg)`, width: w + pad * 2}}>
      <div style={{background: C.white, padding: pad, paddingBottom: pad * 3.2, boxShadow: `10px 14px 0 rgba(0,0,0,0.45)`}}>
        <div style={{position: 'relative'}}>
          <Flag code={code} w={w} dim={verdict === 'fake' ? 0.15 * p : 0} />
          {verdict === 'fake' && mark ? (
            <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
              <circle
                cx={mark.x * w}
                cy={mark.y * h}
                r={mark.r * w}
                fill="none"
                stroke={C.red}
                strokeWidth={w * 0.025}
                strokeDasharray={circ}
                strokeDashoffset={circ * (1 - clamp01(p * 1.6))}
                transform={`rotate(-80 ${mark.x * w} ${mark.y * h})`}
              />
            </svg>
          ) : null}
        </div>
        <div style={{position: 'absolute', left: pad, right: pad, bottom: pad * 0.7, fontFamily: F.mono, fontWeight: 700, fontSize: w * 0.085, color: C.char, display: 'flex', justifyContent: 'space-between'}}>
          <span>{label}</span>
          <span style={{color: C.red}}>●</span>
        </div>
      </div>
      {/* Büroklammer */}
      <div style={{position: 'absolute', top: -w * 0.06, left: w * 0.12, width: w * 0.07, height: w * 0.2, border: `${w * 0.012}px solid #8E9296`, borderRadius: w * 0.04}} />
      {verdict !== 'none' ? <Stamp text={verdict === 'real' ? 'VERIFIED' : 'FAKE'} color={verdict === 'real' ? C.green : C.red} p={p} size={w * 0.16} rot={verdict === 'real' ? -8 : 10} /> : null}
    </div>
  );
};

/** Lupe gleitet während der Denkzeit über die Beweise (CameraMovement im Kleinen) – verrät nichts */
const Loupe: React.FC<{x: number; y: number; size: number; vis: number}> = ({x, y, size, vis}) => (
  <div style={{position: 'absolute', left: x - size / 2, top: y - size / 2, width: size, height: size, opacity: vis, pointerEvents: 'none'}}>
    <div style={{position: 'absolute', inset: 0, borderRadius: '50%', border: `${size * 0.09}px solid ${C.char}`, background: 'rgba(255,255,255,0.08)'}} />
    <div style={{position: 'absolute', left: size * 0.78, top: size * 0.78, width: size * 0.16, height: size * 0.55, background: C.char, borderRadius: size * 0.05, transform: 'rotate(-45deg)', transformOrigin: 'top center'}} />
  </div>
);

/** Countdown als Stoppuhr-Zettel (Countdown) */
const Clock: React.FC<{s: FrameState; size: number}> = ({s, size}) => {
  const a = (1 - s.timer) * 360;
  return (
    <div style={{display: 'flex', alignItems: 'center', gap: size * 0.18}}>
      <svg width={size} height={size}>
        <circle cx={size / 2} cy={size / 2} r={size * 0.45} fill={C.white} stroke={C.char} strokeWidth={size * 0.07} />
        <path d={`M ${size / 2} ${size / 2} L ${size / 2} ${size * 0.08} A ${size * 0.42} ${size * 0.42} 0 ${a > 180 ? 1 : 0} 1 ${size / 2 + size * 0.42 * Math.sin((a * Math.PI) / 180)} ${size / 2 - size * 0.42 * Math.cos((a * Math.PI) / 180)} Z`} fill={s.timer < 0.34 ? C.red : C.yellow} />
        <circle cx={size / 2} cy={size / 2} r={size * 0.06} fill={C.char} />
      </svg>
      <div style={{fontFamily: F.mono, fontWeight: 700, fontSize: size * 0.42, color: s.phase === 'reveal' ? C.green : s.timer < 0.34 ? C.red : C.char}}>{s.phase === 'reveal' ? 'SOLVED' : `00:0${s.count}`}</div>
    </div>
  );
};

const Tab: React.FC<{s: FrameState; fs: number}> = ({s, fs}) => (
  <div style={{display: 'flex', gap: 12, alignItems: 'flex-end'}}>
    <div style={{background: C.paper, padding: `${fs * 0.3}px ${fs * 0.7}px`, borderRadius: `${fs * 0.3}px ${fs * 0.3}px 0 0`, fontFamily: F.anton, fontSize: fs, color: C.char, letterSpacing: 2}}>CASE #{s.r.caseNo ?? String(s.r.round).padStart(4, '0')}</div>
    <div style={{background: C.red, padding: `${fs * 0.15}px ${fs * 0.4}px`, fontFamily: F.anton, fontSize: fs * 0.7, color: C.white, letterSpacing: 3, transform: 'rotate(-3deg)', marginBottom: fs * 0.3}}>CLASSIFIED</div>
  </div>
);

export const Short: React.FC<{s: FrameState}> = ({s}) => {
  const {r} = s;
  const rv = s.phase === 'reveal' ? s.reveal : 0;
  const open = ease(clamp01(s.enter * 1.6));
  const drop = (i: number) => ease(clamp01(s.enter * 1.8 - 0.35 - i * 0.2));
  const lx = 300 + Math.sin(s.t * 1.7) * 260;
  const ly = 900 + Math.cos(s.t * 1.3) * 260;
  return (
    <AbsoluteFill style={{background: C.desk, overflow: 'hidden', transform: `translateX(${-s.exit * 1080}px)`}}>
      {/* Schreibtisch-Maserung */}
      <AbsoluteFill style={{backgroundImage: 'repeating-linear-gradient(8deg, rgba(255,255,255,0.025) 0 3px, transparent 3px 26px)'}} />
      {/* Aktenordner */}
      <div style={{position: 'absolute', top: 175, left: 40, right: 40}}>
        <Tab s={s} fs={46} />
      </div>
      <div style={{position: 'absolute', top: 250, left: 40, right: 40, height: 1300, background: C.paper, borderRadius: '0 18px 18px 18px', transform: `perspective(2000px) rotateX(${(1 - open) * 70}deg)`, transformOrigin: 'top center', boxShadow: '0 18px 0 rgba(0,0,0,0.4)'}}>
        <div style={{position: 'absolute', inset: 0, backgroundImage: `repeating-linear-gradient(0deg, transparent 0 58px, rgba(41,43,41,0.08) 58px 60px)`}} />
        <div style={{position: 'absolute', top: 36, left: 50, right: 150}}>
          <Typed text={r.mode === 'duel' ? `TASK: ${r.question}` : `TASK: IDENTIFY THE SUBJECT`} p={clamp01(s.t / 0.6)} size={34} />
        </div>
        <div style={{position: 'absolute', top: 90, left: 46, right: 140, fontFamily: F.anton, fontSize: r.mode === 'duel' ? ((r.target ?? '').length > 9 ? 104 : (r.target ?? '').length > 7 ? 124 : 150) : 104, color: C.char, lineHeight: 1, whiteSpace: 'nowrap'}}>
          {r.mode === 'duel' ? `${r.target}?` : r.question}
        </div>
        <div style={{position: 'absolute', top: 70, right: 36, width: 100, height: 100, borderRadius: '50%', border: `8px solid ${C.red}`, color: C.red, fontFamily: F.anton, fontSize: 40, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'rotate(12deg)'}}>
          {r.round}/{r.total}
        </div>
        {r.mode === 'duel' ? (
          <div style={{position: 'absolute', top: 290, left: 0, right: 0}}>
            {[0, 1].map((i) => (
              <div key={i} style={{position: 'absolute', left: i === 0 ? 14 : 330, top: i === 0 ? 0 : 400}}>
              <Exhibit
                code={r.flags[i]}
                label={i === 0 ? 'EXHIBIT A · LEFT' : 'EXHIBIT B · RIGHT'}
                w={500}
                drop={drop(i)}
                tilt={i === 0 ? -3 : 2.5}
                verdict={rv > 0 ? (i === r.correct ? 'real' : 'fake') : 'none'}
                p={rv}
                mark={r.mark}
                frame={s.frame}
              />
              </div>
            ))}
          </div>
        ) : (
          <>
            <div style={{position: 'absolute', top: 280, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
              <Exhibit code={r.flags[0]} label="EXHIBIT A" w={560} drop={drop(0)} tilt={-2} verdict="none" p={0} frame={s.frame} />
            </div>
            <div style={{position: 'absolute', top: 880, left: 50, right: 50, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 18}}>
              {(r.options ?? []).map((o, i) => {
                const st = rv > 0 ? (i === r.correct ? 'right' : 'wrong') : 'idle';
                return (
                  <div key={i} style={{position: 'relative', background: st === 'right' ? C.yellow : C.white, border: `4px solid ${C.char}`, padding: '16px 20px', fontFamily: F.mono, fontWeight: 700, fontSize: 36, color: C.char, opacity: st === 'wrong' ? 0.45 : 1, transform: `rotate(${(i % 2 ? 1 : -1) * 1.2}deg)`}}>
                    SUSPECT {'ABCD'[i]}
                    <div style={{fontFamily: F.anton, fontSize: 46}}>{o}</div>
                    {st === 'wrong' ? <div style={{position: 'absolute', left: 10, right: 10, top: '55%', height: 6, background: C.red}} /> : null}
                  </div>
                );
              })}
            </div>
          </>
        )}
        {/* Befund */}
        <div style={{position: 'absolute', top: 1190, left: 50, right: 60, minHeight: 60}}>
          {rv > 0 && r.fact ? <Typed text={`FINDING: ${r.fact}`} p={clamp01(rv * 1.4)} size={34} color={C.red} cursor /> : <Typed text="ANALYSING EVIDENCE…" p={clamp01((s.t - 0.4) / 0.8)} size={30} color={C.grey} />}
        </div>
      </div>
      {/* Uhr + Marke unterhalb der Akte (über der unteren Safe Zone) */}
      <div style={{position: 'absolute', top: 436, right: 80}}>
        <Clock s={s} size={70} />
      </div>
      <div style={{position: 'absolute', top: 170, right: 190}}>
        <Logo size={60} />
      </div>
      {s.phase === 'ask' && s.enter >= 1 ? <Loupe x={lx} y={ly} size={170} vis={clamp01((s.t - 0.6) * 3)} /> : null}
    </AbsoluteFill>
  );
};

export const Long: React.FC<{s: FrameState}> = ({s}) => {
  const {r} = s;
  const rv = s.phase === 'reveal' ? s.reveal : 0;
  const open = ease(clamp01(s.enter * 1.6));
  const drop = (i: number) => ease(clamp01(s.enter * 1.8 - 0.35 - i * 0.2));
  return (
    <AbsoluteFill style={{background: C.desk, overflow: 'hidden', transform: `translateX(${-s.exit * 1920}px)`}}>
      <AbsoluteFill style={{backgroundImage: 'repeating-linear-gradient(8deg, rgba(255,255,255,0.025) 0 3px, transparent 3px 26px)'}} />
      <div style={{position: 'absolute', top: 28, left: 60}}>
        <Tab s={s} fs={40} />
      </div>
      <div style={{position: 'absolute', top: 34, right: 60}}>
        <Logo size={66} />
      </div>
      {/* Akte: linke Seite Dossier, rechte Seite Pinnwand */}
      <div style={{position: 'absolute', top: 100, left: 60, right: 60, bottom: 50, display: 'flex', transform: `perspective(2400px) rotateY(${(1 - open) * -60}deg)`, transformOrigin: 'left center'}}>
        <div style={{flex: 0.42, background: C.paper, borderRadius: '0 0 0 18px', padding: 40, position: 'relative', borderRight: `6px solid ${C.paper2}`}}>
          <Typed text={`LEVEL: ${r.level}\nROUND: ${r.round}/${r.total}\n`} p={1} size={30} color={C.char} />
          <div style={{fontFamily: F.anton, fontSize: r.mode === 'duel' ? 96 : 78, color: C.char, lineHeight: 1.02, marginTop: 14}}>{r.mode === 'duel' ? `${r.question} ${r.target}?` : r.question}</div>
          {r.mode === 'choice' ? (
            <div style={{marginTop: 26, display: 'flex', flexDirection: 'column', gap: 12}}>
              {(r.options ?? []).map((o, i) => {
                const st = rv > 0 ? (i === r.correct ? 'right' : 'wrong') : 'idle';
                return (
                  <div key={i} style={{position: 'relative', display: 'flex', gap: 18, alignItems: 'center', background: st === 'right' ? C.yellow : C.white, border: `4px solid ${C.char}`, padding: '10px 18px', opacity: st === 'wrong' ? 0.45 : 1}}>
                    <span style={{fontFamily: F.mono, fontWeight: 700, fontSize: 30, color: C.red}}>SUSPECT {'ABCD'[i]}</span>
                    <span style={{fontFamily: F.anton, fontSize: 44, color: C.char}}>{o}</span>
                    {st === 'wrong' ? <div style={{position: 'absolute', left: 8, right: 8, top: '50%', height: 5, background: C.red}} /> : null}
                  </div>
                );
              })}
            </div>
          ) : null}
          <div style={{position: 'absolute', left: 40, bottom: 34}}>
            <Clock s={s} size={80} />
          </div>
        </div>
        <div style={{flex: 0.58, background: '#B48A5A', borderRadius: '0 18px 18px 0', position: 'relative', backgroundImage: 'radial-gradient(rgba(0,0,0,0.12) 2px, transparent 2px)', backgroundSize: '22px 22px'}}>
          {/* rote Fäden */}
          <svg width="100%" height="100%" style={{position: 'absolute', inset: 0}}>
            <line x1="10%" y1="12%" x2="50%" y2="30%" stroke={C.red} strokeWidth={4} />
            <line x1="90%" y1="10%" x2="50%" y2="30%" stroke={C.red} strokeWidth={4} />
          </svg>
          {r.mode === 'duel' ? (
            <div style={{position: 'absolute', top: 90, left: 0, right: 0, display: 'flex', justifyContent: 'space-around'}}>
              {[0, 1].map((i) => (
                <Exhibit key={i} code={r.flags[i]} label={i === 0 ? 'EXHIBIT A · LEFT' : 'EXHIBIT B · RIGHT'} w={440} drop={drop(i)} tilt={i === 0 ? -3 : 2.5} verdict={rv > 0 ? (i === r.correct ? 'real' : 'fake') : 'none'} p={rv} mark={r.mark} frame={s.frame} />
              ))}
            </div>
          ) : (
            <div style={{position: 'absolute', top: 90, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
              <Exhibit code={r.flags[0]} label="EXHIBIT A" w={720} drop={drop(0)} tilt={-2} verdict={rv > 0 ? 'real' : 'none'} p={rv} frame={s.frame} />
            </div>
          )}
          {rv > 0 && r.fact ? (
            <div style={{position: 'absolute', left: 40, right: 40, bottom: 34, background: C.white, border: `4px solid ${C.char}`, padding: '12px 18px', transform: 'rotate(-1deg)'}}>
              <Typed text={`FINDING: ${r.fact}`} p={clamp01(rv * 1.4)} size={32} color={C.red} cursor />
            </div>
          ) : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};

/** Levelwechsel: neue Akte schiebt sich über den Tisch, Stempel mit Level (LevelTransition) */
export const Level: React.FC<{level: string; p: number; long?: boolean}> = ({level, p, long}) => {
  const slide = ease(clamp01(p * 3));
  const out = ease(clamp01((p - 0.78) * 4.5));
  return (
    <AbsoluteFill style={{background: C.desk, transform: `translateX(${(1 - slide) * 100 - out * 100}%)`}}>
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center'}}>
        <div style={{background: C.paper, width: long ? 1200 : 900, padding: 60, textAlign: 'center', boxShadow: '0 18px 0 rgba(0,0,0,0.4)', transform: 'rotate(-2deg)', position: 'relative'}}>
          <div style={{fontFamily: F.mono, fontWeight: 700, fontSize: 40, color: C.char}}>NEW CASE FILE</div>
          <div style={{fontFamily: F.anton, fontSize: long ? 200 : 170, color: C.char, lineHeight: 1}}>{level}</div>
          <div style={{fontFamily: F.mono, fontWeight: 700, fontSize: 34, color: C.red}}>KEEP TRACK OF YOUR SCORE</div>
          <div style={{position: 'absolute', right: 40, top: 30}}>
            <Stamp text="OPEN" color={C.red} p={clamp01((p - 0.25) * 3)} size={70} rot={14} />
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
