'use strict';
// V8 battery: DEF2-D9 (H(s-2,X,s-11), s>=11) vertical reduction with
// def2d8claim (K3601) as A-child and the NEW def3d9claim as C-child;
// B (DEF2-D7) remains engine.
//   A-children: distinct x>=2 -> def2d8claim(s-1, X with x->x-1)  [DEF2-D8 point]
//   B-child:    r>=1 -> engine H(s-3, X minus one 1, s-10)        [DEF2-D7 point, family s-1]
//   C-child:    s>=12 -> 1 ^ def3d9claim(s, X)                    [DEF3-D9 point, family s]
// Battery mex must equal engine H(s-2,X,s-11) AND def2d9claim (K3602).
const { H } = require('./engine.js');
const { def3d9claim } = require('./claims_def3d9.js');
const { def2d9claim } = require('./claims_def2d9.js');
const { def2d8claim } = require('./claims_def2d8.js');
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
        opts.add(def2d8claim(s - 1, YA));           // A-child: DEF2-D8 claim (K3601)
      }
    }
    if (X.includes(1)) {
      const i1 = X.indexOf(1);
      const YB = norm(X.slice(0, i1).concat(X.slice(i1 + 1)));
      opts.add(H(s - 3, YB, s - 10));                // B-child: DEF2-D7 point (engine)
    }
    if (s >= 12) opts.add(1 ^ def3d9claim(s, X));     // C-child: DEF3-D9 claim (NEW)
    const bv = mex(opts);
    const ev = H(s - 2, X, s - 11);
    const cv = def2d9claim(s, X);
    n++;
    if (bv !== ev) { badEngine++; if (exE.length < 10) exE.push(s + ':' + X.join(',') + ' bat=' + bv + ' eng=' + ev); }
    if (bv !== cv) { badClaim++; if (exC.length < 10) exC.push(s + ':' + X.join(',') + ' bat=' + bv + ' claim=' + cv); }
  }
  console.error('s=' + s + ' cum n=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
}
console.log('V8 s=' + SMIN + '..' + SMAX + ' n=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
for (const e of exE.concat(exC).slice(0, 20)) console.log(e);
