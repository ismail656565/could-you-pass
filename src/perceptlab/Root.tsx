import React from 'react';
import {Composition} from 'remotion';
import {EpisodeProps, PerceptLabShort} from './PerceptLabShort';

const DEFAULT_PROPS: EpisodeProps = {
  id: '001',
  series: 'Percept Lab #001',
  effect_type: 'ames_window',
  duration_sec: 20,
  script: {hook: 'Hook', interaction: 'Interaction', reveal: 'Reveal', loop: 'Loop'},
};

export const PerceptLabRoot: React.FC = () => (
  <Composition
    id="PerceptLabShort"
    component={PerceptLabShort}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={600}
    defaultProps={DEFAULT_PROPS}
    calculateMetadata={({props}) => {
      const s = Number(props.duration_sec) > 0 ? Number(props.duration_sec) : 20;
      return {durationInFrames: Math.max(30, Math.round(s * 30))};
    }}
  />
);
