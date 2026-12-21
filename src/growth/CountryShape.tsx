// Länderumriss für „Guess the Country by Its Shape“ (E49) – Variante von FlagZoom (story.mode = "shape").
// Geometrie: world-atlas 50m (Natural Earth, gemeinfrei), Mercator um den Landesmittelpunkt, Norden oben.
// Der Umriss zeichnet sich in ≈ 1 s auf; bei der Auflösung füllt er sich mit der Flagge.
// Überseegebiete/Mini-Inseln (< 0,5 % der Hauptfläche) bestimmen die Skalierung nicht mit.
import React, {useMemo} from 'react';
import {Img, interpolate, staticFile} from 'remotion';
import {geoArea, geoMercator, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
import world from 'world-atlas/countries-50m.json';
import geoIndex from '../data/geoIndex.json';
import {B, hard} from './brand';

const GEO = geoIndex as Record<string, {id: string; name: string; lon: number; lat: number}>;
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const COUNTRIES = (feature(world as any, (world as any).objects.countries) as any).features as any[];

const shapeOf = (code: string, w: number, h: number) => {
  const g = GEO[code];
  const f = g ? COUNTRIES.find((c) => String(c.id) === g.id) : undefined;
  if (!f) throw new Error(`Kein Länderumriss für "${code}"`);
  const coords = f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const polys = coords.map((c: any) => ({type: 'Polygon', coordinates: c}) as any);
  const areas = polys.map((p: never) => geoArea(p));
  const max = Math.max(...areas);
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const main: any = {type: 'MultiPolygon', coordinates: polys.filter((_: never, i: number) => areas[i] >= max * 0.005).map((p: any) => p.coordinates)};
  const m = 62;
  const proj = geoMercator().rotate([-g.lon, 0]).fitExtent([[m, m], [w - m, h - m]], main);
  const path = geoPath(proj);
  return {paths: polys.map((p: never) => path(p) ?? '').filter(Boolean) as string[], box: path.bounds(main)};
};

export const CountryShape: React.FC<{code: string; w: number; h: number; t: number; start: number; reveal: number; corner?: 'bl' | 'br' | 'tl' | 'tr'}> = ({
  code,
  w,
  h,
  t,
  start,
  reveal,
  corner = 'br',
}) => {
  const {paths, box} = useMemo(() => shapeOf(code, w, h), [code, w, h]);
  const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
  const draw = interpolate(t, [start, start + 1], [0.4, 1], clamp); // erstes Bild zeigt schon einen Teil des Umrisses
  const fill = interpolate(t, [start + 0.7, start + 1.2], [0, 1], clamp);
  const flag = interpolate(t, [reveal, reveal + 0.25], [0, 1], clamp);
  const drift = interpolate(t, [start, reveal], [0.95, 1.02], clamp);
  const id = `shape-${code}`;
  const [[x0, y0], [x1, y1]] = box;
  const fw = Math.max(x1 - x0, (y1 - y0) / 0.75) + 8; // Flagge 4:3 deckt den ganzen Umriss ab
  const pos: React.CSSProperties = {[corner[0] === 'b' ? 'bottom' : 'top']: 28, [corner[1] === 'r' ? 'right' : 'left']: 28};
  return (
    <div style={{position: 'absolute', inset: 0, background: '#1D4E89'}}>
      <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{position: 'absolute', left: 0, top: 0, transform: `scale(${drift})`}}>
        <defs>
          <clipPath id={id}>
            {paths.map((d, i) => (
              <path key={i} d={d} />
            ))}
          </clipPath>
        </defs>
        {paths.map((d, i) => (
          <path key={i} d={d} fill={B.cream} fillOpacity={fill} />
        ))}
        <g clipPath={`url(#${id})`} opacity={flag}>
          <image href={staticFile(`flags/${code}.svg`)} x={(x0 + x1 - fw) / 2} y={(y0 + y1 - fw * 0.75) / 2} width={fw} height={fw * 0.75} />
        </g>
        {paths.map((d, i) => (
          <path key={i} d={d} fill="none" stroke={flag > 0 ? B.yellow : fill >= 1 ? B.ink : B.cream} strokeWidth={fill >= 1 ? 7 : 10} strokeLinejoin="round" pathLength={1} strokeDasharray={draw >= 1 ? undefined : `${draw} 2`} />
        ))}
      </svg>
      {flag > 0 ? (
        <Img
          src={staticFile(`flags/${code}.svg`)}
          style={{position: 'absolute', ...pos, width: 240, height: 180, border: `6px solid ${B.ink}`, borderRadius: 14, boxShadow: hard(6), opacity: flag, transform: `scale(${0.7 + 0.3 * flag})`}}
        />
      ) : null}
    </div>
  );
};
