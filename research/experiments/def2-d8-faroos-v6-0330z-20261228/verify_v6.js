'use strict';
// V6 battery: DEF2-D10 (H(s-2,X,s-12)) with A and B children replaced by claims:
//   v = mex{ def2d9claim(s-1, A(X)) A-child CLAIM [K3602],
//            def2d8claim(s-1, X\1)  B-child CLAIM [K3601],
//            1 ^ engine H(s-3, X, s-13) C-child ENGINE }
// Compare against (a) engine H(s-2,X,s-12), (b) def2d10claim [K3599].
// Usage: node verify_v6.js SMIN SMAX  (12 <= S)
const { H, norm } = require('./engine.js');
const { def2d9claim } = require('./claims_def2d9.js');
const { def2d8claim } = require('./claims_def2d8.js');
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
      if (x >= 2) opts.add(def2d9claim(S - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1))))); // A CLAIM
      else opts.add(def2d8claim(S - 1, norm(X.slice(0, i).concat(X.slice(i + 1)))));                  // B CLAIM
    }
    if (S >= 13) opts.add(1 ^ H(S - 3, X, S - 13)); // C engine (z = s-12 >= 1 iff s >= 13; s=12 -> z=0, no C move)
    const v6 = mex(opts);
    const eng = H(S - 2, X, S - 12);
    const c10 = def2d10claim(S, X);
    if (v6 !== eng) { badEngine++; if (badEngine <= 15) console.log('BAD-ENG ' + X.join(',') + ' eng=' + eng + ' v6=' + v6); }
    if (v6 !== c10) { badClaim++; if (badClaim <= 15) console.log('BAD-CLAIM ' + X.join(',') + ' c10=' + c10 + ' v6=' + v6); }
  }
  console.error('s=' + S + ' tot=' + tot + ' ms=' + (Date.now() - t0));
}
console.log('V6 tot=' + tot + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
