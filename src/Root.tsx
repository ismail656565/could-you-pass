import React from 'react';
import {Composition} from 'remotion';
import {WildlyTrue} from './WildlyTrue';
import {WildlyTrueMotion, type MotionStory} from './WildlyTrueMotion';
import wtMotionDemo from '../stories/wt-motion-demo.json';
import type {Story} from './types';
import beispiel from '../stories/beispiel.json';
import {Quiz, type QuizStory} from './Quiz';
import {QuizLong, QuizThumb} from './QuizLong';
import {examIntroSeconds} from './ExamIntro';
import quizDemo from '../stories/quiz-demo.json';
import {TrueSize, TrueSizeThumb, type TrueSizeStory} from './TrueSize';
import mapLie from '../stories/map-lie-1.json';
import {FlagDuel, type FlagDuelStory} from './FlagDuel';
import flagDuel from '../stories/flag-duel-1.json';
import {FlagBlitz, FlagBlitzThumb, type FlagBlitzStory} from './FlagBlitz';
import flagBlitzDemo from '../stories/flag-blitz-demo.json';
import {MomDad, type MomDadStory} from './MomDad';
import momDadDemo from '../stories/mom-or-dad-demo.json';
import {FlashlightFlag, type FlashlightStory} from './FlashlightFlag';
import {FlagStory, type FlagStoryProps} from './FlagStory';
import {FlagMistake, type FlagMistakeStory} from './FlagMistake';
import flagMistakeDemo from '../stories/flagmistake-test-1.json';
import flagStoryDemo from '../stories/flagstory-test-ph.json';
import flashlightDemo from '../stories/flashlight-test-1.json';
import {FlagLadder, ladderDuration, type LadderStory} from './FlagLadder';
import flagLadderDemo from '../stories/flag-ladder-demo.json';
import {WhatIf3D, type WhatIfStory} from './WhatIf3D';
import whatIfDemo from '../stories/whatif-earth-stops.json';
import {ShadowRule3D, type RuleStory} from './ShadowRule3D';
import shadowRule from '../stories/plotmelt-shadow-rule.json';
import {GameShowV3, type GameShowStory} from './longv3/GameShowV3';
import longV3Demo from '../stories/longv3-demo.json';
import {ThumbV3, type ThumbV3Props} from './longv3/ThumbV3';
import {FlagZoom, type FlagZoomStory} from './growth/FlagZoom';
import {FlagBlitzShort, type FlagBlitzShortStory} from './growth/FlagBlitzShort';
import flagZoomDemo from '../stories/growth/flag-zoom-demo.json';
import flagBlitzShortDemo from '../stories/growth/flag-blitz-short-demo.json';
import {StyleFrameShort, StyleFrameLong, type StyleFrameProps} from './gameshow/StyleFrame';
import {GameshowDemo, type DemoProps} from './gameshow/Demo';

export const FPS = 30;

export const RemotionRoot: React.FC = () => {
  return (
    <>
    <Composition id="GSStyleShort" component={StyleFrameShort} width={1080} height={1920} fps={FPS} durationInFrames={30} defaultProps={{theme: 'grand-quiz'} as StyleFrameProps} />
    <Composition id="GSDemoShort" component={GameshowDemo} width={1080} height={1920} fps={FPS} durationInFrames={300} defaultProps={{theme: 'flag-investigators', format: 'short', timing: {enter: 0.5, think: 3, reveal: 1.6, out: 0.4}, rounds: [], levels: [], outro: {start: 9, text: ''}, durationInSeconds: 10} as DemoProps} calculateMetadata={({props}) => ({durationInFrames: Math.ceil(props.durationInSeconds * FPS)})} />
    <Composition id="GSDemoLong" component={GameshowDemo} width={1920} height={1080} fps={FPS} durationInFrames={300} defaultProps={{theme: 'grand-quiz', format: 'long', timing: {enter: 0.5, think: 3, reveal: 1.6, out: 0.4}, rounds: [], levels: [], outro: {start: 9, text: ''}, durationInSeconds: 10} as DemoProps} calculateMetadata={({props}) => ({durationInFrames: Math.ceil(props.durationInSeconds * FPS)})} />
    <Composition id="GSStyleLong" component={StyleFrameLong} width={1920} height={1080} fps={FPS} durationInFrames={30} defaultProps={{theme: 'grand-quiz'} as StyleFrameProps} />
    <Composition
      id="FlagZoom"
      component={FlagZoom}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((flagZoomDemo as unknown as FlagZoomStory).durationInSeconds * FPS)}
      defaultProps={flagZoomDemo as unknown as FlagZoomStory}
      calculateMetadata={({props}) => ({durationInFrames: Math.ceil(props.durationInSeconds * FPS)})}
    />
    <Composition
      id="FlagBlitzShort"
      component={FlagBlitzShort}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((flagBlitzShortDemo as unknown as FlagBlitzShortStory).durationInSeconds * FPS)}
      defaultProps={flagBlitzShortDemo as unknown as FlagBlitzShortStory}
      calculateMetadata={({props}) => ({durationInFrames: Math.ceil(props.durationInSeconds * FPS)})}
    />
    <Composition
      id="WhatIf3D"
      component={WhatIf3D}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((whatIfDemo as unknown as WhatIfStory).durationInSeconds * FPS)}
      defaultProps={whatIfDemo as unknown as WhatIfStory}
      calculateMetadata={({props}) => ({durationInFrames: Math.ceil(props.durationInSeconds * FPS)})}
    />
    <Composition
      id="ShadowRule3D"
      component={ShadowRule3D}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((shadowRule as unknown as RuleStory).durationInSeconds * FPS)}
      defaultProps={shadowRule as unknown as RuleStory}
      calculateMetadata={({props}) => ({durationInFrames: Math.ceil(props.durationInSeconds * FPS)})}
    />
    <Composition
      id="WildlyTrue"
      component={WildlyTrue}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((beispiel as Story).durationInSeconds * FPS)}
      defaultProps={beispiel as Story}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition
      id="WildlyTrueMotion"
      component={WildlyTrueMotion}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((wtMotionDemo as unknown as MotionStory).durationInSeconds * FPS)}
      defaultProps={wtMotionDemo as unknown as MotionStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition
      id="Quiz"
      component={Quiz}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((quizDemo as QuizStory).durationInSeconds * FPS)}
      defaultProps={quizDemo as QuizStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition
      id="QuizLong"
      component={QuizLong}
      width={1920}
      height={1080}
      fps={FPS}
      durationInFrames={Math.ceil((quizDemo as QuizStory).durationInSeconds! * FPS)}
      defaultProps={quizDemo as QuizStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil((props.durationInSeconds! + examIntroSeconds(props)) * FPS),
      })}
    />
    <Composition id="QuizThumb" component={QuizThumb} width={1280} height={720} fps={FPS} durationInFrames={1} defaultProps={quizDemo as QuizStory} />
    <Composition
      id="TrueSize"
      component={TrueSize}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((mapLie as unknown as TrueSizeStory).durationInSeconds * FPS)}
      defaultProps={mapLie as unknown as TrueSizeStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition
      id="TrueSizeLong"
      component={TrueSize}
      width={1920}
      height={1080}
      fps={FPS}
      durationInFrames={Math.ceil((mapLie as unknown as TrueSizeStory).durationInSeconds * FPS)}
      defaultProps={mapLie as unknown as TrueSizeStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition id="TrueSizeThumb" component={TrueSizeThumb} width={1280} height={720} fps={FPS} durationInFrames={1} defaultProps={mapLie as unknown as TrueSizeStory} />
    <Composition
      id="FlagMistake"
      component={FlagMistake}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((flagMistakeDemo as unknown as FlagMistakeStory).durationInSeconds * FPS)}
      defaultProps={flagMistakeDemo as unknown as FlagMistakeStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition
      id="FlagStory"
      component={FlagStory}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((flagStoryDemo as unknown as FlagStoryProps).durationInSeconds * FPS)}
      defaultProps={flagStoryDemo as unknown as FlagStoryProps}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition
      id="FlashlightFlag"
      component={FlashlightFlag}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((flashlightDemo as unknown as FlashlightStory).durationInSeconds * FPS)}
      defaultProps={flashlightDemo as unknown as FlashlightStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition
      id="FlagLadder"
      component={FlagLadder}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil(ladderDuration(flagLadderDemo as unknown as LadderStory) * FPS)}
      defaultProps={flagLadderDemo as unknown as LadderStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(ladderDuration(props) * FPS),
      })}
    />
    <Composition
      id="FlagDuel"
      component={FlagDuel}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil((flagDuel as unknown as FlagDuelStory).durationInSeconds * FPS)}
      defaultProps={flagDuel as unknown as FlagDuelStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition
      id="FlagBlitz"
      component={FlagBlitz}
      width={1920}
      height={1080}
      fps={FPS}
      durationInFrames={Math.ceil((flagBlitzDemo as unknown as FlagBlitzStory).durationInSeconds * FPS)}
      defaultProps={flagBlitzDemo as unknown as FlagBlitzStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition id="FlagBlitzThumb" component={FlagBlitzThumb} width={1280} height={720} fps={FPS} durationInFrames={1} defaultProps={flagBlitzDemo as unknown as FlagBlitzStory} />
    <Composition
      id="MomDad"
      component={MomDad}
      width={1080}
      height={1920}
      fps={FPS}
      durationInFrames={Math.ceil(((momDadDemo as unknown as MomDadStory).durationInSeconds || 30) * FPS)}
      defaultProps={momDadDemo as unknown as MomDadStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition
      id="GameShowV3"
      component={GameShowV3}
      width={1920}
      height={1080}
      fps={FPS}
      durationInFrames={Math.ceil((longV3Demo as unknown as GameShowStory).durationInSeconds * FPS)}
      defaultProps={longV3Demo as unknown as GameShowStory}
      calculateMetadata={({props}) => ({
        durationInFrames: Math.ceil(props.durationInSeconds * FPS),
      })}
    />
    <Composition id="ThumbV3" component={ThumbV3} width={1280} height={720} fps={FPS} durationInFrames={1} defaultProps={{variant: 'missing', flag: 'fake/bt', hole: [318, 246], label: 'BHUTAN'} as ThumbV3Props} />
    </>
  );
};
