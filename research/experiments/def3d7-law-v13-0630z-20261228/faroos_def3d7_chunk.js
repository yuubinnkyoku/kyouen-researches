'use strict';
// Chunked far-OOS DEF3-D7 check: node faroos_def3d7_chunk.js <s> <chunkIndex> <chunkSize>
const { H } = require('./engine.js');
const { def3d7claim } = require('./claims_def3d7.js');
const s = parseInt(process.argv[2], 10);
const ci = parseInt(process.argv[3], 10);
const cs = parseInt(process.argv[4], 10);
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
let tot = 0, bad = 0;
for (let i = lo; i < hi; i++) {
  const X = all[i];
  tot++;
  if (H(s - 3, X, s - 10) !== def3d7claim(s, X)) bad++;
}
console.log('DEF3-D7 far-OOS: s=' + s + ' chunk=' + ci + ' fams=' + tot + ' bad=' + bad);
process.exit(bad === 0 ? 0 : 1);
