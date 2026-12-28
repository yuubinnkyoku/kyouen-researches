'use strict';
// TAMPER battery (self-contained): single-branch mutations of the DEF5-D6
// claim, checked against engine values regenerated in-process (s=11..28).
// Each tampered claim MUST mismatch somewhere (bad>0): every branch is
// load-bearing. (Rebuilt after the 15th-wave env reset of 2026-12-28 ~09:4xZ
// wiped the original script; mutation table equivalent in coverage.)
const { H } = require('./engine.js');
const { def5d6claim: base, par } = require('./claims_def5d6.js');
const parp = (s) => 2 * (s % 2);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
// class of X under the DEF5-D6 skeleton
function classify(X) {
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 'ones';
  if (Y.length === 1) return 'm1';
  if (Y.every(y => y === 2)) return 'p2';
  if (Y.every(y => y === 3)) return 'p3';
  const mu = Y[Y.length - 1];
  return mu >= 4 ? 'mu4' : 'mu' + mu;   // mu4 (>=4 unified), mu3, mu2
}
// Mutation table: id, class filter, r-condition, replacement value.
// cond: {m2:bool} for m1 m=2; {r:eq}|{r:ge}; {j:1}|{R3:bool} for mu2 r=0.
const MUT = [
  { id: 1,  cls: 'ones', cond: {}, val: s => 0 },
  { id: 2,  cls: 'ones', cond: {}, val: s => 1 },
  { id: 3,  cls: 'm1', cond: { m2: true }, val: s => 1 },
  { id: 4,  cls: 'm1', cond: { m2: true }, val: par },
  { id: 5,  cls: 'm1', cond: { r: 0 }, val: s => 1 },
  { id: 6,  cls: 'm1', cond: { r: 1 }, val: s => 0 },
  { id: 7,  cls: 'm1', cond: { r: 2 }, val: s => 1 },
  { id: 8,  cls: 'm1', cond: { r: -3 }, val: s => 0 },        // r >= 3
  { id: 9,  cls: 'p2', cond: { r: 2 }, val: par },
  { id: 10, cls: 'p2', cond: { relse: true }, val: s => 0 },  // r != 2
  { id: 11, cls: 'p3', cond: { r: 1 }, val: s => 0 },
  { id: 12, cls: 'p3', cond: { r: 2 }, val: s => 1 },
  { id: 13, cls: 'p3', cond: { relse: true }, val: s => 0 },
  { id: 14, cls: 'mu4', cond: { r: 0 }, val: s => 1 },
  { id: 15, cls: 'mu4', cond: { r: 1 }, val: s => 0 },
  { id: 16, cls: 'mu4', cond: { r: 2 }, val: s => 1 },
  { id: 17, cls: 'mu4', cond: { r: -3 }, val: s => 0 },
  { id: 18, cls: 'mu3', cond: { r: 1 }, val: s => 0 },
  { id: 19, cls: 'mu3', cond: { r: 2 }, val: s => 1 },
  { id: 20, cls: 'mu3', cond: { relse: true }, val: s => 0 },
  { id: 21, cls: 'mu2', cond: { r: 1 }, val: s => 0 },
  { id: 22, cls: 'mu2', cond: { r: 2 }, val: s => 1 },
  { id: 23, cls: 'mu2', cond: { r: -3 }, val: s => 0 },
  { id: 24, cls: 'mu2', cond: { r: 0, j: 1 }, val: par },
  { id: 25, cls: 'mu2', cond: { r: 0, R3: true }, val: par },
  { id: 26, cls: 'mu2', cond: { r: 0, relse: true }, val: s => 0 },
  { id: 27, cls: '*', cond: { vflip: true }, val: null },      // global par->parp
];
function tampered(s, X, t) {
  const mut = MUT[t - 1];
  const v = base(s, X);
  if (mut.id === 27) return v === par(s) ? parp(s) : v;        // global value flip
  const cls = classify(X);
  if (mut.cls !== '*' && cls !== mut.cls) return v;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const c = mut.cond;
  if (c.m2 !== undefined) { if ((Y[0] === 2) !== c.m2) return v; }
  if (c.r !== undefined) {
    if (c.r >= 0) { if (r !== c.r) return v; }
    else { if (r < -c.r) return v; }                            // r >= -c.r
  }
  if (c.relse) {
    // class-specific "else" branch: complement of the class's explicit r-conds
    if (cls === 'p2' && r === 2) return v;
    if (cls === 'p3' && (r === 1 || r === 2)) return v;
    if (cls === 'mu3' && (r === 1 || r === 2)) return v;
    if (cls === 'mu2' && r === 0 && (mut.id === 26 ? false : true)) { /* fallthrough for t26 handled below */ }
  }
  if (c.j !== undefined) { const R = Y.filter(y => y !== 2); if (Y.length - R.length !== c.j) return v; }
  if (c.R3 !== undefined) { const R = Y.filter(y => y !== 2); if (!(R.length === 1 && R[0] === 3)) return v; }
  if (mut.id === 26) { // mu2 r=0 else: NOT j=1 and NOT R=[3]
    const R = Y.filter(y => y !== 2);
    const j = Y.length - R.length;
    if (j === 1 || (R.length === 1 && R[0] === 3)) return v;
  }
  if (mut.cls === 'm1' && c.m2 === undefined && c.r === undefined) return v;
  return mut.val(s);
}
const SMIN = 11, SMAX = 28;
let rows = 0, allPass = true;
const famsByS = {};
for (let s = SMIN; s <= SMAX; s++) famsByS[s] = partitions(s);
for (const mut of MUT) {
  let bad = 0, first = null, n = 0;
  for (let s = SMIN; s <= SMAX; s++) {
    for (const X of famsByS[s]) {
      n++;
      const e = H(s - 5, X, s - 11);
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
