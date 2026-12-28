'use strict';
// OOS check for DEF1-D8 claim: single s, partitions, H(s-1,X,s-9) vs def1d8claim.
const { H } = require('./engine.js');
const { def1d8claim } = require('./claims_def1d8.js');
const S = parseInt(process.argv[2], 10);
let n = 0, bad = 0; const ex = [];
(function rec(rem, max, cur) {
  if (rem === 0) {
    n++;
    const v = H(S - 1, cur, S - 9);
    const c = def1d8claim(S, cur);
    if (v !== c) { bad++; if (ex.length < 15) ex.push('X=' + cur.join(',') + ' want=' + v + ' got=' + c); }
    return;
  }
  for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
})(S, S, []);
console.log('s=' + S + ' n=' + n + ' bad=' + bad);
for (const e of ex) console.log('  ' + e);
