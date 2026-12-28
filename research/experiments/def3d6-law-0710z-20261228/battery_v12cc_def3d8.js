'use strict';
// V12'' battery: DEF3-D8 vertical reduction, ALL THREE children claim-only.
//   def3d8 = mex{ A: def3d7claim (K3615-equiv), B: def3d6claim (NEW),
//                 C: 1 ^ def4d8claim (K3613) }
// compared against raw engine H(s-3,X,s-11) AND K3608 canonical def3d8claim.
// -> DEF3-D8 vertical reduction FULLY claim-only (5th complete chain).
// Usage: node battery_v12cc_def3d8.js SMIN SMAX
const { H } = require('./engine.js');
const { def3d7claim } = require('./claims_def3d7.js');
const { def3d6claim } = require('./claims_def3d6.js');
const { def4d8claim } = require('./claims_def4d8.js');
const { def3d8claim } = require('./claims_def3d8.js');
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
    const seen = new Set();
    for (let i = 0; i < X.length; i++) {
      const x = X[i];
      if (x < 2 || seen.has(x)) continue;
      seen.add(x);
      const Y = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
      opts.add(def3d7claim(s - 1, Y));      // A: DEF3-D7 point of s-1 (claim, K3615-equiv)
    }
    if (X.includes(1)) {
      const i = X.indexOf(1);
      const Y = norm(X.slice(0, i).concat(X.slice(i + 1)));
      opts.add(def3d6claim(s - 1, Y));       // B: DEF3-D6 point of s-1 (claim, NEW)
    }
    if (z >= 1) opts.add(1 ^ def4d8claim(s, X)); // C: DEF4-D8 point of s (claim, K3613)
    const v = mex(opts);
    const e = H(s - 3, X, z);
    const c = def3d8claim(s, X);
    if (v !== e) { badEng++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' battery=' + v + ' engine=' + e); }
    if (v !== c) { badCanon++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' battery=' + v + ' canon=' + c); }
  }
}
console.log('V12\'\' def3d8: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' badEngine=' + badEng + ' badCanon=' + badCanon);
bads.forEach(b => console.log('  ' + b));
process.exit((badEng + badCanon) === 0 ? 0 : 1);
