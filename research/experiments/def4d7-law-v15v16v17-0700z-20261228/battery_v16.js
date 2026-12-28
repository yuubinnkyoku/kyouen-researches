'use strict';
// V16 battery: DEF4-D9 (H(s-4,X,s-13), s>=13) vertical reduction with the
// NEW def4d7claim as the B-child; A (DEF4-D8) is the K3613 claim, C (DEF5-D9) remains engine.
//   A-children: distinct parts x>=2 -> def4d8claim(s-1, X with x->x-1)   [DEF4-D8 point, family s-1, z unchanged] K3613
//   B-child:    r>=1 -> def4d7claim(s-1, X minus one 1)                  [DEF4-D7 point, family s-1, z+1] NEW
//   C-child:    s>=14 (z=s-13>=1) -> 1 ^ engine H(s-5, X, s-14)          [DEF5-D9 point, family s, z-1]
// Battery mex must equal engine H(s-4,X,s-13) AND def4d9claim (K3614).
const { H } = require('./engine.js');
const { def4d9claim } = require('./claims_def4d9.js');
const { def4d8claim } = require('./claims_def4d8.js');
const { def4d7claim } = require('./claims_def4d7.js');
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
        opts.add(def4d8claim(s - 1, YA));          // A-child: DEF4-D8 claim (K3613)
      }
    }
    if (X.includes(1)) {
      const i1 = X.indexOf(1);
      const YB = norm(X.slice(0, i1).concat(X.slice(i1 + 1)));
      opts.add(def4d7claim(s - 1, YB));            // B-child: DEF4-D7 claim (NEW)
    }
    if (s >= 14) opts.add(1 ^ H(s - 5, X, s - 14)); // C-child: DEF5-D9 point (engine)
    const bv = mex(opts);
    const ev = H(s - 4, X, s - 13);
    const cv = def4d9claim(s, X);
    n++;
    if (bv !== ev) { badEngine++; if (exE.length < 10) exE.push(s + ':' + X.join(',') + ' bat=' + bv + ' eng=' + ev); }
    if (bv !== cv) { badClaim++; if (exC.length < 10) exC.push(s + ':' + X.join(',') + ' bat=' + bv + ' claim=' + cv); }
  }
  console.error('s=' + s + ' cum n=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
}
console.log('V16 s=' + SMIN + '..' + SMAX + ' n=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
for (const e of exE.concat(exC).slice(0, 20)) console.log(e);
