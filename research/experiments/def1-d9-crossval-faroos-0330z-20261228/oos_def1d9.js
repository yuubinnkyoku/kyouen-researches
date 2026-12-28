'use strict';
// Engine-vs-claim check for the DEF1-D9 law: all families of s,
// v = H(s-1, X, s-10) vs def1d9claim(s, X). Usage: node oos_def1d9.js S
const { H } = require('./engine.js');
const { def1d9claim } = require('./claims_def1d9.js');
const S = parseInt(process.argv[2], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot = 0, bad = 0;
const t0 = Date.now();
for (const X of partitions(S)) {
  tot++;
  const v = H(S - 1, X, S - 10);
  const want = def1d9claim(S, X);
  if (v !== want) { bad++; if (bad <= 25) console.log('BAD ' + X.join(',') + ' v=' + v + ' want=' + want); }
}
console.log('s=' + S + ' tot=' + tot + ' bad=' + bad + ' ms=' + (Date.now() - t0));
