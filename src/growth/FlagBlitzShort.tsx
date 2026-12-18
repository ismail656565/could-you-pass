// Format "Flag Blitz Short" (story.type "flagblitzshort") – „Guess All 10 Flags in 30 Seconds!“
// 10 Flaggen, je ~3 s inklusive Auflösung. Eine große Flaggenkarte in der Mitte (kein Links-Rechts-Duell),
// segmentierter 10er-Fortschritt oben, Schwierigkeitsleiste rechts, Name klappt nach 2 s auf.
// Zeiten setzt autopilot/growth/voice.py (feste 3-s-Taktung, Name gesprochen bei der Auflösung).
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {B, BrandTag, FONT_HEAD, FONT_TEXT, LEVEL_COL, Stroke, hard, useBrandFonts} from './brand';

export type BlitzShortRound = {
  level: string;
  flag: string;
  name: string;
  start: number;
  reveal: number;
  end: number;
  aAudio?: string;
};
export type FlagBlitzShortStory = {
  id: string;
  type: 'flagblitzshort';
  title?: string;
  hook: {text: string; audio?: string; start?: number; end?: number};
  rounds: BlitzShortRound[];
  outro: {start: number; text: string; sub?: string};
  music?: string;
  musicVolume?: number;
  durationInSeconds: number;
};

const LEVELS = ['EASY', 'MEDIUM', 'HARD', 'EXPERT', 'LEGEND'];
const LEVEL_BG: Record<string, [string, string]> = {
  EASY: ['#0B1638', '#14306B'],
  MEDIUM: ['#0B1638', '#1B3A5E'],
  HARD: ['#1A1238', '#3A1F5E'],
  EXPERT: ['#2A0E1E', '#5A1630'],
  LEGEND: ['#1E0B33', '#40146B'],
};

export const FlagBlitzShort: React.FC<FlagBlitzShortStory> = (story) => {
  useBrandFonts();
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const rounds = story.rounds;
  let idx = rounds.findIndex((r) => t >= r.start && t < r.end);
  if (idx < 0) idx = t < rounds[0].start ? 0 : rounds.length - 1;
  const r = rounds[idx];
  const [bg1, bg2] = LEVEL_BG[r.level] ?? LEVEL_BG.EASY;
  const local = t - r.start;
  const flipS = spring({frame: Math.max(0, Math.round(local * fps)), fps, config: {damping: 15, stiffness: 190}});
  const flip = idx === 0 ? 1 : flipS; // erste Flagge ab Frame 0 voll sichtbar
  const revealed = t >= r.reveal;
  const namePop = spring({frame: Math.max(0, Math.round((t - r.reveal) * fps)), fps, config: {damping: 10, stiffness: 200}});
  const think = interpolate(t, [r.start, r.reveal], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const hookEnd = story.hook.end ?? 2;
  const hookOp = interpolate(t, [hookEnd, hookEnd + 0.25], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const inOutro = t >= story.outro.start;
  const outroIn = spring({frame: Math.max(0, frame - Math.round(story.outro.start * fps)), fps, config: {damping: 14}});
  const lvlIdx = Math.max(0, LEVELS.indexOf(r.level));
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${bg1}, ${bg2})`}}>
      {story.music ? <Audio src={staticFile(story.music)} volume={story.musicVolume ?? 0.1} loop /> : null}
      {story.hook.audio ? <Audio src={staticFile(story.hook.audio)} /> : null}
      {/* große Zahl im Hintergrund */}
      <div style={{position: 'absolute', top: 360, left: 0, right: 0, textAlign: 'center', fontFamily: FONT_HEAD, fontSize: 900, color: 'rgba(255,255,255,0.05)', lineHeight: 1}}>
        {idx + 1}
      </div>
      {/* 10er-Fortschritt */}
      <div style={{position: 'absolute', top: 70, left: 50, right: 50, display: 'flex', gap: 10}}>
        {rounds.map((_, i) => (
          <div
            key={i}
            style={{
              flex: 1,
              height: 34,
              borderRadius: 8,
              border: `4px solid ${B.ink}`,
              background: i < idx || (i === idx && revealed) ? B.yellow : i === idx ? B.cream : 'rgba(255,255,255,0.15)',
            }}
          />
        ))}
      </div>
      {/* Kopf: Zähler + Level */}
      <div style={{position: 'absolute', top: 140, left: 60, right: 60, display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
        <div style={{fontFamily: FONT_HEAD, fontSize: 64, color: B.white}}>
          FLAG {idx + 1}
          <span style={{color: B.yellow}}>/{rounds.length}</span>
        </div>
        <div
          style={{
            background: LEVEL_COL[r.level] ?? B.yellow,
            color: r.level === 'MEDIUM' ? B.ink : B.white,
            fontFamily: FONT_HEAD,
            fontSize: 40,
            padding: '8px 24px',
            borderRadius: 14,
            border: `5px solid ${B.ink}`,
            boxShadow: hard(5),
          }}
        >
          {r.level}
        </div>
      </div>
      {/* Flaggenkarte mit Klapp-Animation */}
      <div
        style={{
          position: 'absolute',
          top: 330,
          left: 90,
          width: 900,
          height: 675,
          borderRadius: 30,
          background: B.cream,
          border: `10px solid ${B.ink}`,
          boxShadow: hard(14),
          padding: 22,
          boxSizing: 'border-box',
          transform: `perspective(1600px) rotateY(${(1 - flip) * 70}deg) scale(${0.85 + 0.15 * flip})`,
        }}
      >
        <Img src={staticFile(`flags/${r.flag}.svg`)} style={{width: '100%', height: '100%', objectFit: 'fill', borderRadius: 12, border: '2px solid rgba(0,0,0,0.2)', boxSizing: 'border-box'}} />
      </div>
      {/* Denkzeit-Ring als Balken */}
      <div style={{position: 'absolute', top: 1050, left: 90, width: 900, height: 22, borderRadius: 11, background: 'rgba(255,255,255,0.18)', overflow: 'hidden'}}>
        <div style={{width: `${think * 100}%`, height: '100%', background: B.yellow}} />
      </div>
      {/* Namensschild */}
      <div style={{position: 'absolute', top: 1120, left: 60, right: 60, display: 'flex', justifyContent: 'center'}}>
        <div
          style={{
            minWidth: 640,
            padding: '24px 40px',
            borderRadius: 26,
            background: revealed ? B.yellow : B.navy2,
            border: `7px solid ${B.ink}`,
            boxShadow: hard(10),
            textAlign: 'center',
            fontFamily: FONT_HEAD,
            fontSize: revealed ? (r.name.length > 12 ? 70 : 92) : 92,
            color: revealed ? B.ink : B.cream,
            transform: `scale(${revealed ? 0.8 + 0.2 * namePop : 1})`,
          }}
        >
          {revealed ? r.name.toUpperCase() : '?'}
        </div>
      </div>
      {/* Leiter EASY → LEGEND */}
      <div style={{position: 'absolute', top: 1340, left: 60, right: 60, display: 'flex', gap: 12}}>
        {LEVELS.map((l, i) => (
          <div
            key={l}
            style={{
              flex: 1,
              textAlign: 'center',
              padding: '14px 0',
              borderRadius: 12,
              border: `4px solid ${B.ink}`,
              fontFamily: FONT_TEXT,
              fontWeight: 900,
              fontSize: 26,
              background: i <= lvlIdx ? LEVEL_COL[l] : 'rgba(255,255,255,0.12)',
              color: i <= lvlIdx ? (l === 'MEDIUM' ? B.ink : B.white) : 'rgba(255,255,255,0.5)',
            }}
          >
            {l}
          </div>
        ))}
      </div>
      <div style={{position: 'absolute', bottom: 70, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
        <BrandTag scale={0.9} />
      </div>
      {/* Hook ab Frame 0 über der Karte */}
      {hookOp > 0 ? (
        <div style={{position: 'absolute', top: 1120, left: 40, right: 40, opacity: hookOp}}>
          <div style={{background: B.yellow, border: `7px solid ${B.ink}`, borderRadius: 26, boxShadow: hard(10), padding: '20px 10px', transform: 'rotate(-2deg)'}}>
            <div style={{fontFamily: FONT_HEAD, fontSize: 70, color: B.ink, textAlign: 'center', lineHeight: 1.05}}>{story.hook.text}</div>
          </div>
        </div>
      ) : null}
      {/* Ton je Runde */}
      {rounds.map((rd, i) => (
        <Sequence key={i} from={Math.round(rd.start * fps)} layout="none">
          <Audio src={staticFile('sfx/growth/blitz-flip.wav')} volume={0.4} />
          <Sequence from={Math.round((rd.reveal - rd.start) * fps)} layout="none">
            <Audio src={staticFile('sfx/growth/blitz-pop.wav')} volume={0.45} />
            {rd.aAudio ? <Audio src={staticFile(rd.aAudio)} /> : null}
          </Sequence>
        </Sequence>
      ))}
      {inOutro ? (
        <AbsoluteFill style={{background: B.navy, alignItems: 'center', justifyContent: 'center', gap: 40, transform: `scale(${0.85 + 0.15 * outroIn})`}}>
          <Stroke size={120} color={B.yellow}>
            {story.outro.text}
          </Stroke>
          {story.outro.sub ? (
            <Stroke size={72} color={B.white}>
              {story.outro.sub}
            </Stroke>
          ) : null}
          <BrandTag scale={1.3} />
        </AbsoluteFill>
      ) : null}
    </AbsoluteFill>
  );
};
