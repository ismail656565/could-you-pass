// THEME C — PASSPORT QUEST: Weltreise / Reisepass / Scrapbook. Frage als Bordkarte, Flaggen als Postkarten mit
// Klebeband (kommen aus dem Umschlag), Countdown = Flugzeug auf gestrichelter Route + Poststempel, Reveal = roter
// Gummistempel „CORRECT“, Runden als Visa-Stempel. Bewusst ruhig: Papier + wenige Elemente, Flaggen dominieren.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {WORLD_DOTS} from '../../longv3/worldDots';
import {F, Flag, Logo, clamp01, ease, type FrameState} from '../engine';

const C = {paper: '#F3E6CC', paper2: '#EAD9B8', navy: '#214C61', red: '#B94732', gold: '#E6AA37', green: '#63876A', grey: '#AAA69C', ink: '#1F2A30', white: '#FFFDF7'};
const LEVEL_COL: Record<string, string> = {EASY: C.green, MEDIUM: C.gold, HARD: C.red, EXPERT: C.navy, LEGEND: '#7A3E8E'};

/** Papier + Punkt-Weltkarte (kein Foto, keine Textur-Datei) */
const PaperMap: React.FC<{w: number; h: number; frame: number}> = ({w, h, frame}) => {
  const mw = Math.max(w, h * 1.6);
  const mh = mw / 2;
  const ox = (w - mw) / 2 - ((frame * 0.4) % 40);
  const oy = (h - mh) / 2;
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 40%, ${C.paper} 0%, ${C.paper2} 100%)`, overflow: 'hidden'}}>
      <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
        {WORLD_DOTS.map(([lon, lat], i) => (
          <circle key={i} cx={ox + ((lon + 180) / 360) * mw} cy={oy + ((90 - lat) / 180) * mh} r={mw / 360} fill={C.navy} opacity={0.13} />
        ))}
      </svg>
      {/* feine Papierfasern als Linien (deterministisch) */}
      <AbsoluteFill style={{backgroundImage: 'repeating-linear-gradient(8deg, rgba(120,90,40,0.035) 0 2px, transparent 2px 22px)'}} />
    </AbsoluteFill>
  );
};

const Tape: React.FC<{w?: number; rot?: number; style?: React.CSSProperties}> = ({w = 150, rot = -6, style}) => (
  <div style={{position: 'absolute', width: w, height: 46, background: 'rgba(230,170,55,0.72)', transform: `rotate(${rot}deg)`, boxShadow: '0 2px 0 rgba(0,0,0,0.08)', clipPath: 'polygon(3% 0, 97% 4%, 100% 50%, 96% 100%, 2% 96%, 0 50%)', ...style}} />
);

/** Postkarte mit Flagge */
const Postcard: React.FC<{s: FrameState; code: string; w: number; rot: number; idx: number; win: boolean; lose: boolean; label?: string}> = ({s, code, w, rot, idx, win, lose, label}) => {
  const p = ease(clamp01(s.enter * 1.3 - idx * 0.18)); // aus dem Umschlag nach oben
  const pad = 22;
  return (
    <div style={{position: 'relative', transform: `translateY(${(1 - p) * 520}px) rotate(${rot + (1 - p) * 14}deg)`, opacity: clamp01(p * 3)}}>
      <div style={{background: C.white, padding: pad, paddingBottom: label ? 74 : pad, boxShadow: `8px 10px 0 rgba(31,42,48,0.22)`, border: `3px solid ${win ? C.green : 'rgba(31,42,48,0.12)'}`}}>
        <Flag code={code} w={w} font={F.bowlby} dim={lose ? 0.45 * s.reveal : 0} />
        {label ? (
          <div style={{position: 'absolute', left: 0, right: 0, bottom: 14, textAlign: 'center', fontFamily: F.bowlby, fontSize: 44, color: lose ? C.grey : C.navy, letterSpacing: 2}}>{label}</div>
        ) : null}
      </div>
      <Tape style={{left: w / 2 - 55, top: -22}} rot={idx ? 5 : -5} />
      {win ? <RubberStamp s={s} text="CORRECT" col={C.red} /> : null}
      {lose && s.reveal > 0 ? (
        <div style={{position: 'absolute', left: '50%', top: '42%', transform: `translate(-50%,-50%) rotate(8deg)`, opacity: s.reveal * 0.85, border: `5px solid ${C.grey}`, color: C.grey, fontFamily: F.bowlby, fontSize: 30, padding: '6px 14px', whiteSpace: 'nowrap', background: 'rgba(255,253,247,0.6)'}}>
          RETURN TO SENDER
        </div>
      ) : null}
    </div>
  );
};

/** Gummistempel, landet mit Wucht */
const RubberStamp: React.FC<{s: FrameState; text: string; col: string}> = ({s, text, col}) => {
  if (s.phase !== 'reveal') return null;
  const k = s.reveal;
  return (
    <div
      style={{
        position: 'absolute',
        left: '50%',
        top: '44%',
        transform: `translate(-50%,-50%) rotate(-12deg) scale(${2.2 - 1.2 * k})`,
        opacity: clamp01(k * 2),
        border: `9px double ${col}`,
        borderRadius: 18,
        padding: '6px 26px',
        color: col,
        fontFamily: F.bowlby,
        fontSize: 72,
        letterSpacing: 4,
        background: 'rgba(255,253,247,0.55)',
        whiteSpace: 'nowrap',
      }}
    >
      {text}
    </div>
  );
};

/** Bordkarte mit Frage */
const BoardingPass: React.FC<{s: FrameState; w: number; big: number; compact?: boolean}> = ({s, w, big, compact}) => {
  const p = ease(clamp01(s.enter * 2));
  const stub = compact ? 200 : 230;
  return (
    <div style={{position: 'relative', width: w, display: 'flex', transform: `translateX(${(1 - p) * -60}px) rotate(-1.5deg)`, opacity: p, filter: 'drop-shadow(8px 10px 0 rgba(31,42,48,0.25))'}}>
      <div style={{flex: 1, background: C.navy, borderRadius: '22px 0 0 22px', padding: compact ? '22px 28px' : '28px 34px', color: C.white, position: 'relative'}}>
        <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: F.dmsans, fontWeight: 700, fontSize: 24, letterSpacing: 4, color: C.gold}}>
          <span>BOARDING PASS</span>
          <span>FLIGHT CYP-{String(s.r.round).padStart(3, '0')}</span>
        </div>
        <div style={{fontFamily: F.dmsans, fontWeight: 900, fontSize: big * 0.42, marginTop: 10, lineHeight: 1.05}}>{s.r.question}</div>
        {s.r.target ? <div style={{fontFamily: F.bowlby, fontSize: big, color: C.gold, lineHeight: 1.05}}>{s.r.target}?</div> : null}
      </div>
      {/* Perforation */}
      <div style={{width: 0, borderLeft: `6px dotted ${C.paper}`, background: C.navy}} />
      <div style={{width: stub, background: C.gold, borderRadius: '0 22px 22px 0', padding: '20px 18px', display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', gap: 6, color: C.ink}}>
        <div style={{fontFamily: F.dmsans, fontWeight: 700, fontSize: 22, letterSpacing: 3}}>ROUND</div>
        <div style={{fontFamily: F.bowlby, fontSize: 64, lineHeight: 1}}>{s.r.round}/{s.r.total}</div>
        <div style={{fontFamily: F.dmsans, fontWeight: 900, fontSize: 24, padding: '2px 10px', background: LEVEL_COL[s.r.level], color: C.white, borderRadius: 6}}>{s.r.level}</div>
      </div>
      {/* Kerben */}
      <div style={{position: 'absolute', right: stub - 16, top: -16, width: 32, height: 32, borderRadius: '50%', background: C.paper}} />
      <div style={{position: 'absolute', right: stub - 16, bottom: -16, width: 32, height: 32, borderRadius: '50%', background: C.paper}} />
    </div>
  );
};

/** Flugroute: gestrichelter Bogen, Flugzeug fliegt mit der Denkzeit */
const FlightRoute: React.FC<{s: FrameState; w: number; h: number}> = ({s, w, h}) => {
  const prog = s.phase === 'reveal' ? 1 : 1 - s.timer;
  const x0 = 30;
  const x1 = w - 30;
  const y0 = h - 20;
  const cy = -h * 0.35;
  const pt = (t: number) => {
    const x = (1 - t) * (1 - t) * x0 + 2 * (1 - t) * t * (w / 2) + t * t * x1;
    const y = (1 - t) * (1 - t) * y0 + 2 * (1 - t) * t * cy + t * t * y0;
    const dx = 2 * (1 - t) * (w / 2 - x0) + 2 * t * (x1 - w / 2);
    const dy = 2 * (1 - t) * (cy - y0) + 2 * t * (y0 - cy);
    return {x, y, a: (Math.atan2(dy, dx) * 180) / Math.PI};
  };
  const p = pt(prog);
  return (
    <div style={{position: 'relative', width: w, height: h}}>
      <svg width={w} height={h} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
        <path d={`M${x0},${y0} Q${w / 2},${cy} ${x1},${y0}`} fill="none" stroke={C.navy} strokeWidth={6} strokeDasharray="4 18" strokeLinecap="round" opacity={0.5} />
        <circle cx={x0} cy={y0} r={14} fill={C.red} />
        <circle cx={x1} cy={y0} r={14} fill={s.phase === 'reveal' ? C.green : C.paper} stroke={C.navy} strokeWidth={5} />
      </svg>
      {/* Flugzeug (eigene Form) */}
      <svg width={70} height={70} viewBox="-35 -35 70 70" style={{position: 'absolute', left: p.x - 35, top: p.y - 35, transform: `rotate(${p.a}deg)`, overflow: 'visible'}}>
        <path d="M30 0 L-18 -6 L-30 -22 L-36 -22 L-28 -4 L-30 0 L-28 4 L-36 22 L-30 22 L-18 6 Z" fill={C.red} stroke={C.ink} strokeWidth={3} />
        <path d="M2 -4 L-12 -30 L-18 -30 L-10 -4 Z M2 4 L-12 30 L-18 30 L-10 4 Z" fill={C.red} stroke={C.ink} strokeWidth={3} />
      </svg>
    </div>
  );
};

/** Poststempel-Countdown */
const Postmark: React.FC<{s: FrameState; size: number}> = ({s, size}) => {
  const rev = s.phase === 'reveal';
  const deg = (rev ? 0 : s.timer) * 360;
  return (
    <div style={{width: size, height: size, borderRadius: '50%', background: `conic-gradient(${C.red} ${deg}deg, rgba(31,42,48,0.12) ${deg}deg)`, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'rotate(-6deg)'}}>
      <div style={{width: size - 26, height: size - 26, borderRadius: '50%', background: C.paper, border: `5px dashed ${C.navy}`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{fontFamily: F.dmsans, fontWeight: 900, fontSize: size * 0.1, color: C.navy, letterSpacing: 3}}>{rev ? 'LANDED' : 'DEPARTS IN'}</div>
        <div style={{fontFamily: F.bowlby, fontSize: size * 0.42, color: C.ink, lineHeight: 1}}>{rev ? '✓' : s.count}</div>
      </div>
    </div>
  );
};

/** Visa-Stempel als Rundenfortschritt */
const VisaRow: React.FC<{s: FrameState; n?: number; size?: number}> = ({s, n = 5, size = 120}) => {
  const total = Math.min(n, s.r.total);
  const cur = ((s.r.round - 1) % total) + 1;
  return (
    <div style={{display: 'flex', gap: 22}}>
      {Array.from({length: total}, (_, i) => {
        // gestempelt = Runde gespielt (kein Punktestand des Zuschauers)
        const done = i + 1 < cur || (i + 1 === cur && s.phase === 'reveal');
        const now = i + 1 === cur;
        const col = [C.red, C.green, C.navy, C.gold, '#7A3E8E'][i % 5];
        return (
          <div key={i} style={{width: size, height: size, borderRadius: i % 2 ? 18 : '50%', border: done ? `6px double ${col}` : `4px dashed ${now ? C.navy : C.grey}`, color: done ? col : now ? C.navy : C.grey, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `rotate(${[-10, 6, -4, 9, -7][i % 5]}deg)`, fontFamily: F.bowlby, fontSize: size * 0.3, opacity: done || now ? 1 : 0.6}}>
            {i + 1}
          </div>
        );
      })}
    </div>
  );
};

/** Gepäckanhänger-Antwort */
const Tag: React.FC<{letter: string; text: string; w: number; state: 'idle' | 'win' | 'lose'}> = ({letter, text, w, state}) => (
  <div style={{width: w, height: 104, position: 'relative', display: 'flex', alignItems: 'center', opacity: state === 'lose' ? 0.5 : 1, filter: 'drop-shadow(6px 8px 0 rgba(31,42,48,0.22))'}}>
    <div style={{position: 'absolute', inset: 0, background: state === 'win' ? C.green : C.white, clipPath: 'polygon(28px 0, 100% 0, 100% 100%, 28px 100%, 0 50%)', border: 'none'}} />
    <div style={{position: 'absolute', left: 16, top: 44, width: 16, height: 16, borderRadius: '50%', background: C.paper2, border: `3px solid ${C.ink}`}} />
    <div style={{position: 'relative', marginLeft: 48, width: 66, height: 66, borderRadius: 10, background: state === 'win' ? C.white : C.navy, color: state === 'win' ? C.green : C.gold, fontFamily: F.bowlby, fontSize: 40, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{letter}</div>
    <div style={{position: 'relative', marginLeft: 22, fontFamily: F.dmsans, fontWeight: 900, fontSize: text.length > 10 ? 36 : 44, color: state === 'win' ? C.white : C.ink, letterSpacing: 1}}>{text}</div>
  </div>
);

const Envelope: React.FC<{w: number}> = ({w}) => (
  <div style={{width: w, height: w * 0.42, position: 'relative', filter: 'drop-shadow(6px 8px 0 rgba(31,42,48,0.18))'}}>
    <div style={{position: 'absolute', inset: 0, background: '#E2CFA6'}} />
    <div style={{position: 'absolute', inset: 0, background: '#D8C293', clipPath: 'polygon(0 0, 50% 55%, 100% 0, 100% 100%, 0 100%)'}} />
    <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 12, backgroundImage: `repeating-linear-gradient(135deg, ${C.red} 0 22px, ${C.white} 22px 44px, ${C.navy} 44px 66px, ${C.white} 66px 88px)`}} />
  </div>
);

const FactNote: React.FC<{s: FrameState; w: number}> = ({s, w}) => {
  if (s.phase !== 'reveal' || !s.r.fact) return null;
  return (
    <div style={{width: w, background: '#FFF3B8', padding: '22px 30px', transform: `rotate(1.5deg) translateY(${(1 - s.reveal) * 30}px)`, opacity: s.reveal, boxShadow: '6px 8px 0 rgba(31,42,48,0.2)', position: 'relative'}}>
      <Tape w={120} rot={-3} style={{left: w / 2 - 60, top: -24}} />
      <div style={{fontFamily: F.dmsans, fontWeight: 900, fontSize: 40, color: C.ink, textAlign: 'center', lineHeight: 1.2}}>{s.r.fact}</div>
    </div>
  );
};

// Seite umblättern beim Ausgang
const exitT = (s: FrameState): React.CSSProperties => (s.exit > 0 ? {transform: `perspective(2400px) rotateY(${-s.exit * 95}deg)`, transformOrigin: 'left center', opacity: 1 - s.exit * 0.6} : {});

// ============================ SHORT 1080×1920 ============================
export const Short: React.FC<{s: FrameState}> = ({s}) => {
  const duel = s.r.mode === 'duel';
  const rev = s.phase === 'reveal';
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <PaperMap w={1080} h={1920} frame={s.frame} />
      {/* Umschlag unten (Deko, Safe-Zone) */}
      <div style={{position: 'absolute', left: 120, bottom: -40, transform: 'rotate(-3deg)'}}>
        <Envelope w={760} />
      </div>
      <AbsoluteFill style={exitT(s)}>
        <div style={{position: 'absolute', top: 56, left: 60}}>
          <Logo size={64} font={F.bowlby} dark />
        </div>
        <div style={{position: 'absolute', top: 175, left: 60}}>
          <BoardingPass s={s} w={860} big={duel ? 112 : 88} />
        </div>
        {duel ? (
          <>
            <div style={{position: 'absolute', top: 560, left: 60, width: 860, height: 150}}>
              <FlightRoute s={s} w={860} h={150} />
            </div>
            <div style={{position: 'absolute', top: 730, left: 54, display: 'flex', gap: 34}}>
              {[0, 1].map((i) => (
                <Postcard key={i} s={s} code={s.r.flags[i]} w={370} rot={i ? 3 : -3} idx={i} label={i ? 'RIGHT' : 'LEFT'} win={rev && s.r.correct === i} lose={rev && s.r.correct !== i} />
              ))}
            </div>
            <div style={{position: 'absolute', top: 1170, left: 60, width: 860, display: 'flex', alignItems: 'center', justifyContent: 'space-between'}}>
              {rev && s.r.fact ? <FactNote s={s} w={860} /> : (
                <>
                  <Postmark s={s} size={230} />
                  <div style={{display: 'flex', flexDirection: 'column', gap: 16, alignItems: 'flex-end'}}>
                    <div style={{fontFamily: F.dmsans, fontWeight: 900, fontSize: 28, letterSpacing: 4, color: C.navy}}>ROUNDS PLAYED</div>
                    <VisaRow s={s} size={100} />
                  </div>
                </>
              )}
            </div>
          </>
        ) : (
          <>
            <div style={{position: 'absolute', top: 540, left: 60 + (860 - 600 - 44) / 2}}>
              <Postcard s={s} code={s.r.flags[0]} w={600} rot={-2} idx={0} win={rev} lose={false} />
            </div>
            <div style={{position: 'absolute', top: 1060, left: 60, width: 860, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24}}>
              {(s.r.options ?? []).map((o, i) => (
                <Tag key={i} letter={'ABCD'[i]} text={o} w={418} state={rev ? (i === s.r.correct ? 'win' : 'lose') : 'idle'} />
              ))}
            </div>
            <div style={{position: 'absolute', top: 1330, left: 60, width: 860, display: 'flex', alignItems: 'center', justifyContent: 'space-between'}}>
              <Postmark s={s} size={210} />
              <VisaRow s={s} size={96} />
            </div>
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
      <PaperMap w={1920} h={1080} frame={s.frame} />
      {/* offener Reisepass als Spielfeld */}
      <div style={{position: 'absolute', left: 70, right: 70, top: 150, bottom: 50, filter: 'drop-shadow(10px 14px 0 rgba(31,42,48,0.25))'}}>
        <div style={{position: 'absolute', inset: -16, background: '#6E2A22', borderRadius: 30}} />
        <div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: '50%', background: C.white, borderRadius: '22px 0 0 22px', backgroundImage: `repeating-linear-gradient(0deg, rgba(33,76,97,0.06) 0 2px, transparent 2px 36px)`}} />
        <div style={{position: 'absolute', right: 0, top: 0, bottom: 0, width: '50%', background: '#FBF6EA', borderRadius: '0 22px 22px 0'}} />
        <div style={{position: 'absolute', left: '50%', top: 0, bottom: 0, width: 30, marginLeft: -15, background: 'linear-gradient(90deg, rgba(0,0,0,0.12), rgba(0,0,0,0) 40%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.12))'}} />
      </div>
      <AbsoluteFill style={exitT(s)}>
        {/* Kopf: Logo + Route */}
        <div style={{position: 'absolute', top: 28, left: 70}}>
          <Logo size={78} font={F.bowlby} dark />
        </div>
        <div style={{position: 'absolute', top: 10, left: 520, width: 880, height: 120}}>
          <FlightRoute s={s} w={880} h={120} />
        </div>
        <div style={{position: 'absolute', top: 30, right: 80, display: 'flex', gap: 14, alignItems: 'center'}}>
          <div style={{border: `5px double ${LEVEL_COL[s.r.level]}`, color: LEVEL_COL[s.r.level], fontFamily: F.bowlby, fontSize: 36, padding: '4px 18px', transform: 'rotate(-4deg)', borderRadius: 10}}>VISA · {s.r.level}</div>
          <div style={{background: C.navy, color: C.white, fontFamily: F.dmsans, fontWeight: 900, fontSize: 32, padding: '10px 20px', borderRadius: 10}}>
            ROUND <span style={{color: C.gold}}>{s.r.round}/{s.r.total}</span>
          </div>
        </div>
        {duel ? (
          <>
            <div style={{position: 'absolute', top: 200, left: 120, width: 1680, textAlign: 'center'}}>
              <div style={{fontFamily: F.dmsans, fontWeight: 900, fontSize: 46, color: C.navy}}>{s.r.question}</div>
              <div style={{fontFamily: F.bowlby, fontSize: 104, color: C.red, lineHeight: 1}}>{s.r.target}?</div>
            </div>
            {[0, 1].map((i) => (
              <div key={i} style={{position: 'absolute', top: 430, left: i ? 1060 : 200}}>
                <Postcard s={s} code={s.r.flags[i]} w={560} rot={i ? 2.5 : -2.5} idx={i} label={i ? 'RIGHT' : 'LEFT'} win={rev && s.r.correct === i} lose={rev && s.r.correct !== i} />
              </div>
            ))}
            <div style={{position: 'absolute', left: 960 - 95, top: 640}}>
              <Postmark s={s} size={190} />
            </div>
          </>
        ) : (
          <>
            {/* linke Seite: Flagge */}
            <div style={{position: 'absolute', top: 260, left: 190}}>
              <Postcard s={s} code={s.r.flags[0]} w={620} rot={-2} idx={0} win={rev} lose={false} />
            </div>
            <div style={{position: 'absolute', top: 800, left: 160}}>
              <VisaRow s={s} size={92} />
            </div>
            {/* rechte Seite: Frage + Anhänger */}
            <div style={{position: 'absolute', top: 190, left: 1010, width: 820}}>
              <div style={{fontFamily: F.dmsans, fontWeight: 900, fontSize: 28, letterSpacing: 5, color: C.red}}>DESTINATION UNKNOWN</div>
              <div style={{fontFamily: F.bowlby, fontSize: 74, color: C.navy, lineHeight: 1.02}}>{s.r.question}</div>
            </div>
            <div style={{position: 'absolute', top: 400, left: 1010, display: 'flex', flexDirection: 'column', gap: 22}}>
              {(s.r.options ?? []).map((o, i) => (
                <Tag key={i} letter={'ABCD'[i]} text={o} w={560} state={rev ? (i === s.r.correct ? 'win' : 'lose') : 'idle'} />
              ))}
            </div>
            <div style={{position: 'absolute', top: 470, left: 1610}}>
              <Postmark s={s} size={190} />
            </div>
            {rev && s.r.fact ? (
              <div style={{position: 'absolute', top: 880, left: 1010}}>
                <FactNote s={s} w={780} />
              </div>
            ) : null}
          </>
        )}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
