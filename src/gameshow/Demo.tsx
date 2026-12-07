// Animierte Gameshow-Demo (Phase 2): spielt einen vorberechneten Zeitplan (autopilot/gameshow/build_demo.py) in einem Theme.
// Sound zentral über SOUND_PROFILES (Lautstärken an einer Stelle), Musik wird unter der Stimme abgesenkt (Ducking).
import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {F, Logo, stateAt, useGameshowFonts, type TimedRound, type Timing} from './engine';
import {THEMES, type ThemeId} from './themes';
import * as GrandQuiz from './themes/GrandQuiz';
import * as Investigators from './themes/Investigators';

type Snd = {src: string; vol: number};
export type SoundProfile = {
  music: Snd;
  enter?: Snd;
  type?: Snd;
  tick: Snd;
  tickFinal?: Snd;
  preReveal?: Snd;
  correct: Snd;
  correct2?: Snd;
  transition?: Snd;
  level: Snd;
  final?: Snd;
  duck: number;
};

export const SOUND_PROFILES: Partial<Record<ThemeId, SoundProfile>> = {
  'grand-quiz': {
    music: {src: 'sfx/pack-v2/music-loop-long.mp3', vol: 0.5},
    enter: {src: 'sfx/pack-v2/whoosh.wav', vol: 0.5},
    tick: {src: 'sfx/pack-v2/tick.wav', vol: 0.55},
    tickFinal: {src: 'sfx/pack-v2/tick-final.wav', vol: 0.6},
    preReveal: {src: 'sfx/gameshow/grand-quiz/drumroll.wav', vol: 0.35},
    correct: {src: 'sfx/pack-v2/correct.wav', vol: 0.7},
    correct2: {src: 'sfx/gameshow/grand-quiz/applause.wav', vol: 0.35},
    level: {src: 'sfx/pack-v2/level-up.wav', vol: 0.65},
    final: {src: 'sfx/pack-v2/final-fanfare.wav', vol: 0.7},
    duck: 0.35,
  },
  'flag-investigators': {
    music: {src: 'sfx/gameshow/investigators/music-mystery.wav', vol: 0.55},
    enter: {src: 'sfx/gameshow/investigators/paper.wav', vol: 0.6},
    type: {src: 'sfx/gameshow/investigators/typewriter.wav', vol: 0.45},
    tick: {src: 'sfx/gameshow/investigators/clock-tick.wav', vol: 0.6},
    correct: {src: 'sfx/gameshow/investigators/shutter.wav', vol: 0.6},
    correct2: {src: 'sfx/gameshow/investigators/stamp.wav', vol: 0.7},
    level: {src: 'sfx/pack-v2/level-up.wav', vol: 0.5},
    duck: 0.4,
  },
};

const LEVEL_VIEWS: Partial<Record<ThemeId, React.FC<{level: string; p: number; long?: boolean}>>> = {
  'grand-quiz': GrandQuiz.Level,
  'flag-investigators': Investigators.Level,
};

export type DemoProps = {
  theme: ThemeId;
  format: 'short' | 'long';
  timing: Timing;
  rounds: TimedRound[];
  levels: {at: number; dur: number; level: string; audio?: string}[];
  outro: {start: number; text: string; sub?: string};
  durationInSeconds: number;
};

const At: React.FC<{t: number; s: Snd; fps: number}> = ({t, s, fps}) => (
  <Sequence from={Math.max(0, Math.round(t * fps))} layout="none">
    <Audio src={staticFile(s.src)} volume={s.vol} />
  </Sequence>
);

export const GameshowDemo: React.FC<DemoProps> = (p) => {
  useGameshowFonts();
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const time = frame / fps;
  const T = THEMES[p.theme];
  const View = p.format === 'short' ? T.Short : T.Long;
  const snd = SOUND_PROFILES[p.theme]!;
  const LevelView = LEVEL_VIEWS[p.theme];
  const lv = p.levels.find((l) => time >= l.at && time < l.at + l.dur);
  // Sprachfenster für Ducking
  const voice: [number, number][] = p.rounds.flatMap((r) => [
    [r.start, r.start + ((r as unknown as {qDur?: number}).qDur ?? 1.5)],
    [r.revealAt + 0.2, r.revealAt + 0.2 + ((r as unknown as {aDur?: number}).aDur ?? 1.5)],
  ]);
  const musicVol = (f: number) => {
    const t = f / fps;
    const talking = voice.some(([a, b]) => t >= a - 0.1 && t <= b + 0.1);
    const fadeOut = interpolate(t, [p.durationInSeconds - 1, p.durationInSeconds], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    return snd.music.vol * 0.25 * (talking ? snd.duck : 1) * fadeOut;
  };
  const inOutro = time >= p.outro.start;
  // Scrollstopper: erste Runde ist ab Frame 0 komplett sichtbar (Frage + Flaggen), keine Eingangsanimation
  const first = (st: ReturnType<typeof stateAt>) => (st.r === p.rounds[0] ? {...st, enter: 1} : st);
  const roundTime = lv ? lv.at - 0.001 : Math.min(time, p.outro.start - 0.001);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <View s={first(stateAt(p.rounds, roundTime, fps, frame, p.timing))} />
      {lv && LevelView ? <LevelView level={lv.level} p={(time - lv.at) / lv.dur} long={p.format === 'long'} /> : null}
      {inOutro ? (
        <AbsoluteFill style={{background: p.theme === 'grand-quiz' ? '#202040' : '#1E201E', alignItems: 'center', justifyContent: 'center', gap: 30}}>
          <div style={{fontFamily: p.theme === 'grand-quiz' ? F.archivo : F.anton, fontSize: p.format === 'short' ? 110 : 130, color: p.theme === 'grand-quiz' ? '#F5B82E' : '#E5D5AE', textAlign: 'center', lineHeight: 1.05}}>{p.outro.text}</div>
          {p.outro.sub ? <div style={{fontFamily: p.theme === 'grand-quiz' ? F.sora : F.mono, fontWeight: 800, fontSize: p.format === 'short' ? 52 : 56, color: '#F8F3E7', textAlign: 'center'}}>{p.outro.sub}</div> : null}
          <Logo size={p.format === 'short' ? 90 : 100} />
        </AbsoluteFill>
      ) : null}
      {/* Ton */}
      <Audio src={staticFile(snd.music.src)} volume={musicVol} loop />
      {p.rounds.map((r, i) => {
        const think = r.revealAt - r.thinkStart;
        const ticks = Array.from({length: Math.round(think)}, (_, k) => r.thinkStart + k);
        return (
          <React.Fragment key={i}>
            {snd.enter ? <At t={r.start} s={snd.enter} fps={fps} /> : null}
            {snd.type ? <At t={r.start + 0.1} s={snd.type} fps={fps} /> : null}
            {r.qAudio ? <At t={r.start + 0.05} s={{src: r.qAudio, vol: 1}} fps={fps} /> : null}
            {ticks.map((tt, k) => (
              <At key={k} t={tt} s={k === ticks.length - 1 && snd.tickFinal ? snd.tickFinal : snd.tick} fps={fps} />
            ))}
            {snd.preReveal ? <At t={r.revealAt - 1.6} s={snd.preReveal} fps={fps} /> : null}
            <At t={r.revealAt} s={snd.correct} fps={fps} />
            {snd.correct2 ? <At t={r.revealAt + 0.12} s={snd.correct2} fps={fps} /> : null}
            {r.aAudio ? <At t={r.revealAt + 0.2} s={{src: r.aAudio, vol: 1}} fps={fps} /> : null}
          </React.Fragment>
        );
      })}
      {p.levels.map((l, i) => (
        <React.Fragment key={i}>
          <At t={l.at} s={snd.level} fps={fps} />
          {l.audio ? <At t={l.at + 0.3} s={{src: l.audio, vol: 1}} fps={fps} /> : null}
        </React.Fragment>
      ))}
      {snd.final ? <At t={p.outro.start} s={snd.final} fps={fps} /> : null}
    </AbsoluteFill>
  );
};
