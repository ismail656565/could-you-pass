// THEME B – THE GRAND QUIZ: grafisches TV-Studio. Bühne mit Kandidatenpodesten, Studio-Bildschirm als Fragewand,
// flache Lichtkegel, Publikum als Silhouetten, Moderationspult mit Countdown-Ring. Virtuelle Kamera fährt langsam
// heran und schwenkt beim Reveal auf das richtige Podest. Flach, harte Kanten, kein Glow.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {F, Flag, Logo, clamp01, ease, seeded, type FrameState} from '../engine';

const C = {bg: '#202040', bg2: '#16162E', blue: '#344E91', gold: '#F5B82E', cream: '#F8F3E7', red: '#C74B55', grey: '#999DA8', ink: '#0E0E1E', green: '#2E9E62'};
const LV: Record<string, string> = {EASY: '#2E9E62', MEDIUM: '#F5B82E', HARD: '#E07A2E', EXPERT: '#C74B55', LEGEND: '#8E5CE6'};

/** flache Lichtkegel, die sich langsam bewegen (StageAnimation) */
const Beams: React.FC<{w: number; h: number; frame: number; reveal: number; count: number}> = ({w, h, frame, reveal, count}) => {
  const beams = [0.12, 0.32, 0.68, 0.88];
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      {beams.map((x, i) => {
        const sway = Math.sin(frame / 38 + i * 1.7) * w * 0.05;
        const top = x * w;
        const tx = w / 2 + (x - 0.5) * w * 0.35 + sway;
        const spread = w * 0.08;
        return <polygon key={i} points={`${top - 12},0 ${top + 12},0 ${tx + spread},${h} ${tx - spread},${h}`} fill={reveal > 0.2 ? C.gold : C.cream} opacity={0.05 + 0.03 * ((i + count) % 2)} />;
      })}
    </svg>
  );
};

/** Publikum: Silhouetten-Reihe (deterministisch), hüpft beim Reveal */
const Audience: React.FC<{w: number; y: number; n: number; scale: number; frame: number; cheer: number}> = ({w, y, n, scale, frame, cheer}) => {
  const rnd = seeded(77);
  return (
    <div style={{position: 'absolute', left: 0, top: y, width: w, height: 200 * scale}}>
      {Array.from({length: n}).map((_, i) => {
        const x = (i + 0.5) * (w / n) + (rnd() - 0.5) * 20;
        const s = (0.85 + rnd() * 0.3) * scale;
        const hop = cheer * Math.abs(Math.sin(frame / 4 + i)) * 14 * scale;
        return (
          <div key={i} style={{position: 'absolute', left: x - 40 * s, top: 20 * scale - hop, width: 80 * s, height: 170 * s}}>
            <div style={{width: 46 * s, height: 46 * s, borderRadius: '50%', background: C.ink, margin: '0 auto'}} />
            <div style={{width: 80 * s, height: 110 * s, borderRadius: `${40 * s}px ${40 * s}px 0 0`, background: C.ink, marginTop: 4 * s}} />
          </div>
        );
      })}
    </div>
  );
};

/** Podest mit Flagge – fährt beim Eintritt hoch (FlagEntrance), Sieger leuchtet golden (CorrectAnswerHighlight) */
const Podium: React.FC<{code: string; label: string; w: number; rise: number; win: number; lose: number}> = ({code, label, w, rise, win, lose}) => (
  <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `translateY(${(1 - rise) * 420}px)`}}>
    <div style={{padding: 14, background: win > 0 ? C.gold : C.cream, border: `8px solid ${C.ink}`, borderRadius: 18, boxShadow: `0 12px 0 ${C.ink}`, transform: `scale(${1 + 0.06 * win})`, opacity: 1 - 0.45 * lose}}>
      <Flag code={code} w={w} dim={0.55 * lose} />
    </div>
    <div style={{width: w * 0.62, height: 26, background: C.blue, border: `6px solid ${C.ink}`, borderBottom: 'none', marginTop: 10}} />
    <div
      style={{
        width: w * 0.8,
        height: 110,
        background: `linear-gradient(180deg, ${C.blue}, #26386B)`,
        border: `6px solid ${C.ink}`,
        borderRadius: '0 0 16px 16px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      <div style={{fontFamily: F.archivo, fontSize: 44, color: win > 0 ? C.gold : C.cream, letterSpacing: 2}}>{label}</div>
    </div>
  </div>
);

/** Antwortfeld, das sich beim Reveal umdreht (AnswerReveal / WrongAnswerFade) */
const Panel: React.FC<{k: string; text: string; w: number; h: number; state: 'idle' | 'right' | 'wrong'; flip: number; fs: number}> = ({k, text, w, h, state, flip, fs}) => {
  const turned = state !== 'idle' ? flip : 0;
  const rot = turned < 0.5 ? turned * 180 : 180 - turned * 180;
  const face = turned >= 0.5 ? state : 'idle';
  const bg = face === 'right' ? C.gold : face === 'wrong' ? '#3A3A5C' : C.cream;
  return (
    <div style={{width: w, height: h, transform: `perspective(900px) rotateX(${rot}deg)`, display: 'flex', alignItems: 'stretch', border: `6px solid ${C.ink}`, borderRadius: 14, overflow: 'hidden', boxShadow: `0 8px 0 ${C.ink}`, background: bg}}>
      <div style={{width: h, background: face === 'right' ? C.ink : C.gold, color: face === 'right' ? C.gold : C.ink, fontFamily: F.archivo, fontSize: fs * 1.1, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{k}</div>
      <div style={{flex: 1, display: 'flex', alignItems: 'center', paddingLeft: 24, fontFamily: F.sora, fontWeight: 800, fontSize: fs, color: face === 'wrong' ? C.grey : C.ink}}>{text}</div>
    </div>
  );
};

/** Moderationspult mit Countdown-Ring (Countdown) */
const HostDesk: React.FC<{s: FrameState; size: number; ringOnly?: boolean}> = ({s, size, ringOnly}) => {
  const R = size * 0.34;
  const circ = 2 * Math.PI * R;
  const done = s.phase === 'reveal';
  return (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
      <div style={{position: 'relative', width: size, height: size}}>
        <svg width={size} height={size} style={{position: 'absolute', inset: 0}}>
          <circle cx={size / 2} cy={size / 2} r={R + size * 0.1} fill={C.ink} />
          <circle cx={size / 2} cy={size / 2} r={R} fill="none" stroke="#3A3A5C" strokeWidth={size * 0.09} />
          <circle
            cx={size / 2}
            cy={size / 2}
            r={R}
            fill="none"
            stroke={s.timer < 0.34 ? C.red : C.gold}
            strokeWidth={size * 0.09}
            strokeDasharray={circ}
            strokeDashoffset={circ * (1 - s.timer)}
            transform={`rotate(-90 ${size / 2} ${size / 2})`}
            strokeLinecap="round"
          />
        </svg>
        <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: F.archivo, fontSize: size * 0.4, color: done ? C.gold : C.cream}}>{done ? '✓' : s.count}</div>
      </div>
      {ringOnly ? null : <div style={{width: size * 1.7, height: size * 0.5, background: C.blue, border: `6px solid ${C.ink}`, borderRadius: '12px 12px 0 0', marginTop: -size * 0.08, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <Logo size={size * 0.26} />
      </div>}
    </div>
  );
};

/** Konfetti (flach, deterministisch) beim Reveal */
const Confetti: React.FC<{w: number; h: number; p: number; frame: number; x0: number}> = ({w, h, p, frame, x0}) => {
  if (p <= 0) return null;
  const rnd = seeded(5);
  const cols = [C.gold, C.cream, C.red, C.blue, C.green];
  return (
    <div style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}>
      {Array.from({length: 46}).map((_, i) => {
        const a = rnd() * Math.PI * 2;
        const v = 200 + rnd() * 500;
        const x = x0 + Math.cos(a) * v * p;
        const y = h * 0.35 + Math.sin(a) * v * p * 0.7 + 600 * p * p;
        return <div key={i} style={{position: 'absolute', left: x, top: y, width: 18, height: 30, background: cols[i % 5], transform: `rotate(${frame * 9 + i * 40}deg)`, opacity: 1 - clamp01((p - 0.7) / 0.3)}} />;
      })}
      <div style={{display: 'none', width: w}} />
    </div>
  );
};

const LevelChip: React.FC<{level: string; round: number; total: number; fs: number}> = ({level, round, total, fs}) => (
  <div style={{display: 'flex', gap: 14}}>
    <div style={{background: LV[level], color: level === 'MEDIUM' ? C.ink : C.cream, fontFamily: F.archivo, fontSize: fs, padding: '8px 22px', border: `5px solid ${C.ink}`, borderRadius: 10, transform: 'skewX(-10deg)'}}>{level}</div>
    <div style={{background: C.cream, color: C.ink, fontFamily: F.archivo, fontSize: fs, padding: '8px 22px', border: `5px solid ${C.ink}`, borderRadius: 10, transform: 'skewX(-10deg)'}}>
      ROUND {round}/{total}
    </div>
  </div>
);

/** Studio-Bildschirm mit der Frage (QuestionEntrance: klappt von oben auf) */
const Screen: React.FC<{s: FrameState; w: number; fs: number; showFact?: boolean}> = ({s, w, fs, showFact}) => {
  const e = ease(s.enter * 1.4);
  return (
    <div style={{width: w, background: C.ink, border: `8px solid ${C.gold}`, borderRadius: 22, padding: 14, transform: `perspective(1200px) rotateX(${(1 - e) * -80}deg)`, transformOrigin: 'top center', boxShadow: `0 14px 0 ${C.ink}`}}>
      <div style={{background: `linear-gradient(180deg, ${C.blue}, #23345F)`, borderRadius: 12, padding: '18px 20px', textAlign: 'center'}}>
        <div style={{fontFamily: F.sora, fontWeight: 800, fontSize: fs * 0.55, color: C.cream, letterSpacing: 1}}>{s.r.question}</div>
        {s.r.target ? <div style={{fontFamily: F.archivo, fontSize: fs, color: C.gold, lineHeight: 1.05}}>{s.r.target}?</div> : null}
        {showFact && s.phase === 'reveal' && s.r.fact ? (
          <div style={{marginTop: 10, background: C.gold, color: C.ink, borderRadius: 10, padding: '8px 14px', fontFamily: F.sora, fontWeight: 800, fontSize: fs * 0.34, opacity: s.reveal}}>{s.r.fact}</div>
        ) : null}
      </div>
    </div>
  );
};

export const Short: React.FC<{s: FrameState}> = ({s}) => {
  const {r} = s;
  const rv = s.phase === 'reveal' ? s.reveal : 0;
  const cam = 1 + 0.03 * (1 - s.timer) * (s.phase === 'ask' ? 1 : 0) + 0.015 * rv;
  const camX = r.mode === 'duel' && rv > 0 ? (r.correct === 0 ? 1 : -1) * 14 * ease(rv) : 0;
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 30%, ${C.blue} 0%, ${C.bg} 55%, ${C.bg2} 100%)`, overflow: 'hidden', opacity: 1 - s.exit}}>
      <Beams w={1080} h={1920} frame={s.frame} reveal={rv} count={s.count} />
      {/* Studio-Rückwand: Lichtleiste */}
      <div style={{position: 'absolute', top: 700, left: 0, right: 0, height: 16, background: C.gold, opacity: 0.85}} />
      <div style={{position: 'absolute', top: 740, left: 0, right: 0, height: 8, background: C.gold, opacity: 0.4}} />
      <AbsoluteFill style={{transform: `scale(${cam}) translateX(${camX}px)`, transformOrigin: '50% 55%'}}>
        {/* Bühnenboden */}
        <div style={{position: 'absolute', left: -200, right: -200, top: 1090, height: 420, borderRadius: '50%', background: '#2B2B55', border: `10px solid ${C.gold}`}} />
        <div style={{position: 'absolute', left: 60, right: 60, top: 1180, height: 200, borderRadius: '50%', background: '#33336A'}} />
        <div style={{position: 'absolute', top: 170, left: 60, right: 180}}>
          <LevelChip level={r.level} round={r.round} total={r.total} fs={34} />
        </div>
        <div style={{position: 'absolute', top: 260, left: 60, right: 60, display: 'flex', justifyContent: 'center'}}>
          <Screen s={s} w={960} fs={116} showFact />
        </div>
        {r.mode === 'duel' ? (
          <div style={{position: 'absolute', top: 640, left: 20, right: 20, display: 'flex', justifyContent: 'space-around'}}>
            {[0, 1].map((i) => (
              <Podium
                key={i}
                code={r.flags[i]}
                label={i === 0 ? 'LEFT' : 'RIGHT'}
                w={450}
                rise={ease(clamp01(s.enter * 1.3 - i * 0.15))}
                win={rv > 0 && i === r.correct ? rv : 0}
                lose={rv > 0 && i !== r.correct ? rv : 0}
              />
            ))}
          </div>
        ) : (
          <>
            <div style={{position: 'absolute', top: 640, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
              <Podium code={r.flags[0]} label="MYSTERY FLAG" w={560} rise={ease(s.enter)} win={rv} lose={0} />
            </div>
            <div style={{position: 'absolute', top: 1220, left: 60, width: 840, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 18}}>
              {(r.options ?? []).map((o, i) => (
                <Panel key={i} k={'ABCD'[i]} text={o} w={411} h={92} fs={36} state={rv > 0 ? (i === r.correct ? 'right' : 'wrong') : 'idle'} flip={rv} />
              ))}
            </div>
          </>
        )}
      </AbsoluteFill>
      {/* Pult mit Countdown */}
      {r.mode === 'duel' ? (
        <div style={{position: 'absolute', top: 1245, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
          <HostDesk s={s} size={200} />
        </div>
      ) : (
        <div style={{position: 'absolute', top: 1440, left: 60}}>
          <HostDesk s={s} size={120} />
        </div>
      )}
      {/* Reveal-Plakette + Fakt */}
      {rv > 0 && r.fact && r.mode !== 'duel' ? (
        <div style={{position: 'absolute', top: 1450, left: 280, right: 180, transform: `scale(${0.6 + 0.4 * rv})`, opacity: rv}}>
          <div style={{background: C.gold, border: `6px solid ${C.ink}`, borderRadius: 14, padding: '12px 20px', fontFamily: F.sora, fontWeight: 800, fontSize: 34, color: C.ink, textAlign: 'center', boxShadow: `0 8px 0 ${C.ink}`}}>
            {r.fact}
          </div>
        </div>
      ) : null}
      <Audience w={1080} y={1660} n={9} scale={1.1} frame={s.frame} cheer={rv} />
      <Confetti w={1080} h={1920} p={rv} frame={s.frame} x0={r.mode === 'duel' ? (r.correct === 0 ? 270 : 810) : 540} />
    </AbsoluteFill>
  );
};

export const Long: React.FC<{s: FrameState}> = ({s}) => {
  const {r} = s;
  const rv = s.phase === 'reveal' ? s.reveal : 0;
  const cam = 1 + 0.035 * (1 - s.timer) * (s.phase === 'ask' ? 1 : 0) + 0.025 * rv;
  const camX = r.mode === 'duel' && rv > 0 ? (r.correct === 0 ? 1 : -1) * 60 * ease(rv) : 0;
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 25%, ${C.blue} 0%, ${C.bg} 55%, ${C.bg2} 100%)`, overflow: 'hidden', opacity: 1 - s.exit}}>
      <Beams w={1920} h={1080} frame={s.frame} reveal={rv} count={s.count} />
      <div style={{position: 'absolute', top: 430, left: 0, right: 0, height: 12, background: C.gold, opacity: 0.8}} />
      <AbsoluteFill style={{transform: `scale(${cam}) translateX(${camX}px)`, transformOrigin: '50% 60%'}}>
        <div style={{position: 'absolute', left: -100, right: -100, top: 700, height: 420, borderRadius: '50%', background: '#2B2B55', border: `10px solid ${C.gold}`}} />
        <div style={{position: 'absolute', top: 30, left: 40}}>
          <Logo size={78} />
        </div>
        <div style={{position: 'absolute', top: 44, right: 40}}>
          <LevelChip level={r.level} round={r.round} total={r.total} fs={36} />
        </div>
        {r.mode === 'choice' ? (
          <>
            <div style={{position: 'absolute', top: 160, left: 110}}>
              <Podium code={r.flags[0]} label="MYSTERY FLAG" w={640} rise={ease(s.enter)} win={rv} lose={0} />
            </div>
            <div style={{position: 'absolute', top: 160, left: 900, width: 920}}>
              <Screen s={s} w={920} fs={84} />
              <div style={{display: 'flex', flexDirection: 'column', gap: 18, marginTop: 30}}>
                {(r.options ?? []).map((o, i) => (
                  <Panel key={i} k={'ABCD'[i]} text={o} w={920} h={96} fs={44} state={rv > 0 ? (i === r.correct ? 'right' : 'wrong') : 'idle'} flip={clamp01(rv * 1.3 - i * 0.08)} />
                ))}
              </div>
            </div>
          </>
        ) : (
          <>
            <div style={{position: 'absolute', top: 150, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
              <Screen s={s} w={860} fs={92} />
            </div>
            <div style={{position: 'absolute', top: 400, left: 120, right: 120, display: 'flex', justifyContent: 'space-between'}}>
              {[0, 1].map((i) => (
                <Podium key={i} code={r.flags[i]} label={i === 0 ? 'LEFT' : 'RIGHT'} w={520} rise={ease(clamp01(s.enter * 1.3 - i * 0.15))} win={rv > 0 && i === r.correct ? rv : 0} lose={rv > 0 && i !== r.correct ? rv : 0} />
              ))}
            </div>
          </>
        )}
      </AbsoluteFill>
      <div style={{position: 'absolute', top: r.mode === 'duel' ? 640 : 128, left: r.mode === 'duel' ? 840 : 680}}>
        <HostDesk s={s} size={r.mode === 'duel' ? 160 : 150} ringOnly={r.mode !== 'duel'} />
      </div>
      {rv > 0 && r.fact ? (
        <div style={{position: 'absolute', bottom: 150, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: rv}}>
          <div style={{background: C.gold, border: `6px solid ${C.ink}`, borderRadius: 14, padding: '12px 30px', fontFamily: F.sora, fontWeight: 800, fontSize: 38, color: C.ink, boxShadow: `0 8px 0 ${C.ink}`}}>{r.fact}</div>
        </div>
      ) : null}
      <Audience w={1920} y={940} n={16} scale={0.85} frame={s.frame} cheer={rv} />
      <Confetti w={1920} h={1080} p={rv} frame={s.frame} x0={r.mode === 'duel' ? (r.correct === 0 ? 500 : 1420) : 430} />
    </AbsoluteFill>
  );
};

/** Levelwechsel: Studio dreht auf die Level-Farbe, großer Schriftzug fährt durch (LevelTransition) */
export const Level: React.FC<{level: string; p: number; long?: boolean}> = ({level, p, long}) => {
  const inP = ease(clamp01(p * 3));
  const outP = ease(clamp01((p - 0.75) * 4));
  return (
    <AbsoluteFill style={{background: C.bg, clipPath: `circle(${150 * inP * (1 - outP)}% at 50% 50%)`}}>
      <AbsoluteFill style={{background: `repeating-conic-gradient(from 0deg at 50% 50%, ${LV[level]} 0deg 10deg, ${C.bg} 10deg 20deg)`, opacity: 0.35}} />
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', flexDirection: 'column', gap: 10}}>
        <div style={{fontFamily: F.sora, fontWeight: 800, fontSize: long ? 60 : 70, color: C.cream, letterSpacing: 6}}>NEXT UP</div>
        <div style={{fontFamily: F.archivo, fontSize: long ? 200 : 170, color: LV[level], WebkitTextStroke: `10px ${C.ink}`, paintOrder: 'stroke fill', transform: `scale(${0.7 + 0.3 * inP})`}}>{level}</div>
        <div style={{fontFamily: F.sora, fontWeight: 800, fontSize: long ? 44 : 48, color: C.cream}}>KEEP TRACK OF YOUR SCORE</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
