// Format "Flag Story" (story.type "flagstory") – eine Flagge verändert sich Schritt für Schritt mit der Erzählung:
// Element ein-/ausblenden, Flagge drehen, spiegeln (z. B. Philippinen im Krieg), Vorder-/Rückseite umklappen
// (z. B. Paraguay). Jede Szene ("beat") setzt den Zielzustand, der Übergang wird weich animiert.
// Untertitel 1 Wort wie bei flashlight (captions), Musik longv3/bed3.wav, Klänge nur aus sfx/cc0/.
// Flaggen: flag-icons (MIT) bzw. Dateien mit Eintrag in assets.json / image-credits.json. Eigene Grafik, ≤ 30 s.
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont as loadInter} from '@remotion/google-fonts/Inter';

const FONT = loadInter('normal', {weights: ['800', '900'], subsets: ['latin', 'latin-ext']}).fontFamily;

export type FlagOverlay = {
  id: string;
  src?: string; // Bild aus public/ (nur mit belegten Rechten)
  color?: string; // oder Farbfläche (z. B. um ein Element zu verdecken)
  round?: boolean; // Ellipse statt Rechteck (z. B. ausgeschnittenes Loch, Rumänien 1989)
  edge?: string; // Randfarbe der Fläche (z. B. ausgefranster Stoffrand)
  x: number; // relativ zur Flagge 0..1
  y: number;
  w: number;
  h: number;
};
export type FlagState = {
  flag: string; // public/flags/<flag>.svg
  back?: string; // Rückseite (Pfad in public/), sonst gleiche Flagge gespiegelt
  side?: 'front' | 'back';
  rotate?: number; // Grad
  flipY?: boolean; // vertikal gespiegelt (oben/unten getauscht)
  show?: string[]; // ids der sichtbaren Overlays
  label?: string; // kurzer Text unter der Flagge (z. B. "PEACE" / "WAR")
  labelColor?: string;
  highlight?: {x: number; y: number; w: number; h: number}; // Rahmen um ein Detail
};
export type FlagBeat = {
  start: number;
  end: number;
  text: string; // gesprochener Satz
  audio?: string;
  state: FlagState;
  question?: boolean; // Rate-Moment: Countdown-Balken bis end
  audioDelay?: number; // Sprechbeginn nach start (s), gesetzt von autopilot/flagstory_voice.py
};
export type FlagStoryProps = {
  id: string;
  type: 'flagstory';
  title: string;
  header?: string;
  music?: string;
  musicVolume?: number;
  overlays?: FlagOverlay[];
  beats: FlagBeat[];
  captions: {w: string; s: number; e: number}[];
  outro?: {text: string; sub?: string};
  durationInSeconds: number;
  brand?: string;
};

const FR = {x: 90, y: 470, w: 900, h: 600};
const C = {ink: '#0B1226', paper: '#F4EEDF', gold: '#E9B44C', sky1: '#16224A', sky2: '#2B3F7A', red: '#D7263D', green: '#2E8B57'};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const TR = 0.6; // Übergangsdauer in s
const outline = (c: string, w: number) => {
  const s: string[] = [];
  for (let a = 0; a < 16; a++) s.push(`${(Math.cos((a / 16) * 2 * Math.PI) * w).toFixed(1)}px ${(Math.sin((a / 16) * 2 * Math.PI) * w).toFixed(1)}px 0 ${c}`);
  return s.join(',');
};

const ease = Easing.bezier(0.45, 0, 0.55, 1);

export const flagStoryDuration = (p: FlagStoryProps) => p.durationInSeconds;

export const FlagStory: React.FC<FlagStoryProps> = (story) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const beats = story.beats;
  let bi = beats.findIndex((b) => t < b.end);
  if (bi === -1) bi = beats.length - 1;
  const b = beats[bi];
  const prev = bi > 0 ? beats[bi - 1].state : b.state;
  const cur = b.state;
  const k = interpolate(t, [b.start, b.start + TR], [0, 1], {...clamp, easing: ease});
  const lerp = (a: number, c: number) => a + (c - a) * k;

  // Zustand interpolieren
  const rot = lerp(prev.rotate ?? 0, cur.rotate ?? 0);
  const sy = lerp(prev.flipY ? -1 : 1, cur.flipY ? -1 : 1); // geht durch 0 → "Umklappen" um die waagrechte Achse
  const sideA = prev.side === 'back' ? 180 : 0;
  const sideB = cur.side === 'back' ? 180 : 0;
  const ry = lerp(sideA, sideB); // Drehung um die senkrechte Achse
  const showBack = ry > 90;
  const flagSrc = prev.flag !== cur.flag && k < 0.5 ? prev.flag : cur.flag;
  const backSrc = cur.back ?? prev.back;
  const shown = (id: string) => {
    const a = prev.show?.includes(id) ? 1 : 0;
    const c = cur.show?.includes(id) ? 1 : 0;
    return a + (c - a) * k;
  };
  const enter = spring({frame, fps, config: {damping: 16, stiffness: 120}});
  const beatIn = spring({frame: frame - Math.round(b.start * fps), fps, config: {damping: 12}});
  const cap = story.captions.find((c) => t >= c.s && t < c.e + 0.08);
  const outroOn = story.outro && t >= beats[beats.length - 1].end;
  const outroK = outroOn ? spring({frame: frame - Math.round(beats[beats.length - 1].end * fps), fps, config: {damping: 14}}) : 0;
  const qLeft = b.question ? interpolate(t, [b.start, b.end], [1, 0], clamp) : 0;
  const swing = Math.sin(t * 1.3) * 1.2; // Flagge "lebt" leicht

  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.sky1} 0%, ${C.sky2} 100%)`, overflow: 'hidden'}}>
      {/* Kopfzeile */}
      <div style={{position: 'absolute', top: 110, left: 40, right: 40, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 72, lineHeight: 1.05, color: '#fff', textShadow: outline(C.ink, 6)}}>
        {story.header ?? 'FLAG STORY'}
      </div>
      {/* Szenen-Zähler */}
      <div style={{position: 'absolute', top: 300, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 14}}>
        {beats.map((_, i) => (
          <div key={i} style={{width: i === bi ? 46 : 18, height: 18, borderRadius: 9, background: i <= bi ? C.gold : 'rgba(255,255,255,0.3)', border: `3px solid ${C.ink}`}} />
        ))}
      </div>
      {/* Fahnenstange */}
      <div style={{position: 'absolute', left: FR.x - 34, top: FR.y - 60, width: 18, height: FR.h + 520, background: 'linear-gradient(90deg,#8C8C8C,#E6E6E6,#8C8C8C)', borderRadius: 9, border: `3px solid ${C.ink}`}} />
      <div style={{position: 'absolute', left: FR.x - 45, top: FR.y - 82, width: 40, height: 40, borderRadius: 20, background: C.gold, border: `3px solid ${C.ink}`}} />
      {/* Flagge */}
      <div style={{position: 'absolute', left: FR.x, top: FR.y, width: FR.w, height: FR.h, perspective: 2200, transform: `scale(${0.85 + 0.15 * enter})`}}>
        <div
          style={{
            position: 'absolute',
            inset: 0,
            transform: `rotate(${rot + swing}deg) rotateY(${ry}deg) scaleY(${Math.abs(sy) < 0.02 ? 0.02 * Math.sign(sy || 1) : sy})`,
            transformOrigin: '50% 50%',
            borderRadius: 10,
            overflow: 'hidden',
            border: `8px solid ${C.paper}`,
            boxShadow: '0 22px 0 rgba(0,0,0,0.3)',
            background: '#fff',
          }}
        >
          {showBack ? (
            <div style={{position: 'absolute', inset: 0, transform: 'scaleX(-1)'}}>
              <Img src={staticFile(backSrc ?? `flags/${flagSrc}.svg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill', transform: backSrc ? undefined : 'scaleX(-1)'}} />
            </div>
          ) : (
            <Img src={staticFile(`flags/${flagSrc}.svg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'fill'}} />
          )}
          {(story.overlays ?? []).map((o) => {
            const a = shown(o.id);
            if (a <= 0.001) return null;
            const style: React.CSSProperties = {position: 'absolute', left: `${o.x * 100}%`, top: `${o.y * 100}%`, width: `${o.w * 100}%`, height: `${o.h * 100}%`, opacity: a, transform: `scale(${0.7 + 0.3 * a})`};
            return o.src ? <Img key={o.id} src={staticFile(o.src)} style={{...style, objectFit: 'contain'}} /> : <div key={o.id} style={{...style, background: o.color ?? '#fff', borderRadius: o.round ? '50%' : undefined, border: o.edge ? `10px dashed ${o.edge}` : undefined, boxSizing: 'border-box', boxShadow: o.round ? 'inset 0 10px 24px rgba(0,0,0,0.45)' : undefined}} />;
          })}
          {cur.highlight ? (
            <div
              style={{
                position: 'absolute',
                left: `${cur.highlight.x * 100}%`,
                top: `${cur.highlight.y * 100}%`,
                width: `${cur.highlight.w * 100}%`,
                height: `${cur.highlight.h * 100}%`,
                border: `10px solid ${C.gold}`,
                borderRadius: 18,
                boxShadow: `0 0 0 6px ${C.ink}`,
                opacity: k,
                transform: `scale(${1 + 0.04 * Math.sin(t * 7)})`,
              }}
            />
          ) : null}
        </div>
      </div>
      {/* Label unter der Flagge */}
      {cur.label ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: FR.y + FR.h + 60, display: 'flex', justifyContent: 'center', transform: `scale(${beatIn})`}}>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 62, color: '#fff', background: cur.labelColor ?? C.green, padding: '10px 44px', borderRadius: 50, border: '6px solid #fff', boxShadow: '0 8px 0 rgba(0,0,0,0.35)'}}>{cur.label}</div>
        </div>
      ) : null}
      {/* Rate-Moment */}
      {b.question ? (
        <div style={{position: 'absolute', left: 140, right: 140, top: FR.y + FR.h + 190, height: 26, borderRadius: 13, background: 'rgba(255,255,255,0.25)', border: `4px solid ${C.ink}`, overflow: 'hidden'}}>
          <div style={{width: `${qLeft * 100}%`, height: '100%', background: qLeft < 0.3 ? C.red : C.gold}} />
        </div>
      ) : null}
      {/* 1-Wort-Untertitel */}
      {cap && !outroOn ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: 1420, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 112, color: '#fff', textShadow: outline(C.ink, 9), transform: `scale(${interpolate(t, [cap.s, cap.s + 0.08], [0.85, 1], clamp)})`}}>
          {cap.w.toUpperCase()}
        </div>
      ) : null}
      {/* Abspann */}
      {outroOn && story.outro ? (
        <AbsoluteFill style={{background: 'rgba(11,18,38,0.82)', alignItems: 'center', justifyContent: 'center', gap: 30, transform: `scale(${0.85 + 0.15 * outroK})`}}>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 96, color: C.gold, textShadow: outline(C.ink, 7), textAlign: 'center', padding: '0 60px'}}>{story.outro.text}</div>
          {story.outro.sub ? <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 56, color: '#fff', textShadow: outline(C.ink, 5)}}>{story.outro.sub}</div> : null}
        </AbsoluteFill>
      ) : null}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 70, textAlign: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 36, color: 'rgba(255,255,255,0.75)'}}>{story.brand ?? 'COULD YOU PASS?'}</div>

      {/* Ton */}
      {story.music ? <Audio src={staticFile(story.music)} volume={story.musicVolume ?? 0.08} loop /> : null}
      {beats.map((x, i) => (
        <React.Fragment key={i}>
          {i > 0 && JSON.stringify(x.state) !== JSON.stringify(beats[i - 1].state) ? (
            <Sequence from={Math.round(Math.max(0, x.start - 0.1) * fps)} durationInFrames={fps}>
              <Audio src={staticFile('sfx/cc0/whoosh-1.wav')} volume={0.3} />
            </Sequence>
          ) : null}
          {x.question ? (
            <Sequence from={Math.round(x.start * fps)} durationInFrames={Math.max(1, Math.round((x.end - x.start) * fps))}>
              <Audio src={staticFile('sfx/cc0/tick-1.wav')} volume={0.4} loop />
            </Sequence>
          ) : null}
          {i > 0 && beats[i - 1].question ? (
            <Sequence from={Math.round(x.start * fps)} durationInFrames={2 * fps}>
              <Audio src={staticFile('sfx/cc0/correct-1.wav')} volume={0.55} />
            </Sequence>
          ) : null}
          {x.audio ? (
            <Sequence from={Math.round((x.start + (x.audioDelay ?? 0)) * fps)}>
              <Audio src={staticFile(x.audio)} />
            </Sequence>
          ) : null}
        </React.Fragment>
      ))}
    </AbsoluteFill>
  );
};
