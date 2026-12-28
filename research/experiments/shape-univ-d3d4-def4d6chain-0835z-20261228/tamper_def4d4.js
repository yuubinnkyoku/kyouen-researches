'use strict';
// TAMPER battery (self-contained): single-branch mutations of the DEF4-D4
// claim, checked against engine values regenerated in-process (s=8..28).
// Each tampered claim MUST mismatch somewhere (bad>0): every branch is
// load-bearing. Per-class splits (p3/mu3/mu4/mu5) verify that the five-class
// mu>=3 unification is load-bearing in each constituent class.
// (Rebuilt after the 15th-wave env reset of 2026-12-28 ~09:4xZ.)
const { H } = require('./engine.js');
const { def4d4claim: base, parp } = require('./claims_def4d4.js');
const par = (s) => 2 * (1 - (s % 2));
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
  { id: 1,  cls: 'ones', cond: {}, val: s => 0 },
  { id: 2,  cls: 'ones', cond: {}, val: s => 1 },
  { id: 3,  cls: 'm1', cond: { m2: true }, val: s => 0 },
  { id: 4,  cls: 'm1', cond: { m2: true }, val: parp },
  { id: 5,  cls: 'm1', cond: { r: 0 }, val: s => 1 },
  { id: 6,  cls: 'm1', cond: { r: 1 }, val: s => 0 },
  { id: 7,  cls: 'm1', cond: { r: -2 }, val: s => 0 },         // r >= 2
  { id: 8,  cls: 'p2', cond: { r: 1 }, val: s => 0 },
  { id: 9,  cls: 'p2', cond: { relse: true }, val: s => 0 },   // r != 1
  { id: 10, cls: 'p3', cond: { r: 0 }, val: s => 1 },
  { id: 11, cls: 'p3', cond: { r: 1 }, val: s => 0 },
  { id: 12, cls: 'p3', cond: { r: -2 }, val: s => 0 },
  { id: 13, cls: 'mu3', cond: { r: 0 }, val: s => 1 },
  { id: 14, cls: 'mu3', cond: { r: 1 }, val: s => 0 },
  { id: 15, cls: 'mu3', cond: { r: -2 }, val: s => 0 },
  { id: 16, cls: 'mu4', cond: { r: 0 }, val: s => 1 },
  { id: 17, cls: 'mu4', cond: { r: 1 }, val: s => 0 },
  { id: 18, cls: 'mu4', cond: { r: -2 }, val: s => 0 },
  { id: 19, cls: 'mu5', cond: { r: 0 }, val: s => 1 },
  { id: 20, cls: 'mu5', cond: { r: 1 }, val: s => 0 },
  { id: 21, cls: 'mu5', cond: { r: -2 }, val: s => 0 },
  { id: 22, cls: 'mu2', cond: { r: 1 }, val: s => 0 },
  { id: 23, cls: 'mu2', cond: { relse: true }, val: s => 0 },   // r != 1
  { id: 24, cls: '*', cond: { vflip: true }, val: null },       // global parp->par
];
function tampered(s, X, t) {
  const mut = MUT[t - 1];
  const v = base(s, X);
  if (mut.id === 24) return v === parp(s) ? par(s) : v;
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
  return mut.val(s);
}
const SMIN = 8, SMAX = 28;
let rows = 0, allPass = true;
const famsByS = {};
for (let s = SMIN; s <= SMAX; s++) famsByS[s] = partitions(s);
for (const mut of MUT) {
  let bad = 0, first = null, n = 0;
  for (let s = SMIN; s <= SMAX; s++) {
    for (const X of famsByS[s]) {
      n++;
      const e = H(s - 4, X, s - 8);
      const t = tampered(s, X, mut.id);
      if (e !== t) { bad++; if (!first) first = 's=' + s + ' X=' + X.join(','); }
    }
  }
  rows += n;
  const ok = bad > 0;
  if (!ok) allPass = false;
  console.log('TAMPER t=' + mut.id + ' bad=' + bad + (ok ? ' DETECTED' : ' *** NOT DETECTED ***') + (first ? ' first=' + first : ''));
}
console.log('TAMPER_ALL=' + (allPass ? 'PASS' : 'FAIL') + ' rows=' + rows + ' t=1..' + MUT.length);
process.exit(allPass ? 0 : 1);
