'use strict';
// W-LAW probe: all census families with exactly two 3s, rest >=4, s=18..30, k<=14.
// Law: W = c - (c%2===sig ? 1 : 0), c = min(R); dev k%!sigma, k<=W -> 2.
// Quirks: [4,4,4,4,3,3]@22 W1, [5,4,4,4,3,3]@23 W2.
const { H } = require('./engine.js');
const { d8claim: v2 } = require('./claims_d8_v2.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
for (let s = 18; s <= 30; s++) {
  for (const X of parts(s)) {
    const n3 = X.filter(x => x === 3).length;
    if (n3 !== 2) continue;
    const R = X.filter(x => x !== 3);
    if (R.some(x => x < 4)) continue;
    const sig = s % 2, base = sig;
    const dev = [];
    let v2bad = 0;
    for (let k = 1; k <= 14; k++) {
      const e = H(s + k, X, s - 8);
      if (e !== base) dev.push(k + ':' + e);
      if (v2(s, X, k) !== e) v2bad++;
    }
    const W = dev.length ? parseInt(dev[dev.length - 1].split(':')[0]) : 0;
    console.log('s=' + s + ' [' + X.join(',') + '] nR=' + R.length + ' sig=' + sig + ' W=' + W + ' dev{' + dev.join(' ') + '} v2bad=' + v2bad);
  }
}
