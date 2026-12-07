// Theme-Registry: jedes Theme liefert eine eigene Short- (1080×1920) und Long-Ansicht (1920×1080)
import type React from 'react';
import type {FrameState} from '../engine';
import * as Flagcade from './Flagcade';
import * as GrandQuiz from './GrandQuiz';
import * as PassportQuest from './PassportQuest';
import * as FlagLeague from './FlagLeague';
import * as Investigators from './Investigators';

export type ThemeId = 'flagcade' | 'grand-quiz' | 'passport-quest' | 'flag-league' | 'flag-investigators';
export const THEMES: Record<ThemeId, {name: string; Short: React.FC<{s: FrameState}>; Long: React.FC<{s: FrameState}>}> = {
  flagcade: {name: 'FLAGCADE', ...Flagcade},
  'grand-quiz': {name: 'THE GRAND QUIZ', ...GrandQuiz},
  'passport-quest': {name: 'PASSPORT QUEST', ...PassportQuest},
  'flag-league': {name: 'FLAG LEAGUE', ...FlagLeague},
  'flag-investigators': {name: 'FLAG INVESTIGATORS', ...Investigators},
};
