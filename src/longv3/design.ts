// Long V3 – zentrale Design-Konfiguration (Besitzer-Referenz 06.12.: grünes Broadcast-Paket, Gold + Creme).
// Alle Maße in px auf der 1920×1080-Fläche. Änderungen am Look nur hier.
import {continueRender, delayRender, staticFile} from 'remotion';

export const COL = {
  bg: '#063B2B',
  dark: '#00251B',
  green2: '#10513D',
  gold: '#FFC400',
  cream: '#F5F0E4',
  white: '#FFFFFF',
  black: '#071C13',
  placeholder: '#B5B5B5',
  right: '#FFC400',
};

export const FONT_HEAD = 'CYP Archivo Black';
export const FONT_TEXT = 'CYP Inter';

// Schriften lokal aus public/fonts/longv3 (OFL) – kein Netz beim Rendern nötig
const FONTS: [string, string, string][] = [
  [FONT_HEAD, 'fonts/longv3/ArchivoBlack-400.woff2', '400'],
  [FONT_TEXT, 'fonts/longv3/Inter-700.woff2', '700'],
  [FONT_TEXT, 'fonts/longv3/Inter-800.woff2', '800'],
  [FONT_TEXT, 'fonts/longv3/Inter-900.woff2', '900'],
];
let fontsRequested = false;
export const loadLocalFonts = () => {
  if (fontsRequested || typeof document === 'undefined') return;
  fontsRequested = true;
  const handle = delayRender('Long V3 fonts');
  Promise.all(
    FONTS.map(([family, file, weight]) => {
      const ff = new FontFace(family, `url(${staticFile(file)}) format('woff2')`, {weight});
      return ff.load().then((f) => document.fonts.add(f));
    }),
  )
    .catch((e) => console.error('Font load failed', e))
    .finally(() => continueRender(handle));
};

export const LAYOUT = {
  logo: {x: 48, y: 32, w: 410, h: 145},
  level: {x: 610, y: 38, w: 680, h: 100, size: 54},
  round: {x: 1390, y: 55, w: 470, h: 85, size: 44},
  banner: {x: 85, y: 190, w: 1750, h: 140, size: 72, minOneLine: 56, twoLine: 58},
  flag: {x: 95, y: 365, w: 840, h: 630, border: 8, radius: 24},
  answers: {x: 980, w: 860, h: 145, ys: [385, 560, 735], radius: 20, badge: 145, letter: 84, text: 64},
  answers4: {h: 118, ys: [372, 510, 648, 786], letter: 70, text: 52},
  timer: {x: 1010, y: 925, d: 110},
  progress: {x: 1150, y: 960, w: 690, h: 38, gap: 3},
  fact: {x: 980, y: 925, w: 860, h: 110},
  pair: {y: 380, w: 610, gap: 110},
  grid: {y: 368, w: 352, gapX: 48, gapY: 24},
  endReserve: 0.38,
};

export const LEVELS = ['EASY', 'MEDIUM', 'HARD', 'EXPERT', 'LEGEND'];

/** Schriftgröße so wählen, dass ein Text in eine Breite passt (grobe Zeichenbreite je Schrift). */
export const fitSize = (text: string, width: number, max: number, min: number, em = 0.7) =>
  Math.max(min, Math.min(max, Math.floor(width / Math.max(1, text.length * em))));

// Animationsdauern in Frames (30 fps)
export const ANIM = {question: 8, flag: 10, answer: 8, stagger: 3, correct: 6, wrongFade: 8, check: 6, wipe: 12};
