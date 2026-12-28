'use strict';
const { H } = require('./engine.js');
const { def3d7claim } = require('./claims_def3d7.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot = 0, bad = 0;
const bads = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    tot++;
    const v = H(s - 3, X, s - 10);
    const p = def3d7claim(s, X);
    if (v !== p) { bad++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' engine=' + v + ' claim=' + p); }
  }
}
console.log('DEF3-D7 census check: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' bad=' + bad);
bads.forEach(b => console.log('  ' + b));
process.exit(bad === 0 ? 0 : 1);
