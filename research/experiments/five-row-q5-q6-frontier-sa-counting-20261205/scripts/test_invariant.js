// test_invariant.js: incremental add/remove vs full recompute, randomized.
// Usage: node test_invariant.js W M Q K SEED NMOVES
'use strict';
const { buildCensus } = require('./engine.js');
const { Search, randomStart, mulberry32, moveOk } = require('./sa.js');
const [W, M, Q, K, seedVal, nmoves] = process.argv.slice(2);
const cen = buildCensus(+W, +M, +Q);
const rng = mulberry32(+seedVal);
const S = new Search(cen);
randomStart(S, +K, +Q, rng);
let checked = 0;
for (let i = 0; i < +nmoves; i++) {
  // random legal move
  let s = -1, e = -1;
  for (let t = 0; t < 128; t++) {
    const st = S.stones[Math.floor(rng() * S.stones.length)];
    const to = Math.floor(rng() * cen.N);
    if (moveOk(S, st, to, +Q)) { s = st; e = to; break; }
  }
  if (s < 0) continue;
  S.removeStone(s); S.addStone(e);
  // compare incremental vs full recompute
  const v = S.violations, u = S.unblockedEmpty, b = Int32Array.from(S.blockedBy), c = Int32Array.from(S.cnt);
  S.recomputeAll();
  let ok = v === S.violations && u === S.unblockedEmpty;
  if (ok) for (let j = 0; j < b.length; j++) if (b[j] !== S.blockedBy[j]) { ok = false; break; }
  if (ok) for (let j = 0; j < c.length; j++) if (c[j] !== S.cnt[j]) { ok = false; break; }
  if (!ok) { console.log('INVARIANT MISMATCH at move', i); process.exit(1); }
  checked++;
}
console.log(JSON.stringify({ moves: checked, all_match: true }));