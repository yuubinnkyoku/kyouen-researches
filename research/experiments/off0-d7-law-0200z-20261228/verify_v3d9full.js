'use strict';
// V3'''-style battery for DEF1-D9: FULLY claim-only OFF0-D9 reconstruction:
//   OFF0-D9(S,X) = mex{ off0d8claim(S-1, A(X)) [claim A-lane],
//                      off0d7claim(S-1, B(X)) [NEW claim B-lane, replaces engine],
//                      1 ^ def1d9claim(S, X)  [claim C-lane] }
// compare against (a) engine H(S, X, S-9), (b) off0d9claim(S, X).
// Usage: node verify_v3d9full.js SMIN SMAX
const { H } = require('./engine.js');
const { off0d8claim } = require('./claims_d7.js');
const { off0d9claim } = require('./claims_d9.js');
const { def1d9claim } = require('./claims_def1d9.js');
const { off0d7claim } = require('./claims_off0d7.js');
const SMIN = parseInt(process.argv[2] || '12', 10);
const SMAX = parseInt(process.argv[3] || '30', 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, [], fams);
  return fams;
}
function norm(X) { return X.slice().sort((a, b) => b - a); }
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
      if (x >= 2) opts.add(off0d8claim(S - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)))));
      else opts.add(off0d7claim(S - 1, norm(X.slice(0, i).concat(X.slice(i + 1)))));
    }
    opts.add(1 ^ def1d9claim(S, X));
    const v3 = mex(opts);
    const eng = H(S, X, S - 9);
    const c9 = off0d9claim(S, X);
    if (v3 !== eng) { badEngine++; if (badEngine <= 15) console.log('BAD-ENG s=' + S + ' X=' + X.join(',') + ' eng=' + eng + ' v3=' + v3); }
    if (v3 !== c9) { badClaim++; if (badClaim <= 15) console.log('BAD-CLAIM s=' + S + ' X=' + X.join(',') + ' c9=' + c9 + ' v3=' + v3); }
  }
  process.stderr.write('s=' + S + ' done ' + (Date.now() - t0) + 'ms\n');
}
console.log('V3d9full: s=' + SMIN + '..' + SMAX + ' tot=' + tot + ' badEngine=' + badEngine + ' badClaim=' + badClaim + ' ms=' + (Date.now() - t0));
