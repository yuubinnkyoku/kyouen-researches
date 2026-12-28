'use strict';
// V22 battery (C-child closure): DEF4-D7 vertical reduction, ALL THREE children claim-only.
//   def4d7 = mex{ A: def4d6claim (K3621), B: def4d5claim (K3625),
//                 C: 1 ^ def5d7claim (NEW, this kit; gate s>=12) }
// compared against raw engine H(s-4,X,s-11) AND K3619 canonical def4d7claim.
// If badEngine=0 and badCanon=0: K3621 V19's and K3625 V19''s C-child close;
// DEF4-D7 becomes a COMPLETE claim-only chain (9th).
// Usage: node battery_v22_def4d7.js SMIN SMAX
const { H } = require('./engine.js');
const { def4d6claim } = require('./claims_def4d6.js');
const { def4d5claim } = require('./claims_def4d5.js');
const { def5d7claim } = require('./claims_def5d7.js');
const { def4d7claim } = require('./claims_def4d7.js');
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
      opts.add(def4d6claim(s - 1, Y));      // A: DEF4-D6 point of s-1 (claim, K3621)
    }
    if (X.includes(1)) {
      const i = X.indexOf(1);
      const Y = norm(X.slice(0, i).concat(X.slice(i + 1)));
      opts.add(def4d5claim(s - 1, Y));     // B: DEF4-D5 point of s-1 (claim, K3625)
    }
    if (z >= 1) opts.add(1 ^ def5d7claim(s, X)); // C: DEF5-D7 point of s (claim, NEW; gate z>=1 i.e. s>=12)
    const v = mex(opts);
    const e = H(s - 4, X, z);
    const c = def4d7claim(s, X);
    if (v !== e) { badEng++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' battery=' + v + ' engine=' + e); }
    if (v !== c) { badCanon++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' battery=' + v + ' canon=' + c); }
  }
}
console.log('V22 def4d7: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' badEngine=' + badEng + ' badCanon=' + badCanon);
bads.forEach(b => console.log('  ' + b));
process.exit((badEng + badCanon) === 0 ? 0 : 1);
