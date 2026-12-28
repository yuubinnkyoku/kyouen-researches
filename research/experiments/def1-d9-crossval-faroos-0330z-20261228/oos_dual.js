'use strict';
// OOS check of BOTH DEF1-D9 law formulations vs engine, all families of s.
const { H } = require('./engine.js');
const { def1d9claim: mine } = require('./claims_def1d9.js');
const { def1d9claim: theirs } = require('./claims_k3594.js');
const S = parseInt(process.argv[2], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot = 0, badMine = 0, badTheirs = 0;
for (const X of partitions(S)) {
  tot++;
  const v = H(S - 1, X, S - 10);
  if (v !== mine(S, X)) badMine++;
  if (v !== theirs(S, X)) badTheirs++;
}
console.log('s=' + S + ' tot=' + tot + ' badMine=' + badMine + ' badK3594=' + badTheirs);
