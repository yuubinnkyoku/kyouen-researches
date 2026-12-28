'use strict';
// Far-OOS chunk: DEF4-D8 claim vs engine, chunk #k (1500 families) of s. Fresh process per chunk.
const { H } = require('./engine.js');
const { def4d8claim } = require('./claims_def4d8.js');
const s = parseInt(process.argv[2], 10), k = parseInt(process.argv[3], 10);
function partitions(n) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(n, n, []);
  return fams;
}
const fams = partitions(s);
const lo = k * 1500, hi = Math.min(lo + 1500, fams.length);
let n = 0, bad = 0; const badEx = [];
for (let i = lo; i < hi; i++) {
  const X = fams[i];
  const ev = H(s - 4, X, s - 12);
  const cv = def4d8claim(s, X);
  n++;
  if (ev !== cv) { bad++; if (badEx.length < 10) badEx.push(s + ':' + X.join(',') + ' engine=' + ev + ' claim=' + cv); }
}
console.log('CHUNK s=' + s + ' [' + lo + ',' + hi + ') n=' + n + ' bad=' + bad + (hi >= fams.length ? ' END' : ''));
for (const e of badEx) console.log(e);
