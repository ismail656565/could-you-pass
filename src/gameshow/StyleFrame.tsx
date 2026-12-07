// Style-Frames für den Design-Vergleich (Phase 1): gleicher Quiz-Zustand, 5 Themes, Short + Long, graue FLAG-Platzhalter
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {SafeZones, staticState, useGameshowFonts, type RoundData} from './engine';
import {THEMES, type ThemeId} from './themes';

export const SHORT_ROUND: RoundData = {
  mode: 'duel',
  question: 'WHICH IS THE REAL',
  target: 'GERMANY',
  flags: ['placeholder', 'placeholder'],
  correct: 0,
  level: 'MEDIUM',
  round: 2,
  total: 5,
  caseNo: '0417',
  mark: {x: 0.5, y: 0.2, r: 0.2},
  fact: 'Black on top, gold at the bottom.',
};
export const LONG_ROUND: RoundData = {
  mode: 'choice',
  question: 'WHICH FLAG IS THIS?',
  flags: ['placeholder'],
  options: ['BELGIUM', 'GERMANY', 'ROMANIA', 'CHAD'],
  correct: 1,
  level: 'MEDIUM',
  round: 14,
  total: 50,
  caseNo: '0014',
};

export type StyleFrameProps = {theme: ThemeId; safe?: boolean; reveal?: boolean};

export const StyleFrameShort: React.FC<StyleFrameProps> = ({theme, safe, reveal}) => {
  useGameshowFonts();
  const T = THEMES[theme];
  return (
    <AbsoluteFill>
      <T.Short s={staticState(SHORT_ROUND, reveal ? {phase: 'reveal', reveal: 1, timer: 0, count: 0} : {})} />
      {safe ? <SafeZones /> : null}
    </AbsoluteFill>
  );
};
export const StyleFrameLong: React.FC<StyleFrameProps> = ({theme, reveal}) => {
  useGameshowFonts();
  const T = THEMES[theme];
  return <T.Long s={staticState(LONG_ROUND, reveal ? {phase: 'reveal', reveal: 1, timer: 0, count: 0} : {})} />;
};
