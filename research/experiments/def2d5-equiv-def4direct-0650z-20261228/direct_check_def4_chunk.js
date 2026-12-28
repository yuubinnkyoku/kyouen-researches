'use strict';
// Chunked direct cross-lane check of K3613 (DEF4-D8) / K3614 (DEF4-D9) claims
// vs pinned engine, far-OOS s=31..34. Fresh node per chunk.
// Usage: node direct_check_def4_chunk.js S CI CS
const { H } = require('./engine.js');
const { def4d8claim } = require('./claims_def4d8.js');
const { def4d9claim } = require('./claims_def4d9.js');
const s = parseInt(process.argv[2], 10);
const ci = parseInt(process.argv[3], 10), cs = parseInt(process.argv[4], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const all = partitions(s);
const lo = ci * cs, hi = Math.min(all.length, (ci + 1) * cs);
let tot8 = 0, bad8 = 0, tot9 = 0, bad9 = 0;
for (let i = lo; i < hi; i++) {
  const X = all[i];
  tot8++;
  if (def4d8claim(s, X) !== H(s - 4, X, s - 12)) bad8++;
  tot9++;
  if (def4d9claim(s, X) !== H(s - 4, X, s - 13)) bad9++;
}
console.log('DIRECT far-OOS: s=' + s + ' chunk=' + ci + ' fams=' + (hi - lo) + ' d8bad=' + bad8 + ' d9bad=' + bad9);
process.exit((bad8 + bad9) === 0 ? 0 : 1);
