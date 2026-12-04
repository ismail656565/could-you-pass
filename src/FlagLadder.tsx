// Format "Flag Ladder" (story.type "flagladder") – "Can you get all 10?"
// 10 Flaggen nacheinander, je ~4,5 s: große Flaggen-Karte, Zeitbalken, Auflösung, dann fliegt die Flagge
// in ihre Sprosse der Leiter rechts (1 grün → 10 rot). Ein Gastgeber-Ball reagiert; in einer Runde
// (bubble) sagt er einen Gag. Kein Abspann: nach Runde 10 kurzer Halt → Loop an den Anfang.
// Idee: Besitzer-Link 2Kj37F2bevY (Missing-Letter-Leiter) + vidIQ „Can You Guess All 10 Flags?“ 66×.
// Flaggen: public/flags/<iso2>.svg (flag-icons, MIT). Hintergrund + Bälle aus FlagDuel.
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont as loadInter} from '@remotion/google-fonts/Inter';
import {loadFont as loadSerif} from '@remotion/google-fonts/DMSerifDisplay';
import {Ball, Scene, outline, themeFor, type Mood} from './FlagDuel';

const FONT = loadInter('normal', {weights: ['700', '800', '900'], subsets: ['latin', 'latin-ext']}).fontFamily;
const SERIF = loadSerif('normal', {weights: ['400'], subsets: ['latin']}).fontFamily;

export type LadderRound = {
  flag: string;
  name: string;
  /** Sprechblase des Gastgeber-Balls in dieser Runde (Gag), z. B. "WAIT… THAT'S ME!" */
  bubble?: string;
  q?: string;
  a?: string;
  qAudio?: string;
  aAudio?: string;
  start?: number;
  reveal?: number;
  /** Rundenende aus der Stimme (Antwort länger als timing.reveal) */
  end?: number;
};
export type LadderStory = {
  id: string;
  type: 'flagladder';
  title: string;
  kicker?: string;
  bg?: string;
  /** Flagge des Gastgeber-Balls unten links */
  host?: string;
  rounds: LadderRound[];
  timing?: {intro?: number; think?: number; reveal?: number};
  hook?: {audio?: string; end?: number};
  music?: string;
  musicVolume?: number;
  brand?: string;
  durationInSeconds: number;
};

const W = 1080;
const CARD = {x: 50, y: 520, w: 640, h: 480};
const LAD = {x: 730, y: 330, w: 310, row: 118};
const LEVEL_COL = ['#2E9E5B', '#2E9E5B', '#2E9E5B', '#7DB536', '#C9B22E', '#E9A23B', '#E9803B', '#E2603A', '#D8412F', '#B5232A'];
const INK = '#0B1226';
const GOLD = '#E9B44C';
const PAPER = '#F4EEDF';

/** Zeiten je Runde (falls nicht aus der Stimme gesetzt): Start, Auflösung, Ende */
export const ladderTimes = (s: LadderStory) => {
  const intro = s.timing?.intro ?? 1.6;
  const think = s.timing?.think ?? 2.2;
  const rev = s.timing?.reveal ?? 1.5;
  let t = intro;
  return s.rounds.map((r) => {
    const start = r.start ?? t;
    const reveal = r.reveal ?? start + 0.35 + think;
    const end = r.end ?? reveal + rev;
    t = end;
    return {start, reveal, end, fly: reveal + 0.75};
  });
};
export const ladderDuration = (s: LadderStory) => {
  const ts = ladderTimes(s);
  return Math.max(ts[ts.length - 1].end + 0.5, s.durationInSeconds ?? 0);
};

export const FlagLadder: React.FC<LadderStory> = (story) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const n = story.rounds.length;
  const ts = ladderTimes(story);
  let idx = ts.findIndex((x) => t < x.end);
  if (idx < 0) idx = n - 1;
  const r = story.rounds[idx];
  const tm = ts[idx];
  const inRound = t >= tm.start;
  const revealed = t >= tm.reveal;
  const thinking = inRound && !revealed;
  const theme = themeFor(story.id, story.bg);
  const flyP = interpolate(t, [tm.fly, tm.fly + 0.45], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const pop = spring({frame: Math.max(0, Math.round((t - tm.start) * fps)), fps, config: {damping: 18, stiffness: 170}});
  const thinkLen = tm.reveal - tm.start - 0.35;
  const left = thinking ? Math.max(0, 1 - (t - tm.start - 0.35) / thinkLen) : 0;
  const slotY = (i: number) => LAD.y + i * LAD.row;
  // Gastgeber
  let mood: Mood = 'calm';
  if (thinking && left < 0.5) mood = 'angry';
  if (revealed) mood = 'happy';
  const bubbleOn = !!r.bubble && t >= tm.start + 0.3 && t < tm.end;
  const hop = revealed ? Math.sin(Math.min(1, (t - tm.reveal) / 0.5) * Math.PI) * 60 : Math.sin(t * 5) * 6;
  const hostFlag = story.host ?? 'un';
  const introP = spring({frame, fps, config: {damping: 12}});

  return (
    <AbsoluteFill style={{background: INK, overflow: 'hidden'}}>
      <Scene theme={theme} t={t} />

      {/* Kopf */}
      <div style={{position: 'absolute', left: 48, top: 64, fontFamily: FONT, fontWeight: 900, fontSize: 46, color: INK, background: GOLD, padding: '6px 24px', borderRadius: 30}}>
        {Math.min(n, idx + 1)}/{n}
      </div>
      <div style={{position: 'absolute', right: 52, top: 70, fontFamily: SERIF, fontSize: 44, color: PAPER, textShadow: outline(INK, 3)}}>{story.brand ?? 'Could You Pass?'}</div>
      <div style={{position: 'absolute', left: 0, width: 720, top: 160, textAlign: 'center', transform: `scale(${introP})`}}>
        <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 50, color: PAPER, textShadow: outline(INK, 5), lineHeight: 1}}>{story.kicker ?? 'CAN YOU GET'}</div>
        <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 118, color: GOLD, textShadow: `${outline(INK, 8)}, 0 10px 0 ${INK}`, lineHeight: 1.05}}>ALL {n}?</div>
      </div>

      {/* Leiter */}
      {story.rounds.map((rd, i) => {
        const done = i < idx || (i === idx && flyP >= 1);
        const active = i === idx && inRound && !done;
        return (
          <div key={i} style={{position: 'absolute', left: LAD.x, top: slotY(i), width: LAD.w, height: LAD.row - 14, display: 'flex', alignItems: 'center', gap: 12, background: active ? 'rgba(233,180,76,0.35)' : 'rgba(11,18,38,0.55)', border: `4px solid ${active ? GOLD : 'rgba(255,255,255,0.18)'}`, borderRadius: 18, padding: '0 10px', boxSizing: 'border-box'}}>
            <div style={{width: 62, height: 62, borderRadius: '50%', background: LEVEL_COL[Math.min(9, Math.round((i * 9) / Math.max(1, n - 1)))], display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 34, color: '#fff', textShadow: outline(INK, 2), flexShrink: 0, border: `3px solid ${INK}`}}>{i + 1}</div>
            {done ? (
              <>
                <Img src={staticFile(`flags/${rd.flag}.svg`)} style={{width: 84, height: 63, objectFit: 'fill', borderRadius: 4, border: `2px solid ${INK}`, flexShrink: 0}} />
                <div style={{fontFamily: FONT, fontWeight: 900, fontSize: rd.name.length > 9 ? 15.5 : rd.name.length > 7 ? 18 : rd.name.length > 5 ? 22 : 26, color: '#fff', textShadow: outline(INK, 2), lineHeight: 1.05, overflow: 'hidden'}}>{rd.name.toUpperCase()}</div>
              </>
            ) : (
              <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 40, color: 'rgba(255,255,255,0.45)'}}>?</div>
            )}
          </div>
        );
      })}

      {/* Flaggen-Karte */}
      {inRound && flyP < 1 ? (
        <div
          style={{
            position: 'absolute',
            left: interpolate(flyP, [0, 1], [CARD.x, LAD.x + 82]),
            top: interpolate(flyP, [0, 1], [CARD.y, slotY(idx) + 18]),
            width: CARD.w,
            height: CARD.h,
            transformOrigin: flyP > 0 ? '0 0' : '50% 50%',
            transform: `scale(${flyP > 0 ? interpolate(flyP, [0, 1], [1, 84 / CARD.w]) : Math.min(1.02, pop)})`,
            background: PAPER,
            borderRadius: 16,
            padding: 16,
            boxSizing: 'border-box',
            border: `6px solid ${revealed ? '#3DA56A' : PAPER}`,
            boxShadow: '0 14px 0 rgba(0,0,0,0.35)',
          }}
        >
          <Img src={staticFile(`flags/${r.flag}.svg`)} style={{width: '100%', height: '100%', objectFit: 'fill', borderRadius: 4, border: '1px solid rgba(0,0,0,0.15)', boxSizing: 'border-box'}} />
        </div>
      ) : null}

      {/* Zeitbalken / Name */}
      {thinking ? (
        <div style={{position: 'absolute', left: CARD.x + 20, top: CARD.y + CARD.h + 50, width: CARD.w - 40, height: 34, borderRadius: 20, background: 'rgba(11,18,38,0.6)', border: `4px solid ${INK}`, overflow: 'hidden'}}>
          <div style={{width: `${left * 100}%`, height: '100%', background: left > 0.5 ? '#3DA56A' : left > 0.25 ? GOLD : '#D8412F'}} />
        </div>
      ) : null}
      {revealed && flyP < 1 ? (
        <div style={{position: 'absolute', left: CARD.x - 40, width: CARD.w + 80, top: CARD.y + CARD.h + 30, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: r.name.length > 12 ? 76 : 96, color: GOLD, textShadow: `${outline(INK, 7)}, 0 8px 0 ${INK}`, transform: `scale(${spring({frame: Math.round((t - tm.reveal) * fps), fps, config: {damping: 10, stiffness: 200}})})`}}>
          {r.name.toUpperCase()}
        </div>
      ) : null}

      {/* Gastgeber-Ball + Sprechblase */}
      <div style={{position: 'absolute', left: 120, top: 1390 - hop, width: 394, height: 394, transform: 'scale(1)', transformOrigin: '50% 100%'}}>
        <Ball id="host" flag={hostFlag} mood={mood} facing={1} />
      </div>
      {bubbleOn ? (
        <div style={{position: 'absolute', left: 330, top: 1200 - hop, maxWidth: 420, background: '#fff', border: `6px solid ${INK}`, borderRadius: 34, padding: '16px 26px', fontFamily: FONT, fontWeight: 900, fontSize: 44, color: INK, transform: `scale(${spring({frame: Math.round((t - tm.start - 0.3) * fps), fps, config: {damping: 11}})})`, transformOrigin: '0% 100%'}}>
          {r.bubble}
        </div>
      ) : null}

      {/* Ton */}
      {story.music ? <Audio src={staticFile(story.music)} volume={story.musicVolume ?? 0.1} loop /> : null}
      {story.hook?.audio ? <Audio src={staticFile(story.hook.audio)} /> : null}
      {story.rounds.map((rd, i) => (
        <React.Fragment key={i}>
          {i === n - 1 ? (
            <Sequence from={Math.round((ts[i].start + 0.4) * fps)} durationInFrames={Math.round(1.6 * fps)}>
              <Audio src={staticFile('sfx/cc0/drumroll-3.wav')} volume={0.45} />
            </Sequence>
          ) : null}
          {i === n - 1 ? (
            <Sequence from={Math.round(ts[i].fly * fps)} durationInFrames={Math.round(1.2 * fps)}>
              <Audio src={staticFile('sfx/cc0/cheer-3.wav')} volume={0.6} />
            </Sequence>
          ) : null}
          <Sequence from={Math.round(ts[i].start * fps)} durationInFrames={Math.round(0.6 * fps)}>
            <Audio src={staticFile('sfx/cc0/whoosh-2.wav')} volume={0.3} />
          </Sequence>
          {rd.qAudio ? (
            <Sequence from={Math.round(ts[i].start * fps)}>
              <Audio src={staticFile(rd.qAudio)} />
            </Sequence>
          ) : null}
          {(i === n - 1 ? [] : [0, 1]).map((k) => (
            <Sequence key={k} from={Math.round((ts[i].start + 0.5 + k) * fps)} durationInFrames={Math.round(0.6 * fps)}>
              <Audio src={staticFile('sfx/cc0/tick-2.wav')} volume={0.5} />
            </Sequence>
          ))}
          <Sequence from={Math.round(ts[i].reveal * fps)} durationInFrames={Math.round(1.4 * fps)}>
            <Audio src={staticFile('sfx/cc0/correct-1.wav')} volume={0.55} />
          </Sequence>
          {rd.aAudio ? (
            <Sequence from={Math.round(ts[i].reveal * fps)}>
              <Audio src={staticFile(rd.aAudio)} />
            </Sequence>
          ) : null}
          <Sequence from={Math.round(ts[i].fly * fps)} durationInFrames={Math.round(0.8 * fps)}>
            <Audio src={staticFile('sfx/cc0/pop-1.wav')} volume={0.55} />
          </Sequence>
        </React.Fragment>
      ))}
    </AbsoluteFill>
  );
};
