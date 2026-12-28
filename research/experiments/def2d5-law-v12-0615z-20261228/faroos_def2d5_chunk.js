'use strict';
// Chunked far-OOS DEF2-D5 check: node faroos_def2d5_chunk.js <s> <chunkIndex> <chunkSize>
const { H } = require('./engine.js');
const { def2d5claim } = require('./claims_def2d5.js');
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
  if (H(s - 2, X, s - 7) !== def2d5claim(s, X)) bad++;
}
console.log('DEF2-D5 far-OOS: s=' + s + ' chunk=' + ci + ' fams=' + tot + ' bad=' + bad);
process.exit(bad === 0 ? 0 : 1);
