'use strict';
// TAMPER battery (self-contained): 30 single-branch mutations of the DEF4-D9
// claim, checked against engine values regenerated in-process (s=13..24).
// Each tampered claim MUST mismatch somewhere (bad>0): the law is not
// vacuous and every branch is load-bearing.
const { H } = require('./engine.js');
const { def4d9claim: base } = require('./claims_def4d9.js');
const parp = (s) => 2 * (s % 2);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
function tampered(s, X, t) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const v = base(s, X);
  let cls;
  if (Y.length === 0) cls = 'ones';
  else if (Y.length === 1) cls = 'm1';
  else if (Y.every(y => y === 2)) cls = 'p2';
  else if (Y.every(y => y === 3)) cls = 'p3';
  else {
    const mu = Y[Y.length - 1];
    cls = 'mu' + (mu >= 5 ? 5 : mu);
    if (mu === 3) cls += (Y.filter(y => y === 3).length >= 2 ? 'R' : 'n1');
  }
  const R2 = Y.filter(y => y !== 2);
  const j2 = Y.length - R2.length;
  const mn2 = R2.length ? R2[R2.length - 1] : 0;
  const rk2 = R2.join(',');
  const sig2 = R2.reduce((a, b) => a + b, 0) % 2;
  switch (t) {
    case 1: return cls === 'ones' ? 0 : v;
    case 2: return cls === 'ones' ? parp(s) : v;
    case 3: return (cls === 'm1' && r === 1) ? 1 : v;
    case 4: return (cls === 'm1' && r === 3) ? 1 : v;
    case 5: return (cls === 'm1' && Y[0] === 3) ? 1 : v;
    case 6: return (cls === 'm1' && (r === 1 || r === 3)) ? parp(s) : v;
    case 7: return (cls === 'p2' && (r === 2 || Y.length === 2)) ? 1 : v;
    case 8: return (cls === 'p2' && r === 1) ? 1 : v;
    case 9: return (cls === 'p2' && r === 1) ? 0 : v;
    case 10: return (cls === 'p3' && r === 3) ? 1 : v;
    case 11: return (cls === 'mu5' && r === 1) ? 1 : v;
    case 12: return (cls === 'mu5' && r === 3) ? 1 : v;
    case 13: return (cls === 'mu4' && r === 0) ? 1 : v;
    case 14: return (cls === 'mu4' && r === 1) ? 1 : v;
    case 15: return (cls === 'mu4' && r === 3) ? 1 : v;
    case 16: {
      if (cls === 'mu3n1' && r === 0) { const R = Y.filter(y => y !== 3); return R.includes(4) ? 2 * (1 - (s % 2)) : v; }
      return v;
    }
    case 17: {
      if (cls === 'mu3n1' && r === 0) { const R = Y.filter(y => y !== 3); return R.includes(4) ? 0 : v; }
      return v;
    }
    case 18: return (cls === 'mu3n1' && r === 3) ? 1 : v;
    case 19: {
      if (cls === 'mu3R' && r === 0) { const rk = Y.filter(y => y !== 3).join(','); return (rk === '5' || rk === '4,4') ? 1 : v; }
      return v;
    }
    case 20: {
      if (cls === 'mu3R' && r === 0) { const rk = Y.filter(y => y !== 3).join(','); return (rk === '5' || rk === '4,4') ? 2 * (1 - (s % 2)) : v; }
      return v;
    }
    case 21: return (cls === 'mu3R' && r === 3) ? 1 : v;
    case 22: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 3) ? 0 : v;
    case 23: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 4) ? 1 : v;
    case 24: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 >= 5) ? parp(s) : v;
    case 25: return (cls === 'mu2' && r === 0 && j2 >= 2) ? 0 : v;
    case 26: return (cls === 'mu2' && r === 1 && j2 === 1) ? 0 : v;
    case 27: return (cls === 'mu2' && r === 1 && j2 >= 2 && sig2 === 0 && (rk2 === '4' || rk2 === '3,3')) ? 2 : v;
    case 28: return (cls === 'mu2' && r === 1 && j2 >= 2 && sig2 === 1) ? 1 : v;
    case 29: return (cls === 'mu2' && r === 2) ? 1 : v;
    case 30: return (cls === 'mu2' && r === 3) ? 1 : v;
  }
  return v;
}
const rows = [];
for (let s = 13; s <= 24; s++) for (const X of partitions(s)) rows.push({ s, X, v: H(s - 4, X, s - 13) });
let allOK = true;
for (let t = 1; t <= 30; t++) {
  let bad = 0, first = null;
  for (const { s, X, v } of rows) {
    if (tampered(s, X, t) !== v) { bad++; if (!first) first = s + ':' + X.join(','); }
  }
  const ok = bad > 0;
  if (!ok) allOK = false;
  console.log('TAMPER ' + (t < 10 ? '0' + t : t) + ': bad=' + bad + (ok ? ' (rejected, first mismatch ' + first + ')' : ' *** NOT REJECTED ***'));
}
console.log(allOK ? 'TAMPER_ALL_REJECTED 30/30' : 'TAMPER_FAILURE');
