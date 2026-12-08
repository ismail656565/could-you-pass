import React from 'react';
import {Composition} from 'remotion';
import {Globe3DTest, type Globe3DTestProps} from '../components/Globe3DTest';
import {GameShowV3, type GameShowStory} from '../longv3/GameShowV3';
import ms50 from '../../autopilot/longv3/missing-symbol-50.timed.json';
export const GlobePreviewRoot: React.FC = () => (
  <>
    <Composition id="Globe3DTest" component={Globe3DTest} width={1080} height={1080} fps={30} durationInFrames={90} defaultProps={{from: 'fr', to: 'bt'} as Globe3DTestProps} />
    <Composition id="GameShowV3" component={GameShowV3} width={1920} height={1080} fps={30} durationInFrames={Math.ceil((ms50 as unknown as GameShowStory).durationInSeconds * 30)} defaultProps={ms50 as unknown as GameShowStory} />
  </>
);
