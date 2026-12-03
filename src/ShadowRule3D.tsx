import React, {useMemo} from 'react';
import {AbsoluteFill, Audio, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import * as THREE from 'three';
import {Captions} from './components/Captions';
import type {CaptionWord} from './types';
import {theme} from './theme';

/**
 * PlotMelt – "Rule Horror" in 3D: Klötzchen-Figuren, farbige Schatten, Nebel, Lichter.
 * Eigene Welt-Regel: jeder Schatten hat eine Farbe. Kinderfreundlich-gruselig, kein Blut.
 */

type Scene = 'street' | 'family' | 'rule' | 'bedroom' | 'creep' | 'look' | 'door' | 'walkaway' | 'end';
export type RuleBeat = {scene: Scene; text: string; start: number; end: number};
export type RuleStory = {id: string; title: string; beats: RuleBeat[]; captions: CaptionWord[]; audio?: string; music?: string; durationInSeconds: number};

const YELLOW = '#ffd23f';
const BLUE = '#3fa9ff';
const GREEN = '#5dff8a';
const GREY = '#8a8f99';

// ---------- Bausteine ------------------------------------------------------------
const Box: React.FC<{p: [number, number, number]; s: [number, number, number]; c: string; r?: [number, number, number]; e?: number}> = ({p, s, c, r = [0, 0, 0], e = 0}) => (
  <mesh position={p} rotation={r} castShadow>
    <boxGeometry args={s} />
    <meshStandardMaterial color={c} roughness={0.85} emissive={c} emissiveIntensity={e} />
  </mesh>
);

/** Farbiger Schatten: flacher, leuchtender Fleck am Boden */
const ColorShadow: React.FC<{color: string; x: number; z: number; len?: number; glow?: number; rot?: number}> = ({color, x, z, len = 2.2, glow = 1, rot = 0}) => (
  <group position={[x, 0.02, z]} rotation={[-Math.PI / 2, 0, rot]}>
    <mesh position={[0, -len / 2, 0]} scale={[0.75, len / 1.2, 1]}>
      <circleGeometry args={[0.6, 32]} />
      <meshBasicMaterial color={color} transparent opacity={0.75 * glow} toneMapped={false} />
    </mesh>
    <mesh position={[0, -len / 2, -0.01]} scale={[1.15, len / 0.95, 1]}>
      <circleGeometry args={[0.6, 32]} />
      <meshBasicMaterial color={color} transparent opacity={0.22 * glow} toneMapped={false} />
    </mesh>
  </group>
);

/** Klötzchen-Figur; walk = Phase für Beinschwung, face = 'calm' | 'scared' */
const Person: React.FC<{x: number; z: number; ry?: number; shirt: string; hair?: string; walk?: number; scale?: number; face?: 'calm' | 'scared'; skin?: string}> = ({x, z, ry = 0, shirt, hair = '#3b2618', walk = 0, scale = 1, face = 'calm', skin = '#e9b98e'}) => {
  const sw = Math.sin(walk) * 0.5;
  const eyeH = face === 'scared' ? 0.16 : 0.09;
  return (
    <group position={[x, 0, z]} rotation={[0, ry, 0]} scale={scale}>
      <Box p={[-0.17, 0.45, 0]} s={[0.28, 0.9, 0.3]} c="#2b3a67" r={[sw, 0, 0]} />
      <Box p={[0.17, 0.45, 0]} s={[0.28, 0.9, 0.3]} c="#2b3a67" r={[-sw, 0, 0]} />
      <Box p={[0, 1.35, 0]} s={[0.75, 0.95, 0.42]} c={shirt} />
      <Box p={[-0.5, 1.35, 0]} s={[0.24, 0.85, 0.26]} c={shirt} r={[-sw, 0, 0]} />
      <Box p={[0.5, 1.35, 0]} s={[0.24, 0.85, 0.26]} c={shirt} r={[sw, 0, 0]} />
      <Box p={[0, 2.12, 0]} s={[0.62, 0.6, 0.56]} c={skin} />
      <Box p={[0, 2.46, -0.02]} s={[0.66, 0.16, 0.6]} c={hair} />
      <Box p={[-0.14, 2.16, 0.29]} s={[0.1, eyeH, 0.02]} c="#111" />
      <Box p={[0.14, 2.16, 0.29]} s={[0.1, eyeH, 0.02]} c="#111" />
      {face === 'scared' ? <Box p={[0, 1.96, 0.29]} s={[0.12, 0.12, 0.02]} c="#111" /> : <Box p={[0, 1.97, 0.29]} s={[0.2, 0.04, 0.02]} c="#6b3b2a" />}
    </group>
  );
};

const Dog: React.FC<{x: number; z: number; walk?: number}> = ({x, z, walk = 0}) => {
  const sw = Math.sin(walk) * 0.4;
  return (
    <group position={[x, 0, z]}>
      {[-0.28, 0.28].map((lx) => [-0.18, 0.18].map((lz) => <Box key={`${lx}${lz}`} p={[lx, 0.2, lz]} s={[0.14, 0.4, 0.14]} c="#c98b4a" r={[0, 0, lx > 0 ? sw : -sw]} />))}
      <Box p={[0, 0.5, 0]} s={[0.8, 0.36, 0.42]} c="#d99a55" />
      <Box p={[0.5, 0.72, 0]} s={[0.36, 0.34, 0.34]} c="#d99a55" />
      <Box p={[0.72, 0.66, 0]} s={[0.12, 0.14, 0.2]} c="#2a1a10" />
    </group>
  );
};

const Lamp: React.FC<{x: number; z: number}> = ({x, z}) => (
  <group position={[x, 0, z]}>
    <Box p={[0, 2.2, 0]} s={[0.14, 4.4, 0.14]} c="#2a2f3a" />
    <Box p={[0, 4.45, 0]} s={[0.5, 0.25, 0.5]} c="#ffe7a3" e={2} />
    <pointLight position={[0, 4.1, 0]} intensity={45} distance={14} color="#ffcf7a" />
  </group>
);

const Houses: React.FC = () => {
  const hs = useMemo(() => [...Array(8)].map((_, i) => ({x: -14 + i * 4, h: 3.6 + (i % 3) * 1.1, c: ['#5b4b8a', '#3f5d7d', '#7d4b5b', '#4b6b5b'][i % 4]})), []);
  return (
    <>
      {hs.map((h, i) => (
        <group key={i} position={[h.x, 0, -7]}>
          <Box p={[0, h.h / 2, 0]} s={[3.6, h.h, 3]} c={h.c} />
          <Box p={[-0.8, h.h * 0.6, 1.51]} s={[0.7, 0.7, 0.02]} c="#ffd98a" e={i % 2 ? 1.6 : 0.1} />
          <Box p={[0.8, h.h * 0.6, 1.51]} s={[0.7, 0.7, 0.02]} c="#ffd98a" e={i % 3 ? 0.1 : 1.6} />
        </group>
      ))}
    </>
  );
};

const NightBase: React.FC<{fog?: number}> = ({fog = 26}) => (
  <>
    <color attach="background" args={['#0b1030']} />
    <fog attach="fog" args={['#0b1030', 8, fog]} />
    <ambientLight intensity={1.1} color="#8f9cff" />
    <hemisphereLight args={['#7a8cff', '#20263f', 1.2]} />
    <directionalLight position={[-6, 10, 8]} intensity={1.3} color="#b8c4ff" />
  </>
);

const Ground: React.FC = () => (
  <>
    <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[80, 80]} /><meshStandardMaterial color="#2a2f45" roughness={0.6} /></mesh>
    <mesh position={[0, 0.01, 1]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[80, 4]} /><meshStandardMaterial color="#1d2133" /></mesh>
  </>
);

// ---------- Szenen ---------------------------------------------------------------
const Cam: React.FC<{pos: [number, number, number]; look: [number, number, number]}> = ({pos, look}) => {
  // Kamera direkt über eine Gruppe "bewegen": Welt verschieben statt Kamera (stabil in ThreeCanvas)
  return null;
};
void Cam;

/** Welt so drehen/verschieben, dass sie aus Sicht von `eye` auf `target` erscheint */
const View: React.FC<{eye: [number, number, number]; target: [number, number, number]; children: React.ReactNode}> = ({eye, target, children}) => {
  const m = useMemo(() => {
    const mat = new THREE.Matrix4().lookAt(new THREE.Vector3(...eye), new THREE.Vector3(...target), new THREE.Vector3(0, 1, 0));
    mat.setPosition(new THREE.Vector3(...eye));
    return mat.invert();
  }, [eye[0], eye[1], eye[2], target[0], target[1], target[2]]);
  return <group matrixAutoUpdate={false} matrix={m}>{children}</group>;
};

const StreetScene: React.FC<{t: number; local: number}> = ({t, local}) => {
  const people = [
    {x: -6 + local * 0.9, z: 1.6, shirt: '#e85d75', col: '#ff5fa2'},
    {x: 4 - local * 0.8, z: 0.4, shirt: '#3fb5a3', col: '#a46bff', ry: Math.PI},
    {x: -1 + local * 0.6, z: 2.6, shirt: '#f2994a', col: '#ff9f1c'},
  ];
  return (
    <View eye={[2 - local * 0.3, 4.2, 13]} target={[0, 1.2, 0]}>
      <NightBase />
      <Ground />
      <Houses />
      <Lamp x={-4} z={-2.5} />
      <Lamp x={5} z={-2.5} />
      {people.map((p, i) => (
        <group key={i}>
          <Person x={p.x} z={p.z} ry={(p.ry ?? 0) + Math.PI / 2} shirt={p.shirt} walk={t * 7 + i} />
          <ColorShadow color={p.col} x={p.x} z={p.z + 0.2} rot={0} />
        </group>
      ))}
    </View>
  );
};

const FamilyScene: React.FC<{t: number; local: number}> = ({t, local}) => {
  const n = local; // nacheinander leuchten die Schatten auf
  const g = (d: number) => interpolate(n, [d, d + 0.4], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <View eye={[0.4, 3.6, 9.5 - local * 0.25]} target={[0.2, 1.0, 0]}>
      <NightBase />
      <Ground />
      <Houses />
      <Lamp x={0} z={-3} />
      <Person x={-1.6} z={0.5} shirt="#ffcc33" walk={0} />
      <ColorShadow color={YELLOW} x={-1.6} z={0.7} glow={g(0.1)} />
      <Person x={0.4} z={0} shirt="#3f6fd1" hair="#6b3d24" scale={1.12} skin="#d9a477" />
      <ColorShadow color={BLUE} x={0.4} z={0.2} glow={g(1.2)} len={2.5} />
      <Dog x={2.1} z={0.8} walk={t * 6} />
      <ColorShadow color={GREEN} x={2.3} z={1.0} glow={g(2.4)} len={1.3} />
    </View>
  );
};

const RuleScene: React.FC<{t: number; local: number}> = ({t, local}) => (
  <View eye={[0, 4.2 + Math.sin(t) * 0.05, 7.5 - local * 0.3]} target={[0.8, 0, 0]}>
    <NightBase fog={16} />
    <Ground />
    <Lamp x={-2.5} z={-1.5} />
    {/* ein grauer Schatten OHNE Person */}
    <ColorShadow color={GREY} x={1} z={0.6} glow={0.6 + 0.4 * Math.sin(t * 3)} len={2.6} />
  </View>
);

const Bedroom: React.FC<{t: number; local: number; scene: Scene}> = ({t, local, scene}) => {
  const creep = scene === 'creep' ? interpolate(local, [0, 2], [0.2, 3.4], {extrapolateRight: 'clamp'}) : scene === 'look' ? 3.4 : 0;
  const lookP = scene === 'look' ? interpolate(local, [1.2, 3.6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
  const myColor = new THREE.Color(YELLOW).lerp(new THREE.Color(GREY), lookP).getStyle();
  const kidUp = scene !== 'bedroom';
  const eye: [number, number, number] = scene === 'bedroom' ? [3.2, 4.4, 7] : scene === 'creep' ? [3.2, 3.2, 5.2] : [2.2 - lookP * 0.3, 6.2 - lookP * 0.8, 5.2 - lookP * 0.8];
  const target: [number, number, number] = scene === 'creep' ? [-0.6, 0.4, -1.6] : scene === 'look' ? [1.4, 0.2, 0.6] : [1.4, 0.8, -1];
  return (
    <View eye={eye} target={target}>
      <color attach="background" args={['#05060d']} />
      <fog attach="fog" args={['#05060d', 6, 18]} />
      <ambientLight intensity={0.75} color="#7f8bff" />
      {/* Mondlicht durchs Fenster */}
      <directionalLight position={[4, 6, 3]} intensity={1.4} color="#9fb3ff" />
      {/* Zimmer */}
      <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[10, 10]} /><meshStandardMaterial color="#3b2f2a" /></mesh>
      <Box p={[0, 2.5, -3]} s={[10, 5, 0.2]} c="#2d3557" />
      <Box p={[-4, 2.5, 0]} s={[0.2, 5, 10]} c="#283050" />
      {/* Tür mit Lichtspalt */}
      <Box p={[-1.5, 1.6, -2.88]} s={[1.4, 3.2, 0.08]} c="#4a3426" />
      <Box p={[-1.5, 0.03, -2.84]} s={[1.4, 0.05, 0.05]} c="#ffe3a0" e={2.5} />
      {/* Bett */}
      <Box p={[2, 0.35, -0.8]} s={[2.2, 0.7, 3.6]} c="#5a3d2b" />
      <Box p={[2, 0.78, -0.8]} s={[2.0, 0.2, 3.4]} c="#d9dfff" />
      <Box p={[2, 0.95, -2.2]} s={[1.2, 0.25, 0.6]} c="#ffffff" />
      {/* Wecker 3:00 */}
      <Box p={[3.6, 0.9, -2.4]} s={[0.6, 0.35, 0.3]} c="#ff3b3b" e={scene === 'bedroom' ? 1.5 : 0.4} />
      {kidUp ? (
        <>
          <Person x={1.4 + (scene === 'creep' ? local * 0.15 : 0)} z={0.6} ry={-0.5} shirt="#ffcc33" face={lookP > 0.3 || scene === 'creep' ? 'scared' : 'calm'} />
          <ColorShadow color={myColor} x={1.45} z={0.8} len={2.1} rot={-0.5} glow={1} />
        </>
      ) : (
        <Person x={2} z={-1.2} ry={0} shirt="#ffcc33" scale={0.8} face="scared" />
      )}
      {/* grauer Schatten kriecht unter der Tür durch */}
      {creep > 0 ? (
        <group position={[-1.5, 0.03, -2.8]} rotation={[-Math.PI / 2, 0, 0]}>
          <mesh position={[0, -creep / 2, 0]} scale={[0.9, creep / 1.1, 1]}>
            <circleGeometry args={[0.6, 32]} />
            <meshBasicMaterial color="#6d7280" transparent opacity={0.85} />
          </mesh>
        </group>
      ) : null}
    </View>
  );
};

const DoorScene: React.FC<{t: number; local: number}> = ({local}) => {
  const open = interpolate(local, [0.6, 1.6], [0, -1.3], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <View eye={[0.5, 2.4, 5 - local * 0.6]} target={[0, 1.6, -3]}>
      <color attach="background" args={['#04050b']} />
      <ambientLight intensity={0.6} color="#7f8cff" />
      <pointLight position={[1, 3, 2]} intensity={6} distance={9} color="#ffb36b" />
      <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[12, 12]} /><meshStandardMaterial color="#3a2b22" /></mesh>
      <Box p={[0, 2.5, -3.1]} s={[8, 5, 0.2]} c="#2a2440" />
      {/* Außenlicht hinter der Tür */}
      <pointLight position={[0, 2, -4.5]} intensity={open < -0.2 ? 30 : 0} distance={12} color="#cfd8ff" />
      <Box p={[0, 1.6, -3.3]} s={[1.5, 3.2, 0.05]} c="#cfd8ff" e={open < -0.1 ? 1.2 : 0} />
      <group position={[-0.75, 0, -3]} rotation={[0, open, 0]}>
        <Box p={[0.75, 1.6, 0]} s={[1.5, 3.2, 0.12]} c="#5b3a22" />
        <Box p={[1.3, 1.5, 0.08]} s={[0.12, 0.12, 0.1]} c="#d9b44a" e={0.4} />
      </group>
    </View>
  );
};

const WalkAway: React.FC<{t: number; local: number}> = ({local}) => {
  const x = -0.5 + local * 1.4;
  return (
    <View eye={[-1, 6.5, 10]} target={[2, 0, 0.5]}>
      <NightBase fog={22} />
      <Ground />
      <Houses />
      <Lamp x={-3} z={-2.5} />
      <Lamp x={6} z={-2.5} />
      {/* Nur ein gelber Schatten läuft – ohne Körper */}
      <ColorShadow color={YELLOW} x={x} z={1.2 + Math.sin(local * 7) * 0.05} len={2.3} rot={Math.PI / 2} glow={1} />
      {/* Fußspuren-Takt: kleine Lichtpunkte */}
      {[...Array(6)].map((_, i) => (
        <mesh key={i} position={[x - 0.8 - i * 0.7, 0.03, 1.1 + (i % 2) * 0.3]} rotation={[-Math.PI / 2, 0, 0]}>
          <circleGeometry args={[0.12, 16]} />
          <meshBasicMaterial color={YELLOW} transparent opacity={Math.max(0, 0.7 - i * 0.12)} toneMapped={false} />
        </mesh>
      ))}
    </View>
  );
};

const EndScene: React.FC<{t: number; local: number}> = ({t, local}) => (
  <View eye={[0.3, 2.1, 3.4 - local * 0.25]} target={[0, 1.9, 0]}>
    <color attach="background" args={['#05060d']} />
    <ambientLight intensity={0.8} color="#7f8cff" />
    <pointLight position={[1.5, 2.5, 2]} intensity={14} distance={8} color="#ffd23f" />
    <Person x={0} z={0} shirt="#ffcc33" face="scared" walk={Math.sin(t * 20) * 0.02} />
  </View>
);

// ---------- Overlays -------------------------------------------------------------
const Chip: React.FC<{text: string; color?: string; top?: number; size?: number}> = ({text, color = YELLOW, top = 230, size = 66}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = spring({frame, fps, config: {damping: 14, stiffness: 200}});
  return (
    <div style={{position: 'absolute', top, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: p, transform: `translateY(${(1 - p) * -30}px)`}}>
      <div style={{fontFamily: theme.display, fontSize: size, color: '#fff', background: 'rgba(5,6,13,0.8)', padding: '10px 30px 4px', borderRadius: 14,
        borderBottom: `8px solid ${color}`, textTransform: 'uppercase', textAlign: 'center', maxWidth: 960}}>{text}</div>
    </div>
  );
};

export const ShadowRule3D: React.FC<RuleStory> = (story) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const t = frame / fps;
  const beats = story.beats;
  let bi = beats.findIndex((b, i) => t < (beats[i + 1]?.start ?? 1e9));
  if (bi < 0) bi = beats.length - 1;
  const scene = beats[bi].scene;
  const sceneStart = (() => { let i = bi; while (i > 0 && beats[i - 1].scene === scene) i--; return beats[i].start; })();
  const local = t - (bi === 0 ? 0 : sceneStart);
  const flash = scene === 'look' ? interpolate(t - beats.find((b) => b.scene === 'look' && b.text.startsWith('My'))!.start, [0, 0.3], [0.5, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;

  return (
    <AbsoluteFill style={{backgroundColor: '#05060d'}}>
      <ThreeCanvas width={1080} height={1920} camera={{fov: 55, position: [0, 0, 0], near: 0.1, far: 100}}>
        {scene === 'street' ? <StreetScene t={t} local={local} />
          : scene === 'family' ? <FamilyScene t={t} local={local} />
          : scene === 'rule' ? <RuleScene t={t} local={local} />
          : scene === 'door' ? <DoorScene t={t} local={local} />
          : scene === 'walkaway' ? <WalkAway t={t} local={local} />
          : scene === 'end' ? <EndScene t={t} local={local} />
          : <Bedroom t={t} local={local} scene={scene} />}
      </ThreeCanvas>
      <AbsoluteFill style={{background: '#ffffff', opacity: flash}} />
      {/* Vignette */}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 50%, rgba(0,0,0,0.7) 100%)'}} />

      {beats.map((b, i) => {
        if (i > 0 && beats[i - 1].scene === b.scene) return null;
        const from = Math.round(b.start * fps);
        let j = i; while (beats[j + 1]?.scene === b.scene) j++;
        const len = Math.max(1, Math.round(((beats[j + 1]?.start ?? story.durationInSeconds) - b.start) * fps));
        const el = b.scene === 'rule' ? <Chip text="Rule #1: no color = RUN" color="#ff4d3d" />
          : b.scene === 'bedroom' ? <Chip text="3:00 AM" color="#ff4d3d" size={90} />
          : b.scene === 'end' ? <Chip text="Part 2? Comment 💛" />
          : null;
        return el ? <Sequence key={i} from={from} durationInFrames={len} layout="none">{el}</Sequence> : null;
      })}

      <Captions words={story.captions} energy="normal" />
      <div style={{position: 'absolute', left: 0, top: 0, height: 10, width: `${(frame / durationInFrames) * 100}%`, background: YELLOW}} />
      {story.audio ? <Audio src={staticFile(story.audio)} /> : null}
      {story.music ? <Audio src={staticFile(story.music)} volume={0.07} loop /> : null}
      {beats.slice(1).filter((b, i) => b.scene !== beats[i].scene).map((b, i) => (
        <Sequence key={`w${i}`} from={Math.max(0, Math.round(b.start * fps) - 3)} durationInFrames={Math.round(0.8 * fps)} layout="none">
          <Audio src={staticFile(b.scene === 'look' || b.scene === 'end' ? 'sfx/cc0/freeze-2.wav' : 'sfx/cc0/whoosh-1.wav')} volume={0.2} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
