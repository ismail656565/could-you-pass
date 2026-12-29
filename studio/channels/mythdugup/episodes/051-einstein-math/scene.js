// Myth Dug Up 051 (MYTH BUSTED) – Einstein never failed math. Generic figures only, no portrait/likeness.
const KID = {skin: 'fair', hair: 'side', hairColor: '#3b2416', build: 'kid', shirt: '#3d5fa8', pants: '#3a3f4f', shoes: '#2a2a33', tie: true};

export default ({set, person, prop, cam, fx, card, stamp, counter, sfx, shake, obj, mesh, g, mat, flat, cue}) => {
  // giant report card with a red F that slams down
  const room = set.classroom({mood: 'indoor', board: 'MATH TEST'});
  const rep = prop.paper('MATH\n\n', {w: 1.6, h: 2.0, fg: '#2a2436', font: 'Anton'}).at(0, 0.9, 0.4).rot(-8, 0, 0);
  const F = prop.text('F', {fg: '#e0303c', stroke: '#5a0a12'}).at(0, 0.85, 0.6).size(2.2).squash(0.05).shake(0.05, 0.35, 0.12);
  sfx(0.05, 'impact'); shake(0.05, 0.25, 0.25); fx.burst(0.05, [0, 1.3, 0.7], {n: 18, color: '#e0303c', shape: 'chip'});
  const kid = person(KID).at(-1.3, 0, 0.9).face(30).expr('shock').do(0.05, 'shock', {until: 'L0:never'}).expr('L0:never', 'smug');
  card(0, 'MYTH', {style: 'red', y: 0.13, size: 200, until: 'L0:never'});
  stamp('L0:never', 'WRONG', {y: 0.15, size: 170, until: 'L1-0.05'});
  F.shake('L0:never', 0.4, 0.15).hide('L0:never+0.4');
  cam(0, {on: [-0.1, 1.7, 0.5], h: 3.6, from: [-8, 4], off: [0, -0.05], to: {h: 2.8, from: [6, 4]}, dur: 1.4, ease: 'inOut'});
  cam('L0:it', {on: kid, at: 'head', h: 1.5, off: [0, -0.07], from: [20, 0], to: {h: 1.3}, cut: 'zoom', dur: 1.0});

  // 1935: a spinning newspaper headline
  const pr = set.studio({color: '#f2d27a'});
  const news = prop.paper('DAILY NEWS\nGREAT\nMATHEMATICIAN\nFAILED MATH!', {w: 1.5, h: 1.9, font: 'Anton'}).at(0, 0.3, 0).size(0.05).grow('L1', 1, 0.7, 'back').turn('L1', [0, 0, 720], 0.7, 'out');
  counter('L1:nineteen', {from: 1935, to: 1935, dur: 0.1, y: 0.13, size: 190, style: 'yellow', until: 'L1:greatest-0.05', fmt: (n) => String(Math.round(n))});
  card('L1:failed', 'FAKE FACT', {y: 0.13, size: 170, style: 'red', until: 'L2-0.05'});
  cam('L1', {set: pr, on: [0, 1.25, 0], h: 2.8, from: [0, 2], to: {h: 2.4}, cut: 'flash', dur: 1.6});
  cam('L1:greatest', {set: pr, on: [0, 1.35, 0], h: 1.7, from: [-10, 4], to: {h: 1.5, from: [8, 4]}, cut: 'zoom', dur: 2.0});

  // he laughed: the newspaper flies away; calculus on the board before 15
  const pr2 = set.studio({color: '#f2d27a'});
  const news2 = prop.paper('DAILY NEWS\nGREAT\nMATHEMATICIAN\nFAILED MATH!', {w: 1.5, h: 1.9, font: 'Anton'}).at(0, 0.3, 0).shake('L2', 0.6, 0.12).arc('L2:he#1', [4.5, 3.5, -2], {h: 2.5, dur: 0.8, spin: 2});
  sfx('L2', 'boing'); card('L2', 'HA!', {y: 0.13, size: 220, style: 'yellow', until: 'L2:he-0.05'});
  cam('L2', {set: pr2, on: [0, 1.25, 0], h: 2.6, from: [0, 2], to: {h: 3.4}, cut: 'whip', dur: 1.2});
  const cls = set.classroom({mood: 'indoor', board: '∫ x dx = x²/2', desks: false});
  const k2 = person(KID).at(0.4, 0, -2.3).face('away').do('L2:he#1', 'write', {until: 'L3'});
  const chalk = prop.box({w: 0.06, h: 0.06, d: 0.2, color: '#ffffff'});
  card('L2:mastered', 'CALCULUS', {y: 0.13, size: 170, style: 'white', until: 'L2:fifteen-0.05'});
  card('L2:fifteen', 'BEFORE 15', {y: 0.13, size: 180, style: 'green', until: 'L3-0.05'});
  cam('L2:he#1', {set: cls, on: [0, 1.6, -2.6], h: 5.2, from: [-10, 2], off: [0, -0.04], to: {h: 4.6, from: [8, 2]}, cut: 'whip', dur: 2.6});

  // the certificate: 6 = best
  const cs = set.studio({color: '#cfe8d8'});
  const cert = prop.paper('CERTIFICATE 1896\nALGEBRA: 6\nGEOMETRY: 6', {w: 1.6, h: 2.0, font: 'Anton'}).at(0, 0.2, 0).size(0.05).grow('L3', 1, 0.6, 'back');
  sfx('L3:six', 'ding');
  card('L3:top', 'TOP MARKS', {y: 0.13, size: 170, style: 'green', until: 'L3:six-0.05'});
  card('L3:six', '6 = BEST', {y: 0.13, size: 190, style: 'green', until: 'L4-0.05'});
  cam('L3', {set: cs, on: [0, 1.25, 0], h: 2.8, from: [-6, 2], to: {h: 2.3, from: [6, 2]}, cut: 'flash', dur: 2.2});
  cam('L3:top', {set: cs, on: [0, 1.3, 0], h: 2.4, from: [12, 6], to: {h: 2.1, from: [-4, 4]}, cut: 'zoom', dur: 2.4});
  cam('L3:six', {set: cs, on: [0, 1.15, 0], h: 2.6, from: [8, 4], to: {h: 1.5}, cut: 'zoom', dur: 1.6});

  // busted: the F shatters on the report card; still true: the entrance exam
  const r5 = set.classroom({mood: 'indoor', board: 'MATH TEST'});
  prop.paper('MATH\n\n', {w: 1.6, h: 2.0, font: 'Anton'}).at(0, 0.9, 0.4).rot(-8, 0, 0);
  const F5 = prop.text('F', {fg: '#e0303c', stroke: '#5a0a12'}).at(0, 0.85, 0.6).size(2.2).hide('L4:busted+0.15');
  fx.burst('L4:busted+0.15', [0, 1.4, 0.7], {n: 30, color: '#e0303c', shape: 'chip', speed: 4}); sfx('L4:busted+0.15', 'impact');
  stamp('L4:busted', 'BUSTED', {y: 0.15, size: 170, until: 'L4:still-0.05'});
  cam('L4', {set: r5, on: [-0.1, 1.7, 0.5], h: 3.4, from: [6, 4], off: [0, -0.05], to: {h: 2.6, from: [-4, 4]}, cut: 'zoom', dur: 1.6});
  const ex = set.classroom({mood: 'indoor', board: 'ENTRANCE EXAM', desks: false});
  prop.paper('MATH: TOP\nOTHERS: FAIL', {w: 1.3, h: 1.6, font: 'Anton'}).at(0.8, 0, 0.3).rot(0, -15, 0);
  const k3 = person(KID).at(-0.5, 0, 0.5).face(20).expr('worried').do('L4:still', 'think', {until: 'L4:just'}).expr('L4:just', 'smug').do('L4:just', 'show');
  stamp('L4:still', 'STILL TRUE', {y: 0.15, size: 150, color: '#1f8a4c', until: 'L4:just-0.05'});
  card('L4:just', 'MATH: TOP', {y: 0.13, size: 180, style: 'green'});
  cam('L4:still', {set: ex, on: [0.1, 1.2, 0.4], h: 3.4, off: [0, -0.06], from: [-10, 6], to: {h: 3.0, from: [6, 6]}, cut: 'whip', dur: 2.0});
  cam('L4:just', {set: ex, on: [0.8, 0.85, 0.3], h: 2.0, from: [0, 2], to: {h: 2.0}, cut: 'zoom', dur: 2.0});
};
