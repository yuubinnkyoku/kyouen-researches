'use strict';
// Far-OOS chunk: DEF3-D9 claim vs engine for partitions[lo..hi) of s. Fresh process per chunk.
const { H } = require('./engine.js');
const { def3d9claim } = require('./claims_def3d9.js');
const s = parseInt(process.argv[2], 10), lo = parseInt(process.argv[3], 10), hi = parseInt(process.argv[4], 10);
function partitions(n) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(n, n, []);
  return fams;
}
const fams = partitions(s);
let n = 0, bad = 0; const badEx = [];
for (let i = lo; i < hi && i < fams.length; i++) {
  const X = fams[i];
  const ev = H(s - 3, X, s - 12);
  const cv = def3d9claim(s, X);
  n++;
  if (ev !== cv) { bad++; if (badEx.length < 10) badEx.push(s + ':' + X.join(',') + ' engine=' + ev + ' claim=' + cv); }
}
console.log('CHUNK s=' + s + ' [' + lo + ',' + Math.min(hi, fams.length) + ') n=' + n + ' bad=' + bad);
for (const e of badEx) console.log(e);
