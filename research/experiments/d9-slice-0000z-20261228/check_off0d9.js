'use strict';
// Self-contained checker for OFF0-D9 (claims_d9.js, this work).
// Phase A: census s=1..24 (all families), engine-direct H(s;X;s-9).
// Phase B: OOS s=25..30 (all families), engine-direct.
// (Supersedes the JSON-file-based variant; values are recomputed from the
//  K3513-pinned engine instead of read from off0d9_census_24.json /
//  off0d9_oos_30.json. Those JSON dumps matched this check when generated.)
// Exit 0 iff all points match.
const { H } = require('./engine.js');
const { off0d9claim } = require('./claims_d9.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
function run(lo, hi, label) {
  let n = 0, bad = 0;
  const badList = [];
  for (let s = lo; s <= hi; s++) {
    for (const X of parts(s)) {
      n++;
      const eng = H(s, X, s - 9);
      const pred = off0d9claim(s, X);
      if (pred !== eng) {
        bad++;
        if (badList.length < 30) badList.push('[' + X.join(',') + '] s=' + s + ' engine=' + eng + ' claim=' + pred);
      }
    }
  }
  console.log(label + ': n=' + n + ' bad=' + bad);
  if (badList.length) console.log(badList.join('\n'));
  return bad;
}
const b1 = run(1, 24, 'CENSUS s=1..24');
const b2 = run(25, 30, 'OOS s=25..30');
if (b1 + b2 > 0) { console.log('FAIL'); process.exit(1); }
console.log('ALL PASS');
