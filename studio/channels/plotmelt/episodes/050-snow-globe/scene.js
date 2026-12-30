// PlotMelt 050 – QUIET OBJECT MYSTERY: the empty snow globe turns, it snows outside, one flake appears inside. Calm still life.
export default ({set, prop, cam, fx, card, sfx, obj, mesh, g, mat, flat, cue}) => {
  card(0, 'THE SNOW GLOBE IS EMPTY.', {y: 0.11, size: 78, style: 'white', font: 'Alfa', rot: 0, maxW: 0.94});
  const s = set.bedroom({bed: false});
  const GX = 1.5, GY = 1.36, GZ = -2.22;
  s.lamp({at: [GX - 0.6, GY + 0.7, GZ + 0.9], color: '#ffd9a0', power: 1.1, reach: 4});
  prop.box(1.8, 0.07, 0.36, {color: '#f4ecdf'}).at(GX, GY - 0.07, GZ - 0.02);
  // own snow globe: wooden base, glass dome, tiny house and pine tree, no snow
  const globe = obj([
    mesh(g.cyl(0.15, 0.18, 0.11, 32), mat('#8a4f2a'), {at: [0, 0.055, 0]}),
    mesh(g.cyl(0.155, 0.155, 0.02, 32), mat('#d9a441'), {at: [0, 0.115, 0]}),
    mesh(g.box(0.07, 0.06, 0.06, 0.005), mat('#e8493f'), {at: [-0.03, 0.155, 0]}),
    mesh(g.cone(0.06, 0.05, 4), mat('#3a2a2a'), {at: [-0.03, 0.21, 0], rot: [0, 45, 0]}),
    mesh(g.cone(0.035, 0.12, 12), mat('#2f8f5b'), {at: [0.06, 0.18, 0.02]}),
    mesh(g.ball(40), mat('#a9d6ff', {alpha: 0.32, rim: 1.0}), {ink: false, size: 0.19, at: [0, 0.29, 0]}),
  ]).at(GX, GY - 0.035, GZ);
  globe.turn('L1:turned', [0, 120, 0], 2.4, 'inOut');
  sfx('L1:turned', 'creak', {level: 0.35});

  // window behind it: dark night, then white snow
  const white = obj([mesh(g.plane(1.4, 1.3), flat('#c9d6ea'), {ink: false})]).at(GX, GY + 0.66, -2.415).hide(0).show('L2:white');
  white.size(0.001).grow('L2:white', 1, 1.6, 'inOut');
  fx.air('snow', {area: [1.4, 1.3, 0.01], centre: [GX, GY + 0.02, -2.405], from: 'L2:white', size: 0.32});
  sfx('L2:white', 'wind', {level: 0.4, dur: 3});

  // the single flake inside
  const flake = prop.ball(0.016, {color: '#ffffff'}).at(GX, GY + 0.43, GZ + 0.02).hide(0).show('L5:flake');
  flake.move('L5:flake', [GX + 0.02, GY + 0.22, GZ + 0.02], 2.4, 'lin');
  sfx('L5:flake', 'sparkle', {level: 0.4});

  // calm shots
  cam(0, {set: s, on: [GX, GY + 0.28, GZ], h: 0.85, from: [-8, 8], to: {h: 0.75, from: [6, 10]}, dur: cue('L0:inside'), off: [0, -0.06]});
  cam('L0:inside', {set: s, on: [GX, GY + 0.22, GZ], h: 0.6, from: [14, 18], to: {h: 0.55, from: [4, 16]}, cut: 'smooth', dur: cue('L1') - cue('L0:inside')});
  cam('L1', {set: s, on: [GX, GY + 0.25, GZ], h: 0.6, from: [20, 14], to: {h: 0.55, from: [8, 12]}, cut: 'smooth', dur: cue('L2') - cue('L1')});
  cam('L2', {set: s, on: [GX, GY + 0.6, GZ - 0.1], h: 1.9, from: [-4, 4], to: {h: 1.6, from: [4, 6]}, cut: 'smooth', dur: cue('L3') - cue('L2'), off: [0, -0.04]});
  cam('L3', {set: s, on: [GX, GY + 0.75, -2.4], h: 1.1, from: [10, 2], to: {h: 0.95, from: [0, 2]}, cut: 'smooth', dur: cue('L4') - cue('L3')});
  cam('L4', {set: s, on: [GX, GY + 0.3, GZ], h: 1.0, from: [-14, 10], to: {h: 0.7, from: [-4, 10]}, cut: 'smooth', dur: cue('L5') - cue('L4'), off: [0, -0.05]});
  cam('L5', {set: s, on: [GX, GY + 0.32, GZ], h: 0.55, from: [0, 8], to: {h: 0.48, from: [3, 8]}, cut: 'smooth', dur: 2.4});
  cam('L5.end', {set: s, on: [GX, GY + 0.28, GZ], h: 0.75, from: [6, 10], to: {h: 0.85, from: [-8, 8]}, cut: 'smooth', dur: 2.0, off: [0, -0.06]});
};
