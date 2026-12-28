'use strict';
// V3' battery: reconstruct OFF0-D10 value from claims only:
//   v = mex{ off0d9claim(s-1, A(X)) , off0d8claim(s-1, B(X)) , 1 ^ def1d10claim(s, X) }
// and compare against (a) engine H(s, X, s-10), (b) off0d10claim(s, X).
// Usage: node verify_v3prime.js S   (single s, all families)
const { H } = require('./engine.js');
const { off0d9claim } = require('./claims_d9.js');
const { off0d8claim } = require('./claims_d7.js');
const { off0d10claim } = require('./claims_d10.js');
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
    if (x >= 2) opts.add(off0d9claim(S - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)))));
    else opts.add(off0d8claim(S - 1, norm(X.slice(0, i).concat(X.slice(i + 1)))));
  }
  opts.add(1 ^ def1d10claim(S, X));
  const v3 = mex(opts);
  const eng = H(S, X, S - 10);
  const c10 = off0d10claim(S, X);
  if (v3 !== eng) { badEngine++; if (badEngine <= 15) console.log('BAD-ENG ' + X.join(',') + ' eng=' + eng + ' v3=' + v3); }
  if (v3 !== c10) { badClaim++; if (badClaim <= 15) console.log('BAD-CLAIM ' + X.join(',') + ' c10=' + c10 + ' v3=' + v3); }
}
console.log('s=' + S + ' tot=' + tot + ' badEngine=' + badEngine + ' badClaim=' + badClaim + ' ms=' + (Date.now() - t0));
