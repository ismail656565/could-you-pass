// PlotMelt 049 – one pinch of food and the class goldfish outgrows the bowl, the classroom and the school bus. Own characters.
const KID = {build: 'kid', hair: 'messy', hairColor: '#6b3b1f', shirt: '#3a8dde', pants: '#2b2f4a', skin: 'tan', backpack: true};

export default ({set, person, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, label, sfx, shake, cue}) => {
  const GOLD = '#ff8a2b';
  const waterBall = (r) => obj([mesh(g.ball(40), mat('#8fd3ff', {alpha: 0.16}), {ink: false, size: r})]);
  const wobble = (o, a = 0.04) => o.mod((t, p) => { p.s[0] *= 1 + a * Math.sin(t * 5); p.s[1] *= 1 - a * Math.sin(t * 5); });

  // --- frame 0: kid's huge calm face, one pinch already falling into the bowl
  const c = set.classroom({});
  prop.table({w: 1.0, d: 0.7, h: 0.75, color: '#c98b4a'}).at(0.35, 0, 0);
  const bowl = obj([mesh(g.ball(40), mat('#e8f8ff', {alpha: 0.14}), {ink: false, size: 0.56}), mesh(g.ball(40), mat('#8fd3ff', {alpha: 0.16}), {ink: false, size: 0.48, at: [0, -0.02, 0]})]).at(0.35, 1.03, 0);
  bowl.hide('L1:bowl+0.1');
  const fish = prop.fish({color: GOLD}).size(0.2).at(0.25, 1.0, 0.02).sway(10, 1.2);
  fish.grow('L1', 0.62, 1.4, 'out');
  const wb = waterBall(0.5).at(0.35, 1.03, 0).hide(0).show('L1:bowl+0.1'); wb.grow('L1:bowl+0.1', 1.5, 0.6, 'elastic'); wobble(wb);
  fx.burst('L1:bowl', [0.35, 1.05, 0.1], {n: 40, color: ['#d8f2ff', '#ffffff'], shape: 'chip', speed: 3, size: 0.05, grav: 2});
  sfx('L1:bowl', 'impact'); shake('L1:bowl', 0.5, 0.3);
  for (let i = 0; i < 8; i++) fx.burst(i * 0.12, [0.35, 1.45, 0.02], {n: 3, color: ['#ffb347', '#e0672b'], shape: 'chip', speed: 0.3, size: 0.025, grav: 1.4});
  const kid = person(KID).at(-0.45, 0, 0.35).face(60).expr('smile').do(0, 'reach', {dur: 1.2}).blink(false);
  kid.expr('L1:bowl', 'shock').do('L1:bowl', 'shock');
  card(0, 'JUST ONE PINCH', {until: 'L1-0.05', y: 0.13, size: 140});
  cam(0, {set: c, on: [-0.05, 1.12, 0.2], h: 1.75, from: [14, 4], to: {h: 1.5, from: [2, 3]}, dur: 1.6, off: [0, -0.05]});
  cam('L0:one', {set: c, on: [0.3, 1.05, 0], h: 0.9, from: [-8, 6], to: {h: 0.8}, cut: 'zoom'});
  cam('L1', {set: c, on: [0.2, 1.1, 0.1], h: 1.6, from: [12, 6], to: {h: 2.0, from: [0, 6]}, cut: 'zoom', dur: cue('L2') - cue('L1')});
  card('L1:five', '5 SECONDS LATER', {until: 'L2-0.05', y: 0.13, size: 120, style: 'white'});

  // --- by lunch: Bubbles fills the classroom, desks floating
  const r = set.classroom({});
  const big = prop.fish({color: GOLD}).size(3.6).at(-0.3, 0.2, -1.0).bob(0.08, 0.4);
  const wb2 = waterBall(4.6).at(0, 1.6, -0.8); wobble(wb2, 0.02);
  [[-2.6, 0.4], [2.4, 0.6], [-1.8, 1.6], [2.0, 1.8]].forEach(([x, z], i) => { const d = prop.desk().at(x, 0, z); d.move('L2', [x, 1.6 + i * 0.3, z], 2.0, 'out').turn('L2', [10 + i * 8, i * 20, 15 - i * 10], 2.0); });
  const kid2 = person(KID).at(0.3, 0, 2.0).face(200).expr('shock').do('L2', 'float', {dur: 4});
  card('L2', 'BY LUNCH', {until: 'L3-0.05', y: 0.13, size: 150, style: 'yellow'});
  sfx('L2', 'splash');
  cam('L2', {set: r, on: [0, 1.5, -0.5], h: 5.4, from: [0, 4], to: {h: 4.6, from: [12, 4]}, cut: 'whip', dur: cue('L3') - cue('L2'), off: [0, -0.05]});

  // --- by recess: bigger than the school bus
  const st = set.street({});
  const bus = obj([mesh(g.box(5, 1.8, 1.9, 0.12), mat('#ffc61a'), {at: [0, 1.25, 0]}), mesh(g.box(5.02, 0.12, 1.92), flat('#1d1d22'), {ink: false, at: [0, 1.1, 0]}),
    ...[-1.8, -0.9, 0, 0.9].map((x) => mesh(g.box(0.7, 0.5, 1.94, 0.03), mat('#9fd8ff'), {at: [x, 1.65, 0]})),
    ...[-1.7, 1.6].flatMap((x) => [-0.95, 0.95].map((z) => mesh(g.cyl(0.38, 0.38, 0.25, 20), mat('#222228'), {at: [x, 0.38, z], rot: [90, 0, 0]})))]).at(0, 0, 0.5);
  const huge = prop.fish({color: GOLD}).size(9).at(-1.5, 0.6, -5).bob(0.1, 0.3);
  const wb3 = waterBall(10).at(-0.5, 2.8, -5.2); wobble(wb3, 0.015);
  const kid3 = person(KID).at(2.6, 0, 2.2).face(200).expr('shock');
  card('L3', 'BY RECESS', {until: 'L4-0.05', y: 0.13, size: 150, style: 'yellow'});
  sfx('L3:bus', 'boing');
  cam('L3', {set: st, on: [0, 4.5, -2.5], h: 15, from: [20, 4], to: {h: 13, from: [5, 6]}, cut: 'whip', dur: cue('L4') - cue('L3'), off: [0, -0.05]});

  // --- the principal on the loudspeaker; a giant eye at the window
  const p = set.classroom({});
  const spk = obj([mesh(g.box(0.6, 0.4, 0.25, 0.05), mat('#4a4f5a')), mesh(g.cyl(0.14, 0.14, 0.05, 24), flat('#1d1d22'), {ink: false, rot: [90, 0, 0], at: [0, 0, 0.13]})]).at(-1.2, 2.9, -2.9);
  spk.mod((t, o) => { if (t > cue('L4') && t < cue('L5')) o.s[0] *= 1 + 0.06 * Math.sin(t * 40); });
  const kid4 = person(KID).at(0, 0, 0.6).face('camera').expr('L4', 'worried').look('L4', spk);
  card('L4:whoever', '📢 PRINCIPAL', {until: 'L4:still-0.05', y: 0.13, size: 120, style: 'white'});
  card('L4:still', 'STILL HUNGRY', {until: 'L5-0.05', y: 0.13, size: 150, style: 'red'});
  sfx('L4', 'bell', {level: 0.5});
  cam('L4', {set: p, on: [-0.6, 2.0, -1.2], h: 3.2, from: [10, -6], to: {h: 2.8, from: [-4, -4]}, cut: 'zoom', dur: cue('L4:still') - cue('L4'), off: [0, -0.03]});
  const w = set.street({});
  const eyeFish = prop.fish({color: GOLD}).size(9).at(-2, 0.6, -5).bob(0.06, 0.5);
  cam('L4:still', {set: w, on: [0, 4.5, -5], h: 9, from: [-10, 4], to: {h: 7.5, from: [5, 4]}, cut: 'zoom', shake: 0.05, dur: cue('L5') - cue('L4:still')});
  sfx('L4:still', 'impact');

  // --- the food box: one flake per year; kid looks at the camera (loop to the pinch)
  const f = set.classroom({});
  prop.table({w: 1.0, d: 0.7, h: 0.75, color: '#c98b4a'}).at(0.35, 0, 0);
  const box = obj([mesh(g.box(0.3, 0.42, 0.12, 0.02), mat('#ffd23f'), {at: [0, 0.21, 0]}), mesh(g.box(0.22, 0.14, 0.01), flat('#ff8a2b'), {ink: false, at: [0, 0.28, 0.065]})]);
  const kid5 = person(KID).at(-0.2, 0, 0.35).face('camera').expr('L5', 'suspicious').blink(false);
  box.held('L5', kid5, 'R', {at: [0, -0.05, 0.08], rot: [0, 0, 0]});
  kid5.do('L5', 'show', {dur: 3}).look('L5:one', box).look('L5:year', 'camera').expr('L5:year', 'shock');
  card('L5:one', 'ONE FLAKE', {until: 'L5:year-0.05', y: 0.13, size: 150, style: 'white'});
  card('L5:year', 'PER YEAR', {y: 0.13, size: 160, style: 'red'});
  sfx('L5:year', 'fail');
  cam('L5', {set: f, on: kid5, at: 'chest', h: 1.6, from: [-10, 4], to: {h: 1.35, from: [4, 3]}, cut: 'whip', dur: cue('L5:year') - cue('L5'), off: [0, -0.05]});
  cam('L5:year', {set: f, on: kid5, at: 'head', h: 1.1, from: [0, 2], to: {h: 1.25}, cut: 'zoom', off: [0, -0.07]});
};
