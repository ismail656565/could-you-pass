import React, {useMemo} from 'react';
import {AbsoluteFill, Audio, interpolate, random, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import * as THREE from 'three';
import {geoEquirectangular, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
import world from 'world-atlas/countries-110m.json';
import {Captions} from './components/Captions';
import type {CaptionWord} from './types';
import {theme} from './theme';

/**
 * "What if…?"-Simulation in echtem 3D (@remotion/three).
 * Eigener Look: Low-Poly-Welt, Erde mit echten Ländergrenzen (world-atlas), Zähler-Overlays.
 */

export type WhatIfBeat = {scene: 'globe' | 'speed' | 'stop' | 'street' | 'wind' | 'poles' | 'restart' | 'end'; text: string; start: number; end: number};
export type WhatIfStory = {
  id: string; title: string; hookText?: string; beats: WhatIfBeat[]; captions: CaptionWord[];
  audio?: string; music?: string; musicVolume?: number; durationInSeconds: number;
};

const W = 1080;
const H = 1920;

// ---------- Erde -----------------------------------------------------------------
const useEarthTexture = () =>
  useMemo(() => {
    const c = document.createElement('canvas');
    c.width = 2048;
    c.height = 1024;
    const ctx = c.getContext('2d')!;
    ctx.fillStyle = '#1d4f91';
    ctx.fillRect(0, 0, c.width, c.height);
    const proj = geoEquirectangular().fitSize([c.width, c.height], {type: 'Sphere'});
    const path = geoPath(proj, ctx);
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    const land = feature(world as any, (world as any).objects.countries) as any;
    ctx.beginPath();
    path(land);
    ctx.fillStyle = '#4caf6e';
    ctx.fill();
    ctx.lineWidth = 1.2;
    ctx.strokeStyle = '#2e7d4f';
    ctx.stroke();
    // Polkappen
    ctx.fillStyle = '#eef6ff';
    ctx.fillRect(0, 0, c.width, 40);
    ctx.fillRect(0, c.height - 70, c.width, 70);
    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.anisotropy = 8;
    return tex;
  }, []);

const Stars: React.FC = () => {
  const geo = useMemo(() => {
    const g = new THREE.BufferGeometry();
    const n = 900;
    const pos = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) {
      const r = 40 + random(`r${i}`) * 30;
      const th = random(`t${i}`) * Math.PI * 2;
      const ph = Math.acos(2 * random(`p${i}`) - 1);
      pos[i * 3] = r * Math.sin(ph) * Math.cos(th);
      pos[i * 3 + 1] = r * Math.sin(ph) * Math.sin(th);
      pos[i * 3 + 2] = r * Math.cos(ph);
    }
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    return g;
  }, []);
  return (
    <points geometry={geo}>
      <pointsMaterial color="#ffffff" size={0.18} sizeAttenuation />
    </points>
  );
};

/** Drehwinkel der Erde: dreht, steht zwischen stopT und restartT still, dreht dann wieder */
const earthAngle = (t: number, stopT: number, restartT: number) => {
  const rate = 0.55; // rad/s (Show-Tempo, nicht maßstabsgetreu)
  if (t < stopT) return t * rate;
  if (t < restartT) return stopT * rate;
  return stopT * rate + (t - restartT) * rate;
};

const Globe: React.FC<{t: number; stopT: number; restartT: number; tilt: number; ring: number; camZ: number; shake: number}> = ({t, stopT, restartT, tilt, ring, camZ, shake}) => {
  const tex = useEarthTexture();
  const a = earthAngle(t, stopT, restartT);
  const sx = Math.sin(t * 61) * shake;
  const sy = Math.cos(t * 47) * shake;
  return (
    <>
      <color attach="background" args={['#04060f']} />
      <ambientLight intensity={0.55} />
      <directionalLight position={[5, 3, 6]} intensity={2.2} />
      <Stars />
      <group position={[sx, 0.9 + sy, -camZ]} rotation={[tilt, 0, 0.41 * (1 - Math.abs(tilt))]}>
        <mesh rotation={[0, a, 0]}>
          <sphereGeometry args={[2.2, 96, 96]} />
          <meshStandardMaterial map={tex} roughness={0.85} metalness={0} />
        </mesh>
        {/* Atmosphäre */}
        <mesh>
          <sphereGeometry args={[2.32, 64, 64]} />
          <meshBasicMaterial color="#7fc4ff" transparent opacity={0.12} side={THREE.BackSide} />
        </mesh>
        {ring > 0 ? (
          <>
            <mesh rotation={[Math.PI / 2, 0, 0]}>
              <torusGeometry args={[2.26, 0.035, 12, 160]} />
              <meshBasicMaterial color="#ff4d3d" transparent opacity={ring} />
            </mesh>
            <mesh position={[0, 2.25, 0]}>
              <sphereGeometry args={[0.11, 24, 24]} />
              <meshBasicMaterial color="#59b8ff" transparent opacity={ring} />
            </mesh>
            <mesh position={[0, -2.25, 0]}>
              <sphereGeometry args={[0.11, 24, 24]} />
              <meshBasicMaterial color="#59b8ff" transparent opacity={ring} />
            </mesh>
          </>
        ) : null}
      </group>
    </>
  );
};

// ---------- Straße ---------------------------------------------------------------
const CAR_COLORS = ['#e94b3c', '#f5c242', '#3a86ff', '#ffffff', '#2ec4b6', '#ff8fab'];
const SHIRT = ['#ff595e', '#ffca3a', '#8ac926', '#1982c4', '#6a4c93', '#f15bb5'];

type Flyer = {kind: 'car' | 'person' | 'barrel' | 'wave'; lane: number; offset: number; speed: number; color: string; spin: number; lift: number};

const useFlyers = (seed: string): Flyer[] =>
  useMemo(() => {
    const out: Flyer[] = [];
    for (let i = 0; i < 60; i++) {
      const r = random(`${seed}-${i}`);
      const kind: Flyer['kind'] = r < 0.35 ? 'car' : r < 0.8 ? 'person' : 'barrel';
      out.push({
        kind, lane: -2.8 + random(`${seed}-l${i}`) * 6.5, offset: random(`${seed}-o${i}`) * 60, speed: 26 + random(`${seed}-s${i}`) * 18,
        color: (kind === 'car' ? CAR_COLORS : SHIRT)[Math.floor(random(`${seed}-c${i}`) * 6)], spin: (random(`${seed}-sp${i}`) - 0.5) * 9,
        lift: random(`${seed}-u${i}`) * 2.2,
      });
    }
    return out;
  }, [seed]);

const Car: React.FC<{color: string}> = ({color}) => (
  <group>
    <mesh position={[0, 0.35, 0]}><boxGeometry args={[1.9, 0.5, 0.95]} /><meshStandardMaterial color={color} roughness={0.5} /></mesh>
    <mesh position={[-0.1, 0.8, 0]}><boxGeometry args={[1.0, 0.45, 0.85]} /><meshStandardMaterial color="#cfe8ff" roughness={0.2} /></mesh>
    {[-0.6, 0.6].map((x) => [-0.48, 0.48].map((z) => (
      <mesh key={`${x}${z}`} position={[x, 0.12, z]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.2, 0.2, 0.12, 16]} /><meshStandardMaterial color="#1a1a1a" /></mesh>
    )))}
  </group>
);

const Person: React.FC<{color: string}> = ({color}) => (
  <group>
    <mesh position={[0, 0.55, 0]}><capsuleGeometry args={[0.22, 0.6, 6, 12]} /><meshStandardMaterial color={color} /></mesh>
    <mesh position={[0, 1.22, 0]}><sphereGeometry args={[0.2, 16, 16]} /><meshStandardMaterial color="#f1c27d" /></mesh>
  </group>
);

const Street: React.FC<{t: number; stopT: number; wind: number; shake: number; local: number}> = ({t, stopT, wind, shake, local}) => {
  const flyers = useFlyers('fly');
  const buildings = useMemo(() => [...Array(14)].map((_, i) => ({
    x: -26 + i * 4, h: 3 + random(`bh${i}`) * 7, w: 2.6 + random(`bw${i}`) * 1.2,
    c: ['#ffd6a5', '#bde0fe', '#caffbf', '#ffadad', '#e4c1f9', '#fdffb6'][i % 6],
  })), []);
  const streaks = useMemo(() => [...Array(90)].map((_, i) => ({y: 0.3 + random(`sy${i}`) * 9, z: -6 + random(`sz${i}`) * 12, o: random(`so${i}`) * 80, s: 55 + random(`ss${i}`) * 40, l: 2 + random(`sl${i}`) * 5})), []);
  const since = Math.max(0, t - stopT);
  const sx = Math.sin(t * 53) * shake;
  const sy = Math.cos(t * 41) * shake * 0.6;
  return (
    <>
      <color attach="background" args={['#8fd3ff']} />
      <fog attach="fog" args={['#8fd3ff', 30, 70]} />
      <ambientLight intensity={0.8} />
      <directionalLight position={[-8, 14, 10]} intensity={2.2} />
      <group position={[sx, -2.6 + sy, -8.5]} rotation={[0.12, -0.12, 0]} scale={1.15}>
        {/* Boden, Straße, Mittellinie */}
        <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[120, 60]} /><meshStandardMaterial color="#9bd17a" /></mesh>
        <mesh position={[0, 0.02, 0]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[120, 7]} /><meshStandardMaterial color="#3b3f4a" /></mesh>
        {[...Array(30)].map((_, i) => (
          <mesh key={i} position={[-60 + i * 4, 0.04, 0]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[2, 0.18]} /><meshStandardMaterial color="#ffe066" /></mesh>
        ))}
        {/* Häuser stehen fest (verankert) – wackeln nur */}
        {buildings.map((b, i) => (
          <mesh key={i} position={[b.x, b.h / 2, -8 - (i % 2) * 2]} rotation={[0, 0, Math.sin(t * 30 + i) * 0.01 * (shake > 0 ? 1 : 0)]}>
            <boxGeometry args={[b.w, b.h, 3]} /><meshStandardMaterial color={b.c} roughness={0.9} />
          </mesh>
        ))}
        {/* Alles Lose fliegt nach Osten (rechts) */}
        {flyers.map((f, i) => {
          const range = 60;
          const x = (((f.offset + since * f.speed + (since > 0 ? 0 : 0)) % range) + range) % range - range / 2;
          const air = since > 0 ? Math.abs(Math.sin((x + f.offset) * 0.15)) * f.lift : 0;
          const rot = since * f.spin;
          return (
            <group key={i} position={[since > 0 ? x : f.offset - 30, f.kind === 'car' ? air * 0.6 : air, f.lane]} rotation={[rot * 0.3, 0, -rot]}>
              {f.kind === 'car' ? <Car color={f.color} /> : f.kind === 'person' ? <Person color={f.color} /> : (
                <mesh position={[0, 0.45, 0]}><cylinderGeometry args={[0.35, 0.35, 0.9, 16]} /><meshStandardMaterial color="#ff7b00" /></mesh>
              )}
            </group>
          );
        })}
        {/* Wind-Streifen */}
        {wind > 0 ? streaks.map((s, i) => {
          const x = ((s.o + local * s.s) % 90) - 45;
          return (
            <mesh key={i} position={[x, s.y, s.z]}><boxGeometry args={[s.l, 0.05, 0.05]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.65 * wind} /></mesh>
          );
        }) : null}
      </group>
    </>
  );
};

// ---------- Overlays -------------------------------------------------------------
const Chip: React.FC<{text: string; color?: string; top?: number; size?: number}> = ({text, color = theme.yellow, top = 210, size = 64}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = spring({frame, fps, config: {damping: 14, stiffness: 200}});
  return (
    <div style={{position: 'absolute', top, left: 0, right: 0, display: 'flex', justifyContent: 'center', transform: `scale(${0.6 + 0.4 * p})`, opacity: p}}>
      <div style={{fontFamily: theme.display, fontSize: size, color: '#fff', background: 'rgba(8,10,20,0.78)', padding: '10px 30px 4px', borderRadius: 14,
        borderBottom: `8px solid ${color}`, textTransform: 'uppercase', letterSpacing: 1, textAlign: 'center', maxWidth: 980}}>{text}</div>
    </div>
  );
};

const BigNumber: React.FC<{from: number; to: number; dur: number; suffix: string; label: string; color?: string; top?: number}> = ({from, to, dur, suffix, label, color = theme.yellow, top = 330}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = interpolate(frame, [0, dur * fps], [0, 1], {extrapolateRight: 'clamp'});
  const v = Math.round(from + (to - from) * (1 - Math.pow(1 - p, 3)));
  return (
    <div style={{position: 'absolute', top, left: 0, right: 0, textAlign: 'center'}}>
      <div style={{fontFamily: theme.display, fontSize: 170, color, lineHeight: 1, WebkitTextStroke: '10px #000', paintOrder: 'stroke fill'}}>{v.toLocaleString('en-US')}{suffix}</div>
      <div style={{fontFamily: theme.display, fontSize: 52, color: '#fff', marginTop: 6, textTransform: 'uppercase', WebkitTextStroke: '6px #000', paintOrder: 'stroke fill'}}>{label}</div>
    </div>
  );
};

const Timer: React.FC<{t: number; stopT: number; restartT: number}> = ({t, stopT, restartT}) => {
  if (t < stopT || t > restartT + 1.5) return null;
  // Die 5 Sekunden im Video gedehnt erzählt: Uhr läuft proportional bis 5,0
  const p = Math.min(1, (t - stopT) / Math.max(0.1, restartT - stopT));
  const red = p < 1;
  return (
    <div style={{position: 'absolute', top: 70, right: 50, fontFamily: theme.display, fontSize: 58, color: red ? '#ff4d3d' : '#7CFC9A',
      background: 'rgba(0,0,0,0.7)', padding: '6px 22px 0', borderRadius: 12}}>
      {red ? '■ STOPPED ' : '▶ SPINNING '}{(p * 5).toFixed(1)}s
    </div>
  );
};

// ---------- Komposition ----------------------------------------------------------
export const WhatIf3D: React.FC<WhatIfStory> = (story) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const t = frame / fps;
  const beats = story.beats;
  const first = (s: WhatIfBeat['scene']) => beats.find((b) => b.scene === s);
  const stopT = first('stop')?.start ?? 1e9;
  const restartT = first('restart')?.start ?? 1e9;
  let bi = beats.findIndex((b, i) => t < (beats[i + 1]?.start ?? 1e9));
  if (bi < 0) bi = beats.length - 1;
  const beat = beats[bi];
  const scene = beat.scene;
  const local = t - beat.start;
  const streetScene = scene === 'street' || scene === 'wind';
  const shake = scene === 'stop' ? interpolate(local, [0, 0.2, 1.4], [0, 0.18, 0.03], {extrapolateRight: 'clamp'}) : streetScene ? 0.08 : 0;
  // Kamera-Zoom je Szene (Kamera bleibt fix, die Welt rückt)
  const camZ = scene === 'globe' ? interpolate(local, [0, 2.5], [5, 2.2], {extrapolateRight: 'clamp'})
    : scene === 'speed' ? 1.2 : scene === 'stop' ? 0.6 : scene === 'poles' ? 2.4 : scene === 'end' ? 3.4 : 2.4;
  const tilt = scene === 'poles' ? interpolate(local, [0, 1.2], [0, 0.85], {extrapolateRight: 'clamp'}) : 0;
  const ring = scene === 'speed' || scene === 'poles' ? 1 : 0;
  const flash = scene === 'stop' ? interpolate(local, [0, 0.25], [0.8, 0], {extrapolateRight: 'clamp'}) : 0;
  const words = story.captions;

  return (
    <AbsoluteFill style={{backgroundColor: '#04060f'}}>
      <ThreeCanvas width={W} height={H} camera={{fov: 50, position: [0, 0, 6]}}>
        {streetScene ? (
          <Street t={t} stopT={stopT} wind={scene === 'wind' ? 1 : 0} shake={shake} local={local} />
        ) : (
          <Globe t={t} stopT={stopT} restartT={restartT} tilt={tilt} ring={ring} camZ={camZ} shake={shake} />
        )}
      </ThreeCanvas>

      <AbsoluteFill style={{background: '#fff', opacity: flash}} />

      {/* Szenen-Overlays */}
      {beats.map((b, i) => {
        const from = Math.round(b.start * fps);
        const len = Math.max(1, Math.round(((beats[i + 1]?.start ?? story.durationInSeconds) - b.start) * fps));
        let el: React.ReactNode = null;
        if (b.scene === 'globe') el = <Chip text={story.hookText ?? story.title} top={230} size={70} />;
        else if (b.scene === 'speed' && beats[i - 1]?.scene !== 'speed') el = <BigNumber from={0} to={1670} dur={2.2} suffix=" km/h" label="Ground speed at the equator" />;
        else if (b.scene === 'speed') el = <Chip text="You move with it" color="#59b8ff" />;
        else if (b.scene === 'stop') el = <Chip text="Earth: STOP" color="#ff4d3d" size={90} />;
        else if (b.scene === 'street' && beats[i - 1]?.scene !== 'street') el = <Chip text="Everything loose keeps going east →" color="#ff4d3d" />;
        else if (b.scene === 'street') el = <BigNumber from={0} to={2325} dur={2.6} suffix=" m" label="Distance flown in 5 seconds" color="#ff4d3d" />;
        else if (b.scene === 'wind') el = <BigNumber from={0} to={1670} dur={1.8} suffix=" km/h" label="Wind · sound is 1,235 km/h" color="#59b8ff" />;
        else if (b.scene === 'poles') el = <Chip text="Poles: almost 0 km/h" color="#59b8ff" />;
        else if (b.scene === 'restart') el = <Chip text="Spinning again…" color="#7CFC9A" />;
        else if (b.scene === 'end') el = <Chip text="What should stop next? 👇" size={66} top={260} />;
        return <Sequence key={i} from={from} durationInFrames={len} name={`${b.scene} ${i}`} layout="none">{el}</Sequence>;
      })}

      <Timer t={t} stopT={stopT} restartT={restartT} />
      <Captions words={words} energy="normal" />

      <div style={{position: 'absolute', left: 0, top: 0, height: 12, width: `${(frame / durationInFrames) * 100}%`, background: theme.yellow}} />
      {story.audio ? <Audio src={staticFile(story.audio)} /> : null}
      {story.music ? <Audio src={staticFile(story.music)} volume={story.musicVolume ?? 0.08} loop /> : null}
      {/* Whoosh bei jedem Szenenwechsel */}
      {beats.slice(1).filter((b, i) => b.scene !== beats[i].scene).map((b, i) => (
        <Sequence key={`w${i}`} from={Math.max(0, Math.round(b.start * fps) - 3)} durationInFrames={Math.round(0.8 * fps)} layout="none">
          <Audio src={staticFile(b.scene === 'stop' ? 'sfx/cc0/freeze-1.wav' : 'sfx/cc0/whoosh-2.wav')} volume={0.25} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
