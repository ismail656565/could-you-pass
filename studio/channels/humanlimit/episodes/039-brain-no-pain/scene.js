// HumanLimit 039 – MYTH-FLIP: brain tissue has no pain receptors; headache pain comes from the layers, vessels and muscles around it.
export default ({set, body, person, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, sfx, shake, cue}) => {
  const probe = () => obj([
    mesh(g.cyl(0.012, 0.012, 0.9, 10), mat('#c9d1db', {rim: 0.6}), {at: [0, 0.45, 0]}),
    mesh(g.ball(), mat('#e8eef5', {rim: 0.5}), {at: [0, 0, 0], size: 0.05}),
  ]);
  const poke = (p, x, y, z) => p.at(x, y, z).rot(0, 0, 45).mod((t, o) => { const k = Math.max(0, Math.sin(t * 3.0)); o.p[0] += 0.07 * (1 - k); o.p[1] += 0.07 * (1 - k); });

  // --- frame 0: giant glass brain, a probe pokes it – nothing lights up
  const v = set.void({});
  const b0 = body.brain({glass: true}).at(0, 0, 0).size(1.8).spin(8);
  poke(probe(), 0.42, 1.2, 0.3);
  card(0, 'FEELS NOTHING', {until: 'L1-0.05', y: 0.13, size: 150});
  stamp('L0:not', 'NOT EVEN A CUT', {color: '#2f8cff', until: 'L1-0.05'});
  cam(0, {set: v, on: [0.1, 0.85, 0], h: 2.3, from: [15, 12], to: {h: 1.9, from: [0, 12]}, dur: 1.6, off: [0, -0.05]});
  cam('L0:not', {set: v, on: [0.3, 1.1, 0.2], h: 1.2, from: [30, 15], cut: 'zoom', dur: cue('L1') - cue('L0:not')});

  // --- so where does a headache come from? a person holding their throbbing head
  const s1 = set.livingroom({});
  const pp = person({skin: 'brown', hair: 'curly', hairColor: '#2b1d14', shirt: '#6c8cff', pants: '#38425a'}).at(0, 0, 0).face('camera')
    .expr('L1', 'pain').do('L1', 'facepalm', {dur: 3});
  const ring = obj([mesh(g.torus(0.32, 0.03, 1), flat('#ff2a2a'), {rot: [90, 0, 0]})]).at(0, 1.95, 0).pulse(0.12, 120);
  sfx('L1', 'heartbeat', {level: 0.7, dur: 2.5});
  card('L1:headache', 'HEADACHE?', {until: 'L2-0.05', y: 0.13, size: 160, style: 'red'});
  cam('L1', {set: s1, on: pp, at: 'head', h: 1.7, from: [-15, 6], to: {h: 1.4, from: [-5, 6]}, cut: 'whip', dur: cue('L2') - cue('L1'), off: [0, -0.07], shake: 0.1});

  // --- no pain sensors: sparks fly at the brain and fizzle out
  const v2 = set.void({});
  const b2 = body.brain({glass: true}).at(0, 0, 0).size(1.8);
  for (let i = 0; i < 3; i++) fx.burst(cue('L2') + 0.4 + i * 0.6, [0.5 - i * 0.5, 1.1, 0.4], {n: 10, color: ['#ff4a4a'], speed: 0.8, size: 0.04, grav: 1});
  stamp('L2:pain', 'NO PAIN SENSORS', {color: '#e0262e', until: 'L3-0.05'});
  cam('L2', {set: v2, on: [0, 0.85, 0], h: 2.4, from: [-20, 25], to: {h: 2.0, from: [10, 20]}, cut: 'zoom', dur: cue('L3') - cue('L2'), off: [0, -0.04]});

  // --- awake surgery: patient lying, eyes open, calm; surgeon at the head
  const s3 = set.lab({});
  prop.bed().at(0, 0, 0).rot(0, 90, 0);
  const pat = person({skin: 'tan', hair: 'short', shirt: '#9fd3e8', pants: '#9fd3e8'}).at(0, 0.55, 0).do('L3', 'lie', {dur: 9}).expr('L3', 'smile');
  const doc = person({skin: 'light', outfit: 'lab', hat: 'cap', hatColor: '#4fb3a9', shirt: '#4fb3a9'}).at(-1.3, 0, 0.3).face(90).do('L3', 'think', {dur: 1.5});
  card('L3:awake', 'AWAKE', {until: 'L4-0.05', y: 0.13, size: 170, style: 'yellow'});
  cam('L3', {set: s3, on: [-0.3, 1.0, 0], h: 3.2, from: [75, 22], to: {h: 2.8, from: [65, 22]}, cut: 'whip', dur: cue('L3:awake') - cue('L3'), off: [0, -0.04]});
  cam('L3:awake', {set: s3, on: pat, at: 'head', h: 1.4, from: [10, 35], cut: 'zoom', dur: cue('L4') - cue('L3:awake')});

  // --- the pain is around it: layers, vessels, muscles flash red
  const v4 = set.void({});
  const b4 = body.brain({glass: true}).at(0, 0, 0).size(1.6);
  const wrap = obj([mesh(g.ball(0.78), mat('#ff3b3b', {alpha: 0.28, glow: 0.6}), {size: [1, 0.78, 1.1]})]).at(0, 0.72, 0).hide(0).show('L4:layers');
  wrap.pulse(0.04, 90);
  const ves = body.nerve([[-0.9, 0.2, 0.5], [-0.75, 0.9, 0.6], [-0.2, 1.4, 0.55], [0.5, 1.3, 0.55], [0.9, 0.6, 0.5]]).fire('L4:blood');
  const mus = obj([mesh(g.box(0.35, 0.9, 0.2, 0.08), mat('#e0563c'), {at: [-1.05, 0.5, 0]}), mesh(g.box(0.35, 0.9, 0.2, 0.08), mat('#e0563c'), {at: [1.05, 0.5, 0]})]).hide(0).show('L4:muscles');
  mus.shake('L4:muscles', 1.0, 0.02);
  card('L4', 'AROUND IT', {until: 'L4:layers-0.05', y: 0.13, size: 150, style: 'white'});
  card('L4:layers', 'LAYERS', {until: 'L4:blood-0.05', y: 0.13, size: 150, style: 'red'});
  card('L4:blood', 'BLOOD VESSELS', {until: 'L4:muscles-0.05', y: 0.13, size: 130, style: 'red'});
  card('L4:muscles', 'MUSCLES', {until: 'L5-0.05', y: 0.13, size: 150, style: 'red'});
  cam('L4', {set: v4, on: [0, 0.75, 0], h: 2.6, from: [20, 10], to: {h: 2.3, from: [5, 10]}, cut: 'zoom', dur: cue('L4:blood') - cue('L4'), off: [0, -0.04]});
  cam('L4:blood', {set: v4, on: [-0.3, 1.0, 0.3], h: 1.6, from: [-25, 12], cut: 'zoom', dur: cue('L4:muscles') - cue('L4:blood')});
  cam('L4:muscles', {set: v4, on: [0, 0.7, 0], h: 4.2, from: [0, 8], cut: 'whip', dur: cue('L5') - cue('L4:muscles'), off: [0, -0.04]});

  // --- loop: back to the calm brain and the probe
  const v5 = set.void({});
  const b5 = body.brain({glass: true}).at(0, 0, 0).size(1.8).spin(8);
  poke(probe(), 0.42, 1.2, 0.3);
  card('L5:just', 'NOT YOUR BRAIN', {y: 0.13, size: 140, style: 'yellow', hl: 'NOT'});
  cam('L5', {set: v5, on: [0.1, 0.85, 0], h: 2.0, from: [0, 12], to: {h: 2.3, from: [15, 12]}, cut: 'whip', dur: cue('L5:just') - cue('L5'), off: [0, -0.05]});
  cam('L5:just', {set: v5, on: [0.3, 1.1, 0.2], h: 1.3, from: [30, 15], to: {h: 1.6, from: [20, 15]}, cut: 'zoom', dur: 3, off: [0, -0.03]});
};
