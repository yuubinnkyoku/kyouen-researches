// count_hlines.js — count-mode instance classification by horizontal 4-lines.
// Reuses kill_forced's DFS shape via require, but with a patched counting:
// enumerates all partition instances (count semantics) at the forced profile
// and classifies each realization by whether some row y appears in >= 4 columns
// (horizontal 4-collinear points => forbidden quad [1,1,1,1] type).
// Cross-check: total should equal kill count real; hline-containing count
// should explain count - R2count(K2171) at (5,9)@15.
'use strict';
const { genQuads2d } = require('./twod_capacity3.js');

function enumerate(a, b, T) {
  const S = 2 * b - 3;
  const E = T - a;
  const t3 = Math.max(0, E - a), t2 = E - 2 * t3, t1 = a - t2 - t3;
  if (3 * t3 + t2 !== S) throw new Error('not locus');
  const sumMaskOf = (i, j, k) => (1 << (i + j - 1)) | (1 << (i + k - 1)) | (1 << (j + k - 1));
  const tripCands = [], pairCands = [];
  for (let x = 0; x < a; x++) {
    const t = [], p = [];
    for (let i = 0; i < b; i++) for (let j = i + 1; j < b; j++) {
      p.push([i, j, 1 << (i + j - 1)]);
      for (let k = j + 1; k < b; k++) t.push([i, j, k, sumMaskOf(i, j, k)]);
    }
    tripCands.push(t); pairCands.push(p);
  }
  let total = 0, withH = 0;
  const colSets = [];  // per column: array of chosen heights
  const cur = [];
  function hasH4() {
    // count per y how many columns contain y
    const cnt = new Array(b).fill(0);
    for (const hs of colSets) for (const y of hs) cnt[y]++;
    return cnt.some(c => c >= 4);
  }
  function dfs(x, r3, r2, r1, used) {
    if (x === a) {
      total++;
      if (hasH4()) withH++;
      return;
    }
    if (r3 > 0) for (const [i, j, k, sm] of tripCands[x]) {
      if (sm & used) continue;
      colSets.push([i, j, k]);
      dfs(x + 1, r3 - 1, r2, r1, used | sm);
      colSets.pop();
    }
    if (r2 > 0) for (const [i, j, sm] of pairCands[x]) {
      if (sm & used) continue;
      colSets.push([i, j]);
      dfs(x + 1, r3, r2 - 1, r1, used | sm);
      colSets.pop();
    }
    if (r1 > 0) for (let h = 0; h < b; h++) {
      colSets.push([h]);
      dfs(x + 1, r3, r2, r1 - 1, used);
      colSets.pop();
    }
  }
  dfs(0, t3, t2, t1, 0);
  return { a, b, T, S, profile: { t3, t2, t1 }, totalInstances: total, withHorizontal4: withH, withoutHorizontal4: total - withH };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3], T = +process.argv[4];
  const res = enumerate(a, b, T);
  console.log(JSON.stringify(res));
}
module.exports = { enumerate };
