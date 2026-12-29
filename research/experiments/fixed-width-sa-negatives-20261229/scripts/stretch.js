'use strict';
// Stretch enumeration: place a witness on w x m0 into w x m (m > m0) via every
// order-preserving injection of columns. Reports min E over all C(m, m0) maps.
// Subsumes all 2/3/4-block splits with arbitrary gap sizes.
const fs = require('fs');
const { makeGame, fullEval } = require('./sa.js');

function* combos(n, k) {
  const idx = Array.from({ length: k }, (_, i) => i);
  while (true) {
    yield idx.slice();
    let i = k - 1;
    while (i >= 0 && idx[i] === i + n - k) i--;
    if (i < 0) return;
    idx[i]++;
    for (let j = i + 1; j < k; j++) idx[j] = idx[j - 1] + 1;
  }
}

function stretch(witnessFile, m) {
  const d = JSON.parse(fs.readFileSync(witnessFile, 'utf8'));
  const { w, q } = d;
  const m0 = d.m;
  const G = makeGame(w, m, q);
  const cols = d.stones.map(([x, y]) => ({ x, y }));
  let best = Infinity, bestMap = null, hist = {};
  let count = 0;
  for (const tgt of combos(m, m0)) {
    const stones = cols.map(c => tgt[c.x] + c.y * m);
    const res = fullEval(G, stones);
    count++;
    hist[res.E] = (hist[res.E] || 0) + 1;
    if (res.E < best) { best = res.E; bestMap = { tgt: tgt.slice(), stones: stones.map(p => [p % m, Math.floor(p / m)]) }; }
    if (res.E === 0) {
      console.log('WITNESS via stretch:', JSON.stringify({ w, m, q, stones: bestMap.stones }));
      fs.writeFileSync(`witness_stretch_${w}x${m}q${q}.json`, JSON.stringify({ w, m, q, stones: bestMap.stones, map: bestMap.tgt }, null, 1));
      return { best: 0, bestMap, count };
    }
  }
  console.log(`${witnessFile} -> ${w}x${m}: ${count} maps, minE=${best}, hist=${JSON.stringify(hist)}`);
  if (bestMap && best <= 3) fs.writeFileSync(`stretchbest_${w}x${m}q${q}.json`, JSON.stringify({ w, m, q, E: best, ...bestMap }, null, 1));
  return { best, bestMap, count };
}

if (require.main === module) {
  stretch(process.argv[2], Number(process.argv[3]));
}
module.exports = { stretch };

