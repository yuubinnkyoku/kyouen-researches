'use strict';
// Far-OOS chunk: DEF5-D7 claim vs engine, chunk #k (1500 families) of s. Fresh process per chunk.
const { H } = require('./engine.js');
const { def5d7claim } = require('./claims_def5d7.js');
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
  const ev = H(s - 5, X, s - 12);
  const cv = def5d7claim(s, X);
  n++;
  if (ev !== cv) { bad++; if (badEx.length < 10) badEx.push(s + ':' + X.join(',') + ' engine=' + ev + ' claim=' + cv); }
}
console.log('CHUNK s=' + s + ' [' + lo + ',' + hi + ') n=' + n + ' bad=' + bad + (hi >= fams.length ? ' END' : ''));
for (const e of badEx) console.log(e);
