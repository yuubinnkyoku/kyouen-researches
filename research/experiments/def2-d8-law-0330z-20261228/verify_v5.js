'use strict';
// V5 battery: DEF1-D8 (H(s-1,X,s-9)) with C-child replaced by the DEF2-D8 claim:
//   v = mex{ engine A-children (x->x-1, z same),
//            engine B-children (remove 1, z+1),
//            1 ^ def2d8claim(s, X) C-child CLAIM [NEW] }
// Compare against (a) engine H(s-1,X,s-9), (b) def1d8claim [K3596].
// Usage: node verify_v5.js SMIN SMAX
const { H, norm } = require('./engine.js');
const { def2d8claim } = require('./claims_def2d8.js');
const { def1d8claim } = require('./claims_def1d8.js');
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
      if (x >= 2) opts.add(H(S - 2, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1))), S - 9));
      else opts.add(H(S - 2, norm(X.slice(0, i).concat(X.slice(i + 1))), S - 8));
    }
    opts.add(1 ^ def2d8claim(S, X)); // C-child CLAIM (z = s-9 >= 2 in domain)
    const v5 = mex(opts);
    const eng = H(S - 1, X, S - 9);
    const c8 = def1d8claim(S, X);
    if (v5 !== eng) { badEngine++; if (badEngine <= 15) console.log('BAD-ENG ' + X.join(',') + ' eng=' + eng + ' v5=' + v5); }
    if (v5 !== c8) { badClaim++; if (badClaim <= 15) console.log('BAD-CLAIM ' + X.join(',') + ' c8=' + c8 + ' v5=' + v5); }
  }
  console.error('s=' + S + ' done tot=' + tot + ' ms=' + (Date.now() - t0));
}
console.log('V5 tot=' + tot + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
