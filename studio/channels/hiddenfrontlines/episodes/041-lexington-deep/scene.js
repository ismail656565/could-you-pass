// HiddenFrontlines 041 – USS Lexington (CV-2), sunk in the Battle of the Coral Sea (8 May 1942), wreck found 2018 about two miles down with planes on the seabed. Generic models, no portraits, no injuries.
export default ({set, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, counter, sfx, shake, cue}) => {
  const carrier = (hull, deck) => obj([
    mesh(g.box(2.4, 1.3, 12, 0.15), mat(hull), {at: [0, 0.65, 0]}),
    mesh(g.box(2.9, 0.14, 13, 0.03), mat(deck), {at: [0, 1.37, 0]}),
    mesh(g.box(0.45, 1.0, 2.2, 0.05), mat(hull), {at: [1.2, 1.95, 1.0]}),
    mesh(g.box(0.5, 0.9, 0.5, 0.05), mat(hull), {at: [1.2, 2.9, 0.6]}),
  ]);
  const plane = (c) => obj([
    mesh(g.cyl(0.16, 0.1, 1.6, 14), mat(c), {rot: [90, 0, 0]}),
    mesh(g.box(2.2, 0.06, 0.45, 0.02), mat(c), {at: [0, -0.02, 0.15]}),
    mesh(g.box(0.8, 0.05, 0.28, 0.02), mat(c), {at: [0, 0.02, -0.72]}),
    mesh(g.box(0.05, 0.42, 0.34, 0.02), mat(c), {at: [0, 0.22, -0.7]}),
    mesh(g.cyl(0.13, 0.13, 0.05, 16), flat('#e8e8e0'), {at: [0.75, 0.02, 0.15]}),
    mesh(g.ball(), mat('#2a333a'), {size: [0.12, 0.1, 0.22], at: [0, 0.16, 0.1]}),
  ]);

  // --- frame 0: the wreck already on screen, a sub's light sweeping over a plane's tail
  const deep = set.underwater({mood: 'underwater'});
  deep.dim(0, 0.8, 0.01);
  const wreck = carrier('#4f5d5c', '#5b5140').at(-1.5, -0.35, -2).rot(6, 70, 7);
  const P = [2.2, 0.15, 2.4];
  const pl = plane('#6f7f80').at(...P).rot(8, -35, 10);
  const sub = obj([mesh(g.ball(), mat('#e8eef2'), {size: [0.7, 0.55, 1.1]}), mesh(g.ball(), mat('#2b3d48', {glow: 0.2}), {at: [0, 0.08, 0.5], size: 0.3}), mesh(g.box(0.8, 0.12, 0.2, 0.03), mat('#ffb21f'), {at: [0, 0.35, -0.2]})]).at(4.2, 3.2, 4.6);
  sub.mod((t, o) => { o.p[0] += 0.25 * Math.sin(t * 0.6); o.p[1] += 0.1 * Math.sin(t * 1.1); });
  const beam = obj([mesh(g.cone(0.9, 3.2, 24), flat('#fff3c4', {alpha: 0.16}), {at: [0, -1.6, 0], rot: [180, 0, 0]})]).at(4.2, 3.2, 4.6);
  beam.mod((t, o) => { o.r[2] = -28 + 14 * Math.sin(t * 0.9); o.r[0] = -12 + 8 * Math.sin(t * 0.7); });
  fx.glow([P[0], P[1] + 0.3, P[2]], {color: '#fff6d8', size: 2.4});
  fx.air('bubbles', {area: [8, 4, 6], centre: [1, 0, 1]});
  card(0, 'FOUND', {until: 'L1-0.05', y: 0.13, size: 170, style: 'yellow'});
  sfx(0, 'wind', {dur: 3, level: 0.5});
  cam(0, {set: deep, on: [1.2, 0.8, 0.8], h: 7, from: [25, 14], to: {h: 6, from: [15, 12]}, dur: cue('L0:nobody'), off: [0, -0.04]});
  cam('L0:nobody', {set: deep, on: [-1.5, 1.0, -2], h: 9, from: [-35, 32], to: {h: 8, from: [-25, 28]}, cut: 'zoom', dur: cue('L1') - cue('L0:nobody')});
  cam('L1', {set: deep, on: [P[0], P[1] + 0.3, P[2]], h: 2.6, from: [35, 18], to: {h: 2.1, from: [20, 14]}, cut: 'whip', dur: cue('L2') - cue('L1')});
  card('L1:light', 'A PLANE', {until: 'L2-0.05', y: 0.13, size: 150, style: 'white'});
  sfx('L1:light', 'ding', {level: 0.5});

  // --- May 1942: bombs and torpedoes hit the carrier
  const sea = set.sea({mood: 'storm', wave: 0.3, clouds: true});
  const lex = carrier('#7d8790', '#a88a5e').at(0, 0, 0).rot(0, 20, 0);
  lex.mod((t, o) => { o.r[2] += 2 * Math.sin(t * 1.3); o.p[1] += 0.05 * Math.sin(t * 2.1); });
  [[-0.6, -3.5], [0.6, -2.0], [-0.5, 3.5]].forEach(([x, z]) => plane('#8a98a6').on(lex, {at: [x, 1.6, z]}));
  for (let i = 0; i < 5; i++) fx.splash(cue('L2:bombs') + i * 0.45, [(i % 2 ? 3 : -3), 0.1, -4 + i * 2], {size: 1.6, color: '#e8f6ff'});
  fx.explode('L2:bombs+0.4', [0.3, 1.6, -1], {size: 1.6}); shake('L2:bombs+0.4', 0.4, 0.5);
  fx.explode('L2:torpedoes+0.3', [1.3, 0.6, 2], {size: 1.8});
  card('L2', 'MAY 1942', {until: 'L2:bombs-0.05', y: 0.13, size: 160, style: 'white'});
  card('L2:bombs', 'CORAL SEA', {until: 'L3-0.05', y: 0.13, size: 150, style: 'red'});
  cam('L2', {set: sea, on: lex, h: 9, from: [40, 14], to: {h: 8, from: [30, 12]}, cut: 'flash', dur: cue('L2:bombs') - cue('L2')});
  cam('L2:bombs', {set: sea, on: [0.5, 1.2, 0], h: 5.5, from: [70, 8], to: {h: 5, from: [60, 8]}, cut: 'zoom', shake: 0.1, dur: cue('L3') - cue('L2:bombs')});

  // --- fires, abandon ship, 2,700+ rescued
  fx.fire([0.3, 1.5, -1], {size: 1.2, from: 'L3'});
  fx.fire([1.0, 1.5, 2], {size: 1.0, from: 'L3+0.4'});
  fx.smoke('L3', [0.5, 2, 0], {until: 'L5', rate: 12, size: 0.9, rise: 1.8, spread: 0.5, life: 2, color: '#2f2d33', alpha: 0.7});
  const boats = [[-3.2, 1.5], [-3.6, -1.2], [-4.2, 3.0], [-3.0, -3.5]].map(([x, z]) => obj([mesh(g.box(0.5, 0.2, 1.1, 0.08), mat('#f08a24'))]).at(x, 0.1, z).hide(0).show('L3:abandon'));
  boats.forEach((b, i) => b.move('L3:abandon', [-6 - i * 0.6, 0.1, -3 + i * 2], 4, 'out'));
  counter('L3:more', {from: 0, to: 2770, dur: 1.6, y: 0.2, size: 130, style: 'plainYellow', fmt: (n) => Math.round(n).toLocaleString('en-US') + ' RESCUED', until: 'L4-0.05'});
  card('L3', 'ABANDON SHIP', {until: 'L3:more-0.05', y: 0.13, size: 140, style: 'red'});
  cam('L3', {set: sea, on: [0, 1.5, 0], h: 7, from: [-30, 14], to: {h: 6.2, from: [-40, 12]}, cut: 'whip', dur: cue('L3:abandon') - cue('L3')});
  cam('L3:abandon', {set: sea, on: [-4, 0.8, 0], h: 8, from: [-70, 16], to: {h: 9, from: [-60, 18]}, cut: 'zoom', dur: cue('L4') - cue('L3:abandon')});

  // --- the final torpedoes, she sinks
  const dd = prop.ship({color: '#6f7a86', L: 6}).at(-9, 0, -10).rot(0, 60, 0).size(0.8);
  const torp = obj([mesh(g.cyl(0.08, 0.08, 0.9, 10), mat('#2a2f36'), {rot: [90, 0, 0]})]).at(-7, -0.05, -8).hide(0).show('L4:final');
  torp.move('L4:final', [0, -0.05, 0], 0.8, 'lin');
  fx.trail(torp, {from: 'L4:final', until: 'L4:final+0.8'});
  fx.explode('L4:final+0.8', [0.5, 0.6, 0], {size: 2});
  lex.turn('L4:final+0.8', [14, 20, 18], 2.0, 'in').move('L4:final+0.8', [0, -3.2, 0], 3.0, 'in');
  card('L4:final', 'FINAL TORPEDOES', {until: 'L5-0.05', y: 0.13, size: 130, style: 'white'});
  cam('L4', {set: sea, on: [-4, 1, -4], h: 11, from: [20, 18], to: {h: 10, from: [10, 14]}, cut: 'flash', dur: cue('L4:final') + 0.7 - cue('L4')});
  cam('L4:final+0.7', {set: sea, on: [0, 1, 0], h: 7, from: [50, 8], to: {h: 8, from: [40, 6]}, cut: 'zoom', shake: 0.08});

  // --- 2018: down to the wreck, about two miles
  sub.move('L5', [4.2, 3.2, 4.6], 0.01);
  cam('L5', {set: deep, on: [1, 0.8, 0], h: 9, from: [30, 30], to: {h: 7, from: [20, 18]}, cut: 'flash', dur: cue('L5:about') - cue('L5')});
  card('L5', '2018', {until: 'L5:about-0.05', y: 0.13, size: 170, style: 'white'});
  card('L5:about', '~2 MILES DOWN', {until: 'L6-0.05', y: 0.13, size: 140, style: 'yellow'});
  cam('L5:about', {set: deep, on: [-1.5, 1.0, -2], h: 8, from: [20, 25], to: {h: 7, from: [10, 20]}, cut: 'zoom', dur: cue('L6') - cue('L5:about')});

  // --- planes on the seabed – loop to the frame-0 picture
  stamp('L6:still', 'STILL THERE', {color: '#f2c14e'});
  cam('L6', {set: deep, on: [P[0], P[1] + 0.3, P[2]], h: 2.2, from: [20, 14], to: {h: 2.6, from: [35, 18]}, cut: 'zoom', dur: cue('L6:seabed') - cue('L6')});
  cam('L6:seabed', {set: deep, on: [1.2, 0.8, 0.8], h: 6, from: [15, 12], to: {h: 7, from: [25, 14]}, cut: 'smooth', dur: 3.5, off: [0, -0.04]});
};
