// Kalt-Opener für lange Videos im "exam"-Layout (seit 28.11.2026, Bang-Motion-Test, vom Besitzer freigegeben).
// Idee: Bevor DEIN Test beginnt, sieht man einen schon korrigierten Bogen. Die Kamera startet ganz nah am Rand,
// der Rotstift hakt ab (✓ ✓ ✗) – die Zeilen sind echte Fragen aus der schwersten Runde dieses Videos (ohne
// Antworten, also kein Spoiler). Dann gleitet die Kamera hoch zum Kopf des Bogens, der Stift
// setzt in Nahaufnahme ein rotes „?“ ins Score-Feld (Kamera-Punch), fährt zurück, und der Bogen wird nach links
// weggezogen – darunter liegt der frische Bogen von Frage 1. Kein Schnitt, kein Logo-Gedöns, 4,5 Sekunden.
// Alles ist eine reine Funktion des Frames (deterministisch). Abschalten pro Video: "intro": false im Story-JSON.
import React from 'react';
import {AbsoluteFill, Audio, Freeze, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import type {QuizStory} from './Quiz';
import {ExamLongScene, K, P, Sheet, TYPE, noEmoji} from './QuizExam';

/** Länge des Openers in Sekunden (autopilot.py with_chapters() rechnet denselben Wert dazu) */
export const EXAM_INTRO_SEC = 4.5;
export const examIntroSeconds = (s: Partial<QuizStory> & {intro?: boolean}) =>
  s.layout === 'exam' && s.format === 'long' && s.intro !== false && (s.questions?.length ?? 0) >= 3 ? EXAM_INTRO_SEC : 0;

const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const easeIO = (x: number) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const easeOut3 = (x: number) => 1 - Math.pow(1 - x, 3);

// ---------- Strich-Geometrie (Koordinaten im oberen Bogen) ----------
type Pt = [number, number];
const LINE_Y = [300, 430, 560];
const tick = (y: number): Pt[] => [[26, y - 2], [36, y + 12], [46, y + 24], [56, y + 32], [68, y + 6], [82, y - 20], [98, y - 44]];
const crossA = (y: number): Pt[] => [[28, y - 34], [50, y - 10], [72, y + 12], [94, y + 34]];
const crossB = (y: number): Pt[] => [[94, y - 34], [70, y - 8], [50, y + 12], [28, y + 36]];
// "?" im Score-Feld (Feld: rechts oben im Kopf des Bogens)
const QM: Pt[] = [[1012, 96], [1018, 70], [1042, 60], [1064, 70], [1068, 92], [1052, 110], [1040, 122], [1038, 142]];
const QM_DOT: Pt = [1038, 166];

/** Catmull-Rom → dichte Polylinie, damit Strich + Stiftspitze exakt dieselbe Bahn haben */
const smooth = (pts: Pt[], n = 10): Pt[] => {
  const out: Pt[] = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
    for (let k = 0; k < n; k++) {
      const t = k / n, t2 = t * t, t3 = t2 * t;
      out.push([0, 1].map((j) => 0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3)) as Pt);
    }
  }
  out.push(pts[pts.length - 1]);
  return out;
};
type Stroke = {pts: Pt[]; len: number[]; total: number; a: number; b: number; w: number};
const mk = (raw: Pt[], a: number, b: number, w = 10): Stroke => {
  const pts = smooth(raw);
  const len = [0];
  for (let i = 1; i < pts.length; i++) len.push(len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  return {pts, len, total: len[len.length - 1], a, b, w};
};
const at = (s: Stroke, k: number): Pt => {
  const d = s.total * k;
  let i = 1;
  while (i < s.len.length - 1 && s.len[i] < d) i++;
  const u = (d - s.len[i - 1]) / Math.max(1e-6, s.len[i] - s.len[i - 1]);
  return [s.pts[i - 1][0] + (s.pts[i][0] - s.pts[i - 1][0]) * u, s.pts[i - 1][1] + (s.pts[i][1] - s.pts[i - 1][1]) * u];
};
const STROKES: Stroke[] = [
  mk(tick(LINE_Y[0]), 0.15, 0.45),
  mk(tick(LINE_Y[1]), 0.78, 1.05),
  mk(crossA(LINE_Y[2]), 1.38, 1.5),
  mk(crossB(LINE_Y[2]), 1.56, 1.68),
  mk(QM, 2.42, 2.84, 9),
];
const DOT_T = 2.95;
const PEN_IN: Pt = [520, 1150];
const PEN_OUT: Pt = [1900, 1400];

/** Stiftspitze (Bogen-Koordinaten) + Abheben 0..1 als reine Funktion der Zeit */
const penAt = (t: number): [number, number, number] => {
  type Stop = {a: number; b: number; s: Pt; e: Pt; st?: Stroke};
  const stops: Stop[] = [
    {a: -1, b: -0.5, s: PEN_IN, e: PEN_IN},
    ...STROKES.map((st) => ({a: st.a, b: st.b, s: at(st, 0), e: at(st, 1), st})),
    {a: DOT_T - 0.04, b: DOT_T + 0.06, s: [QM_DOT[0], QM_DOT[1] - 6], e: QM_DOT},
    {a: 3.7, b: 9, s: PEN_OUT, e: PEN_OUT},
  ];
  for (let i = 1; i < stops.length; i++) {
    const s = stops[i], pr = stops[i - 1];
    const from = Math.max(pr.b, i === 1 ? -0.2 : pr.b);
    if (t < s.a) {
      const k = easeIO(interpolate(t, [from, s.a], [0, 1], clamp));
      return [pr.e[0] + (s.s[0] - pr.e[0]) * k, pr.e[1] + (s.s[1] - pr.e[1]) * k, Math.sin(k * Math.PI)];
    }
    if (t <= s.b) {
      if (s.st) {
        const p = at(s.st, interpolate(t, [s.a, s.b], [0, 1], clamp));
        return [p[0], p[1], 0];
      }
      return [s.e[0], s.e[1], 0];
    }
  }
  return [PEN_OUT[0], PEN_OUT[1], 1];
};

// oberer Bogen: etwas verdreht und versetzt, damit man unten den frischen Bogen sieht
const TOP = {rot: -2.2, dx: 18, dy: 10};
const toScreen = ([x, y]: Pt): Pt => {
  const r = (TOP.rot * Math.PI) / 180, cx = P.w / 2, cy = P.h / 2;
  const dx = x - cx, dy = y - cy;
  return [P.x + TOP.dx + cx + dx * Math.cos(r) - dy * Math.sin(r), P.y + TOP.dy + cy + dx * Math.sin(r) + dy * Math.cos(r)];
};

// ---------- Kamera: Keyframes in Bildschirm-Koordinaten (Ende = exakt das Bild von Frage 1) ----------
type Cam = {x: number; y: number; z: number; r: number};
const lineCam = (i: number, z: number): Cam => {
  const [x, y] = toScreen([330, LINE_Y[i]]);
  return {x, y: y + 10, z, r: 2.2};
};
const CAM: Array<[number, Cam]> = [
  [0, {...lineCam(0, 2.3)}],
  [0.5, lineCam(0, 2.15)],
  [0.85, lineCam(1, 2.15)],
  [1.25, lineCam(2, 2.25)],
  [1.72, lineCam(2, 2.25)],
  [2.38, scoreCam(2.0)],
  [DOT_T, scoreCam(2.08)],
  [DOT_T + 0.1, scoreCam(2.3)],
  [3.85, {x: 960, y: 540, z: 1, r: 0}],
];
function scoreCam(z: number): Cam {
  const [x, y] = toScreen([960, 150]);
  return {x, y: Math.max(y, 545 / z), z, r: 2.2}; // nicht über die Tischkante hinaus
}
const camAt = (t: number): Cam => {
  if (t <= CAM[0][0]) return CAM[0][1];
  for (let i = 1; i < CAM.length; i++) {
    const [t1, c1] = CAM[i], [t0, c0] = CAM[i - 1];
    if (t <= t1) {
      const k = easeIO((t - t0) / (t1 - t0));
      return {x: c0.x + (c1.x - c0.x) * k, y: c0.y + (c1.y - c0.y) * k, z: c0.z + (c1.z - c0.z) * k, r: c0.r + (c1.r - c0.r) * k};
    }
  }
  return CAM[CAM.length - 1][1];
};
const shakeAt = (t: number) => {
  const hit = (h: number, amp: number) => (t >= h ? amp * Math.exp(-(t - h) * 9) : 0);
  const a = hit(1.5, 7) + hit(1.68, 8) + hit(DOT_T, 9);
  return [Math.sin(t * 61) * a + Math.sin(t * 37) * a * 0.6, Math.cos(t * 53) * a];
};

/** roter Korrekturstift, Spitze im Ursprung */
const RedPen: React.FC<{x: number; y: number; lift: number}> = ({x, y, lift}) => (
  <svg width={1} height={1} style={{position: 'absolute', left: x, top: y - lift * 22, overflow: 'visible'}}>
    <g transform={`translate(${16 + lift * 36} ${20 + lift * 32})`} opacity={0.32} style={{filter: 'blur(9px)'}}>
      <g transform="rotate(32)"><rect x={-16} y={-460} width={32} height={420} rx={13} fill="#2a1508" /></g>
    </g>
    <g transform={`rotate(${32 - lift * 4})`}>
      <path d="M0 0 L-8 -30 L8 -30 Z" fill="#1b1b1b" />
      <path d="M-11 -30 L11 -30 L15 -74 L-15 -74 Z" fill="#C3C7CE" />
      <rect x={-16} y={-320} width={32} height={248} rx={6} fill={K.redPen} />
      <rect x={-16} y={-320} width={10} height={248} rx={5} fill="#ff7a6c" opacity={0.5} />
      <rect x={7} y={-320} width={9} height={248} rx={4} fill="#7d0f12" opacity={0.45} />
      <rect x={-18} y={-460} width={36} height={148} rx={10} fill="#A8171C" />
      <rect x={-18} y={-460} width={11} height={148} rx={6} fill="#ff8a7d" opacity={0.4} />
      <rect x={11} y={-450} width={7} height={122} rx={3} fill="#D9DDE2" />
    </g>
  </svg>
);

const clip = (s: string, n: number) => (s.length > n ? s.slice(0, n - 1).trimEnd() + '…' : s);

export const ExamIntro: React.FC<{story: QuizStory}> = ({story}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const qs = story.questions;
  // Vorschau: drei Fragen aus der schwersten Runde (keine Antworten → kein Spoiler)
  const pick = qs.length >= 6 ? [qs.length - 3, qs.length - 2, qs.length - 1] : [0, 1, 2];
  const cam = camAt(t);
  const [sx, sy] = shakeAt(t);
  const [px, py, lift] = penAt(t);
  const [wx, wy] = toScreen([px, py]);
  const whisk = easeOut3(interpolate(t, [3.9, 4.45], [0, 1], clamp));
  const dot = interpolate(t, [DOT_T, DOT_T + 0.1], [0, 1], clamp);

  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#2a1a10'}}>
      <AbsoluteFill
        style={{
          transformOrigin: '0 0',
          transform: `translate(${960 + sx}px, ${540 + sy}px) rotate(${cam.r}deg) scale(${cam.z}) translate(${-cam.x}px, ${-cam.y}px)`,
        }}
      >
        {/* darunter: exakt das erste Bild von Frage 1 → beim Wegziehen entsteht kein Schnitt */}
        <Freeze frame={0}>
          <ExamLongScene q={qs[0]} index={0} story={story} />
        </Freeze>

        {/* korrigierter Bogen obendrauf */}
        <Sheet
          story={story}
          style={{
            transform: `translate(${TOP.dx - whisk * 2300}px, ${TOP.dy + whisk * 60}px) rotate(${TOP.rot - whisk * 9}deg)`,
          }}
        >
          {pick.map((qi, i) => (
            <React.Fragment key={qi}>
              <div style={{position: 'absolute', left: 104, top: LINE_Y[i] - 36, width: 88, textAlign: 'right', fontFamily: TYPE, fontSize: 50, color: K.red}}>{qi + 1}.</div>
              <div style={{position: 'absolute', left: 206, top: LINE_Y[i] - 36, width: 1040, fontFamily: TYPE, fontSize: 46, lineHeight: 1.18, color: K.ink, whiteSpace: 'nowrap', overflow: 'hidden'}}>
                {clip(noEmoji(qs[qi].q.replace(/\*\*/g, '')), 40)}
              </div>
            </React.Fragment>
          ))}
          <svg width={P.w} height={P.h} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
            {STROKES.map((s, i) => {
              const k = interpolate(t, [s.a, s.b], [0, 1], clamp);
              if (k <= 0) return null;
              const n = Math.max(2, Math.ceil(s.pts.length * k));
              const pts = s.pts.slice(0, n - 1).concat([at(s, k)]);
              return <polyline key={i} points={pts.map((p) => p.join(',')).join(' ')} fill="none" stroke={K.redPen} strokeWidth={s.w} strokeLinecap="round" strokeLinejoin="round" />;
            })}
            {dot > 0 ? <circle cx={QM_DOT[0]} cy={QM_DOT[1]} r={9 * dot} fill={K.redPen} /> : null}
          </svg>
        </Sheet>

        {t < 3.9 ? <RedPen x={wx} y={wy} lift={lift} /> : null}
      </AbsoluteFill>

      {/* Ton: Haken-Blips, Stempel, Wegziehen */}
      {STROKES.slice(0, 4).map((s, i) => (
        <Sequence key={i} from={Math.round(s.b * fps) - 2} durationInFrames={Math.round(0.4 * fps)}>
          <Audio src={staticFile('sfx/blip.wav')} volume={0.22} />
        </Sequence>
      ))}
      <Sequence from={Math.round(DOT_T * fps)} durationInFrames={Math.round(1 * fps)}>
        <Audio src={staticFile('sfx/wt-boom.wav')} volume={0.3} />
      </Sequence>
      <Sequence from={Math.round(3.9 * fps)} durationInFrames={Math.round(0.8 * fps)}>
        <Audio src={staticFile('sfx/whoosh.wav')} volume={0.35} />
      </Sequence>
    </AbsoluteFill>
  );
};
