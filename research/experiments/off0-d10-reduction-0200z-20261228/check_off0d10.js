'use strict';
// Self-contained checker for OFF0-D10 (claims_d10.js, this work).
// Phase A: census s=1..24 (all families), engine-direct H(s;X;s-10).
// Phase B: OOS s=25..30 (all families), engine-direct.
// Phase C (optional, memory permitting): s=31..34, run separately per s:
//   node check_off0d10.js 31 31  (each in its own process)
// Exit 0 iff all points match.
const { H } = require('./engine.js');
const { off0d10claim } = require('./claims_d10.js');
const LO = parseInt(process.argv[2] || '1', 10);
const HI = parseInt(process.argv[3] || '30', 10);
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
let n = 0, bad = 0;
const badList = [];
for (let s = LO; s <= HI; s++) {
  for (const X of parts(s)) {
    n++;
    const eng = H(s, X, s - 10);
    const pred = off0d10claim(s, X);
    if (pred !== eng) {
      bad++;
      if (badList.length < 30) badList.push('[' + X.join(',') + '] s=' + s + ' engine=' + eng + ' claim=' + pred);
    }
  }
}
console.log('OFF0-D10 check s=' + LO + '..' + HI + ': n=' + n + ' bad=' + bad);
if (badList.length) console.log(badList.join('\n'));
if (bad > 0) { console.log('FAIL'); process.exit(1); }
console.log('ALL PASS');
