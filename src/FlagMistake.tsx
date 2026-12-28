// Format "Mistake or Rule?" (story.type "flagmistake") – die Länder-Bälle stehen im Mittelpunkt:
// Ein Ball zeichnet die Flagge eines anderen Balls und gibt an. Der andere reagiert, die Zuschauer tippen
// MISTAKE oder CORRECT, dann klärt der gezeichnete Ball selbst auf (wütend bei Fehler, zufrieden bei "Regel").
// Wendung: Manche "Fehler" sind echte Regeln. Sprechblasen statt Erzähler, jede Figur hat ihre eigene Stimme.
// Eigenes Design (Kanal-Navy, eigene Figuren aus FlagDuel), Flaggen: flag-icons (MIT) + flags/fake/*.svg (daraus
// abgeleitet, MIT). Klänge nur sfx/cc0/, Musik longv3/. Zeiten + Audio setzt autopilot/mistake_voice.py.
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont as loadInter} from '@remotion/google-fonts/Inter';
import {Ball, Stars, outline, type Mood} from './FlagDuel';

const FONT = loadInter('normal', {weights: ['800', '900'], subsets: ['latin', 'latin-ext']}).fontFamily;

type Mark = {x: number; y: number; r: number; realX?: number; realY?: number};
export type Line = {who: 'drawer' | 'owner'; text: string; audio?: string; start: number; end: number; mood?: Mood};
export type MistakeRound = {
  country: string;
  flag: string; // echte Flagge = Haut des gezeichneten Balls
  voice?: string; // Stimme des gezeichneten Balls
  drawn: string; // Pfad in public/
  verdict: 'mistake' | 'rule';
  marks?: Mark[];
  centerLine?: boolean;
  drawnLabel?: string;
  realLabel?: string;
  stamp?: string;
  say: {draw: string; react?: string; answer: string; after?: string};
  lines: Line[]; // vom Voice-Skript gefüllt
  start: number;
  drawEnd: number;
  reveal: number;
  end: number;
};
export type FlagMistakeStory = {
  id: string;
  type: 'flagmistake';
  title: string;
  drawer: {flag: string; name: string; voice?: string};
  music?: string;
  musicVolume?: number;
  rounds: MistakeRound[];
  outro?: {text: string; sub?: string};
  durationInSeconds: number;
  brand?: string;
};

const C = {ink: '#0B1226', navy: '#14204A', navy2: '#24366E', paper: '#F7F2E6', gold: '#F2B84B', red: '#E5384F', green: '#29A35A', blue: '#2D6CDF'};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ease = Easing.bezier(0.45, 0, 0.55, 1);
const STRIPS = 7;
const BALL_X = [275, 805];
const BALL_Y = 1500; // Mitte der Bälle

const Pencil: React.FC<{x: number; y: number; wob: number}> = ({x, y, wob}) => (
  <svg width={220} height={220} viewBox="0 0 260 260" style={{position: 'absolute', left: x, top: y - 220, overflow: 'visible', transform: `rotate(${wob}deg)`, transformOrigin: '0px 220px', filter: 'drop-shadow(6px 8px 0 rgba(0,0,0,0.3))'}}>
    <g transform="translate(0 260) rotate(-45)">
      <polygon points="0,0 34,-12 34,12" fill="#F1C89A" stroke={C.ink} strokeWidth={5} strokeLinejoin="round" />
      <polygon points="0,0 12,-4 12,4" fill={C.ink} />
      <rect x={34} y={-14} width={190} height={28} fill="#FFC531" stroke={C.ink} strokeWidth={5} />
      <line x1={34} y1={-4} x2={224} y2={-4} stroke="#E0A21A" strokeWidth={5} />
      <rect x={224} y={-14} width={20} height={28} fill="#B9BEC9" stroke={C.ink} strokeWidth={5} />
      <rect x={244} y={-14} width={30} height={28} rx={8} fill="#F48FA8" stroke={C.ink} strokeWidth={5} />
    </g>
  </svg>
);

const DrawnFlag: React.FC<{src: string; w: number; h: number; p: number}> = ({src, w, h, p}) => {
  const sh = h / STRIPS;
  return (
    <>
      {Array.from({length: STRIPS}).map((_, i) => {
        const f = Math.max(0, Math.min(1, p * STRIPS - i));
        if (f <= 0) return null;
        const rtl = i % 2 === 1;
        return (
          <div key={i} style={{position: 'absolute', top: i * sh, height: sh + 1, width: w * f, left: rtl ? w * (1 - f) : 0, overflow: 'hidden'}}>
            <Img src={staticFile(src)} style={{position: 'absolute', top: -i * sh, left: rtl ? -w * (1 - f) : 0, width: w, height: h, objectFit: 'fill'}} />
          </div>
        );
      })}
    </>
  );
};
const tipPos = (w: number, h: number, p: number): [number, number] => {
  const sh = h / STRIPS;
  const i = Math.min(STRIPS - 1, Math.floor(p * STRIPS));
  const f = Math.max(0, Math.min(1, p * STRIPS - i));
  return [i % 2 === 1 ? w * (1 - f) : w * f, i * sh + sh * 0.6];
};

const Tag: React.FC<{text: string; color: string; size?: number}> = ({text, color, size = 32}) => (
  <div style={{fontFamily: FONT, fontWeight: 900, fontSize: size, color: '#fff', background: color, padding: '4px 18px', borderRadius: 12, border: `4px solid ${C.ink}`, whiteSpace: 'nowrap'}}>{text}</div>
);

// Sprechblase: Wörter erscheinen mit dem Ton, Spitze zeigt auf den Sprecher
const Bubble: React.FC<{line: Line; side: 0 | 1; t: number; fps: number; frame: number}> = ({line, side, t, fps, frame}) => {
  const ws = line.text.split(' ');
  const dur = Math.max(0.3, line.end - line.start);
  const shown = Math.max(1, Math.ceil(interpolate(t, [line.start, line.start + dur * 0.9], [0, ws.length], clamp)));
  const pop = spring({frame: frame - Math.round(line.start * fps), fps, config: {damping: 12, stiffness: 180}});
  const angry = line.mood === 'angry';
  const tipX = side === 0 ? 170 : 610;
  return (
    <div style={{position: 'absolute', left: 60, right: 60, bottom: 1920 - (BALL_Y - 225), display: 'flex', justifyContent: side === 0 ? 'flex-start' : 'flex-end', transform: `scale(${0.7 + 0.3 * pop})`, transformOrigin: `${tipX}px 100%`}}>
      <div style={{position: 'relative', maxWidth: 840, background: angry ? '#FFE3E6' : '#fff', border: `7px solid ${C.ink}`, borderRadius: 40, padding: '20px 34px', boxShadow: '0 10px 0 rgba(0,0,0,0.3)', fontFamily: FONT, fontWeight: 900, fontSize: 64, lineHeight: 1.08, color: C.ink, textAlign: 'center'}}>
        {ws.map((w, i) => (
          <span key={i} style={{opacity: i < shown ? 1 : 0}}>{w}{i < ws.length - 1 ? ' ' : ''}</span>
        ))}
        <svg width={70} height={60} style={{position: 'absolute', bottom: -52, [side === 0 ? 'left' : 'right']: 70, overflow: 'visible'}}>
          <polygon points={side === 0 ? '0,0 56,0 14,56' : '14,0 70,0 56,56'} fill={angry ? '#FFE3E6' : '#fff'} stroke={C.ink} strokeWidth={7} strokeLinejoin="round" />
          <rect x={side === 0 ? 4 : 18} y={-8} width={48} height={12} fill={angry ? '#FFE3E6' : '#fff'} />
        </svg>
      </div>
    </div>
  );
};

export const FlagMistake: React.FC<FlagMistakeStory> = (story) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const rounds = story.rounds;
  let idx = rounds.findIndex((r) => t < r.end);
  if (idx === -1) idx = rounds.length - 1;
  const r = rounds[idx];
  const last = idx === rounds.length - 1;
  const lastEnd = rounds[rounds.length - 1].end;
  const outroOn = !!story.outro && t >= lastEnd;

  const p = interpolate(t, [r.start + 0.2, r.drawEnd], [0, 1], clamp);
  const drawing = t < r.drawEnd;
  const thinking = t >= r.drawEnd && t < r.reveal && !r.lines.some((l) => l.who === 'owner' && t >= l.start && t < l.end && l.start < r.reveal);
  const inThink = t >= r.drawEnd && t < r.reveal;
  const revealed = t >= r.reveal;
  const k = revealed ? interpolate(t, [r.reveal, r.reveal + 0.5], [0, 1], {...clamp, easing: ease}) : 0;
  const roundIn = spring({frame: frame - Math.round(r.start * fps), fps, config: {damping: 14}});
  const thinkStart = Math.max(r.drawEnd, ...r.lines.filter((l) => l.start < r.reveal && l.who === 'owner').map((l) => l.end));
  const timeLeft = inThink ? interpolate(t, [thinkStart, r.reveal], [1, 0], clamp) : 0;
  const ok = r.verdict === 'rule';

  // Flaggen: groß auf der Staffelei → nach Auflösung nebeneinander (gezeichnet | echt)
  const BIG = {w: 800, h: 600, x: 140, y: 290};
  const SM = {w: 480, h: 360, y: 400};
  const dw = BIG.w + (SM.w - BIG.w) * k;
  const dh = BIG.h + (SM.h - BIG.h) * k;
  const dx = BIG.x + (30 - BIG.x) * k;
  const dy = BIG.y + (SM.y - BIG.y) * k;
  const [px, py] = tipPos(dw - 16, dh - 16, p);
  const wob = Math.sin(t * 30) * 4;

  const line = r.lines.find((l) => t >= l.start && t < l.end + 0.35);
  const talking = (who: 'drawer' | 'owner') => !!line && line.who === who && t < line.end;
  const ownerLine = r.lines.filter((l) => l.who === 'owner' && t >= l.start).pop();
  const drawerLine = r.lines.filter((l) => l.who === 'drawer' && t >= l.start).pop();
  const ownerMood: Mood = ownerLine?.mood ?? 'calm';
  const drawerMood: Mood = revealed && drawerLine && drawerLine.start >= r.reveal ? drawerLine.mood ?? 'sad' : revealed ? (ok ? 'happy' : 'sad') : 'happy';

  const marks = (fw: number, fh: number, col: string, delay: number, real = false) =>
    (r.marks ?? []).map((m0, i) => {
      const m = real ? {...m0, x: m0.realX ?? m0.x, y: m0.realY ?? m0.y} : m0;
      const a = revealed ? interpolate(t, [r.reveal + delay + i * 0.25, r.reveal + delay + i * 0.25 + 0.35], [0, 1], clamp) : 0;
      if (a <= 0) return null;
      const R = m.r * fw;
      const circ = 2 * Math.PI * R;
      const cx = m.x * fw;
      const cy = m.y * fh;
      return (
        <svg key={i} width={fw} height={fh} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
          <circle cx={cx} cy={cy} r={R} fill="none" stroke={C.ink} strokeWidth={14} strokeDasharray={circ} strokeDashoffset={circ * (1 - a)} transform={`rotate(-90 ${cx} ${cy})`} />
          <circle cx={cx} cy={cy} r={R} fill="none" stroke={col} strokeWidth={8} strokeDasharray={circ} strokeDashoffset={circ * (1 - a)} transform={`rotate(-90 ${cx} ${cy})`} />
          {a >= 1 ? (
            <g>
              <circle cx={cx + R * 0.72} cy={cy - R * 0.72} r={20} fill={col} stroke="#fff" strokeWidth={4} />
              <text x={cx + R * 0.72} y={cy - R * 0.72 + 9} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={24} fill="#fff">{i + 1}</text>
            </g>
          ) : null}
        </svg>
      );
    });
  const center = (w: number) => (r.centerLine && revealed ? <div style={{position: 'absolute', left: w / 2 - 3, top: 0, bottom: 0, borderLeft: '6px dashed #fff', opacity: k}} /> : null);

  // Bälle: groß, sprechen, hüpfen; der gezeichnete Ball schüttelt sich bei einem Fehler
  const ballTop = (i: number) => {
    const who = i === 0 ? 'drawer' : 'owner';
    const talk = talking(who) ? Math.abs(Math.sin(t * 9)) * 26 : Math.sin(t * 2 + i) * 6;
    return BALL_Y - talk;
  };
  const shake = !ok && revealed ? Math.sin((t - r.reveal) * 40) * 14 * Math.max(0, 1 - (t - r.reveal) * 1.2) : 0;
  const ownerIn = spring({frame: frame - Math.round(r.start * fps), fps, config: {damping: 13}});

  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navy} 0%, ${C.navy2} 100%)`, overflow: 'hidden'}}>
      <div style={{position: 'absolute', inset: 0, opacity: 0.45}}>
        <Stars />
      </div>
      {/* Boden */}
      <div style={{position: 'absolute', left: -40, right: -40, top: BALL_Y + 170, height: 400, background: '#1A2A57', borderTop: `8px solid ${C.ink}`, borderRadius: '50% 50% 0 0 / 40px 40px 0 0'}} />
      {/* Kopfzeile */}
      <div style={{position: 'absolute', top: 92, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 76, lineHeight: 1, textShadow: outline(C.ink, 7)}}>
        {revealed ? (
          <span style={{color: ok ? '#6BE39A' : '#FF6B7E'}}>{r.stamp ?? (ok ? 'NOT A MISTAKE!' : 'MISTAKE!')}</span>
        ) : (
          <span style={{color: '#fff'}}>
            MISTAKE <span style={{color: C.gold}}>OR RULE?</span>
          </span>
        )}
      </div>
      <div style={{position: 'absolute', top: 186, left: 0, right: 0, display: 'flex', justifyContent: 'center', transform: `scale(${0.8 + 0.2 * roundIn})`}}>
        <Tag text={last ? 'LAST ONE' : `${idx + 1}/${rounds.length}`} color={last ? C.red : C.blue} size={34} />
      </div>

      {/* gezeichnete Flagge */}
      <div style={{position: 'absolute', left: dx, top: dy, width: dw, height: dh}}>
        {revealed ? (
          <div style={{position: 'absolute', left: -6, top: -56, opacity: k}}>
            <Tag text={r.drawnLabel ?? `${story.drawer.name}'S`} color={ok ? C.green : C.red} />
          </div>
        ) : null}
        <div style={{position: 'absolute', inset: 0, borderRadius: 14, background: C.paper, border: `8px solid ${C.ink}`, boxShadow: '0 14px 0 rgba(0,0,0,0.35)', overflow: 'hidden'}}>
          <DrawnFlag src={r.drawn} w={dw - 16} h={dh - 16} p={p} />
          {p < 1 ? <div style={{position: 'absolute', inset: 0, background: 'repeating-linear-gradient(0deg, rgba(45,108,223,0.10) 0 2px, transparent 2px 46px)'}} /> : null}
        </div>
        <div style={{position: 'absolute', left: 8, top: 8, width: dw - 16, height: dh - 16}}>
          {marks(dw - 16, dh - 16, ok ? C.green : C.red, 0.15)}
          {center(dw - 16)}
        </div>
        {drawing && p > 0 && p < 1 ? <Pencil x={8 + px} y={8 + py} wob={wob} /> : null}
      </div>

      {/* echte Flagge */}
      {revealed ? (
        <div style={{position: 'absolute', left: 570, top: SM.y + (1 - k) * 160, width: SM.w, height: SM.h, opacity: k}}>
          <div style={{position: 'absolute', left: -6, top: -56}}>
            <Tag text={r.realLabel ?? 'REAL'} color={C.green} />
          </div>
          <div style={{position: 'absolute', inset: 0, borderRadius: 14, border: `8px solid ${C.ink}`, boxShadow: '0 14px 0 rgba(0,0,0,0.35)', overflow: 'hidden', background: '#fff'}}>
            <Img src={staticFile(`flags/${r.flag}.svg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill'}} />
          </div>
          <div style={{position: 'absolute', left: 8, top: 8, width: SM.w - 16, height: SM.h - 16}}>
            {marks(SM.w - 16, SM.h - 16, C.green, 0.35, true)}
            {center(SM.w - 16)}
          </div>
        </div>
      ) : null}

      {/* Rate-Moment */}
      {thinking ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: 960, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 24}}>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 56, color: '#fff', textShadow: outline(C.ink, 6)}}>WHAT DO YOU SAY?</div>
          <div style={{display: 'flex', gap: 40}}>
            <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 60, color: '#fff', background: C.red, padding: '12px 40px', borderRadius: 24, border: '6px solid #fff', transform: `rotate(-3deg) scale(${1 + 0.04 * Math.sin(t * 8)})`}}>MISTAKE</div>
            <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 60, color: '#fff', background: C.green, padding: '12px 40px', borderRadius: 24, border: '6px solid #fff', transform: `rotate(3deg) scale(${1 + 0.04 * Math.sin(t * 8 + 1.5)})`}}>CORRECT</div>
          </div>
          <div style={{width: 760, height: 24, borderRadius: 12, background: 'rgba(255,255,255,0.25)', border: `4px solid ${C.ink}`, overflow: 'hidden'}}>
            <div style={{width: `${timeLeft * 100}%`, height: '100%', background: timeLeft < 0.3 ? C.red : C.gold}} />
          </div>
        </div>
      ) : null}

      {/* Sprechblase */}
      {line && !outroOn ? <Bubble line={line} side={line.who === 'drawer' ? 0 : 1} t={t} fps={fps} frame={frame} /> : null}

      {/* Bälle */}
      <div style={{position: 'absolute', left: BALL_X[0] - 200, top: ballTop(0) - 200, width: 400, height: 400, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'scale(1.02)'}}>
        <Ball flag={story.drawer.flag} mood={drawerMood} facing={1} id="drawer" />
      </div>
      <div style={{position: 'absolute', left: BALL_X[1] - 200 + shake + (1 - ownerIn) * 500, top: ballTop(1) - 200, width: 400, height: 400, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'scale(1.02)'}}>
        <Ball flag={r.flag} mood={ownerMood} facing={-1} id={`owner-${idx}`} />
      </div>
      <div style={{position: 'absolute', left: BALL_X[0] - 150, width: 300, top: BALL_Y + 215, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 38, color: '#fff', textShadow: outline(C.ink, 4)}}>{story.drawer.name}</div>
      <div style={{position: 'absolute', left: BALL_X[1] - 170, width: 340, top: BALL_Y + 215, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 38, color: '#fff', textShadow: outline(C.ink, 4)}}>{r.country}</div>

      {outroOn && story.outro ? (
        <AbsoluteFill style={{background: 'rgba(11,18,38,0.86)', alignItems: 'center', justifyContent: 'center', gap: 30}}>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 100, color: C.gold, textShadow: outline(C.ink, 7), textAlign: 'center', padding: '0 60px', transform: `scale(${spring({frame: frame - Math.round(lastEnd * fps), fps, config: {damping: 12}})})`}}>{story.outro.text}</div>
          {story.outro.sub ? <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 56, color: '#fff', textShadow: outline(C.ink, 5)}}>{story.outro.sub}</div> : null}
        </AbsoluteFill>
      ) : null}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 40, textAlign: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 32, color: 'rgba(255,255,255,0.7)'}}>{story.brand ?? 'COULD YOU PASS?'}</div>

      {/* Ton */}
      {story.music ? <Audio src={staticFile(story.music)} volume={story.musicVolume ?? 0.08} loop /> : null}
      {rounds.map((x, i) => {
        const ts = Math.max(x.drawEnd, ...x.lines.filter((l) => l.start < x.reveal && l.who === 'owner').map((l) => l.end));
        return (
          <React.Fragment key={i}>
            {i > 0 ? (
              <Sequence from={Math.round(Math.max(0, x.start - 0.15) * fps)} durationInFrames={fps}>
                <Audio src={staticFile('sfx/cc0/whoosh-2.wav')} volume={0.3} />
              </Sequence>
            ) : null}
            {ts < x.reveal ? (
              <Sequence from={Math.round(ts * fps)} durationInFrames={Math.max(1, Math.round((x.reveal - ts) * fps))}>
                <Audio src={staticFile('sfx/cc0/tick-2.wav')} volume={0.45} loop />
              </Sequence>
            ) : null}
            <Sequence from={Math.round(x.reveal * fps)} durationInFrames={2 * fps}>
              <Audio src={staticFile(x.verdict === 'rule' ? 'sfx/cc0/correct-1.wav' : 'sfx/cc0/pop-2.wav')} volume={0.6} />
            </Sequence>
            {x.lines.map((l, j) =>
              l.audio ? (
                <Sequence key={j} from={Math.round(l.start * fps)}>
                  <Audio src={staticFile(l.audio)} />
                </Sequence>
              ) : null,
            )}
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};
