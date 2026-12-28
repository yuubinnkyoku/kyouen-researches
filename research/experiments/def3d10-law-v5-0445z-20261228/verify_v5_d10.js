'use strict';
// V5 battery: DEF2-D10 value FULLY claim-only (all three children claimed):
//   v = mex{ def2d9claim(s-1, A(X)) A-child [K3602],
//            def2d8claim(s-1, X\1)  B-child [K3601],
//            1 ^ def3d10claim(s, X) C-child [NEW] }
// Compare against (a) engine H(s-2, X, s-12), (b) def2d10claim(s, X) [K3599].
// Usage: node verify_v5_d10.js SMIN SMAX (all families; s>=13)
const { H } = require('./engine.js');
const { def2d9claim } = require('./claims_def2d9.js');
const { def2d8claim } = require('./claims_def2d8.js');
const { def3d10claim } = require('./claims_def3d10.js');
const { def2d10claim } = require('./claims_def2d10.js');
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
let tot = 0, badEngine = 0, badClaim = 0;
const t0 = Date.now();
for (let S = SMIN; S <= SMAX; S++) {
for (const X of partitions(S)) {
  tot++;
  const opts = new Set();
  const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) opts.add(def2d9claim(S - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1))))); // A-child CLAIM
    else opts.add(def2d8claim(S - 1, norm(X.slice(0, i).concat(X.slice(i + 1))))); // B-child CLAIM
  }
  opts.add(1 ^ def3d10claim(S, X)); // C-child CLAIM (z = S-12 >= 1 iff S >= 13)
  const v5 = mex(opts);
  const eng = H(S - 2, X, S - 12);
  const c10 = def2d10claim(S, X);
  if (v5 !== eng) { badEngine++; if (badEngine <= 15) console.log('BAD-ENG s=' + S + ' ' + X.join(',') + ' eng=' + eng + ' v5=' + v5); }
  if (v5 !== c10) { badClaim++; if (badClaim <= 15) console.log('BAD-CLAIM s=' + S + ' ' + X.join(',') + ' c10=' + c10 + ' v5=' + v5); }
}
}
console.log('s=' + SMIN + '..' + SMAX + ' tot=' + tot + ' badEngine=' + badEngine + ' badClaim=' + badClaim + ' ms=' + (Date.now() - t0));
