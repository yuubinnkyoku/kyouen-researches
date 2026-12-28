'use strict';
// V8-FULL battery: DEF2-D9 vertical reduction with ALL THREE children claim-only.
//   def2d9 = mex{ A: def2d8claim (K3601 canonical), B: def2d7claim (NEW this lane),
//                 C: 1 ^ def3d9claim (K3606 canonical) }
// compared against raw engine H(s-2,X,s-11) AND K3602 canonical def2d9claim.
// Usage: node battery_v8full_def2d9.js SMIN SMAX
const { H } = require('./engine.js');
const { def2d8claim } = require('./claims_def2d8.js');      // K3601 canonical (299283c6)
const { def2d7claim } = require('./claims_def2d7.js');      // NEW this lane
const { def3d9claim } = require('./claims_def3d9_k3606.js');// K3606 canonical (c45897b6)
const { def2d9claim } = require('./claims_def2d9.js');      // K3602 canonical (b5bf7d51)
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
function mex(s) { let g = 0; while (s.has(g)) g++; return g; }
const norm = X => X.slice().sort((a, b) => b - a);
let tot = 0, badEng = 0, badCanon = 0;
const bads = [];
for (let s = SMIN; s <= SMAX; s++) {
  const z = s - 11;
  for (const X of partitions(s)) {
    tot++;
    const opts = new Set();
    // A children: distinct x >= 2
    const seen = new Set();
    for (let i = 0; i < X.length; i++) {
      const x = X[i];
      if (x < 2 || seen.has(x)) continue;
      seen.add(x);
      const Y = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
      opts.add(def2d8claim(s - 1, Y));
    }
    // B child: remove a 1
    if (X.includes(1)) {
      const i = X.indexOf(1);
      const Y = norm(X.slice(0, i).concat(X.slice(i + 1)));
      opts.add(def2d7claim(s - 1, Y));
    }
    // C child: z >= 1
    if (z >= 1) opts.add(1 ^ def3d9claim(s, X));
    const v = mex(opts);
    const e = H(s - 2, X, z);
    const c = def2d9claim(s, X);
    if (v !== e) { badEng++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' battery=' + v + ' engine=' + e); }
    if (v !== c) { badCanon++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' battery=' + v + ' canon=' + c); }
  }
}
console.log('V8-FULL def2d9: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' badEngine=' + badEng + ' badCanon=' + badCanon);
bads.forEach(b => console.log('  ' + b));
process.exit((badEng + badCanon) === 0 ? 0 : 1);
