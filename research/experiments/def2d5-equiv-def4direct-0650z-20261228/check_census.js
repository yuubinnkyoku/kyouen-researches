'use strict';
const { H } = require('./engine.js');
const kap = parseInt(process.argv[2], 10), D = parseInt(process.argv[3], 10);
const claimMod = require(process.argv[4]);
const claim = claimMod[Object.keys(claimMod).find(k => k.endsWith('claim'))];
const SMIN = parseInt(process.argv[5], 10), SMAX = parseInt(process.argv[6], 10);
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
    const v = H(s - kap, X, s - kap - D);
    const p = claim(s, X);
    if (v !== p) { bad++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' engine=' + v + ' claim=' + p); }
  }
}
console.log('census check: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' bad=' + bad);
bads.forEach(b => console.log('  ' + b));
process.exit(bad === 0 ? 0 : 1);
