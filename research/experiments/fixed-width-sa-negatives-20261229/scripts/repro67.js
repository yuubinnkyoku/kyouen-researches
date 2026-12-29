// Reproduce pre-reset runner67 chain #1: 6x23 r2 mode seed 30001 (expect bestE=1, lastBest=60591082).
const { makeGame, saChain } = require('./sa.js');
const fs = require('fs');
const G = makeGame(6, 23, 7);
console.log('curves:', G.nC, '(expect 346)');
const w67_22 = [[1,0],[6,0],[7,0],[11,0],[12,0],[16,0],[0,1],[3,1],[5,1],[8,1],[10,1],[19,1],
[7,2],[9,2],[16,2],[19,2],[21,2],[6,3],[7,3],[9,3],[10,3],[13,3],[17,3],[4,4],[9,4],[10,4],
[13,4],[15,4],[18,4],[1,5],[6,5],[7,5],[11,5],[12,5],[16,5]];
const res = saChain(G, [6,6,5,6,6,6], { steps: 150e6, seed: 30001, t0: 2.5, t1: 0.03, targeted: 0.6, crossRow: 0.25 });
console.log('6x23 r2 seed30001 repro: bestE=' + res.bestE + ' finalE=' + res.finalE + ' lastBest=' + res.lastBestStep + ' (expect 1 / 2 / 60591082)');
fs.writeFileSync('repro_6x23_r2_30001.json', JSON.stringify({ w: 6, m: 23, q: 7, bestE: res.bestE, finalE: res.finalE, lastBestStep: res.lastBestStep, stones: res.bestStone.map(p => [p % 23, Math.floor(p / 23)]) }, null, 1));

