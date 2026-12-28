'use strict';
// V19 battery: DEF4-D7 (H(s-4,X,s-11), s>=11) vertical reduction with the
// NEW def4d6claim as the A-child; B (DEF4-D5) and C (DEF5-D7) remain engine.
//   A-children: distinct parts x>=2 -> def4d6claim(s-1, X with x->x-1)   [DEF4-D6 point, family s-1, z unchanged] NEW
//   B-child:    r>=1 -> engine H(s-5, X minus one 1, s-10)               [DEF4-D5 point, family s-1, z+1]
//   C-child:    s>=12 (z=s-11>=1) -> 1 ^ engine H(s-5, X, s-12)          [DEF5-D7 point, family s, z-1]
// Battery mex must equal engine H(s-4,X,s-11) AND def4d7claim (K3619).
const { H } = require('./engine.js');
const { def4d7claim } = require('./claims_def4d7.js');
const { def4d6claim } = require('./claims_def4d6.js');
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
        opts.add(def4d6claim(s - 1, YA));          // A-child: DEF4-D6 claim (NEW)
      }
    }
    if (X.includes(1)) {
      const i1 = X.indexOf(1);
      const YB = norm(X.slice(0, i1).concat(X.slice(i1 + 1)));
      opts.add(H(s - 5, YB, s - 10));              // B-child: DEF4-D5 point (engine)
    }
    if (s >= 12) opts.add(1 ^ H(s - 5, X, s - 12)); // C-child: DEF5-D7 point (engine)
    const bv = mex(opts);
    const ev = H(s - 4, X, s - 11);
    const cv = def4d7claim(s, X);
    n++;
    if (bv !== ev) { badEngine++; if (exE.length < 10) exE.push(s + ':' + X.join(',') + ' bat=' + bv + ' eng=' + ev); }
    if (bv !== cv) { badClaim++; if (exC.length < 10) exC.push(s + ':' + X.join(',') + ' bat=' + bv + ' claim=' + cv); }
  }
  console.error('s=' + s + ' cum n=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
}
console.log('V19 s=' + SMIN + '..' + SMAX + ' n=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
for (const e of exE.concat(exC).slice(0, 20)) console.log(e);
