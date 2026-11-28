// PERCEPT LAB – interaktive Wahrnehmungs-Shorts (Kreidetafel-Look, 1080×1920).
// Entwurf von Gemini, angepasst: Segmentzeiten kommen als Props (perceptlab/tts_mix.py → ep_<id>_props.json).
import React from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

// Kreide-Handschrift aus dem Repo (public/fonts, OFL) – kein Google-Fonts-Abruf beim Rendern
const fontFamily = 'PerceptChalk';
if (typeof document !== 'undefined' && typeof FontFace !== 'undefined') {
  const handle = delayRender('Percept-Lab-Schrift laden');
  new FontFace(fontFamily, `url(${staticFile('fonts/Kalam-700.woff2')}) format('woff2')`, {weight: '400 900'})
    .load()
    .then((f) => document.fonts.add(f))
    .catch((e) => console.warn('Schrift fehlt', e))
    .finally(() => continueRender(handle));
}

export type EffectType =
  | 'ames_window'
  | 'spinning_silhouette'
  | 'lilac_chaser'
  | 'necker_cube_ambiguous'
  | 'motion_induced_blindness'
  | 'stepping_feet_illusion'
  | 'shepard_tone';

type SegKey = 'hook' | 'interaction' | 'reveal' | 'loop';
export interface Segment {
  key: SegKey;
  text: string;
  start_sec: number;
  end_sec: number;
}

export interface EpisodeProps {
  id: string;
  series: string;
  effect_type: EffectType;
  duration_sec: number;
  script: Record<SegKey, string>;
  segments?: Segment[];
}

const P = {
  board: '#141918',
  chalk: '#F2EFE9',
  chalkDim: 'rgba(242, 239, 233, 0.22)',
  amber: '#FFD166',
  coral: '#EF476F',
  lilac: '#C77DFF',
};

export const PerceptLabShort: React.FC<EpisodeProps> = (ep) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const t = frame / fps;
  const d = ep.duration_sec || 20;
  const segs: Segment[] = ep.segments?.length
    ? ep.segments
    : [
        {key: 'hook', text: ep.script.hook, start_sec: 0, end_sec: d * 0.16},
        {key: 'interaction', text: ep.script.interaction, start_sec: d * 0.16, end_sec: d * 0.58},
        {key: 'reveal', text: ep.script.reveal, start_sec: d * 0.58, end_sec: d * 0.86},
        {key: 'loop', text: ep.script.loop, start_sec: d * 0.86, end_sec: d},
      ];
  const revealStart = (segs.find((s) => s.key === 'reveal') ?? segs[2]).start_sec;
  const revealAmount = interpolate(t, [revealStart - 0.2, revealStart + 0.2], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  // Untertitel bleibt bis zum Start des nächsten Satzes stehen (keine leeren Lücken)
  let current = segs[0];
  for (const s of segs) if (t >= s.start_sec) current = s;

  return (
    <AbsoluteFill style={{backgroundColor: P.board, color: P.chalk, fontFamily, padding: 56, justifyContent: 'space-between'}}>
      <Audio src={staticFile(`perceptlab/build/ep_${ep.id}.wav`)} />
      <div style={{position: 'absolute', inset: 28, border: `1.5px solid ${P.chalkDim}`, pointerEvents: 'none'}} />
      <div style={{zIndex: 2, paddingTop: 40}}>
        <div style={{fontSize: 34, fontWeight: 600}}>{ep.series}</div>
        <div style={{marginTop: 6, fontSize: 26, fontWeight: 500, color: revealAmount > 0.5 ? P.coral : P.amber}}>
          {revealAmount > 0.5 ? 'Explanation' : 'Observation'}
        </div>
      </div>
      <div style={{flex: 1, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'scale(1.6)'}}>
        <EffectStage effectType={ep.effect_type} t={t} revealAmount={revealAmount} />
      </div>
      <div style={{zIndex: 2, textAlign: 'center', fontSize: 52, fontWeight: 600, lineHeight: 1.3, padding: '0 20px 120px', minHeight: 300}}>
        {current?.text ?? ''}
      </div>
      <div
        style={{
          position: 'absolute',
          bottom: 28,
          left: 28,
          height: 6,
          width: `${(frame / Math.max(1, durationInFrames)) * (1080 - 56)}px`,
          backgroundColor: revealAmount > 0.5 ? P.coral : P.amber,
        }}
      />
    </AbsoluteFill>
  );
};

const EffectStage: React.FC<{effectType: EffectType; t: number; revealAmount: number}> = ({effectType, t, revealAmount}) => {
  if (effectType === 'ames_window') {
    const angle = t * (18 / 60) * Math.PI * 2;
    const cosA = Math.cos(angle);
    const sinA = Math.sin(angle);
    const focal = 560;
    const w = 195;
    const corners3D = [
      [-w, -180],
      [w, -85],
      [w, 85],
      [-w, 180],
    ];
    const proj = corners3D.map(([x, y]) => {
      const rx = x * cosA;
      const rz = -x * sinA;
      const s = focal / (focal + rz);
      return [260 + rx * s, 270 + y * s] as [number, number];
    });
    const lerp = (a: [number, number], b: [number, number], u: number): [number, number] => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u];
    const topMid = lerp(proj[3], proj[2], 0.5);
    const botMid = lerp(proj[0], proj[1], 0.5);
    const leftMid = lerp(proj[0], proj[3], 0.5);
    const rightMid = lerp(proj[1], proj[2], 0.5);
    const shadeAlpha = 0.08 + 0.08 * Math.abs(sinA);
    return (
      <svg width={520} height={600} viewBox="0 0 520 600">
        <defs>
          <linearGradient id="amesShade" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stopColor={P.chalk} stopOpacity={shadeAlpha * 1.4} />
            <stop offset="100%" stopColor={P.board} stopOpacity={shadeAlpha * 0.4} />
          </linearGradient>
        </defs>
        <polygon points={proj.map((p) => p.join(',')).join(' ')} fill="url(#amesShade)" stroke={P.chalk} strokeWidth={7} />
        <line x1={botMid[0]} y1={botMid[1]} x2={topMid[0]} y2={topMid[1]} stroke={P.chalk} strokeWidth={5} />
        <line x1={leftMid[0]} y1={leftMid[1]} x2={rightMid[0]} y2={rightMid[1]} stroke={P.chalk} strokeWidth={5} />
        <line x1={proj[0][0]} y1={proj[0][1]} x2={proj[3][0]} y2={proj[3][1]} stroke={P.amber} strokeWidth={8} />
        <circle cx={260} cy={270} r={7} fill={P.amber} />
        {revealAmount > 0 && (
          <g opacity={revealAmount}>
            <line x1={260} y1={55} x2={260} y2={485} stroke={P.coral} strokeDasharray="10 8" strokeWidth={4} />
            <circle cx={260} cy={540} r={34} fill="none" stroke={P.coral} strokeWidth={3.5} />
            <circle cx={260 + 34 * Math.cos(angle)} cy={540 + 34 * Math.sin(angle)} r={7} fill={P.coral} />
          </g>
        )}
      </svg>
    );
  }

  if (effectType === 'lilac_chaser') {
    const step = Math.floor(t / 0.16) % 12;
    return (
      <svg width={540} height={540} viewBox="0 0 540 540">
        <defs>
          <filter id="lilacBlur" x="-40%" y="-40%" width="180%" height="180%">
            <feGaussianBlur stdDeviation="11" />
          </filter>
        </defs>
        <g filter="url(#lilacBlur)">
          {Array.from({length: 12}).map((_, i) => {
            const a = (i / 12) * Math.PI * 2;
            const visible = revealAmount > 0.5 ? true : i !== step;
            return <circle key={i} cx={270 + 185 * Math.cos(a)} cy={270 + 185 * Math.sin(a)} r={26} fill={P.lilac} opacity={visible ? 0.78 : 0} />;
          })}
        </g>
        <path d="M 255 270 H 285 M 270 255 V 285" stroke={P.amber} strokeWidth={4} />
      </svg>
    );
  }

  if (effectType === 'spinning_silhouette') {
    const rot = t * 120;
    const widthScale = Math.max(0.18, Math.abs(Math.cos((rot * Math.PI) / 180)));
    return (
      <svg width={480} height={560} viewBox="0 0 480 560">
        <g transform={`translate(240, 280) scale(${widthScale}, 1)`}>
          <circle cx={0} cy={-150} r={28} fill={P.chalk} />
          <path d="M -22 -115 L 22 -115 L 14 25 L -14 25 Z" fill={P.chalk} />
          <path d="M -10 25 L -48 165" stroke={P.chalk} strokeWidth={18} strokeLinecap="round" />
          <path d="M 10 25 L 55 135 L 24 185" stroke={P.chalk} strokeWidth={18} strokeLinecap="round" fill="none" />
          <path d="M -20 -95 L -75 -20" stroke={P.chalk} strokeWidth={14} strokeLinecap="round" />
          <path d="M 20 -95 L 72 -45 L 48 10" stroke={P.chalk} strokeWidth={14} strokeLinecap="round" fill="none" />
        </g>
        {revealAmount > 0 && <circle cx={240} cy={280} r={185} fill="none" stroke={P.coral} strokeDasharray="12 10" strokeWidth={3.5} opacity={revealAmount} />}
      </svg>
    );
  }

  if (effectType === 'necker_cube_ambiguous') {
    const bobY = Math.sin(t * 2.2) * 24;
    const frontShift = revealAmount > 0.5 ? Math.sin(t * 1.4) * 18 : 0;
    const ox = 260 + frontShift;
    const oy = 270 + bobY;
    const s = 95;
    const d = 55;
    const f = [
      [ox - s, oy - s + d],
      [ox + s, oy - s + d],
      [ox + s, oy + s + d],
      [ox - s, oy + s + d],
    ];
    const b = [
      [260 - s + d, 270 - s - d + bobY],
      [260 + s + d, 270 - s - d + bobY],
      [260 + s + d, 270 + s - d + bobY],
      [260 - s + d, 270 + s - d + bobY],
    ];
    return (
      <svg width={520} height={540} viewBox="0 0 520 540">
        <polygon points={b.map((p) => p.join(',')).join(' ')} fill="none" stroke={P.chalkDim} strokeWidth={4} />
        <polygon
          points={f.map((p) => p.join(',')).join(' ')}
          fill={revealAmount > 0.5 ? 'rgba(239, 71, 111, 0.14)' : 'none'}
          stroke={revealAmount > 0.5 ? P.coral : P.chalk}
          strokeWidth={5}
        />
        {f.map((a, i) => (
          <line key={i} x1={a[0]} y1={a[1]} x2={b[i][0]} y2={b[i][1]} stroke={P.chalk} strokeWidth={4} />
        ))}
      </svg>
    );
  }

  if (effectType === 'motion_induced_blindness') {
    const rotDeg = t * 72;
    const targets = [
      {x: 185, y: 185},
      {x: 355, y: 215},
      {x: 225, y: 365},
    ];
    return (
      <svg width={540} height={540} viewBox="0 0 540 540">
        <g transform={`rotate(${revealAmount > 0.5 ? 0 : rotDeg} 270 270)`}>
          {Array.from({length: 5}).map((_, gx) =>
            Array.from({length: 5}).map((__, gy) => {
              const cx = 110 + gx * 80;
              const cy = 110 + gy * 80;
              return <path key={`${gx}-${gy}`} d={`M ${cx - 10} ${cy} H ${cx + 10} M ${cx} ${cy - 10} V ${cy + 10}`} stroke={P.chalkDim} strokeWidth={3} />;
            }),
          )}
        </g>
        {targets.map((pt, i) => (
          <circle key={i} cx={pt.x} cy={pt.y} r={16} fill={revealAmount > 0.5 ? P.coral : P.amber} />
        ))}
        <circle cx={270} cy={270} r={7} fill={P.chalk} />
      </svg>
    );
  }

  if (effectType === 'stepping_feet_illusion') {
    const xPos = 60 + ((t * 135) % 360);
    const showStripes = revealAmount < 0.5;
    return (
      <svg width={540} height={440} viewBox="0 0 540 440">
        {showStripes && Array.from({length: 27}).map((_, i) => <rect key={i} x={i * 20} y={40} width={10} height={360} fill={P.chalk} />)}
        <rect x={xPos} y={120} width={68} height={36} rx={4} fill={P.amber} />
        <rect x={xPos} y={270} width={68} height={36} rx={4} fill="#2A4D4E" stroke={P.chalk} strokeWidth={2.5} />
      </svg>
    );
  }

  // shepard_tone: steigende Balken mit sanftem Umbruch
  return (
    <svg width={520} height={480} viewBox="0 0 520 480">
      {Array.from({length: 6}).map((_, i) => {
        const pos = ((i + t / 6.5) % 6) / 6;
        const y = 400 - pos * 320;
        const amp = 0.5 * (1 - Math.cos(2 * Math.PI * pos));
        return (
          <g key={i} opacity={0.25 + amp * 0.75}>
            <line x1={90} y1={y} x2={430} y2={y} stroke={P.chalkDim} strokeWidth={2} />
            <rect x={110} y={y - 10} width={40 + amp * 260} height={20} rx={6} fill={P.amber} />
          </g>
        );
      })}
    </svg>
  );
};
