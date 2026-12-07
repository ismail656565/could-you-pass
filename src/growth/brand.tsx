// Growth Update V1 – gemeinsames Marken-Paket für die neuen Shorts-Formate (Flag Zoom, Flag Blitz Short).
// Flacher Gameshow-Look: Dunkelblau, Gelb, Creme, harte Schatten. Kein Neon/Glow/3D.
// Schriften lokal (public/fonts/longv3, OFL) → kein Netz beim Rendern.
import React from 'react';
import {loadLocalFonts, FONT_HEAD, FONT_TEXT} from '../longv3/design';

export {FONT_HEAD, FONT_TEXT};
export const useBrandFonts = () => loadLocalFonts();

export const B = {
  navy: '#0B1638',
  navy2: '#13224F',
  yellow: '#FFC400',
  cream: '#F5F0E4',
  white: '#FFFFFF',
  ink: '#0B1020',
  green: '#1FA35B',
  red: '#D7263D',
};

export const LEVEL_COL: Record<string, string> = {
  EASY: '#1FA35B',
  MEDIUM: '#FFC400',
  HARD: '#F28C28',
  EXPERT: '#D7263D',
  LEGEND: '#7B2CBF',
  IMPOSSIBLE: '#7B2CBF',
};

/** harter Offset-Schatten (kein Blur) */
export const hard = (px = 8, col = B.ink) => `${px}px ${px}px 0 ${col}`;

/** Text mit dicker Kontur (über paint-order, sauber auf allen Größen) */
export const Stroke: React.FC<{size: number; color?: string; stroke?: number; font?: string; style?: React.CSSProperties; children: React.ReactNode}> = ({
  size,
  color = B.white,
  stroke = 10,
  font = FONT_HEAD,
  style,
  children,
}) => (
  <div
    style={{
      fontFamily: font,
      fontSize: size,
      color,
      WebkitTextStroke: `${stroke}px ${B.ink}`,
      paintOrder: 'stroke fill',
      lineHeight: 1.02,
      textAlign: 'center',
      textShadow: `0 ${Math.round(size / 14)}px 0 ${B.ink}`,
      ...style,
    }}
  >
    {children}
  </div>
);

/** Logo-Marke oben: gelbes Fragezeichen-Quadrat + COULD YOU PASS? */
export const BrandTag: React.FC<{scale?: number}> = ({scale = 1}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: 14 * scale}}>
    <div
      style={{
        width: 64 * scale,
        height: 64 * scale,
        borderRadius: 14 * scale,
        background: B.yellow,
        border: `${5 * scale}px solid ${B.ink}`,
        boxShadow: hard(4 * scale),
        fontFamily: FONT_HEAD,
        fontSize: 46 * scale,
        color: B.ink,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      ?
    </div>
    <div style={{fontFamily: FONT_HEAD, fontSize: 28 * scale, color: B.white, lineHeight: 1}}>
      COULD YOU
      <div style={{color: B.yellow, fontSize: 34 * scale}}>PASS?</div>
    </div>
  </div>
);
