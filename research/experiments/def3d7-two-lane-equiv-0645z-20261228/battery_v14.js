'use strict';
// V14 battery: DEF3-D9 (H(s-3,X,s-12), s>=12) vertical reduction with the
// NEW def3d7claim as the B-child; A is the K3608 claim, C is the K3614 claim.
//   A-children: distinct parts x>=2 -> def3d8claim(s-1, X with x->x-1)   [DEF3-D8 point, family s-1]
//   B-child:    r>=1 -> def3d7claim(s-1, X minus one 1)                  [DEF3-D7 point, family s-1]
//   C-child:    s>=13 (z=s-12>=1) -> 1 ^ def4d9claim(s, X)               [DEF4-D9 point, family s]
// Battery mex must equal engine H(s-3,X,s-12) AND def3d9claim (K3606).
// If this passes, the DEF3-D9 vertical reduction is FULLY claim-only.
const { H } = require('./engine.js');
const { def3d8claim } = require('./claims_def3d8.js');
const { def3d9claim } = require('./claims_def3d9.js');
const { def3d7claim } = require('./claims_def3d7.js');
const { def4d9claim } = require('./claims_def4d9.js');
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
        opts.add(def3d8claim(s - 1, YA));            // A-child: DEF3-D8 claim (K3608)
      }
    }
    if (X.includes(1)) {
      const i1 = X.indexOf(1);
      const YB = norm(X.slice(0, i1).concat(X.slice(i1 + 1)));
      opts.add(def3d7claim(s - 1, YB));              // B-child: DEF3-D7 claim (NEW)
    }
    if (s >= 13) opts.add(1 ^ def4d9claim(s, X));     // C-child: DEF4-D9 claim (K3614)
    const bm = mex(opts);
    const ev = H(s - 3, X, s - 12);
    const cv = def3d9claim(s, X);
    n++;
    if (bm !== ev) { badEngine++; if (exE.length < 10) exE.push(s + ':' + X.join(',') + ' engine=' + ev + ' battery=' + bm); }
    if (bm !== cv) { badClaim++; if (exC.length < 10) exC.push(s + ':' + X.join(',') + ' claim=' + cv + ' battery=' + bm); }
  }
  console.error('s=' + s + ' cum=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
}
console.log('V14 s=' + SMIN + '..' + SMAX + ' n=' + n + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
for (const e of exE) console.log('E ' + e);
for (const e of exC) console.log('C ' + e);
