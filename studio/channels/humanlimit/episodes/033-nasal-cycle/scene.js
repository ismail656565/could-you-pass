// HUMAN LIMIT 033 – the nasal cycle: one side swells, air takes the other side, then they swap.
export default ({set, prop, body, person, cam, fx, card, label, sfx, cue}) => {
  const NAVY = {sky: ['#050b24', '#0b1d4d', '#1a3a7a'], key: ['#e8f2ff', 2.3, 30, 30], hemi: ['#cfe3ff', '#1a2a55', 1.5], fog: ['#0b1d4d', 14, 60]};
  // --- hook: a huge glowing nose, air rushing through ONE side from frame 0
  const v0 = set.void({mood: NAVY, dust: false});
  const nose = body.nose({}).at(0, 0, 0).flow(0, 'L').flow('L1:swap', 'R');
  fx.air('bubbles', {n: 30, area: [4, 5, 3], centre: [0, -0.5, -1], size: 1.1});
  card(0, 'ONE SIDE', {until: 'L2-0.05', y: 0.13, size: 160});
  sfx(0.05, 'wind', {dur: 2.2, level: 0.8});
  cam(0, {on: [0, 0.6, 0.1], h: 2.2, from: [18, 6], off: [0, -0.04], to: {h: 1.8, from: [-8, 4]}, dur: 1.6});
  label('L0:resting', 'RESTING', [-0.2, 0.5, 0.2], {dx: -0.15, dy: 0.05, until: 'L1'});
  cam('L0:nostrils', {set: v0, on: [0, 0.5, 0.2], h: 1.5, from: [-30, 10], to: {h: 1.3, from: [-5, 6]}, dur: 1.6, cut: 'zoom'});
  sfx('L1:swap', 'swish');

  // --- tissue fills with blood and swells
  const v1 = set.void({mood: NAVY, dust: false});
  body.nose({}).at(0, 0, 0).flow(0, 'R');
  const tL = prop.ball(0.15, {color: '#ff3d6a', glow: 0.5}).at(0.2, 0.45, 0.2).size(0.35).grow('L2:fills', 1.0, 1.4, 'inOut');
  for (let i = 0; i < 10; i++) prop.ball(0.05, {color: '#ff2d55', glow: 0.6}).at(0.9, 0.2 + i * 0.05, -0.1).show(`L2:blood+${(i * 0.08).toFixed(2)}`).move(`L2:blood+${(i * 0.08).toFixed(2)}`, [0.2, 0.42 + (i % 3) * 0.04, 0.2], 0.5, 'out').hide(`L2:swells+${(0.3 + i * 0.03).toFixed(2)}`);
  label('L2:tissue', 'TISSUE', [0.2, 0.62, 0.2], {dx: 0.15, dy: 0.05, until: 'L3'});
  card('L2:swells', 'SWELLS', {until: 'L3-0.05', y: 0.13, size: 150, style: 'plainYellow'});
  sfx('L2:swells', 'heartbeat', {dur: 1.4});
  cam('L2', {set: v1, on: [0.05, 0.5, 0.1], h: 1.7, from: [20, 8], to: {h: 1.4, from: [5, 4]}, dur: 2.2, cut: 'flash'});
  // air takes the other side
  for (let i = 0; i < 8; i++) prop.ball(0.04, {color: '#9fe8ff', glow: 0.8}).at(-0.2, -0.1, 0.2).show(`L3+${(i * 0.18).toFixed(2)}`).move(`L3+${(i * 0.18).toFixed(2)}`, [-0.13, 1.1, -0.1], 0.9, 'lin').hide(`L3+${(0.9 + i * 0.18).toFixed(2)}`);
  card('L3:air', 'AIR →', {until: 'L4-0.05', y: 0.13, size: 140});
  cam('L3', {set: v1, on: [0, 0.6, 0.1], h: 2.0, from: [-25, 6], to: {h: 1.7}, dur: 2.0, cut: 'smooth'});

  // --- they trade places, even while you sleep
  const v2 = set.void({mood: NAVY, dust: false});
  const n2 = body.nose({}).at(0, 0, 0).flow('L4', 'R').flow('L4:places', 'L').flow('L4:again#2', 'R').flow('L4:sleep', 'L');
  cam('L4', {set: v2, on: [0, 0.6, 0.1], h: 2.0, from: [0, 5], to: {h: 1.7, from: [12, 6]}, dur: 1.6, cut: 'whip'});
  const bed = set.bedroom({mood: 'night'});
  prop.bed({}).at(0, 0, -0.6);
  const sleeper = person({hair: 'curly', shirt: '#3a8dde', pants: '#2b2f4a', skin: 'tan'}).at(0, 0.55, -0.6).do('L4:sleep', 'lie', {dur: 4}).expr('L4:sleep', 'sleep');
  cam('L4:sleep', {set: bed, on: [0, 0.8, -0.6], h: 2.8, from: [10, 30], to: {h: 2.4}, dur: 1.6, cut: 'flash'});

  // --- the autopilot switch, then loop back to the nose
  const v3 = set.void({mood: NAVY, dust: false});
  const brain = body.brain({glass: true}).at(0, 1.1, 0);
  const nerve = body.nerve([[0, 1.1, 0], [0.2, 0.6, 0.2], [0, 0.1, 0.3]]).fire('L5:switch');
  card('L5:autopilot', 'AUTOPILOT', {until: 'L5:and-0.05', y: 0.13, size: 150});
  cam('L5', {set: v3, on: [0, 1.0, 0], h: 3.0, from: [25, 8], to: {h: 2.0, from: [5, 5]}, dur: 2.0, cut: 'zoom'});
  sfx('L5:switch', 'zap');
  cam('L5:and', {set: v0, on: [0, 0.6, 0.1], h: 2.2, from: [18, 6], off: [0, -0.04], to: {h: 2.0}, dur: 1.6, cut: 'cut'});
};
