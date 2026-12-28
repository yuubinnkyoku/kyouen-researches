'use strict';
// probe_k1.js — characterize the kappa=1 boundary exceptions for S5/S6/S7.
// For each shape, run kappa=1 over an extended s range and list ALL bad
// families (not just the first), grouped by class.
// Usage: node probe_k1.js <5|6|7> <smax>
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
const WHICH = process.argv[2];
const SMAX = parseInt(process.argv[3], 10);
const D = WHICH === '5' ? 5 : WHICH === '6' ? 6 : 7;
const P = par; // kappa=1 odd
function s5(s, X) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;
  if (Y.length === 1) { if (r === 1) return 0; if (Y[0] === 3) return P(s); return 1; }
  if (Y.every(y => y === 2)) { if (r === 0) return 0; if (r === 1) return P(s); if (Y.length === 2) return P(s); return 1; }
  const mu = Y[Y.length - 1];
  if (mu >= 3) return r === 1 ? 0 : 1;
  return r <= 1 ? P(s) : 1;
}
function s6(s, X) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return P(s);
  if (Y.length === 1) { const m = Y[0]; if (m === 2) return 0; if (r === 0) return 0; if (r === 1) return 1; if (r === 2) return 0; return P(s); }
  if (Y.every(y => y === 2)) { if (r === 2) return 0; return P(s); }
  if (Y.every(y => y === 3)) { if (r === 1) return 1; if (r === 2) return 0; return P(s); }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (mu >= 4) { if (r === 0) return 0; if (r === 1) return 1; if (r === 2) return 0; return P(s); }
  if (mu === 3) { if (r === 1) return 1; if (r === 2) return 0; return P(s); }
  if (r === 1) return P(s);
  if (r === 2) return 0;
  if (r >= 3) return P(s);
  if (j === 1) return 1;
  if (R.length === 1 && R[0] === 3) return 1;
  return P(s);
}
function s7(s, X) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;
  if (Y.length === 1) { if (Y[0] === 3) return 1; if (r === 0) return 1; if (r === 1) return 0; if (r === 2) return 1; return P(s); }
  if (Y.every(y => y === 2)) { if (Y.length === 2) return 1; return r <= 2 ? 1 : P(s); }
  if (Y.every(y => y === 3)) { if (r === 0) return 0; if (r === 2) return 1; return P(s); }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = Math.min(...R);
  if (mu >= 4) { if (r === 0) return 1; if (r === 1) return 0; if (r === 2) return 1; return P(s); }
  if (mu === 3) { if (r === 2) return 1; return P(s); }
  if (r >= 1) return r <= 2 ? 1 : P(s);
  if (j === 1) return mn === 3 ? P(s) : 0;
  if (R.length === 1 && R[0] === 4) return P(s);
  if (R.length === 2 && R[0] === 3 && R[1] === 3) return P(s);
  return 1;
}
const shape = WHICH === '5' ? s5 : WHICH === '6' ? s6 : s7;
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot = 0; const bads = [];
for (let s = 1 + D; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    tot++;
    const v = H(s - 1, X, s - 1 - D);
    if (v !== shape(s, X)) bads.push('s=' + s + ' X=[' + X.join(',') + '] v=' + v + ' shape=' + shape(s, X));
  }
}
console.log('K1-PROBE S' + WHICH + ' (D' + D + '): s=' + (1 + D) + '..' + SMAX + ' fams=' + tot + ' bad=' + bads.length);
bads.forEach(b => console.log('  ' + b));
