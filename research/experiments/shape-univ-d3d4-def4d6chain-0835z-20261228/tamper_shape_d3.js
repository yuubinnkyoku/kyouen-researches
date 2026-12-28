'use strict';
// TAMPER battery for the S3 collapse shape law: single-branch mutations of
// S3, checked against engine values regenerated in-process at a given kappa,
// s=kappa+3..28. Class-conditional mutations (t7..t12) verify the collapse
// uniformity per class. Run at kappa=3 (P=par) and kappa=4 (P=parp);
// parity-dependent detectability expected (see tamper_shape_d4.js).
// Usage: node tamper_shape_d3.js <kappa>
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
  return mu >= 4 ? 'mu4' : 'mu' + mu;
}
const MUT = [
  { id: 1,  cls: 'ones', cond: { ones: true }, val: '1' },
  { id: 2,  cls: 'ones', cond: { ones: true }, val: 'P' },
  { id: 3,  cls: '*', cond: { r: 0 }, val: '0' },
  { id: 4,  cls: '*', cond: { r: 0 }, val: 'P' },
  { id: 5,  cls: '*', cond: { r: -1 }, val: '0' },
  { id: 6,  cls: '*', cond: { r: -1 }, val: '1' },
  { id: 7,  cls: 'm1', cond: { r: 0 }, val: '0' },
  { id: 8,  cls: 'p2', cond: { r: 0 }, val: '0' },
  { id: 9,  cls: 'mu2', cond: { r: 0 }, val: '0' },
  { id: 10, cls: 'm1', cond: { r: -1 }, val: '0' },
  { id: 11, cls: 'p2', cond: { r: -1 }, val: '0' },
  { id: 12, cls: 'mu2', cond: { r: -1 }, val: '0' },
  { id: 13, cls: '*', cond: { vflip: true }, val: null },
];
function s3base(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;
  if (r === 0) return 1;
  return P(s);
}
function tampered(s, X, P, t) {
  const mut = MUT[t - 1];
  const v = s3base(s, X, P);
  if (mut.id === 13) return v === P(s) ? (P === par ? parp(s) : par(s)) : v;
  const cls = classify(X);
  if (mut.cls !== '*' && cls !== mut.cls) return v;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const c = mut.cond;
  if (c.ones) { if (Y.length !== 0) return v; }
  else { if (Y.length === 0) return v; }
  if (c.r !== undefined) {
    if (c.r >= 0) { if (r !== c.r) return v; }
    else { if (r < -c.r) return v; }
  }
  if (mut.val === '0') return 0;
  if (mut.val === '1') return 1;
  return P(s);
}
const kap = parseInt(process.argv[2], 10);
const P = kap % 2 === 1 ? par : parp;
const SMIN = kap + 3, SMAX = 28;
const famsByS = {};
for (let s = SMIN; s <= SMAX; s++) famsByS[s] = partitions(s);
let allPass = true, rows = 0;
for (const mut of MUT) {
  let bad = 0, first = null, n = 0;
  for (let s = SMIN; s <= SMAX; s++) {
    for (const X of famsByS[s]) {
      n++;
      const e = H(s - kap, X, s - kap - 3);
      const t = tampered(s, X, P, mut.id);
      if (e !== t) { bad++; if (!first) first = 's=' + s + ' X=' + X.join(','); }
    }
  }
  rows += n;
  const ok = bad > 0;
  if (!ok) allPass = false;
  console.log('TAMPER-S3 kap=' + kap + ' t=' + mut.id + ' bad=' + bad + (ok ? ' DETECTED' : ' *** NOT DETECTED ***') + (first ? ' first=' + first : ''));
}
console.log('TAMPER-S3_ALL=' + (allPass ? 'PASS' : 'FAIL') + ' kap=' + kap + ' rows=' + rows + ' t=1..' + MUT.length);
process.exit(allPass ? 0 : 1);
