// Everything Rain Rally shows, drawn by the same code as the film The Rain Pact.   node studio/sprites.js examples/rain-rally/sprites.js examples/rain-rally/assets --scale .5
import * as G from '/studio/cast/storm-gods.js';
import { POSES as P } from '/studio/cast/storm-poses.js';
import { stormValley } from '/studio/sets/storm-valley.js';
export const sprites = I => {
  const V = stormValley(I), { thor, indra, child, mixPose: mp } = G, { puffs, bank, lay } = I, { stars } = V;
  const fig = (c, f) => I.figure(c, f, { rims: [[7, 9, V.BLUE, .85, 2.5]], tint: ['#16304d', .20] }), room = { w: 1080, h: 1240, ox: 600, oy: 1160 };
  const clip = (who, list, w) => ({ ...room, n: list.length, draw: (c, i) => fig(c, c => who(c, list[i], { w })) });
  const breath = (p, k) => ({ ...p, chest: [p.chest[0], p.chest[1] - 5 * k], head: [p.head[0], p.head[1] - 7 * k, p.head[2]] }), idle = p => [0, .7, 1, .7, 0, -.4].map(k => breath(p, k)), go = (a, b, ...K) => K.map(k => { const q = mp(a, b, k); return { ...q, vaj: b.vaj, ham: b.ham }; });
  // Indra: calm and quick. Thor: heavy, winds up far
  const iReady = { ...P.iIdle, hN: [-196, -470], hF: [150, -430], chest: [-22, -452], head: [-2, -552, -.05], vaj: 'N', va: -.6, fN: [-90, 0], fF: [96, 0], face: { lid: .85, brow: .6, look: .8, smile: .3 } }, tReady = { ...P.tIdle, hN: [-170, -330], hF: [170, -300], ha: -.4, chest: [-10, -396], head: [22, -496, -.03], fN: [-104, 0], fF: [104, 0], face: { lid: .7, brow: .7, look: .8 } };
  const tLob = { ...P.tUp, hN: [-150, -640], ha: -.5, face: { lid: 1, brow: .5, look: .6, looky: -.8 } }, tSly = { ...P.tBack, face: { lid: .42, brow: -.1, look: 1, smile: .8 } };
  const cells = {
    iIdle: clip(indra, idle(iReady), 7), iHit: clip(indra, [...go(iReady, P.iBack, .6), ...go(P.iBack, P.iSwing, .45, 1), P.iHit, ...go(P.iHit, iReady, .45, .8)], 7), iMiss: clip(indra, [P.iDuck, breath(P.iDuck, .6)], 7), iWin: clip(indra, idle(P.iUp), 7),
    tIdle: clip(thor, idle(tReady), 7.4), tBack: clip(thor, [...go(tReady, P.tBack, .5), P.tBack, breath(P.tBack, 1)], 7.4), tLob: clip(thor, [...go(tReady, tLob, .5), tLob, breath(tLob, 1)], 7.4), tSly: clip(thor, [...go(tReady, tSly, .5), tSly, breath(tSly, 1)], 7.4), tHit: clip(thor, [...go(P.tBack, P.tSwing, .45, 1), breath(P.tSwing, 1), ...go(P.tSwing, tReady, .5, .85)], 7.4), tWin: clip(thor, idle(P.tUp), 7.4),
    girl: { w: 300, h: 420, ox: 150, oy: 380, n: 2, draw: (c, i) => fig(c, c => child(c, { who: 'girl', up: 1, look: [.4, -.9], sad: i ? 0 : 1 })) }, boy: { w: 300, h: 420, ox: 150, oy: 380, n: 2, draw: (c, i) => fig(c, c => child(c, { who: 'boy', up: 1, look: [-.4, -.9], sad: i ? 0 : 1 })) },
    moon: { w: 760, h: 760, ox: 380, oy: 380, n: 1, draw: c => V.moon(c, 0, 0, 66) },
    cloud: { w: 760, h: 460, ox: 380, oy: 150, n: 1, draw: c => puffs(c, [[-190, 60, 74], [190, 64, 70], [-100, 30, 92], [100, 26, 96], [0, 20, 104], [-230, 96, 48], [232, 98, 46], [-40, 96, 84], [70, 100, 76]], V.PB, { a: .8 }) }
  };
  const land = wet => c => { lay(c, V.sky('A', 3, wet ? .10 : .02, wet ? .74 : .62), -130, -60); stars(c, 0, wet ? 20 : 60, 700); puffs(c, bank(5, -60, 1140, 1050, 120, 15, { up: .9 }), V.PD, { a: .6 }); puffs(c, bank(9, -80, 1160, 1140, 84, 20), V.PN, { a: .6 }); lay(c, V.valley(wet)); V.houses(c, 0, wet ? 1.2 : .8); if (wet) V.river(c, 0, 1); };
  return { cells, pictures: { dry: { w: 1080, h: 1920, scale: .75, draw: land(0), type: 'jpeg', quality: .8 }, green: { w: 1080, h: 1920, scale: .75, draw: land(1), type: 'jpeg', quality: .8 } } };
};
