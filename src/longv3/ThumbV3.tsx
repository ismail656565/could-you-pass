// Long V3 – Thumbnail-Konzepte 1280×720 (Entwicklung). Nur Aufgaben zeigen, die im Video vorkommen.
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {loadFont as loadArchivo} from '@remotion/google-fonts/ArchivoBlack';

const HEAD = loadArchivo('normal', {weights: ['400'], subsets: ['latin']}).fontFamily;
const flag = (f: string) => staticFile(`flags/${f}.svg`);

export type ThumbV3Props = {
  variant: 'missing' | 'score' | 'grid';
  text: string; // **Wort** = gelb
  flag?: string;
  grid?: string[];
  fakeIndex?: number;
  badge?: string;
  /** Position der Lücke im 640×480-Raster */
  hole?: [number, number];
};

const Text: React.FC<{text: string; size: number}> = ({text, size}) => (
  <div style={{fontFamily: HEAD, fontSize: size, lineHeight: 0.95, color: '#fff', textShadow: '0 6px 0 #0B1324, 0 0 30px rgba(0,0,0,0.6)', WebkitTextStroke: '3px #0B1324'}}>
    {text.split('**').map((p, i) => (
      <span key={i} style={{color: i % 2 ? '#FACC15' : '#fff'}}>
        {p}
      </span>
    ))}
  </div>
);

const Card: React.FC<{f: string; w: number; rot?: number; hole?: [number, number]; ring?: boolean}> = ({f, w, rot = 0, hole, ring}) => {
  const h = (w * 3) / 4;
  return (
    <div style={{background: '#fff', padding: w * 0.025, borderRadius: w * 0.04, transform: `rotate(${rot}deg)`, boxShadow: '0 24px 50px rgba(0,0,0,0.55)', position: 'relative'}}>
      <div style={{width: w, height: h, borderRadius: w * 0.015, overflow: 'hidden', position: 'relative'}}>
        <Img src={flag(f)} style={{width: '100%', height: '100%', objectFit: 'fill'}} />
        {hole ? (
          <div style={{position: 'absolute', left: (hole[0] / 640) * w - w * 0.17, top: (hole[1] / 480) * h - w * 0.17, width: w * 0.34, height: w * 0.34, borderRadius: '50%', border: `${w * 0.016}px dashed #fff`, background: 'rgba(11,19,36,0.55)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: w * 0.2, color: '#FACC15', textShadow: '0 5px 0 #0B1324'}}>?</div>
        ) : null}
      </div>
      {ring ? <div style={{position: 'absolute', inset: -10, borderRadius: w * 0.05, border: '10px solid #EF4444'}} /> : null}
    </div>
  );
};

export const ThumbV3: React.FC<ThumbV3Props> = (p) => (
  <AbsoluteFill style={{background: 'radial-gradient(110% 100% at 70% 40%, #1E3A6E 0%, #0B1324 70%)', overflow: 'hidden'}}>
    {p.variant === 'grid' ? (
      <>
        <div style={{position: 'absolute', right: 50, top: 60, display: 'grid', gridTemplateColumns: 'repeat(2, 300px)', gap: 30}}>
          {(p.grid ?? []).map((f, i) => (
            <Card key={i} f={f} w={280} ring={i === p.fakeIndex} />
          ))}
        </div>
        <div style={{position: 'absolute', left: 50, top: 150, width: 560}}>
          <Text text={p.text} size={118} />
        </div>
      </>
    ) : (
      <>
        <div style={{position: 'absolute', right: 36, top: 130}}>
          <Card f={p.flag ?? 'tr'} w={600} rot={3} hole={p.hole} />
        </div>
        <div style={{position: 'absolute', left: 50, top: p.variant === 'score' ? 90 : 120, width: 520}}>
          <Text text={p.text} size={p.variant === 'score' ? 138 : 94} />
        </div>
      </>
    )}
    {p.badge ? (
      <div style={{position: 'absolute', left: 50, bottom: 50, fontFamily: HEAD, fontSize: 40, color: '#0B1324', background: '#FACC15', padding: '10px 26px', borderRadius: 16, boxShadow: '0 8px 0 #0B1324'}}>{p.badge}</div>
    ) : null}
  </AbsoluteFill>
);
