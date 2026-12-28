'use strict';
// Chunked far-OOS dump of DEF2-D9 point values: H(s-2, X, s-11).
// Usage: node oos_chunk_def2d9.js S CHUNK_IDX CHUNK_SIZE (fresh memo per chunk process)
const { H } = require('./engine.js');
const S = parseInt(process.argv[2], 10);
const ci = parseInt(process.argv[3], 10);
const ch = parseInt(process.argv[4], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const all = partitions(S);
for (const X of all.slice(ci * ch, (ci + 1) * ch)) console.log(JSON.stringify({ s: S, X: X.join(','), v: H(S - 2, X, S - 11) }));
