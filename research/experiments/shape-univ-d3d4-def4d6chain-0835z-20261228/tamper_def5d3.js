'use strict';
// TAMPER battery (self-contained): single-branch mutations of the DEF5-D3
// collapse claim, checked against engine values regenerated in-process
// (s=8..28). Each tampered claim MUST mismatch somewhere (bad>0). The
// class-conditional mutations (t7..t12) verify the COMPLETE COLLAPSE: the
// r=0 -> 1 and r>=1 -> par(s) rules must hold uniformly across classes, so
// flipping any single class is detected.
// (Rebuilt after the 15th-wave env reset of 2026-12-28 ~09:4xZ.)
const { H } = require('./engine.js');
const { def5d3claim: base, par } = require('./claims_def5d3.js');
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
  return mu >= 4 ? 'mu4' : 'mu' + mu;
}
const MUT = [
  { id: 1,  cls: 'ones', cond: { ones: true }, val: s => 1 },
  { id: 2,  cls: 'ones', cond: { ones: true }, val: par },
  { id: 3,  cls: '*', cond: { r: 0 }, val: s => 0 },            // non-ones r=0 -> 0
  { id: 4,  cls: '*', cond: { r: 0 }, val: par },               // non-ones r=0 -> par
  { id: 5,  cls: '*', cond: { r: -1 }, val: s => 0 },           // r >= 1 -> 0
  { id: 6,  cls: '*', cond: { r: -1 }, val: s => 1 },           // r >= 1 -> 1
  { id: 7,  cls: 'm1', cond: { r: 0 }, val: s => 0 },
  { id: 8,  cls: 'p2', cond: { r: 0 }, val: s => 0 },
  { id: 9,  cls: 'mu2', cond: { r: 0 }, val: s => 0 },
  { id: 10, cls: 'm1', cond: { r: -1 }, val: s => 0 },
  { id: 11, cls: 'p2', cond: { r: -1 }, val: s => 0 },
  { id: 12, cls: 'mu2', cond: { r: -1 }, val: s => 0 },
  { id: 13, cls: '*', cond: { vflip: true }, val: null },      // global par->parp
];
function tampered(s, X, t) {
  const mut = MUT[t - 1];
  const v = base(s, X);
  if (mut.id === 13) return v === par(s) ? parp(s) : v;
  const cls = classify(X);
  if (mut.cls !== '*' && cls !== mut.cls) return v;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const c = mut.cond;
  if (c.ones) { if (Y.length !== 0) return v; }
  else { if (Y.length === 0) return v; }                        // non-ones only
  if (c.r !== undefined) {
    if (c.r >= 0) { if (r !== c.r) return v; }
    else { if (r < -c.r) return v; }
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
      const e = H(s - 5, X, s - 8);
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
