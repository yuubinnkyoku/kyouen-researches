#!/usr/bin/env node
// sieve_count.js — ground-truth count of M in [1, 104291090] expressible as
// a^2+b^2 (a<=b), by direct sieve (independent of both walk implementations).
// Written after the rebuilt xcheck3 revealed that the pre-reset session's
// recorded walkedM 19444516 was bookkeeping error: the true total is
// 19226085, matching the rebuilt Python scan and Node xcheck exactly
// (per-range counts 6045037 / 7436264 also match the pre-reset run).
// Output: out-sieve.json (deterministic).
'use strict';
const fs = require('fs');
const N = 104291090;
const mark = new Uint8Array(N + 1);
for (let b = 0; b * b <= N; b++) {
  const b2 = b * b;
  for (let a = 0; a <= b; a++) {
    const M = a * a + b2;
    if (M > N) break;
    mark[M] = 1;
  }
}
function cnt(lo, hi) { let c = 0; for (let M = lo; M <= hi; M++) c += mark[M]; return c; }
const out = {
  N: N,
  total: cnt(1, N),
  pySplit: { '1_30000000': cnt(1, 30000000), '30000001_63000000': cnt(30000001, 63000000), '63000001_N': cnt(63000001, N) },
  nodeSplit: { '1_40000000': cnt(1, 40000000), '40000001_80000000': cnt(40000001, 80000000), '80000001_N': cnt(80000001, N) },
  preResetRecordedWalkedM: 19444516,
  preResetRecordedWalkedMIsCorrect: false
};
out.pySplit.sum = out.pySplit['1_30000000'] + out.pySplit['30000001_63000000'] + out.pySplit['63000001_N'];
out.nodeSplit.sum = out.nodeSplit['1_40000000'] + out.nodeSplit['40000001_80000000'] + out.nodeSplit['80000001_N'];
fs.writeFileSync('out-sieve.json', JSON.stringify(out, null, 1) + '\n');
console.log(JSON.stringify(out));
