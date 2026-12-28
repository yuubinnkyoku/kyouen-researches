'use strict';
// V10'' battery: DEF2-D6 vertical reduction, ALL THREE children claim-only.
//   def2d6 = mex{ A: def2d5claim (K3612), B: def2d4claim (NEW, this kit),
//                 C: 1 ^ def3d6claim (K3620) }
// compared against raw engine H(s-2,X,s-8) AND K3611 canonical def2d6claim.
// If badEngine=0 and badCanon=0: DEF2-D6 becomes the 6th complete claim-only chain.
// Usage: node battery_v10cc_def2d6.js SMIN SMAX
const { H } = require('./engine.js');
const { def2d5claim } = require('./claims_def2d5.js');
const { def2d4claim } = require('./claims_def2d4.js');
const { def3d6claim } = require('./claims_def3d6.js');
const { def2d6claim } = require('./claims_def2d6.js');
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
  const z = s - 8;
  for (const X of partitions(s)) {
    tot++;
    const opts = new Set();
    const seen = new Set();
    for (let i = 0; i < X.length; i++) {
      const x = X[i];
      if (x < 2 || seen.has(x)) continue;
      seen.add(x);
      const Y = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
      opts.add(def2d5claim(s - 1, Y));      // A: DEF2-D5 point of s-1 (claim, K3612)
    }
    if (X.includes(1)) {
      const i = X.indexOf(1);
      const Y = norm(X.slice(0, i).concat(X.slice(i + 1)));
      opts.add(def2d4claim(s - 1, Y));     // B: DEF2-D4 point of s-1 (claim, NEW)
    }
    if (z >= 1) opts.add(1 ^ def3d6claim(s, X)); // C: DEF3-D6 point of s (claim, K3620)
    const v = mex(opts);
    const e = H(s - 2, X, z);
    const c = def2d6claim(s, X);
    if (v !== e) { badEng++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' battery=' + v + ' engine=' + e); }
    if (v !== c) { badCanon++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' battery=' + v + ' canon=' + c); }
  }
}
console.log("V10'' def2d6: s=" + SMIN + '..' + SMAX + ' fams=' + tot + ' badEngine=' + badEng + ' badCanon=' + badCanon);
bads.forEach(b => console.log('  ' + b));
process.exit((badEng + badCanon) === 0 ? 0 : 1);
