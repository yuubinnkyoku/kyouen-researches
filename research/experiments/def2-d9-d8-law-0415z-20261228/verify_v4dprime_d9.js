'use strict';
// V4''' battery: DEF1-D9 value FULLY claim-only (all three children claimed):
//   v = mex{ def1d8claim(s-1, A(X)) A-child [K3596],
//            def1d7claim(s-1, X\1)  B-child [K3597],
//            1 ^ def2d9claim(s, X) C-child [NEW] }
// Compare against (a) engine H(s-1, X, s-9)... no: DEF1-D9 = H(s-1,X,s-10).
// Compare against (a) engine H(s-1, X, s-10), (b) def1d9claim(s, X) [K3593-published law].
// Usage: node verify_v4dprime_d9.js SMIN SMAX (all families; s>=12)
const { H } = require('./engine.js');
const { def1d8claim } = require('./claims_def1d8.js');
const { def1d7claim } = require('./claims_def1d7.js');
const { def2d9claim } = require('./claims_def2d9.js');
const { def1d9claim } = require('./claims_def1d9.js');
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
    if (x >= 2) opts.add(def1d8claim(S - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1))))); // A-child CLAIM
    else opts.add(def1d7claim(S - 1, norm(X.slice(0, i).concat(X.slice(i + 1))))); // B-child CLAIM
  }
  opts.add(1 ^ def2d9claim(S, X)); // C-child CLAIM (z = S-10 >= 1 iff S >= 11)
  const v4 = mex(opts);
  const eng = H(S - 1, X, S - 10);
  const c9 = def1d9claim(S, X);
  if (v4 !== eng) { badEngine++; if (badEngine <= 15) console.log('BAD-ENG s=' + S + ' ' + X.join(',') + ' eng=' + eng + ' v4=' + v4); }
  if (v4 !== c9) { badClaim++; if (badClaim <= 15) console.log('BAD-CLAIM s=' + S + ' ' + X.join(',') + ' c9=' + c9 + ' v4=' + v4); }
}
}
console.log('s=' + SMIN + '..' + SMAX + ' tot=' + tot + ' badEngine=' + badEngine + ' badClaim=' + badClaim + ' ms=' + (Date.now() - t0));
