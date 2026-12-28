'use strict';
// V3'''' battery chunk worker: DEF1-D10 = mex{A: def1d9claim, B: def1d8claim, C: 1^def2d10claim}
// vs engine H(s-1,X,s-11) and vs K3593 def1d10claim. Chunk file = JSON array of families.
const fs = require('fs');
const { H } = require('./engine.js');
const { def1d9claim } = require('./claims_def1d9.js');
const { def1d8claim } = require('./claims_def1d8.js');
const { def2d10claim } = require('./claims_def2d10.js');
const { def1d10claim } = require('./claims_def1.js');
const chunk = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
function norm(X) { return X.slice().sort((a, b) => b - a); }
function mex(set) { let g = 0; while (set.has(g)) g++; return g; }
let tot = 0, badEngine = 0, badClaim = 0;
for (const row of chunk) {
  tot++;
  const X = row.split(',').map(Number);
  const S = X.reduce((a,b)=>a+b,0);
  const opts = new Set();
  const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) opts.add(def1d9claim(S - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)))));
    else opts.add(def1d8claim(S - 1, norm(X.slice(0, i).concat(X.slice(i + 1)))));
  }
  opts.add(1 ^ def2d10claim(S, X));
  const v3 = mex(opts);
  const eng = H(S - 1, X, S - 11);
  const c10 = def1d10claim(S, X);
  if (v3 !== eng) { badEngine++; if (badEngine <= 10) console.log('BAD-ENG ' + row + ' eng=' + eng + ' v3=' + v3); }
  if (v3 !== c10) { badClaim++; if (badClaim <= 10) console.log('BAD-CLAIM ' + row + ' c10=' + c10 + ' v3=' + v3); }
}
console.log('chunk tot=' + tot + ' badEngine=' + badEngine + ' badClaim=' + badClaim);
