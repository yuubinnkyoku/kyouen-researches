'use strict';
// OOS checker: reads a dump file (lines "s X v"), compares off0d10par.
// EXC rows are census-only by construction (unique (s,X) families), so any
// OOS mismatch is a genuine parametric-law failure.
const { off0d10par } = require('./claims_d10.js');
const fs = require('fs');
function classOf(X) {
  const r = X.filter(x => x === 1).length;
  if (r === X.length) return 'ones';
  const Y = X.filter(x => x !== 1);
  const mu = Y[Y.length - 1];
  if (Y.length === 1) return 'm';
  if (Y.every(y => y === 2)) return '2j';
  if (Y.every(y => y === 3)) return '3j';
  if (mu >= 5) return 'mu5+';
  if (mu === 4) return 'mu4';
  if (mu === 3) return Y.filter(y => y === 3).length === 1 ? 'mu3n1' : 'mu3R';
  const Rr = Y.filter(y => y !== 2);
  return Rr.length === 1 ? 'mu2a' : (Rr.length === 2 ? 'mu2ab' : 'mu2R3');
}
const lines = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n');
const groups = new Map();
let n = 0, bad = 0;
for (const line of lines) {
  const [s, Xs, v] = line.split(' ');
  const X = Xs.split(',').map(Number);
  n++;
  const eng = parseInt(v);
  const pred = off0d10par(parseInt(s), X);
  if (pred !== eng) {
    bad++;
    const cls = classOf(X);
    const r = X.filter(x => x === 1).length;
    const key = cls + '|r' + r;
    if (!groups.has(key)) groups.set(key, []);
    if (groups.get(key).length < 60) groups.get(key).push('s' + s + '[' + Xs + ']e' + eng + 'p' + pred);
  }
}
console.log('n=' + n + ' bad=' + bad);
for (const [k, v] of [...groups.entries()].sort()) {
  console.log('-- ' + k + ' (' + v.length + '): ' + v.join(' '));
}
