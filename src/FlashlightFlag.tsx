// Format "Flashlight Flag Quiz" (story.type "flashlight") – eine Flagge liegt im Dunkeln, ein Lichtkegel
// wandert schnell darüber und zeigt nur Ausschnitte. Drei Länder-Bälle (cast) raten laut (eigene Stimmen),
// dann Auflösung mit Tag-Himmel. Letzte Runde ("open") bleibt offen → „COMMENT YOUR ANSWER!“ (Loop + Kommentare).
// Eigene Figuren/Grafik (Länder-Bälle aus FlagDuel), Flaggen: flag-icons (MIT). Zeiten setzt autopilot/flashlight_voice.py.
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont as loadInter} from '@remotion/google-fonts/Inter';
import {Ball, Ground, Stars, outline, rnd, type Mood} from './FlagDuel';

const FONT = loadInter('normal', {weights: ['800', '900'], subsets: ['latin', 'latin-ext']}).fontFamily;

type Guess = {who: number; text: string; correct?: boolean; audio?: string; start: number; end: number};
type FRound = {
  flag: string;
  name: string;
  open?: boolean;
  path: [number, number][];
  radius?: number;
  lines: {q: string; a: string};
  guesses: Guess[];
  start: number;
  lightStart: number;
  lightEnd: number;
  reveal: number;
  aStart: number;
  end: number;
  qAudio?: string;
  aAudio?: string;
};
export type FlashlightStory = {
  id: string;
  type: 'flashlight';
  title: string;
  header?: string;
  music?: string;
  musicVolume?: number;
  cast: {flag: string; name: string; voice?: string}[];
  rounds: FRound[];
  captions: {w: string; s: number; e: number; who?: number}[];
  durationInSeconds: number;
  brand?: string;
};

const W = 1080;
const FR = {x: 60, y: 330, w: 960, h: 720};
const BALL_X = [215, 540, 865];
const BALL_Y = 1560;
const C = {gold: '#E9B44C', paper: '#F4EEDF', ink: '#0B1226', green: '#2E8B57', red: '#D7263D', night: '#0E1730', night2: '#1B2B4F', day: '#3FA9F5', day2: '#A7DBFF'};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

const mix = (a: string, b: string, k: number) => {
  const h = (s: string) => [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16));
  const [x, y] = [h(a), h(b)];
  return `rgb(${x.map((v, i) => Math.round(v + (y[i] - v) * k)).join(',')})`;
};

// Lichtkegel-Position entlang der Wegpunkte (weiche Übergänge, Tempo leicht schwankend)
const lightPos = (path: [number, number][], k: number) => {
  const n = path.length - 1;
  const f = Math.min(n - 1e-6, Math.max(0, k * n));
  const i = Math.floor(f);
  const u = f - i;
  const e = u * u * (3 - 2 * u);
  return [path[i][0] + (path[i + 1][0] - path[i][0]) * e, path[i][1] + (path[i + 1][1] - path[i][1]) * e];
};

export const FlashlightFlag: React.FC<FlashlightStory> = (story) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const rounds = story.rounds;
  const idx = Math.max(0, rounds.findIndex((r) => t < r.end) === -1 ? rounds.length - 1 : rounds.findIndex((r) => t < r.end));
  const r = rounds[idx];
  const last = idx === rounds.length - 1;
  const revealed = !r.open && t >= r.reveal;
  const rk = revealed ? interpolate(t, [r.reveal, r.reveal + 0.35], [0, 1], clamp) : 0;
  const lightOn = t >= r.lightStart && t < r.lightEnd;
  // Tag/Nacht
  const day = rk;
  const sky1 = mix(C.night, C.day, day);
  const sky2 = mix(C.night2, C.day2, day);
  // Kamera-Drift (ständige leichte Bewegung)
  const drift = Math.sin(t * 0.9) * 18;
  const groundShift = (t * 60) % 200;

  // Untertitel: aktuelles Wort
  const cap = story.captions.find((c) => t >= c.s && t < c.e + 0.08);
  const speaking = rounds.flatMap((x) => x.guesses).find((g) => t >= g.start && t < g.end + 0.1);

  // Lichtkegel
  const k = interpolate(t, [r.lightStart, r.lightEnd], [0, 1], clamp);
  const [lx, ly] = lightPos(r.path, k);
  const rad = (r.radius ?? 0.1) * FR.w;
  const flicker = 1 + 0.04 * Math.sin(t * 40);
  const darkOverlay = lightOn
    ? `radial-gradient(circle at ${lx * FR.w}px ${ly * FR.h}px, rgba(0,0,0,0) 0px, rgba(0,0,0,0) ${rad * flicker}px, rgba(3,5,12,1) ${rad * flicker + 28}px)`
    : 'rgba(3,5,12,1)';
  const qPulse = 1 + 0.06 * Math.sin(t * 6);
  const pop = revealed ? spring({frame: frame - Math.round(r.reveal * fps), fps, config: {damping: 11}}) : 0;
  const roundIn = spring({frame: frame - Math.round(r.start * fps), fps, config: {damping: 14}});

  const counter = last ? 'LAST ONE!' : `FLAG ${idx + 1}/${rounds.length}`;
  const commentOn = r.open && t >= r.aStart;

  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${sky1} 0%, ${sky2} 70%)`, overflow: 'hidden'}}>
      <div style={{position: 'absolute', inset: 0, opacity: 1 - day}}>
        <Stars />
      </div>
      {/* Mond / Sonne */}
      <div style={{position: 'absolute', right: 70, top: 120 + drift * 0.3, width: 110, height: 110, borderRadius: '50%', background: day > 0.5 ? '#FFD447' : '#E8E4D8', boxShadow: day > 0.5 ? '0 0 60px #FFD447' : '0 0 40px rgba(232,228,216,0.5)'}} />
      <div style={{position: 'absolute', inset: 0, transform: `translateX(${-groundShift * 0.15}px) translateY(${120}px)`}}>
        <Ground />
      </div>
      {/* Kopfzeile */}
      <div style={{position: 'absolute', top: 96, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 66, color: '#fff', textShadow: outline(C.ink, 6)}}>{story.header ?? "WHO'S IN THE DARK?"}</div>
      <div style={{position: 'absolute', top: 190, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 46, color: last ? '#FF5A6E' : C.gold, textShadow: outline(C.ink, 5), transform: `scale(${0.8 + 0.2 * roundIn})`}}>{counter}</div>
      {/* Flaggen-Rahmen */}
      <div style={{position: 'absolute', left: FR.x, top: FR.y + drift * 0.2, width: FR.w, height: FR.h, borderRadius: 18, overflow: 'hidden', border: `8px solid ${revealed ? C.paper : '#2A3557'}`, boxShadow: '0 18px 0 rgba(0,0,0,0.35)', transform: `scale(${1 + 0.05 * Math.sin(Math.min(1, pop) * Math.PI)})`}}>
        <Img src={staticFile(`flags/${r.flag}.svg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill'}} />
        {!revealed || rk < 1 ? <div style={{position: 'absolute', inset: 0, background: darkOverlay, opacity: 1 - rk}} /> : null}
        {!lightOn && !revealed ? (
          <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 260, color: r.open && t >= r.aStart ? '#6EC3FF' : C.gold, textShadow: outline(C.ink, 8), transform: `scale(${qPulse})`}}>?</div>
        ) : null}
        {/* Lichtstrahl-Glanz */}
        {lightOn ? <div style={{position: 'absolute', left: lx * FR.w - rad * 1.6, top: ly * FR.h - rad * 1.6, width: rad * 3.2, height: rad * 3.2, borderRadius: '50%', background: 'radial-gradient(circle, rgba(255,250,220,0.18) 0%, rgba(255,250,220,0) 60%)'}} /> : null}
      </div>
      {/* Antwort-Ball + Namensschild */}
      {revealed ? (
        <>
          <div style={{position: 'absolute', left: FR.x - 40, top: FR.y + FR.h - 230, transform: `scale(${0.55 * pop})`, transformOrigin: '30% 70%'}}>
            <Ball flag={r.flag} mood="happy" facing={1} id={`ans-${idx}`} />
          </div>
          <div style={{position: 'absolute', left: 0, right: 0, top: FR.y + FR.h - 40, display: 'flex', justifyContent: 'center', transform: `scale(${pop})`}}>
            <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 64, color: '#fff', background: C.green, padding: '10px 44px', borderRadius: 50, border: '6px solid #fff', boxShadow: '0 8px 0 rgba(0,0,0,0.35)'}}>{r.name}</div>
          </div>
        </>
      ) : null}
      {/* Like/Subscribe nach Runde 1 */}
      {idx === 0 && revealed && t > r.aStart + 0.4 ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: 1180, display: 'flex', justifyContent: 'center', gap: 30, transform: `scale(${spring({frame: frame - Math.round((r.aStart + 0.4) * fps), fps})})`}}>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 46, color: '#fff', background: '#2D6CDF', padding: '10px 34px', borderRadius: 40, border: '5px solid #fff'}}>👍 LIKE</div>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 46, color: '#fff', background: C.red, padding: '10px 34px', borderRadius: 40, border: '5px solid #fff'}}>SUBSCRIBE</div>
        </div>
      ) : null}
      {/* Kommentar-Aufruf (offene letzte Runde) */}
      {commentOn ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: FR.y + FR.h - 46, display: 'flex', justifyContent: 'center', transform: `scale(${1 + 0.05 * Math.sin(t * 8)})`}}>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 58, color: '#fff', background: C.red, padding: '12px 40px', borderRadius: 50, border: '6px solid #fff', boxShadow: '0 8px 0 rgba(0,0,0,0.35)'}}>COMMENT YOUR ANSWER! 👇</div>
        </div>
      ) : null}
      {/* 1-Wort-Untertitel */}
      {cap && !(idx === 0 && revealed && t > r.aStart + 0.4) ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: 1215, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 112, color: cap.who !== undefined ? C.gold : '#fff', textShadow: outline(C.ink, 9), transform: `scale(${interpolate(t, [cap.s, cap.s + 0.08], [0.85, 1], clamp)})`}}>
          {cap.w.toUpperCase()}
        </div>
      ) : null}
      {/* Die drei Länder-Bälle */}
      {story.cast.map((c, i) => {
        const talk = speaking?.who === i && rounds[idx].guesses.includes(speaking);
        const g = r.guesses.find((x) => x.who === i);
        let mood: Mood = 'calm';
        if (revealed && g) mood = g.correct ? 'happy' : 'sad';
        else if (talk) mood = 'happy';
        const bounce = talk ? Math.abs(Math.sin(t * 9)) * 26 : Math.sin(t * 2 + i) * 5;
        return (
          <div key={c.flag} style={{position: 'absolute', left: BALL_X[i] - 140, top: BALL_Y - 140 - bounce, width: 280, textAlign: 'center'}}>
            <div style={{transform: 'scale(0.72)', transformOrigin: '50% 50%', height: 280, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
              <Ball flag={c.flag} mood={mood} facing={i === 0 ? 1 : i === 2 ? -1 : 1} id={`cast-${i}`} />
            </div>
            <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 38, color: talk ? C.gold : '#fff', textShadow: outline(C.ink, 4), marginTop: -6}}>{c.name}</div>
          </div>
        );
      })}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 70, textAlign: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 36, color: 'rgba(255,255,255,0.75)'}}>{story.brand ?? 'COULD YOU PASS?'}</div>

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
          <Sequence from={Math.round(x.lightStart * fps)} durationInFrames={Math.round((x.lightEnd - x.lightStart) * fps)}>
            <Audio src={staticFile('sfx/cc0/tick-2.wav')} volume={0.45} loop />
          </Sequence>
          {x.guesses.map((g, k) =>
            g.audio ? (
              <Sequence key={k} from={Math.round(g.start * fps)}>
                <Audio src={staticFile(g.audio)} />
              </Sequence>
            ) : null,
          )}
          {!x.open ? (
            <Sequence from={Math.round(x.reveal * fps)} durationInFrames={2 * fps}>
              <Audio src={staticFile('sfx/cc0/correct-1.wav')} volume={0.6} />
            </Sequence>
          ) : null}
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
