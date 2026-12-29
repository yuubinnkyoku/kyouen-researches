// Positive control: SA refinds a 6x22 q=7 witness from random init.
const { makeGame, saChain, verifyWitness } = require('./sa.js');
const fs = require('fs');
const G = makeGame(6, 22, 7);
console.log('curves:', G.nC, '(expect 322)');
const t0 = Date.now();
for (let seed = 1; seed <= 6; seed++) {
  const res = saChain(G, [6,6,5,6,6,6], { steps: 30e6, seed: seed * 7919, t0: 2.5, t1: 0.03, targeted: 0.6, crossRow: 0.25 });
  if (res.bestE === 0) {
    const v = verifyWitness(G, res.bestStone);
    const xy = res.bestStone.map(p => [p % 22, Math.floor(p / 22)]);
    fs.writeFileSync('ctrl67_witness.json', JSON.stringify({ w: 6, m: 22, q: 7, stones: xy, verify: v }, null, 1));
    console.log(`seed${seed}: WITNESS in ${((Date.now()-t0)/1000).toFixed(1)}s pass=${v.pass} rows=${JSON.stringify(v.rows)}`);
    process.exit(0);
  }
  console.log(`seed${seed}: bestE=${res.bestE} (${((Date.now()-t0)/1000).toFixed(1)}s)`);
}
console.log('no witness in 6 chains');

