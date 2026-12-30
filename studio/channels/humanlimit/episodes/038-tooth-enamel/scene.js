// HumanLimit 038 – SOUNDS FAKE: enamel is harder than bone but has no living cells, so it can't heal (bone can).
export default ({set, body, prop, obj, mesh, g, mat, flat, cam, fx, card, stamp, sfx, shake, cue}) => {
  const hammer = () => obj([
    mesh(g.cyl(0.035, 0.035, 0.9, 12), mat('#8a5a34'), {at: [0, 0.45, 0]}),
    mesh(g.box(0.38, 0.16, 0.16, 0.02), mat('#9aa3ad', {rim: 0.6}), {at: [0, 0.92, 0]}),
  ]);
  const crack = () => obj([mesh(g.tube([[0, 0.98, 0.2], [0.04, 0.88, 0.29], [-0.03, 0.76, 0.31], [0.05, 0.64, 0.31], [0.0, 0.5, 0.29]], 0.02, 6), flat('#3a2a22'))]);

  // --- frame 0: giant tooth, a steel hammer bouncing off with a spark
  const v = set.void({});
  const t0 = body.tooth().at(0, 0, 0).size(1.4).spin(10);
  fx.glow([0, 0.9, 0], {color: '#bfe6ff', size: 2.6, alpha: 0.35});
  const h0 = hammer().at(0.62, 0.55, 0.35).rot(0, 0, 40);
  h0.mod((t, o) => { const k = Math.abs(Math.sin(t * 3.2)); o.r[2] += -40 * (1 - k); o.p[1] += 0.2 * k; });
  for (let i = 0; i < 4; i++) { const tt = (Math.PI * (i + 1)) / 3.2; fx.burst(tt, [0.1, 1.25, 0.3], {n: 14, color: ['#fff2a8', '#ffffff'], shape: 'star', speed: 2.5, size: 0.05}); sfx(tt, 'impact', {level: 0.6}); }
  card(0, 'HARDER THAN BONE', {until: 'L2-0.05', y: 0.13, size: 120});
  cam(0, {set: v, on: [0.1, 1.0, 0], h: 2.6, from: [10, 8], to: {h: 2.2, from: [-6, 8]}, dur: 1.6, off: [0, -0.05]});
  cam('L0:mouth', {set: v, on: [0.05, 1.2, 0.2], h: 1.3, from: [25, 10], cut: 'zoom', dur: cue('L1') - cue('L0:mouth')});

  // --- it can never grow back: crack appears and stays
  const v1 = set.void({});
  const t1 = body.tooth().at(0, 0, 0).size(1.4);
  const c1 = crack().at(0, 0.0, 0).size(1.4).hide(0).show('L1:never');
  sfx('L1:never', 'zap'); shake('L1:never', 0.3, 0.3);
  stamp('L1:back', 'NO REGROWTH', {color: '#e0262e', until: 'L2-0.05'});
  cam('L1', {set: v1, on: [0, 1.1, 0.2], h: 1.6, from: [0, 6], to: {h: 1.3, from: [8, 6]}, cut: 'whip', dur: cue('L2') - cue('L1')});

  // --- harder than bone: tooth vs bone, mostly minerals
  const v2 = set.void({});
  const t2 = body.tooth().at(-0.48, 0, 0).size(1.1);
  const b2 = body.bone().at(0.5, 0, 0).size(0.9);
  card('L2', 'ENAMEL > BONE', {until: 'L2:mostly-0.05', y: 0.13, size: 130, style: 'yellow'});
  card('L2:mostly', 'MOSTLY MINERALS', {until: 'L3-0.05', y: 0.13, size: 120, style: 'white'});
  fx.air('dust', {area: [1.4, 1.4, 1], centre: [-0.48, 0.2, 0], from: 'L2:mostly'});
  cam('L2', {set: v2, on: [0, 0.75, 0], h: 3.4, from: [-6, 6], to: {h: 3.1, from: [6, 6]}, cut: 'zoom', dur: cue('L2:mostly') - cue('L2'), off: [0, -0.04]});
  cam('L2:mostly', {set: v2, on: [-0.48, 0.8, 0.1], h: 1.2, from: [-20, 10], cut: 'zoom', dur: cue('L3') - cue('L2:mostly')});

  // --- no living cells (cells shown dark / missing)
  const v3 = set.void({mood: 'void'});
  const t3 = body.tooth({glass: true}).at(0, 0, 0).size(1.4);
  const cell = body.cell().at(0.55, 1.45, 0.4).size(0.35);
  stamp('L3:no', 'NO LIVING CELLS', {color: '#e0262e', until: 'L4-0.05'});
  cell.hide('L3:no'); fx.burst('L3:no', [0.55, 1.5, 0.4], {n: 18, color: ['#ff8fa8'], speed: 1.5, size: 0.04});
  cam('L3', {set: v3, on: [0.3, 1.0, 0.1], h: 2.0, from: [12, 6], to: {h: 1.7, from: [-4, 6]}, cut: 'whip', dur: cue('L4') - cue('L3'), off: [0, -0.04]});

  // --- cracks / wears away: the body can't repair it
  const v4 = set.void({});
  const t4 = body.tooth().at(0, 0, 0).size(1.4);
  const c4 = crack().at(0, 0, 0).size(1.4).hide(0).show('L4:cracks');
  sfx('L4:cracks', 'zap');
  fx.dust('L4:wears', [0.15, 1.4, 0.25], {size: 0.5});
  card('L4:can', "CAN'T REPAIR", {until: 'L5-0.05', y: 0.13, size: 130, style: 'red'});
  cam('L4', {set: v4, on: [0, 1.1, 0.2], h: 1.5, from: [-15, 8], to: {h: 1.2, from: [0, 8]}, cut: 'zoom', dur: cue('L4:can') - cue('L4')});
  cam('L4:can', {set: v4, on: [0, 0.95, 0], h: 2.4, from: [20, 6], to: {h: 2.6, from: [30, 6]}, cut: 'smooth', dur: cue('L5') - cue('L4:can'), off: [0, -0.04]});

  // --- bone heals, enamel can't
  const v5 = set.void({});
  const b5 = body.bone().at(-0.6, 0, 0).size(1.0);
  const gap = obj([mesh(g.box(0.2, 0.05, 0.2, 0.01), flat('#3a2a22'))]).at(-0.6, 0.75, 0.05);
  gap.grow('L5:heal', 0.001, 1.2, 'inOut');
  fx.glow([-0.6, 0.75, 0.1], {color: '#7dffb0', size: 1.2, from: 'L5:heal', until: 'L5:enamel'});
  sfx('L5:heal', 'sparkle');
  const t5 = body.tooth().at(0.7, 0, 0).size(1.2);
  crack().at(0.7, 0, 0).size(1.2);
  card('L5:heal', 'BONE HEALS', {until: 'L5:enamel-0.05', y: 0.13, size: 130, style: 'green'});
  card('L5:enamel', "ENAMEL CAN'T", {until: 'L6-0.05', y: 0.13, size: 130, style: 'red'});
  cam('L5', {set: v5, on: [-0.6, 0.8, 0], h: 1.8, from: [-10, 8], to: {h: 1.5, from: [5, 8]}, cut: 'whip', dur: cue('L5:enamel') - cue('L5')});
  cam('L5:enamel', {set: v5, on: [0.7, 0.9, 0.1], h: 1.4, from: [15, 8], cut: 'zoom', dur: cue('L6') - cue('L5:enamel')});

  // --- loop: back to frame 0
  const v6 = set.void({});
  body.tooth().at(0, 0, 0).size(1.4).spin(10);
  fx.glow([0, 0.9, 0], {color: '#bfe6ff', size: 2.6, alpha: 0.35});
  const h6 = hammer().at(0.62, 0.55, 0.35).rot(0, 0, 40);
  h6.mod((t, o) => { const k = Math.abs(Math.sin(t * 3.2)); o.r[2] += -40 * (1 - k); o.p[1] += 0.2 * k; });
  card('L6', 'HARDER THAN BONE', {y: 0.13, size: 120});
  cam('L6', {set: v6, on: [0.1, 1.0, 0], h: 2.0, from: [-6, 8], to: {h: 2.6, from: [10, 8]}, cut: 'whip', dur: 3.2, off: [0, -0.05]});
};
