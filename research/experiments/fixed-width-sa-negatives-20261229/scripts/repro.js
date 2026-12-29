// Deterministic SA reproducibility check: 4x24 chain r0 seed=70001 (pre-reset: bestE=2, lastBest=13168961)
// and 4x20 control (pre-reset: witness at seed 7919).
const { makeGame, saChain, verifyWitness } = require('./sa.js');
const fs = require('fs');
{
  const G = makeGame(4, 24, 5);
  const res = saChain(G, [3,4,4,4], { steps: 50e6, seed: 70001, t0: 2.0, t1: 0.04, targeted: 0.6, crossRow: 0.25 });
  console.log('4x24 r0 seed70001 repro: bestE=' + res.bestE + ' lastBest=' + res.lastBestStep + ' (expect 2 / 13168961)');
  if (res.bestE <= 2) {
    const xy = res.bestStone.map(p => [p % 24, Math.floor(p / 24)]);
    fs.writeFileSync('repro_4x24_r0_70001.json', JSON.stringify({ w: 4, m: 24, q: 5, bestE: res.bestE, stones: xy }, null, 1));
  }
}
{
  const G = makeGame(4, 20, 5);
  const res = saChain(G, [3,4,4,4], { steps: 20e6, seed: 7919, t0: 2.0, t1: 0.04, targeted: 0.6, crossRow: 0.25 });
  if (res.bestE === 0) {
    const v = verifyWitness(G, res.bestStone);
    const xy = res.bestStone.map(p => [p % 20, Math.floor(p / 20)]);
    fs.writeFileSync('repro_4x20_seed7919.json', JSON.stringify({ w: 4, m: 20, q: 5, stones: xy, verify: v }, null, 1));
    console.log('4x20 seed7919 repro: WITNESS bestE=0 rows=' + JSON.stringify(v.rows) + ' pass=' + v.pass);
  } else console.log('4x20 seed7919 repro: bestE=' + res.bestE);
}

