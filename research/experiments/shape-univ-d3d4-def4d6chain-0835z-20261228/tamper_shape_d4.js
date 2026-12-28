'use strict';
// TAMPER battery for the S4 shape law (K3628/K3629 tamper_shape pattern):
// single-branch mutations of S4, checked against engine values regenerated
// in-process at a given kappa, s=kappa+4..28. Each mutation MUST be detected
// (bad>0) at the probed kappa. Parity-dependent detectability is expected
// (K3628 structural observation 1): run at kappa=3 (P=par) and kappa=4
// (P=parp) and require detection in at least one of the two runs per
// mutation, with each run's per-mutation bad count reported.
// Usage: node tamper_shape_d4.js <kappa>
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
function classify(X) {
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 'ones';
  if (Y.length === 1) return 'm1';
  if (Y.every(y => y === 2)) return 'p2';
  if (Y.every(y => y === 3)) return 'p3';
  const mu = Y[Y.length - 1];
  return mu >= 5 ? 'mu5' : 'mu' + mu;
}
const MUT = [
  { id: 1,  cls: 'ones', cond: {}, val: '0' },
  { id: 2,  cls: 'ones', cond: {}, val: '1' },
  { id: 3,  cls: 'm1', cond: { m2: true }, val: '0' },
  { id: 4,  cls: 'm1', cond: { m2: true }, val: 'P' },
  { id: 5,  cls: 'm1', cond: { r: 0 }, val: '1' },
  { id: 6,  cls: 'm1', cond: { r: 1 }, val: '0' },
  { id: 7,  cls: 'm1', cond: { r: -2 }, val: '0' },
  { id: 8,  cls: 'p2', cond: { r: 1 }, val: '0' },
  { id: 9,  cls: 'p2', cond: { relse: true }, val: '0' },
  { id: 10, cls: 'p3', cond: { r: 0 }, val: '1' },
  { id: 11, cls: 'p3', cond: { r: 1 }, val: '0' },
  { id: 12, cls: 'p3', cond: { r: -2 }, val: '0' },
  { id: 13, cls: 'mu3', cond: { r: 0 }, val: '1' },
  { id: 14, cls: 'mu3', cond: { r: 1 }, val: '0' },
  { id: 15, cls: 'mu3', cond: { r: -2 }, val: '0' },
  { id: 16, cls: 'mu4', cond: { r: 0 }, val: '1' },
  { id: 17, cls: 'mu4', cond: { r: 1 }, val: '0' },
  { id: 18, cls: 'mu4', cond: { r: -2 }, val: '0' },
  { id: 19, cls: 'mu5', cond: { r: 0 }, val: '1' },
  { id: 20, cls: 'mu5', cond: { r: 1 }, val: '0' },
  { id: 21, cls: 'mu5', cond: { r: -2 }, val: '0' },
  { id: 22, cls: 'mu2', cond: { r: 1 }, val: '0' },
  { id: 23, cls: 'mu2', cond: { relse: true }, val: '0' },
  { id: 24, cls: '*', cond: { vflip: true }, val: null },
];
function s4base(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return P(s);
  if (Y.length === 1) {
    const m = Y[0];
    if (m === 2) return 1;
    if (r === 0) return 0;
    if (r === 1) return 1;
    return P(s);
  }
  if (Y.every(y => y === 2)) return r === 1 ? 1 : P(s);
  const mu = Y[Y.length - 1];
  if (mu >= 3) return r === 0 ? 0 : (r === 1 ? 1 : P(s));
  return r === 1 ? 1 : P(s);
}
function tampered(s, X, P, t) {
  const mut = MUT[t - 1];
  const v = s4base(s, X, P);
  if (mut.id === 24) return v === P(s) ? (P === par ? parp(s) : par(s)) : v;
  const cls = classify(X);
  if (mut.cls !== '*' && cls !== mut.cls) return v;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const c = mut.cond;
  if (c.m2 !== undefined) { if ((Y[0] === 2) !== c.m2) return v; }
  if (c.r !== undefined) {
    if (c.r >= 0) { if (r !== c.r) return v; }
    else { if (r < -c.r) return v; }
  }
  if (c.relse) {
    if (cls === 'p2' && r === 1) return v;
    if (cls === 'mu2' && r === 1) return v;
  }
  if (mut.val === '0') return 0;
  if (mut.val === '1') return 1;
  return P(s);
}
const kap = parseInt(process.argv[2], 10);
const P = kap % 2 === 1 ? par : parp;
const SMIN = kap + 4, SMAX = 28;
const famsByS = {};
for (let s = SMIN; s <= SMAX; s++) famsByS[s] = partitions(s);
let allPass = true, rows = 0;
for (const mut of MUT) {
  let bad = 0, first = null, n = 0;
  for (let s = SMIN; s <= SMAX; s++) {
    for (const X of famsByS[s]) {
      n++;
      const e = H(s - kap, X, s - kap - 4);
      const t = tampered(s, X, P, mut.id);
      if (e !== t) { bad++; if (!first) first = 's=' + s + ' X=' + X.join(','); }
    }
  }
  rows += n;
  const ok = bad > 0;
  if (!ok) allPass = false;
  console.log('TAMPER-S4 kap=' + kap + ' t=' + mut.id + ' bad=' + bad + (ok ? ' DETECTED' : ' *** NOT DETECTED ***') + (first ? ' first=' + first : ''));
}
console.log('TAMPER-S4_ALL=' + (allPass ? 'PASS' : 'FAIL') + ' kap=' + kap + ' rows=' + rows + ' t=1..' + MUT.length);
process.exit(allPass ? 0 : 1);
