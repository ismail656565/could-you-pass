// Globe3D – echter 3D-Globus (three.js über @remotion/three) im Long-V3-Broadcast-Look.
// Länder aus world-atlas 50m (Natural Earth, gemeinfrei), Zielland in Gold, Pin + Pulsring (auch für Kleinststaaten).
// Datengetrieben: Zielland als ISO-Alpha-2 wie public/flags (geoIndex.json, gebaut von scripts/build-geo-index.mjs).
// Bewegung ist reine Frame-Funktion (keine Physik/Federn) → jedes Frame deterministisch renderbar.
import React, {useMemo} from 'react';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {geoEquirectangular, geoGraticule10, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
import world from 'world-atlas/countries-50m.json';
import geoIndex from '../data/geoIndex.json';

export type GeoInfo = {id: string; name: string; lon: number; lat: number; area: number};
const GEO = geoIndex as Record<string, GeoInfo>;

/** "fake/tr-detail" → "tr", "BT" → "bt"; undefined, wenn unbekannt */
export const geoCode = (flag?: string): string | undefined => {
  if (!flag) return undefined;
  const c = flag.replace(/^fake\//, '').slice(0, 2).toLowerCase();
  return GEO[c] ? c : undefined;
};
export const geoOf = (code?: string): GeoInfo | undefined => (code ? GEO[code] : undefined);

export const GLOBE_COL = {
  ocean: '#00251B',
  ocean2: '#03392A',
  land: '#1F7356',
  border: '#0B4434',
  grid: '#0E4A39',
  gold: '#FFC400',
  cream: '#F5F0E4',
};

// eslint-disable-next-line @typescript-eslint/no-explicit-any
const COUNTRIES = feature(world as any, (world as any).objects.countries) as any;
const TEX_W = 2048;
const TEX_H = 1024;

const makeCanvas = () => {
  const c = document.createElement('canvas');
  c.width = TEX_W;
  c.height = TEX_H;
  return c;
};
const projFor = () => geoEquirectangular().fitSize([TEX_W, TEX_H], {type: 'Sphere'});

let baseTex: THREE.CanvasTexture | null = null;
const getBaseTexture = () => {
  if (baseTex) return baseTex;
  const c = makeCanvas();
  const ctx = c.getContext('2d')!;
  const g = ctx.createLinearGradient(0, 0, 0, TEX_H);
  g.addColorStop(0, GLOBE_COL.ocean);
  g.addColorStop(0.5, GLOBE_COL.ocean2);
  g.addColorStop(1, GLOBE_COL.ocean);
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, TEX_W, TEX_H);
  const path = geoPath(projFor(), ctx);
  ctx.beginPath();
  path(geoGraticule10());
  ctx.strokeStyle = GLOBE_COL.grid;
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.beginPath();
  path(COUNTRIES);
  ctx.fillStyle = GLOBE_COL.land;
  ctx.fill();
  ctx.lineWidth = 1.2;
  ctx.strokeStyle = GLOBE_COL.border;
  ctx.stroke();
  baseTex = new THREE.CanvasTexture(c);
  baseTex.colorSpace = THREE.SRGBColorSpace;
  baseTex.anisotropy = 8;
  return baseTex;
};

const hiCache = new Map<string, THREE.CanvasTexture>();
const getHighlightTexture = (code: string) => {
  const hit = hiCache.get(code);
  if (hit) return hit;
  const info = GEO[code];
  const c = makeCanvas();
  const ctx = c.getContext('2d')!;
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const f = COUNTRIES.features.find((x: any) => String(x.id) === info?.id);
  if (f) {
    const path = geoPath(projFor(), ctx);
    ctx.beginPath();
    path(f);
    ctx.fillStyle = GLOBE_COL.gold;
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = GLOBE_COL.cream;
    ctx.stroke();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  hiCache.set(code, tex);
  return tex;
};

const D2R = Math.PI / 180;
/** Punkt auf der Kugel (gleiche Abbildung wie THREE.SphereGeometry + equirektangulare Textur) */
const onSphere = (lon: number, lat: number, r: number) => {
  const phi = (lon + 180) * D2R;
  return new THREE.Vector3(-Math.cos(phi) * Math.cos(lat * D2R) * r, Math.sin(lat * D2R) * r, Math.sin(phi) * Math.cos(lat * D2R) * r);
};

/** kürzester Weg zwischen zwei Längengraden */
export const lerpLon = (a: number, b: number, p: number) => {
  let d = b - a;
  while (d > 180) d -= 360;
  while (d < -180) d += 360;
  return a + d * p;
};

export type Globe3DProps = {
  size: number;
  /** Blickpunkt (Mitte des Bildes) */
  lon: number;
  lat: number;
  /** Kamera-Abstand: 3.2 = ganze Kugel mit Rand, 1.8 = nah */
  dist?: number;
  /** Zielland (ISO-Alpha-2) in Gold */
  target?: string;
  /** 0..1 Einblenden der Gold-Fläche */
  highlight?: number;
  /** 0..1 Pin + Pulsring */
  pin?: number;
  /** Zeit in s für den Puls */
  t?: number;
  /** Neigung der Achse (Grad) für etwas Tiefe */
  tilt?: number;
};

const CameraRig: React.FC<{dist: number}> = ({dist}) => {
  const camera = useThree((s) => s.camera);
  camera.position.set(0, 0, dist);
  camera.lookAt(0, 0, 0);
  camera.updateProjectionMatrix();
  return null;
};

const GlobeScene: React.FC<Globe3DProps> = ({lon, lat, target, highlight = 0, pin = 0, t = 0, tilt = 0, dist = 3.2}) => {
  const base = getBaseTexture();
  const hi = target ? getHighlightTexture(target) : null;
  const info = target ? GEO[target] : undefined;
  const pinPos = useMemo(() => (info ? onSphere(info.lon, info.lat, 1.0) : null), [info]);
  const pinQuat = useMemo(() => {
    if (!pinPos) return new THREE.Quaternion();
    return new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), pinPos.clone().normalize());
  }, [pinPos]);
  // Winkelradius des Landes (Fläche in Steradiant) → Ring umschließt es, min. sichtbar für Kleinststaaten
  const ringR = info ? Math.min(0.42, Math.max(0.045, 1.35 * Math.sqrt(info.area / Math.PI))) : 0.05;
  const pulse = (t * 0.9) % 1;
  return (
    <>
      <CameraRig dist={dist} />
      <ambientLight intensity={1.35} />
      <directionalLight position={[-2.5, 2, 4]} intensity={1.6} />
      <group rotation={[lat * D2R, 0, tilt * D2R]}>
        <group rotation={[0, -(lon + 90) * D2R, 0]}>
          <mesh>
            <sphereGeometry args={[1, 72, 48]} />
            <meshPhongMaterial map={base} shininess={6} specular={new THREE.Color('#1b3a30')} />
          </mesh>
          {hi && highlight > 0 ? (
            <mesh>
              <sphereGeometry args={[1.0025, 72, 48]} />
              <meshBasicMaterial map={hi} transparent opacity={highlight} depthWrite={false} />
            </mesh>
          ) : null}
          {pinPos && pin > 0 && ringR < 0.12 ? (
            <group position={pinPos} quaternion={pinQuat}>
              {/* Markierungsring um das Land (Kleinststaaten bleiben so sichtbar) + Pulsring */}
              <mesh position={[0, 0, 0.004]} scale={ringR * (1 + pulse * 0.9)}>
                <ringGeometry args={[0.86, 1, 96]} />
                <meshBasicMaterial color={GLOBE_COL.gold} transparent opacity={(1 - pulse) * 0.85 * pin} side={THREE.DoubleSide} depthWrite={false} />
              </mesh>
              <mesh position={[0, 0, 0.005]} scale={ringR * (1.6 - 0.6 * pin)}>
                <ringGeometry args={[0.9, 1, 96]} />
                <meshBasicMaterial color={GLOBE_COL.cream} transparent opacity={pin} side={THREE.DoubleSide} depthWrite={false} />
              </mesh>
            </group>
          ) : null}
        </group>
      </group>
    </>
  );
};

/** Globus mit Atmosphären-Leuchten (HTML) – transparent, legt sich über jeden Hintergrund */
export const Globe3D: React.FC<Globe3DProps> = (props) => {
  const {size, dist = 3.2} = props;
  // sichtbarer Kugelradius in px bei fov 45°
  const rPx = Math.min(size, (size / 2) * (Math.tan(Math.asin(Math.min(1, 1 / dist))) / Math.tan(22.5 * D2R)));
  return (
    <div style={{position: 'relative', width: size, height: size}}>
      <div style={{position: 'absolute', left: size / 2 - rPx * 1.2, top: size / 2 - rPx * 1.2, width: rPx * 2.4, height: rPx * 2.4, borderRadius: '50%', background: `radial-gradient(circle, rgba(255,196,0,0) 52%, rgba(255,196,0,0.28) 58%, rgba(255,196,0,0.08) 66%, rgba(255,196,0,0) 74%)`}} />
      <ThreeCanvas width={size} height={size} camera={{fov: 45, position: [0, 0, dist], near: 0.1, far: 20}} gl={{antialias: true, alpha: true}}>
        <GlobeScene {...props} />
      </ThreeCanvas>
    </div>
  );
};
