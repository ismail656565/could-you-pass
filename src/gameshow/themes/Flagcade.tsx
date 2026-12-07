// THEME A — FLAGCADE: Retro-Arcade / 8-Bit. Spielautomat, Pixelrahmen, segmentierter Pixel-Countdown,
// Münzen/Pokal, Pixel-Welt im Hintergrund. Flaggen erscheinen durch ein Pixel-Portal, Reveal mit Pixelpartikeln.
// Keine geschützten Spiele-Assets – alle Formen sind eigene CSS/SVG-Geometrie.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {F, Flag, Logo, seeded, clamp01, type FrameState} from '../engine';

const C = {bg: '#18152D', bg2: '#231F42', gold: '#FFD23F', red: '#FF5263', turq: '#42C9B4', cream: '#FFF4DC', grey: '#858894', ink: '#0E0B1C'};
const PX = 8; // Pixelraster

// gestufte Ecken (Pixelrahmen) per clip-path
const stepped = (s: number) =>
  `polygon(${s * 2}px 0, calc(100% - ${s * 2}px) 0, calc(100% - ${s * 2}px) ${s}px, calc(100% - ${s}px) ${s}px, calc(100% - ${s}px) ${s * 2}px, 100% ${s * 2}px, 100% calc(100% - ${s * 2}px), calc(100% - ${s}px) calc(100% - ${s * 2}px), calc(100% - ${s}px) calc(100% - ${s}px), calc(100% - ${s * 2}px) calc(100% - ${s}px), calc(100% - ${s * 2}px) 100%, ${s * 2}px 100%, ${s * 2}px calc(100% - ${s}px), ${s}px calc(100% - ${s}px), ${s}px calc(100% - ${s * 2}px), 0 calc(100% - ${s * 2}px), 0 ${s * 2}px, ${s}px ${s * 2}px, ${s}px ${s}px, ${s * 2}px ${s}px)`;

/** Pixel-Box: Außenkante dunkel, Innenfläche, harter Pixel-Schatten */
const PixBox: React.FC<{bg: string; edge?: string; pad?: number; style?: React.CSSProperties; children?: React.ReactNode}> = ({bg, edge = C.ink, pad = 6, style, children}) => (
  <div style={{position: 'relative', ...style}}>
    <div style={{position: 'absolute', inset: 0, transform: `translate(${PX}px, ${PX}px)`, background: C.ink, clipPath: stepped(PX)}} />
    <div style={{position: 'absolute', inset: 0, background: edge, clipPath: stepped(PX)}} />
    <div style={{position: 'absolute', inset: pad, background: bg, clipPath: stepped(PX)}} />
    <div style={{position: 'relative', width: '100%', height: '100%'}}>{children}</div>
  </div>
);

/** Sternenhimmel + Pixel-Berge + Pixel-Wolken (deterministisch) */
const PixelWorld: React.FC<{w: number; h: number; frame: number; level: string}> = ({w, h, frame, level}) => {
  const rnd = seeded(7);
  const stars = Array.from({length: 60}, () => ({x: rnd() * w, y: rnd() * h * 0.7, s: rnd() < 0.2 ? PX : PX / 2, ph: rnd() * 6}));
  const hills: React.ReactNode[] = [];
  const cols = Math.ceil(w / (PX * 4));
  const r2 = seeded(11);
  let hh = 6;
  for (let i = 0; i < cols; i++) {
    hh = Math.max(3, Math.min(16, hh + Math.round((r2() - 0.5) * 3)));
    hills.push(<div key={i} style={{position: 'absolute', left: i * PX * 4, bottom: 0, width: PX * 4, height: hh * PX * 2, background: i % 2 ? '#2C2652' : '#29234D'}} />);
  }
  const lvlCol = {EASY: C.turq, MEDIUM: C.gold, HARD: '#FF9F43', EXPERT: C.red, LEGEND: '#B57BFF'}[level] ?? C.gold;
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.bg} 0%, ${C.bg2} 100%)`, overflow: 'hidden'}}>
      {/* Raster */}
      <AbsoluteFill style={{backgroundImage: `linear-gradient(rgba(255,255,255,0.025) 2px, transparent 2px), linear-gradient(90deg, rgba(255,255,255,0.025) 2px, transparent 2px)`, backgroundSize: `${PX * 6}px ${PX * 6}px`}} />
      {stars.map((s, i) => (
        <div key={i} style={{position: 'absolute', left: Math.round(s.x / PX) * PX, top: Math.round(s.y / PX) * PX, width: s.s, height: s.s, background: C.cream, opacity: 0.25 + 0.5 * (0.5 + 0.5 * Math.sin(frame / 12 + s.ph))}} />
      ))}
      {/* Pixel-Wolken ziehen */}
      {[0, 1, 2].map((i) => {
        const x = ((i * w) / 3 + frame * (1 + i * 0.5)) % (w + 300) - 200;
        return (
          <div key={i} style={{position: 'absolute', left: x, top: h * (0.12 + i * 0.09), opacity: 0.18}}>
            <div style={{width: PX * 18, height: PX * 3, background: C.cream, marginLeft: PX * 4}} />
            <div style={{width: PX * 26, height: PX * 3, background: C.cream}} />
          </div>
        );
      })}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 260}}>{hills}</div>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: PX * 3, background: lvlCol}} />
    </AbsoluteFill>
  );
};

/** Pixel-Münze */
const Coin: React.FC<{size?: number; frame: number; ph?: number}> = ({size = 48, frame, ph = 0}) => {
  const squash = Math.abs(Math.cos(frame / 8 + ph));
  return (
    <div style={{width: size, height: size, display: 'flex', justifyContent: 'center'}}>
      <div style={{width: Math.max(PX, size * squash), height: size, background: C.gold, boxShadow: `inset -${PX / 2}px -${PX / 2}px 0 #C99A10, ${PX / 2}px ${PX / 2}px 0 ${C.ink}`, clipPath: stepped(PX / 2)}} />
    </div>
  );
};

/** Pixel-Pokal aus Blöcken */
const Trophy: React.FC<{u?: number}> = ({u = 6}) => {
  const rows = ['0111110', '1111111', '1011101', '0111110', '0011100', '0001000', '0011100', '0111110'];
  return (
    <div style={{display: 'grid', gridTemplateColumns: `repeat(7, ${u}px)`, filter: `drop-shadow(${u / 2}px ${u / 2}px 0 ${C.ink})`}}>
      {rows.flatMap((r, y) => r.split('').map((c, x) => <div key={`${x}-${y}`} style={{width: u, height: u, background: c === '1' ? (y < 4 ? C.gold : '#E0B020') : 'transparent'}} />))}
    </div>
  );
};

/** segmentierter Countdown: 10 Pixelblöcke verschwinden einzeln */
const SegCountdown: React.FC<{s: FrameState; w: number}> = ({s, w}) => {
  const n = 10;
  const left = s.phase === 'reveal' ? 0 : Math.ceil(s.timer * n);
  const gap = PX;
  const bw = (w - 150 - gap * (n - 1)) / n;
  const warn = left <= 3;
  return (
    <div style={{display: 'flex', alignItems: 'center', gap: 18}}>
      <PixBox bg={warn ? C.red : C.ink} edge={C.cream} style={{width: 130, height: 100}}>
        <div style={{height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: F.pixel, fontWeight: 700, fontSize: 70, color: C.cream}}>
          {s.phase === 'reveal' ? '0' : s.count}
        </div>
      </PixBox>
      <div style={{display: 'flex', gap}}>
        {Array.from({length: n}, (_, i) => (
          <div key={i} style={{width: bw, height: 56, background: i < left ? (warn ? C.red : C.gold) : '#2E2A4E', boxShadow: i < left ? `inset 0 -${PX}px 0 rgba(0,0,0,0.25), ${PX / 2}px ${PX / 2}px 0 ${C.ink}` : 'none'}} />
        ))}
      </div>
    </div>
  );
};

/** Flagge in Pixel-Bildschirm mit Portal-Eingang */
const FlagScreen: React.FC<{s: FrameState; code: string; w: number; idx: number; win: boolean; lose: boolean}> = ({s, code, w, idx, win, lose}) => {
  const p = clamp01(s.enter * 1.25 - idx * 0.2);
  const portal = Math.round(p * 12) / 12; // gestuftes Portal
  const h = (w * 3) / 4;
  const edge = win ? C.gold : lose ? C.grey : C.turq;
  return (
    <PixBox bg={C.ink} edge={edge} pad={PX * 2} style={{width: w + PX * 6, height: h + PX * 6, transform: `scale(${win ? 1 + 0.04 * s.reveal : 1})`}}>
      <div style={{position: 'absolute', left: PX * 3, top: PX * 3, clipPath: `circle(${portal * 75}% at 50% 50%)`}}>
        <Flag code={code} w={w} font={F.pixel} dim={lose ? 0.55 * s.reveal : 0} />
      </div>
      {/* Scanlines */}
      <div style={{position: 'absolute', inset: PX * 3, backgroundImage: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.12) 0 2px, transparent 2px 6px)', pointerEvents: 'none'}} />
      {lose && s.reveal > 0.3 ? (
        <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: F.pixel, fontWeight: 700, fontSize: w * 0.45, color: C.red, textShadow: `${PX}px ${PX}px 0 ${C.ink}`}}>X</div>
      ) : null}
    </PixBox>
  );
};

/** Pixelpartikel beim richtigen Reveal */
const Burst: React.FC<{s: FrameState; cx: number; cy: number; spread: number}> = ({s, cx, cy, spread}) => {
  if (s.phase !== 'reveal') return null;
  const rnd = seeded(s.r.round * 31 + 5);
  const age = s.reveal;
  return (
    <>
      {Array.from({length: 34}, (_, i) => {
        const a = rnd() * Math.PI * 2;
        const d = (0.35 + rnd() * 0.65) * spread * age;
        const col = [C.gold, C.turq, C.red, C.cream][i % 4];
        const sz = PX * (1 + Math.floor(rnd() * 3));
        return <div key={i} style={{position: 'absolute', left: Math.round((cx + Math.cos(a) * d) / PX) * PX, top: Math.round((cy + Math.sin(a) * d - 60 * age * age) / PX) * PX, width: sz, height: sz, background: col, opacity: 1 - age * 0.5}} />;
      })}
    </>
  );
};

const LEVEL_COL: Record<string, string> = {EASY: C.turq, MEDIUM: C.gold, HARD: '#FF9F43', EXPERT: C.red, LEGEND: '#B57BFF'};

const Hud: React.FC<{s: FrameState; scale?: number}> = ({s, scale = 1}) => (
  <div style={{display: 'flex', gap: 22 * scale, alignItems: 'center'}}>
    <PixBox bg={C.ink} edge={LEVEL_COL[s.r.level]} style={{width: 330 * scale, height: 84 * scale}}>
      <div style={{height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 12, fontFamily: F.pixel, fontWeight: 700, fontSize: 40 * scale, color: C.cream}}>
        LVL <span style={{color: LEVEL_COL[s.r.level]}}>{s.r.level}</span>
      </div>
    </PixBox>
    <PixBox bg={C.ink} edge={C.cream} style={{width: 300 * scale, height: 84 * scale}}>
      <div style={{height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: F.pixel, fontWeight: 700, fontSize: 40 * scale, color: C.cream}}>
        ROUND <span style={{color: C.gold, marginLeft: 10, fontFamily: F.barlow, fontWeight: 800, fontSize: 48 * scale}}>{s.r.round}/{s.r.total}</span>
      </div>
    </PixBox>
  </div>
);

const Question: React.FC<{s: FrameState; w: number; big: number}> = ({s, w, big}) => {
  const drop = clamp01(s.enter * 2);
  const blink = s.phase === 'reveal' ? 1 : Math.floor(s.frame / 15) % 2 ? 1 : 0.85;
  return (
    <PixBox bg={C.cream} edge={C.gold} pad={PX * 1.5} style={{width: w, transform: `translateY(${(1 - drop) * -40}px)`, opacity: drop}}>
      <div style={{padding: '26px 30px 30px', textAlign: 'center'}}>
        {s.r.target ? (
          <div style={{fontFamily: F.barlow, fontWeight: 800, fontSize: big * 0.48, color: C.ink, letterSpacing: 2, lineHeight: 1}}>{s.r.question}</div>
        ) : (
          <div style={{fontFamily: F.pixel, fontWeight: 700, fontSize: big * 0.8, color: C.ink, lineHeight: 1.05, textShadow: `${PX / 2}px ${PX / 2}px 0 ${C.gold}`}}>{s.r.question}</div>
        )}
        {s.r.target ? (
          <div style={{fontFamily: F.pixel, fontWeight: 700, fontSize: big, color: C.red, lineHeight: 1.05, textShadow: `${PX / 2}px ${PX / 2}px 0 ${C.ink}`, opacity: blink}}>{s.r.target}?</div>
        ) : null}
      </div>
    </PixBox>
  );
};

const ArcadeButton: React.FC<{label: string; col: string; w: number; state: 'idle' | 'win' | 'lose'; tag?: string; font?: number}> = ({label, col, w, state, tag, font = 40}) => (
  <PixBox bg={state === 'win' ? C.gold : state === 'lose' ? '#3A365C' : C.cream} edge={state === 'win' ? C.cream : C.ink} style={{width: w, height: 96, opacity: state === 'lose' ? 0.6 : 1}}>
    <div style={{height: '100%', display: 'flex', alignItems: 'center', gap: 18, padding: '0 22px'}}>
      {tag ? (
        <div style={{width: 58, height: 58, borderRadius: '50%', background: col, border: `${PX / 2}px solid ${C.ink}`, boxShadow: `inset 0 -6px 0 rgba(0,0,0,0.3)`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: F.pixel, fontWeight: 700, fontSize: 34, color: C.cream, flexShrink: 0}}>{tag}</div>
      ) : null}
      <div style={{fontFamily: F.pixel, fontWeight: 700, fontSize: font, color: state === 'lose' ? C.grey : C.ink, flex: 1, textAlign: tag ? 'left' : 'center'}}>{label}</div>
    </div>
  </PixBox>
);

const Banner: React.FC<{s: FrameState; w: number}> = ({s, w}) => {
  if (s.phase !== 'reveal') return null;
  const k = Math.round(s.reveal * 6) / 6;
  return (
    <div style={{transform: `scale(${0.6 + 0.4 * k})`, opacity: k}}>
      <PixBox bg={C.turq} edge={C.ink} style={{width: w}}>
        <div style={{padding: '14px 26px', textAlign: 'center'}}>
          <div style={{fontFamily: F.pixel, fontWeight: 700, fontSize: 64, color: C.ink, lineHeight: 1}}>CORRECT!</div>
          {s.r.fact ? <div style={{fontFamily: F.barlow, fontWeight: 800, fontSize: 36, color: C.ink, marginTop: 6}}>{s.r.fact}</div> : null}
        </div>
      </PixBox>
    </div>
  );
};

/** Level-Weltkarte: 5 Stationen EASY → LEGEND, aktuelle blinkt */
const LevelMap: React.FC<{s: FrameState; w: number}> = ({s, w}) => {
  const L = ['EASY', 'MEDIUM', 'HARD', 'EXPERT', 'LEGEND'];
  const cur = Math.max(0, L.indexOf(s.r.level));
  const step = (w - 120) / 4;
  return (
    <div style={{position: 'relative', width: w, height: 180}}>
      <div style={{position: 'absolute', left: 60, right: 60, top: 52, height: PX * 2, backgroundImage: `repeating-linear-gradient(90deg, ${C.grey} 0 ${PX * 2}px, transparent ${PX * 2}px ${PX * 4}px)`}} />
      <div style={{position: 'absolute', left: 60, top: 52, width: step * cur, height: PX * 2, background: C.gold}} />
      {L.map((l, i) => {
        const on = i === cur;
        const done = i < cur;
        return (
          <div key={l} style={{position: 'absolute', left: 60 + i * step - 60, top: 6, width: 120, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10}}>
            <div style={{width: 96, height: 96, background: done ? C.gold : on ? LEVEL_COL[l] : '#2E2A4E', border: `${PX / 2}px solid ${C.ink}`, clipPath: stepped(PX / 2), transform: `scale(${on ? 1 + 0.08 * Math.sin(s.frame / 5) : 1})`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: F.barlow, fontWeight: 800, fontSize: 50, color: C.ink}}>{done ? '★' : i + 1}</div>
            <div style={{fontFamily: F.pixel, fontWeight: 700, fontSize: 30, color: on ? C.cream : C.grey, whiteSpace: 'nowrap'}}>{l}</div>
          </div>
        );
      })}
    </div>
  );
};

const exitStyle = (s: FrameState): React.CSSProperties => ({
  // Arcade-Übergang: Bild zerfällt in Zeilen nach oben
  clipPath: s.exit > 0 ? `inset(0 0 ${Math.round(s.exit * 12) / 12 * 100}% 0)` : undefined,
});

// ============================ SHORT 1080×1920 ============================
export const Short: React.FC<{s: FrameState}> = ({s}) => {
  const duel = s.r.mode === 'duel';
  const rev = s.phase === 'reveal';
  const fw = duel ? 372 : 700;
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <PixelWorld w={1080} h={1920} frame={s.frame} level={s.r.level} />
      <AbsoluteFill style={exitStyle(s)}>
        {/* Logo + HUD */}
        <div style={{position: 'absolute', top: 60, left: 60}}>
          <Logo size={66} font={F.pixel} />
        </div>
        <div style={{position: 'absolute', top: 64, left: 520, display: 'flex', gap: 16}}>
          <Coin frame={s.frame} />
          <Coin frame={s.frame} ph={1.2} />
          <Coin frame={s.frame} ph={2.4} />
        </div>
        <div style={{position: 'absolute', top: 170, left: 60}}>
          <Hud s={s} scale={1} />
        </div>
        <div style={{position: 'absolute', top: 300, left: 60}}>
          <Question s={s} w={840} big={duel ? 118 : 96} />
        </div>
        {duel ? (
          <>
            <div style={{position: 'absolute', top: 640, left: 60, display: 'flex', gap: 36}}>
              {[0, 1].map((i) => (
                <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 26}}>
                  <FlagScreen s={s} code={s.r.flags[i]} w={fw} idx={i} win={rev && s.r.correct === i} lose={rev && s.r.correct !== i} />
                  <ArcadeButton label={i === 0 ? 'LEFT' : 'RIGHT'} col={i === 0 ? C.red : C.turq} w={300} state={rev ? (s.r.correct === i ? 'win' : 'lose') : 'idle'} font={46} />
                </div>
              ))}
            </div>
            <Burst s={s} cx={60 + (s.r.correct === 0 ? 0 : fw + 36) + fw / 2 + 24} cy={800} spread={330} />
          </>
        ) : (
          <>
            <div style={{position: 'absolute', top: 600, left: 60 + (840 - fw - 48) / 2}}>
              <FlagScreen s={s} code={s.r.flags[0]} w={fw} idx={0} win={rev} lose={false} />
            </div>
            <div style={{position: 'absolute', top: 1180, left: 60, width: 840, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24}}>
              {(s.r.options ?? []).map((o, i) => (
                <ArcadeButton key={i} tag={'ABCD'[i]} col={[C.red, C.turq, C.gold, '#B57BFF'][i]} label={o} w={408} font={o.length > 9 ? 32 : 40} state={rev ? (i === s.r.correct ? 'win' : 'lose') : 'idle'} />
              ))}
            </div>
            <Burst s={s} cx={480} cy={850} spread={360} />
          </>
        )}
        <div style={{position: 'absolute', top: duel ? 1160 : 1420, left: 60, width: 840}}>
          {rev ? <Banner s={s} w={840} /> : <SegCountdown s={s} w={840} />}
        </div>
        {duel ? (
          <div style={{position: 'absolute', top: 1340, left: 60}}>
            <LevelMap s={s} w={840} />
          </div>
        ) : null}
        {/* Deko unten (Safe-Zone: nur Grafik) */}
        <div style={{position: 'absolute', bottom: 120, left: 60, display: 'flex', alignItems: 'flex-end', gap: 30, opacity: 0.9}}>
          <Trophy u={10} />
          <div style={{fontFamily: F.pixel, fontWeight: 700, fontSize: 34, color: C.grey}}>KEEP TRACK OF YOUR SCORE</div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ============================ LONG 1920×1080 ============================
export const Long: React.FC<{s: FrameState}> = ({s}) => {
  const duel = s.r.mode === 'duel';
  const rev = s.phase === 'reveal';
  const fw = duel ? 520 : 640;
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <PixelWorld w={1920} h={1080} frame={s.frame} level={s.r.level} />
      {/* Spielautomat: Seitenwangen + Marquee + Bedienfeld */}
      <div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: 110, background: C.red, boxShadow: `inset -${PX * 2}px 0 0 #C23345`}} />
      <div style={{position: 'absolute', right: 0, top: 0, bottom: 0, width: 110, background: C.red, boxShadow: `inset ${PX * 2}px 0 0 #C23345`}} />
      <div style={{position: 'absolute', left: 110, right: 110, top: 0, height: 120, background: C.ink, borderBottom: `${PX}px solid ${C.gold}`, display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 40px'}}>
        <Logo size={70} font={F.pixel} />
        <Hud s={s} scale={0.85} />
        <div style={{display: 'flex', gap: 12}}>
          <Coin frame={s.frame} size={44} />
          <Coin frame={s.frame} size={44} ph={1.5} />
          <Trophy u={7} />
        </div>
      </div>
      <div style={{position: 'absolute', left: 110, right: 110, bottom: 0, height: 150, background: C.red, borderTop: `${PX}px solid ${C.ink}`, display: 'flex', alignItems: 'center', gap: 40, padding: '0 50px'}}>
        {/* Joystick */}
        <div style={{position: 'relative', width: 90, height: 110}}>
          <div style={{position: 'absolute', left: 38, top: 30, width: 14, height: 60, background: C.ink, transform: `rotate(${Math.sin(s.frame / 10) * 12}deg)`, transformOrigin: 'bottom'}} />
          <div style={{position: 'absolute', left: 22, top: 4, width: 46, height: 46, borderRadius: '50%', background: C.red, border: `5px solid ${C.ink}`, boxShadow: `inset -6px -6px 0 #B8283A`, transform: `translateX(${Math.sin(s.frame / 10) * 10}px)`}} />
          <div style={{position: 'absolute', left: 0, bottom: 0, width: 90, height: 24, background: C.ink, clipPath: stepped(4)}} />
        </div>
        {[C.gold, C.turq, C.cream].map((c, i) => (
          <div key={i} style={{width: 64, height: 40, borderRadius: '50%', background: c, border: `5px solid ${C.ink}`, boxShadow: `0 8px 0 ${C.ink}`, transform: `translateY(${rev && i === 0 ? 6 : 0}px)`}} />
        ))}
        <div style={{flex: 1, marginLeft: 30}}>{rev ? <Banner s={s} w={900} /> : <SegCountdown s={s} w={900} />}</div>
      </div>
      {/* Bildschirm */}
      <div style={{position: 'absolute', left: 150, right: 150, top: 150, bottom: 180}}>
        <div style={{position: 'absolute', left: 0, top: 0}}>
          <Question s={s} w={1620} big={duel ? 86 : 90} />
        </div>
        {duel ? (
          <div style={{position: 'absolute', top: duel ? 210 : 190, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 140}}>
            {[0, 1].map((i) => (
              <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 20}}>
                <FlagScreen s={s} code={s.r.flags[i]} w={fw * 0.82} idx={i} win={rev && s.r.correct === i} lose={rev && s.r.correct !== i} />
                <ArcadeButton label={i === 0 ? 'LEFT' : 'RIGHT'} col={i === 0 ? C.red : C.turq} w={260} state={rev ? (s.r.correct === i ? 'win' : 'lose') : 'idle'} />
              </div>
            ))}
            <div style={{position: 'absolute', left: '50%', top: 150, transform: 'translateX(-50%)', fontFamily: F.pixel, fontWeight: 700, fontSize: 90, color: C.gold, textShadow: `${PX}px ${PX}px 0 ${C.ink}`}}>VS</div>
          </div>
        ) : (
          <>
            <div style={{position: 'absolute', top: 190, left: 40}}>
              <FlagScreen s={s} code={s.r.flags[0]} w={fw} idx={0} win={rev} lose={false} />
            </div>
            <div style={{position: 'absolute', top: 190, left: 940, width: 680, display: 'flex', flexDirection: 'column', gap: 34}}>
              {(s.r.options ?? []).map((o, i) => (
                <ArcadeButton key={i} tag={'ABCD'[i]} col={[C.red, C.turq, C.gold, '#B57BFF'][i]} label={o} w={680} state={rev ? (i === s.r.correct ? 'win' : 'lose') : 'idle'} font={48} />
              ))}
            </div>
            <Burst s={s} cx={360} cy={420} spread={320} />
          </>
        )}
        {duel ? <Burst s={s} cx={s.r.correct === 0 ? 560 : 1060} cy={420} spread={300} /> : null}
      </div>
    </AbsoluteFill>
  );
};
