'use strict';
// V5 battery edge s=12: z = 0, no z-move, so v = mex{A, B} only.
// Compare vs engine H(s-2, X, s-12) = H(10, X, 0) and def2d10claim(12, X).
const { H } = require('./engine.js');
const { def2d9claim } = require('./claims_def2d9.js');
const { def2d8claim } = require('./claims_def2d8.js');
const { def2d10claim } = require('./claims_def2d10.js');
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
for (const X of partitions(12)) {
  tot++;
  const opts = new Set();
  const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) opts.add(def2d9claim(11, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)))));
    else opts.add(def2d8claim(11, norm(X.slice(0, i).concat(X.slice(i + 1)))));
  }
  const v5 = mex(opts);
  const eng = H(10, X, 0);
  const c10 = def2d10claim(12, X);
  if (v5 !== eng) { badEngine++; console.log('BAD-ENG 12:' + X.join(',') + ' eng=' + eng + ' v5=' + v5); }
  if (v5 !== c10) { badClaim++; console.log('BAD-CLAIM 12:' + X.join(',') + ' c10=' + c10 + ' v5=' + v5); }
}
console.log('s=12 tot=' + tot + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
