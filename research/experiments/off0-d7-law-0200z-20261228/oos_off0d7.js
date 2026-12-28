'use strict';
// OOS check for OFF0-D7 claim: single s, enumerate partitions, H(s,X,s-7) vs off0d7claim, no JSON dump.
const { H } = require('./engine.js');
const { off0d7claim } = require('./claims_off0d7.js');
const S = parseInt(process.argv[2], 10);
let n = 0, bad = 0; const ex = [];
(function rec(rem, max, cur) {
  if (rem === 0) {
    n++;
    const v = H(S, cur, S - 7);
    const c = off0d7claim(S, cur);
    if (v !== c) { bad++; if (ex.length < 15) ex.push('X=' + cur.join(',') + ' want=' + v + ' got=' + c); }
    return;
  }
  for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
})(S, S, []);
console.log('s=' + S + ' n=' + n + ' bad=' + bad);
for (const e of ex) console.log('  ' + e);
