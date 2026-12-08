import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, Easing} from 'remotion';
import {Globe3D, geoOf, lerpLon} from './Globe3D';

export type Globe3DTestProps = {from: string; to: string};
/** Testbild: Flug von Land A zu Land B */
export const Globe3DTest: React.FC<Globe3DTestProps> = ({from, to}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const a = geoOf(from)!;
  const b = geoOf(to)!;
  const p = interpolate(t, [0.3, 1.6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
  const dist = 3.2 + Math.sin(p * Math.PI) * 0.8 - interpolate(t, [1.6, 2.4], [0, 1.2], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{background: '#063B2B', alignItems: 'center', justifyContent: 'center'}}>
      <Globe3D size={900} lon={lerpLon(a.lon, b.lon, p)} lat={a.lat + (b.lat - a.lat) * p} dist={dist} target={to} highlight={interpolate(t, [1.4, 1.8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} pin={interpolate(t, [1.6, 2.0], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.back(2))})} t={t} tilt={0} />
    </AbsoluteFill>
  );
};
