// Format "Flag Zoom" (story.type "flagzoom") – „Guess the Flag Before It Zooms Out!“
// Ab Frame 0: extreme Nahaufnahme eines Flaggen-Details, die Kamera fährt gleichmäßig zurück, bis die ganze
// Flagge sichtbar ist. 4 Antwortkarten unten (Mechanik sofort klar), Zeitbalken, dann Auflösung + Mini-Fakt.
// 5 Runden EASY → LEGEND. Zeiten (start/zoomEnd/reveal/aStart/end) setzt autopilot/growth/voice.py aus der Sprecherspur.
// Flaggen: public/flags/<iso2>.svg (flag-icons, MIT) – echte Vorlagen, keine gezeichneten Flaggen.
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {CountryShape} from './CountryShape';
import {B, BrandTag, FONT_HEAD, FONT_TEXT, LEVEL_COL, Stroke, hard, useBrandFonts} from './brand';

export type ZoomRound = {
  level: string;
  flag: string;
  name: string;
  options: string[];
  correct: number;
  /** Fokuspunkt auf der Flagge (0..1, 0..1) – dort beginnt der Zoom */
  focus: [number, number];
  /** Start-Vergrößerung (Standard 7) */
  zoom?: number;
  /** nur mode "shape": Ecke der kleinen Flagge bei der Auflösung */
  corner?: 'bl' | 'br' | 'tl' | 'tr';
  q: string;
  a: string;
  qAudio?: string;
  aAudio?: string;
  start: number;
  zoomEnd: number;
  reveal: number;
  aStart: number;
  end: number;
};
export type FlagZoomStory = {
  id: string;
  type: 'flagzoom';
  /** "shape" = Länderumriss statt Flaggen-Ausschnitt (E49, CountryShape.tsx) */
  mode?: 'zoom' | 'shape';
  title?: string;
  hook: {text: string; audio?: string; start?: number; end?: number};
  rounds: ZoomRound[];
  outro: {start: number; text: string; sub?: string};
  music?: string;
  musicVolume?: number;
  durationInSeconds: number;
};

const FW = 960; // Flaggenfenster 4:3
const FH = 720;

const Background: React.FC<{level: string}> = ({level}) => (
  <AbsoluteFill style={{background: `linear-gradient(180deg, ${B.navy} 0%, ${B.navy2} 100%)`}}>
    {/* diagonale Broadcast-Streifen */}
    <AbsoluteFill
      style={{
        backgroundImage: `repeating-linear-gradient(135deg, rgba(255,255,255,0.035) 0 60px, transparent 60px 120px)`,
      }}
    />
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 18, background: LEVEL_COL[level] ?? B.yellow}} />
  </AbsoluteFill>
);

const Option: React.FC<{label: string; text: string; state: 'idle' | 'right' | 'wrong'; pop: number}> = ({label, text, state, pop}) => {
  const bg = state === 'right' ? B.yellow : state === 'wrong' ? '#5A6380' : B.cream;
  return (
    <div
      style={{
        width: 470,
        height: 120,
        borderRadius: 22,
        background: bg,
        border: `6px solid ${B.ink}`,
        boxShadow: hard(7),
        display: 'flex',
        alignItems: 'center',
        gap: 18,
        padding: '0 22px',
        boxSizing: 'border-box',
        transform: `scale(${state === 'right' ? 1 + 0.06 * pop : 1})`,
        opacity: state === 'wrong' ? 0.55 : 1,
      }}
    >
      <div
        style={{
          width: 68,
          height: 68,
          borderRadius: 14,
          background: B.navy,
          color: B.yellow,
          fontFamily: FONT_HEAD,
          fontSize: 40,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          flexShrink: 0,
        }}
      >
        {label}
      </div>
      <div style={{fontFamily: FONT_TEXT, fontWeight: 900, fontSize: text.length > 13 ? 34 : 42, color: B.ink, lineHeight: 1.05}}>{text.toUpperCase()}</div>
    </div>
  );
};

const RoundView: React.FC<{r: ZoomRound; idx: number; total: number; hideQ?: number; shape?: boolean}> = ({r, idx, total, hideQ = 0, shape = false}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps + r.start; // absolute Zeit
  const z0 = r.zoom ?? 7;
  // ruhige Rückfahrt (ease-in-out): lange nah dran, dann flüssig ganz heraus
  const z = interpolate(t, [r.start, r.zoomEnd], [z0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.45, 0, 0.55, 1)});
  const [fx, fy] = r.focus;
  // Fokuspunkt bleibt beim Zoom in der Fenstermitte und wandert zum Schluss zur echten Mitte
  const k = (z - 1) / (z0 - 1 || 1);
  const cx = 0.5 + (fx - 0.5) * k;
  const cy = 0.5 + (fy - 0.5) * k;
  const tx = (0.5 - cx) * FW * z;
  const ty = (0.5 - cy) * FH * z;
  const revealed = t >= r.reveal;
  const pop = spring({frame: Math.max(0, Math.round((t - r.reveal) * fps)), fps, config: {damping: 11, stiffness: 160}});
  const timeLeft = interpolate(t, [r.start, r.reveal], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const enter = spring({frame, fps, config: {damping: 18, stiffness: 140}});
  return (
    <AbsoluteFill>
      <Background level={r.level} />
      {/* Kopfzeile */}
      <div style={{position: 'absolute', top: 70, left: 60, right: 60, display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
        <div
          style={{
            background: LEVEL_COL[r.level] ?? B.yellow,
            color: r.level === 'MEDIUM' ? B.ink : B.white,
            fontFamily: FONT_HEAD,
            fontSize: 40,
            padding: '10px 26px',
            borderRadius: 14,
            border: `5px solid ${B.ink}`,
            boxShadow: hard(5),
          }}
        >
          {r.level}
        </div>
        <div style={{fontFamily: FONT_HEAD, fontSize: 52, color: B.white}}>
          {idx + 1}
          <span style={{color: B.yellow}}>/{total}</span>
        </div>
      </div>
      {/* Frage */}
      <div style={{position: 'absolute', top: 190, left: 40, right: 40, opacity: t < hideQ ? 0 : 1}}>
        <Stroke size={76} color={B.white}>
          {revealed ? (
            <span style={{color: B.yellow}}>{r.name.toUpperCase()}!</span>
          ) : (
            <>
              {shape ? 'NAME THE ' : 'WHICH '}
              <span style={{color: B.yellow}}>{shape ? 'COUNTRY' : 'FLAG'}</span>
              {shape ? '!' : ' IS THIS?'}
            </>
          )}
        </Stroke>
      </div>
      {/* Zoom-Fenster */}
      <div
        style={{
          position: 'absolute',
          top: 330,
          left: (1080 - FW) / 2,
          width: FW,
          height: FH,
          borderRadius: 30,
          overflow: 'hidden',
          border: `10px solid ${revealed ? B.yellow : B.cream}`,
          boxShadow: hard(12),
          background: B.cream,
          transform: `scale(${0.9 + 0.1 * enter})`,
        }}
      >
        {shape ? (
          <CountryShape code={r.flag} w={FW - 20} h={FH - 20} t={t} start={r.start} reveal={r.reveal} corner={r.corner} />
        ) : (
          <Img
            src={staticFile(`flags/${r.flag}.svg`)}
            style={{
              position: 'absolute',
              left: 0,
              top: 0,
              width: FW,
              height: FH,
              objectFit: 'fill',
              transform: `translate(${tx}px, ${ty}px) scale(${z})`,
              transformOrigin: '50% 50%',
            }}
          />
        )}
        {/* Sucher-Ecken (Kamera-Optik, flach) */}
        {!revealed && !shape
          ? ([
              [24, 24, 'borderTop', 'borderLeft'],
              [FW - 104, 24, 'borderTop', 'borderRight'],
              [24, FH - 104, 'borderBottom', 'borderLeft'],
              [FW - 104, FH - 104, 'borderBottom', 'borderRight'],
            ] as const).map(([x, y, a, b2], i) => (
              <div key={i} style={{position: 'absolute', left: x, top: y, width: 60, height: 60, [a]: `8px solid ${B.white}`, [b2]: `8px solid ${B.white}`, filter: 'drop-shadow(3px 3px 0 #0B1020)'}} />
            ))
          : null}
      </div>
      {/* Zeitbalken */}
      <div style={{position: 'absolute', top: 1080, left: 60, right: 60, height: 26, borderRadius: 13, background: '#2A3766', border: `4px solid ${B.ink}`, overflow: 'hidden'}}>
        <div style={{width: `${timeLeft * 100}%`, height: '100%', background: timeLeft < 0.3 ? B.red : B.yellow}} />
      </div>
      {/* Antworten */}
      <div style={{position: 'absolute', top: 1150, left: 50, right: 50, display: 'flex', flexWrap: 'wrap', gap: 30, justifyContent: 'center'}}>
        {r.options.map((o, i) => (
          <Option key={i} label={'ABCD'[i]} text={o} state={!revealed ? 'idle' : i === r.correct ? 'right' : 'wrong'} pop={pop} />
        ))}
      </div>
      {/* Antwort-Untertitel */}
      {revealed ? (
        <div style={{position: 'absolute', top: 1470, left: 70, right: 70, opacity: Math.min(1, pop)}}>
          <div
            style={{
              background: B.cream,
              border: `6px solid ${B.ink}`,
              borderRadius: 24,
              boxShadow: hard(8),
              padding: '22px 30px',
              fontFamily: FONT_TEXT,
              fontWeight: 800,
              fontSize: 42,
              color: B.ink,
              textAlign: 'center',
              lineHeight: 1.2,
            }}
          >
            {r.a}
          </div>
        </div>
      ) : null}
      <div style={{position: 'absolute', bottom: 70, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: 0.9}}>
        <BrandTag scale={0.9} />
      </div>
      {/* Ton */}
      {r.qAudio ? <Audio src={staticFile(r.qAudio)} /> : null}
      <Sequence from={Math.round((r.reveal - r.start) * fps)} layout="none">
        <Audio src={staticFile('sfx/growth/zoom-reveal.wav')} volume={0.55} />
      </Sequence>
      {r.aAudio ? (
        <Sequence from={Math.round((r.aStart - r.start) * fps)} layout="none">
          <Audio src={staticFile(r.aAudio)} />
        </Sequence>
      ) : null}
      <Audio src={staticFile('sfx/growth/zoom-out.wav')} volume={0.35} />
    </AbsoluteFill>
  );
};

export const zoomDuration = (s: FlagZoomStory) => s.durationInSeconds;

export const FlagZoom: React.FC<FlagZoomStory> = (story) => {
  useBrandFonts();
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const hookEnd = story.hook.end ?? 1.8;
  const hookOut = interpolate(t, [hookEnd, hookEnd + 0.25], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const os = story.outro.start;
  const outroIn = spring({frame: Math.max(0, frame - Math.round(os * fps)), fps, config: {damping: 14}});
  return (
    <AbsoluteFill style={{background: B.navy}}>
      {story.music ? <Audio src={staticFile(story.music)} volume={story.musicVolume ?? 0.1} loop /> : null}
      {story.rounds.map((r, i) => (
        <Sequence key={i} from={Math.round(r.start * fps)} durationInFrames={Math.max(1, Math.round((r.end - r.start) * fps))}>
          <RoundView r={r} idx={i} total={story.rounds.length} hideQ={i === 0 ? hookEnd : 0} shape={story.mode === 'shape'} />
        </Sequence>
      ))}
      {/* Hook-Banner ab Frame 0 (überlagert Runde 1, Flagge bleibt sichtbar) */}
      {hookOut > 0 ? (
        <div style={{position: 'absolute', top: 170, left: 30, right: 30, opacity: hookOut}}>
          <div
            style={{
              background: B.yellow,
              border: `7px solid ${B.ink}`,
              borderRadius: 26,
              boxShadow: hard(10),
              padding: '18px 10px',
              fontFamily: FONT_HEAD,
              fontSize: 70,
              color: B.ink,
              textAlign: 'center',
              transform: 'rotate(-2deg)',
            }}
          >
            {story.hook.text}
          </div>
        </div>
      ) : null}
      {story.hook.audio ? <Audio src={staticFile(story.hook.audio)} /> : null}
      {/* Schlusskarte (kurz, schneidet keine Auflösung ab) */}
      {t >= os ? (
        <AbsoluteFill style={{background: B.navy, alignItems: 'center', justifyContent: 'center', gap: 40, transform: `scale(${0.85 + 0.15 * outroIn})`}}>
          <Stroke size={120} color={B.yellow}>
            {story.outro.text}
          </Stroke>
          {story.outro.sub ? (
            <Stroke size={70} color={B.white}>
              {story.outro.sub}
            </Stroke>
          ) : null}
          <BrandTag scale={1.3} />
        </AbsoluteFill>
      ) : null}
    </AbsoluteFill>
  );
};
