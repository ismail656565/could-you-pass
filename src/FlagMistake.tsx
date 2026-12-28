// Format "Mistake or Rule?" (story.type "flagmistake") – ein Länder-Ball zeichnet eine Flagge mit dem Stift.
// Zuschauer entscheiden: Fehler oder korrekt? Danach kommt die echte Flagge daneben: Fehler werden eingekreist,
// oder die Wendung: Es ist gar kein Fehler, sondern eine echte Regel (z. B. Philippinen im Krieg).
// Eigenes Design (Kanal-Navy, eigene Figuren aus FlagDuel), Flaggen: flag-icons (MIT) + flags/fake/*.svg (daraus
// abgeleitet, MIT). Klänge nur sfx/cc0/, Musik longv3/. Zeiten + Audio setzt autopilot/mistake_voice.py.
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont as loadInter} from '@remotion/google-fonts/Inter';
import {Ball, Stars, outline, type Mood} from './FlagDuel';

const FONT = loadInter('normal', {weights: ['800', '900'], subsets: ['latin', 'latin-ext']}).fontFamily;

type Mark = {x: number; y: number; r: number; realX?: number; realY?: number}; // relativ zur Flagge (r in Flaggenbreiten); realX/Y = andere Stelle auf der echten Flagge
export type MistakeRound = {
  country: string; // Name, z. B. "SOUTH KOREA"
  flag: string; // echte Flagge (public/flags/<flag>.svg) – auch der Ball
  drawn: string; // gezeichnete Version (Pfad in public/, z. B. flags/fake/kr-mirrored.svg)
  verdict: 'mistake' | 'rule';
  marks?: Mark[]; // Kreise um die Fehler
  centerLine?: boolean; // gestrichelte Mittellinie auf beiden Flaggen (zeigt Verschiebungen)
  drawnLabel?: string; // Schild über der gezeichneten Flagge nach Auflösung (Standard "DRAWN")
  realLabel?: string; // Schild über der echten Flagge (Standard "REAL")
  stamp?: string; // großer Stempel bei der Auflösung, z. B. "MISTAKE!" / "IT'S THE LAW!"
  lines: {q: string; a: string};
  qAudio?: string;
  aAudio?: string;
  start: number;
  drawEnd: number;
  reveal: number;
  aStart: number;
  end: number;
};
export type FlagMistakeStory = {
  id: string;
  type: 'flagmistake';
  title: string;
  header?: string;
  drawer: {flag: string; name: string};
  music?: string;
  musicVolume?: number;
  rounds: MistakeRound[];
  captions: {w: string; s: number; e: number}[];
  outro?: {text: string; sub?: string};
  durationInSeconds: number;
  brand?: string;
};

const C = {ink: '#0B1226', navy: '#14204A', navy2: '#24366E', paper: '#F7F2E6', gold: '#F2B84B', red: '#E5384F', green: '#29A35A', blue: '#2D6CDF'};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ease = Easing.bezier(0.45, 0, 0.55, 1);
const STRIPS = 7;

// Bleistift (eigene Zeichnung), Spitze bei (0,0)
const Pencil: React.FC<{x: number; y: number; wob: number}> = ({x, y, wob}) => (
  <svg width={260} height={260} viewBox="0 0 260 260" style={{position: 'absolute', left: x, top: y - 260, overflow: 'visible', transform: `rotate(${wob}deg)`, transformOrigin: '0px 260px', filter: 'drop-shadow(6px 8px 0 rgba(0,0,0,0.3))'}}>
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

// Flagge, die zeilenweise "gezeichnet" wird (Schlangenlinie), p = 0..1
const DrawnFlag: React.FC<{src: string; w: number; h: number; p: number; onTip?: (x: number, y: number) => void}> = ({src, w, h, p}) => {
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
  const x = i % 2 === 1 ? w * (1 - f) : w * f;
  return [x, i * sh + sh * 0.6];
};

const Tag: React.FC<{text: string; color: string}> = ({text, color}) => (
  <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 34, color: '#fff', background: color, padding: '4px 20px', borderRadius: 12, border: `4px solid ${C.ink}`}}>{text}</div>
);

export const FlagMistake: React.FC<FlagMistakeStory> = (story) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const rounds = story.rounds;
  let idx = rounds.findIndex((r) => t < r.end);
  if (idx === -1) idx = rounds.length - 1;
  const r = rounds[idx];
  const last = idx === rounds.length - 1;
  const outroOn = story.outro && t >= rounds[rounds.length - 1].end;

  const p = interpolate(t, [r.start + 0.25, r.drawEnd], [0, 1], clamp);
  const drawing = t < r.drawEnd;
  const thinking = t >= r.drawEnd && t < r.reveal;
  const revealed = t >= r.reveal;
  const k = revealed ? interpolate(t, [r.reveal, r.reveal + 0.5], [0, 1], {...clamp, easing: ease}) : 0;
  const pop = revealed ? spring({frame: frame - Math.round(r.reveal * fps), fps, config: {damping: 11}}) : 0;
  const roundIn = spring({frame: frame - Math.round(r.start * fps), fps, config: {damping: 14}});
  const timeLeft = thinking ? interpolate(t, [r.drawEnd, r.reveal], [1, 0], clamp) : 0;

  // Flaggen-Rahmen: groß in der Mitte → nach der Auflösung oben (gezeichnet) + unten (echt)
  const BIG = {w: 900, h: 675, x: 90, y: 370}; // 4:3 wie flag-icons
  const SMALL = {w: 600, h: 450, x: 240};
  const dw = BIG.w + (SMALL.w - BIG.w) * k;
  const dh = BIG.h + (SMALL.h - BIG.h) * k;
  const dx = BIG.x + (SMALL.x - BIG.x) * k;
  const dy = BIG.y + (330 - BIG.y) * k;
  const ry = 860;
  const [px, py] = tipPos(dw, dh, p);
  const wob = Math.sin(t * 30) * 4;
  const ok = r.verdict === 'rule';
  const markCol = ok ? C.green : C.red;
  const cap = story.captions.find((c) => t >= c.s && t < c.e + 0.08);

  const drawerMood: Mood = revealed ? (ok ? 'happy' : 'sad') : 'calm';
  const ownerMood: Mood = revealed ? (ok ? 'happy' : 'angry') : thinking ? 'calm' : 'calm';
  const bob = (i: number) => Math.sin(t * 2.2 + i) * 6 + (drawing && i === 0 ? Math.abs(Math.sin(t * 9)) * 10 : 0);

  const marks = (fw: number, fh: number, col: string, delay: number, real = false) =>
    (r.marks ?? []).map((m0, i) => {
      const m = real ? {...m0, x: m0.realX ?? m0.x, y: m0.realY ?? m0.y} : m0;
      const a = revealed ? interpolate(t, [r.reveal + delay + i * 0.25, r.reveal + delay + i * 0.25 + 0.35], [0, 1], clamp) : 0;
      if (a <= 0) return null;
      const R = m.r * fw;
      const circ = 2 * Math.PI * R;
      return (
        <svg key={i} width={fw} height={fh} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
          <circle cx={m.x * fw} cy={m.y * fh} r={R} fill="none" stroke={C.ink} strokeWidth={16} strokeDasharray={circ} strokeDashoffset={circ * (1 - a)} transform={`rotate(-90 ${m.x * fw} ${m.y * fh})`} />
          <circle cx={m.x * fw} cy={m.y * fh} r={R} fill="none" stroke={col} strokeWidth={9} strokeDasharray={circ} strokeDashoffset={circ * (1 - a)} transform={`rotate(-90 ${m.x * fw} ${m.y * fh})`} />
          {a >= 1 ? (
            <g>
              <circle cx={m.x * fw + R * 0.72} cy={m.y * fh - R * 0.72} r={24} fill={col} stroke="#fff" strokeWidth={4} />
              <text x={m.x * fw + R * 0.72} y={m.y * fh - R * 0.72 + 10} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={28} fill="#fff">{i + 1}</text>
            </g>
          ) : null}
        </svg>
      );
    });

  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navy} 0%, ${C.navy2} 100%)`, overflow: 'hidden'}}>
      <div style={{position: 'absolute', inset: 0, opacity: 0.5}}>
        <Stars />
      </div>
      {/* Kopfzeile */}
      <div style={{position: 'absolute', top: 92, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 82, color: '#fff', textShadow: outline(C.ink, 7), lineHeight: 1}}>
        {revealed ? (
          <span style={{color: ok ? '#6BE39A' : '#FF6B7E'}}>{r.stamp ?? (ok ? 'NOT A MISTAKE!' : 'MISTAKE!')}</span>
        ) : (
          <>
            {story.header ?? 'MISTAKE'} <span style={{color: C.gold}}>OR RULE?</span>
          </>
        )}
      </div>
      <div style={{position: 'absolute', top: 196, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 18, alignItems: 'center', transform: `scale(${0.8 + 0.2 * roundIn})`}}>
        <Tag text={last ? 'LAST ONE' : `${idx + 1}/${rounds.length}`} color={last ? C.red : C.blue} />
        <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 48, color: C.gold, textShadow: outline(C.ink, 5)}}>{story.drawer.name} DRAWS {r.country}</div>
      </div>

      {/* gezeichnete Flagge */}
      <div style={{position: 'absolute', left: dx, top: dy, width: dw, height: dh}}>
        {revealed ? (
          <div style={{position: 'absolute', left: -6, top: -58, opacity: k}}>
            <Tag text={r.drawnLabel ?? 'DRAWN'} color={ok ? C.green : C.red} />
          </div>
        ) : null}
        <div style={{position: 'absolute', inset: 0, borderRadius: 14, background: C.paper, border: `8px solid ${C.ink}`, boxShadow: '0 16px 0 rgba(0,0,0,0.35)', overflow: 'hidden'}}>
          <DrawnFlag src={r.drawn} w={dw - 16} h={dh - 16} p={p} />
          {/* Papierlinien, solange noch gezeichnet wird */}
          {p < 1 ? <div style={{position: 'absolute', inset: 0, background: 'repeating-linear-gradient(0deg, rgba(45,108,223,0.10) 0 2px, transparent 2px 46px)'}} /> : null}
        </div>
        <div style={{position: 'absolute', left: 8, top: 8, width: dw - 16, height: dh - 16}}>{marks(dw - 16, dh - 16, markCol, 0.15)}{r.centerLine && revealed ? <div style={{position: 'absolute', left: (dw - 16) / 2 - 3, top: 0, bottom: 0, borderLeft: '6px dashed #fff', opacity: k}} /> : null}</div>
        {drawing && p > 0 && p < 1 ? <Pencil x={8 + px} y={8 + py} wob={wob} /> : null}
      </div>

      {/* echte Flagge (nach Auflösung) */}
      {revealed ? (
        <div style={{position: 'absolute', left: SMALL.x, top: ry + (1 - k) * 260, width: SMALL.w, height: SMALL.h, opacity: k}}>
          <div style={{position: 'absolute', left: -6, top: -58}}>
            <Tag text={r.realLabel ?? 'REAL'} color={C.green} />
          </div>
          <div style={{position: 'absolute', inset: 0, borderRadius: 14, border: `8px solid ${C.ink}`, boxShadow: '0 16px 0 rgba(0,0,0,0.35)', overflow: 'hidden', background: '#fff'}}>
            <Img src={staticFile(`flags/${r.flag}.svg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill'}} />
          </div>
          <div style={{position: 'absolute', left: 8, top: 8, width: SMALL.w - 16, height: SMALL.h - 16}}>{marks(SMALL.w - 16, SMALL.h - 16, C.green, 0.35, true)}{r.centerLine ? <div style={{position: 'absolute', left: (SMALL.w - 16) / 2 - 3, top: 0, bottom: 0, borderLeft: '6px dashed #fff', opacity: k}} /> : null}</div>
        </div>
      ) : null}

      {/* Rate-Moment: zwei Antworten + Zeitbalken */}
      {thinking ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: 1090, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 26}}>
          <div style={{display: 'flex', gap: 40}}>
            <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 60, color: '#fff', background: C.red, padding: '12px 40px', borderRadius: 24, border: '6px solid #fff', transform: `rotate(-3deg) scale(${1 + 0.04 * Math.sin(t * 8)})`}}>MISTAKE</div>
            <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 60, color: '#fff', background: C.green, padding: '12px 40px', borderRadius: 24, border: '6px solid #fff', transform: `rotate(3deg) scale(${1 + 0.04 * Math.sin(t * 8 + 1.5)})`}}>CORRECT</div>
          </div>
          <div style={{width: 760, height: 26, borderRadius: 13, background: 'rgba(255,255,255,0.25)', border: `4px solid ${C.ink}`, overflow: 'hidden'}}>
            <div style={{width: `${timeLeft * 100}%`, height: '100%', background: timeLeft < 0.3 ? C.red : C.gold}} />
          </div>
        </div>
      ) : null}

      {/* 1-Wort-Untertitel */}
      {cap && !outroOn && !thinking ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: revealed ? 1345 : 1110, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 104, color: '#fff', textShadow: outline(C.ink, 9), transform: `scale(${interpolate(t, [cap.s, cap.s + 0.08], [0.85, 1], clamp)})`}}>
          {cap.w.replace(/[.,!?]+$/, '').toUpperCase()}
        </div>
      ) : null}

      {/* Bälle: Zeichner links, Land rechts */}
      {[
        {flag: story.drawer.flag, mood: drawerMood, x: 260, facing: 1 as const},
        {flag: r.flag, mood: ownerMood, x: 820, facing: -1 as const},
      ].map((b, i) => (
        <div key={i} style={{position: 'absolute', left: b.x - 150, top: 1540 - bob(i) - (i === 1 && revealed && !ok ? Math.abs(Math.sin((t - r.reveal) * 14)) * 18 * Math.max(0, 1 - (t - r.reveal)) : 0), width: 300, height: 300, display: 'flex', justifyContent: 'center', alignItems: 'center', transform: 'scale(0.78)'}}>
          <Ball flag={b.flag} mood={b.mood} facing={b.facing} id={`b${i}-${idx}`} />
        </div>
      ))}

      {/* Abspann */}
      {outroOn && story.outro ? (
        <AbsoluteFill style={{background: 'rgba(11,18,38,0.86)', alignItems: 'center', justifyContent: 'center', gap: 30}}>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 100, color: C.gold, textShadow: outline(C.ink, 7), textAlign: 'center', padding: '0 60px', transform: `scale(${spring({frame: frame - Math.round(rounds[rounds.length - 1].end * fps), fps, config: {damping: 12}})})`}}>{story.outro.text}</div>
          {story.outro.sub ? <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 56, color: '#fff', textShadow: outline(C.ink, 5)}}>{story.outro.sub}</div> : null}
        </AbsoluteFill>
      ) : null}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 60, textAlign: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 34, color: 'rgba(255,255,255,0.7)'}}>{story.brand ?? 'COULD YOU PASS?'}</div>

      {/* Ton */}
      {story.music ? <Audio src={staticFile(story.music)} volume={story.musicVolume ?? 0.08} loop /> : null}
      {rounds.map((x, i) => (
        <React.Fragment key={i}>
          {i > 0 ? (
            <Sequence from={Math.round(Math.max(0, x.start - 0.15) * fps)} durationInFrames={fps}>
              <Audio src={staticFile('sfx/cc0/whoosh-2.wav')} volume={0.3} />
            </Sequence>
          ) : null}
          {x.qAudio ? (
            <Sequence from={Math.round(x.start * fps)}>
              <Audio src={staticFile(x.qAudio)} />
            </Sequence>
          ) : null}
          <Sequence from={Math.round(x.drawEnd * fps)} durationInFrames={Math.max(1, Math.round((x.reveal - x.drawEnd) * fps))}>
            <Audio src={staticFile('sfx/cc0/tick-2.wav')} volume={0.45} loop />
          </Sequence>
          <Sequence from={Math.round(x.reveal * fps)} durationInFrames={2 * fps}>
            <Audio src={staticFile(x.verdict === 'rule' ? 'sfx/cc0/correct-1.wav' : 'sfx/cc0/pop-2.wav')} volume={0.6} />
          </Sequence>
          {x.aAudio ? (
            <Sequence from={Math.round(x.aStart * fps)}>
              <Audio src={staticFile(x.aAudio)} />
            </Sequence>
          ) : null}
        </React.Fragment>
      ))}
    </AbsoluteFill>
  );
};
