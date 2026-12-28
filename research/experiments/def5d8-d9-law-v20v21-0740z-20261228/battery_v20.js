'use strict';
// V20 battery: DEF4-D8 (H(s-4,X,s-12), s>=12) vertical reduction with the
// NEW def5d8claim as the C-child; A (DEF4-D7) is the K3619 claim, B (DEF4-D6) is the K3621 claim.
//   A-children: distinct parts x>=2 -> def4d7claim(s-1, X with x->x-1)   [DEF4-D7 point, family s-1, z unchanged] K3619
//   B-child:    r>=1 -> def4d6claim(s-1, X minus one 1)                  [DEF4-D6 point, family s-1, z+1] K3621
//   C-child:    s>=13 (z=s-12>=1) -> 1 ^ def5d8claim(s, X)              [DEF5-D8 point, family s, z-1] NEW
// Battery mex must equal engine H(s-4,X,s-12) AND def4d8claim (K3613).
const { H } = require('./engine.js');
const { def4d8claim } = require('./claims_def4d8.js');
const { def4d7claim } = require('./claims_def4d7.js');
const { def4d6claim } = require('./claims_def4d6.js');
const { def5d8claim } = require('./claims_def5d8.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
function norm(X) { return X.slice().sort((a, b) => b - a); }
function mex(set) { let g = 0; while (set.has(g)) g++; return g; }
let n = 0, badEngine = 0, badClaim = 0; const exE = [], exC = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    const opts = new Set();
    const seen = new Set();
    for (let i = 0; i < X.length; i++) {
      const x = X[i];
      if (seen.has(x)) continue;
      seen.add(x);
      if (x >= 2) {
        const YA = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
        opts.add(def4d7claim(s - 1, YA));          // A-child: DEF4-D7 claim (K3619)
      }
    }
    if (X.includes(1)) {
      const i1 = X.indexOf(1);
      const YB = norm(X.slice(0, i1).concat(X.slice(i1 + 1)));
      opts.add(def4d6claim(s - 1, YB));            // B-child: DEF4-D6 claim (K3621)
    }
    if (s >= 13) opts.add(1 ^ def5d8claim(s, X));  // C-child: DEF5-D8 claim (NEW)
    const bv = mex(opts);
    const ev = H(s - 4, X, s - 12);
    const cv = def4d8claim(s, X);
    n++;
    if (bv !== ev) { badEngine++; if (exE.length < 10) exE.push(s + ':' + X.join(',') + ' bat=' + bv + ' eng=' + ev); }
    if (bv !== cv) { badClaim++; if (exC.length < 10) exC.push(s + ':' + X.join(',') + ' bat=' + bv + ' claim=' + cv); }
  }
  console.error('s=' + s + ' cum n=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
}
console.log('V20 s=' + SMIN + '..' + SMAX + ' n=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
for (const e of exE.concat(exC).slice(0, 20)) console.log(e);
