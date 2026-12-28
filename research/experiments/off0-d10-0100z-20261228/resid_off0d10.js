'use strict';
// Residual finder: census vs off0d10par, grouped output.
const { H } = require('./engine.js');
const { off0d10par } = require('./claims_d10.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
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
const smin = parseInt(process.argv[2] || '1');
const smax = parseInt(process.argv[3] || '24');
const clsFilter = process.argv[4] || null;
const groups = new Map();
let n = 0, bad = 0;
for (let s = smin; s <= smax; s++) {
  for (const X of parts(s)) {
    n++;
    const eng = H(s, X, s - 10);
    const pred = off0d10par(s, X);
    if (pred !== eng) {
      bad++;
      const cls = classOf(X);
      const r = X.filter(x => x === 1).length;
      const key = cls + '|r' + r;
      if (!groups.has(key)) groups.set(key, []);
      if (groups.get(key).length < 400) groups.get(key).push('s' + s + '[' + X.join(',') + ']e' + eng + 'p' + pred);
    }
  }
}
console.log('n=' + n + ' bad=' + bad);
for (const [k, v] of [...groups.entries()].sort()) {
  if (clsFilter && !k.startsWith(clsFilter)) continue;
  console.log('-- ' + k + ' (' + v.length + '): ' + v.join(' '));
}
