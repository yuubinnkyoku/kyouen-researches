'use strict';
// V3'' battery: reconstruct the DEF1-D10 value with the A-child CLAIM-only:
//   v = mex{ def1d9claim(s-1, A(X)) , H(s-2, X\1, s-10) [B-child, DEF1-D8 point, engine] ,
//            1 ^ H(s-2, X, s-12) [C-child, DEF2-D10 point, engine] }
// and compare against (a) engine H(s-1, X, s-11), (b) def1d10claim(s, X).
// Usage: node verify_v3dprime.js S   (single s, all families)
const { H } = require('./engine.js');
const { def1d9claim } = require('./claims_def1d9.js');
const { def1d10claim } = require('./claims_def1.js');
const S = parseInt(process.argv[2], 10);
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
for (const X of partitions(S)) {
  tot++;
  const opts = new Set();
  const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) opts.add(def1d9claim(S - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)))));
    else opts.add(H(S - 2, norm(X.slice(0, i).concat(X.slice(i + 1))), S - 10)); // B-child: DEF1-D8 point
  }
  if (S >= 12) opts.add(1 ^ H(S - 2, X, S - 12)); // C-child: DEF2-D10 point (exists iff z>=1, i.e. s>=12)
  const v3 = mex(opts);
  const eng = H(S - 1, X, S - 11);
  const c10 = def1d10claim(S, X);
  if (v3 !== eng) { badEngine++; if (badEngine <= 15) console.log('BAD-ENG ' + X.join(',') + ' eng=' + eng + ' v3=' + v3); }
  if (v3 !== c10) { badClaim++; if (badClaim <= 15) console.log('BAD-CLAIM ' + X.join(',') + ' c10=' + c10 + ' v3=' + v3); }
}
console.log('s=' + S + ' tot=' + tot + ' badEngine=' + badEngine + ' badClaim=' + badClaim + ' ms=' + (Date.now() - t0));
