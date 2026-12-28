'use strict';
// TAMPER battery (self-contained): 28 single-branch mutations of the DEF4-D8
// claim, checked against engine values regenerated in-process (s=12..24).
// Each tampered claim MUST mismatch somewhere (bad>0): the law is not
// vacuous and every branch is load-bearing.
const { H } = require('./engine.js');
const { def4d8claim: base } = require('./claims_def4d8.js');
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
  const sumR2 = R2.reduce((a, b) => a + b, 0);
  switch (t) {
    case 1: return cls === 'ones' ? parp(s) ^ 2 : v;                       // ones parp->par
    case 2: return cls === 'ones' ? 1 : v;                                 // ones -> 1
    case 3: return (cls === 'm1' && r === 0) ? 1 : v;                      // m1 r=0 -> 1
    case 4: return (cls === 'm1' && r === 1) ? 0 : v;                      // m1 r=1 -> 0
    case 5: return (cls === 'm1' && Y[0] === 2) ? parp(s) : v;             // m1 m=2 -> parp
    case 6: return (cls === 'm1' && Y[0] === 2) ? 0 : v;                   // m1 m=2 -> 0
    case 7: return (cls === 'm1' && r >= 4 && Y[0] !== 2) ? 1 : v;        // m1 default -> 1
    case 8: return (cls === 'p2' && r === 3) ? parp(s) : v;                // p2 r=3 -> parp
    case 9: return (cls === 'p2' && r === 3) ? 0 : v;                      // p2 r=3 -> 0
    case 10: return (cls === 'p3' && r === 2) ? parp(s) : v;               // p3 r=2 -> parp
    case 11: return (cls === 'p3' && r === 3) ? parp(s) : v;               // p3 r=3 -> parp
    case 12: return (cls === 'mu5' && r === 0) ? 1 : v;                    // mu5 r=0 -> 1
    case 13: return (cls === 'mu5' && r === 1) ? 0 : v;                    // mu5 r=1 -> 0
    case 14: return (cls === 'mu5' && r >= 4) ? 1 : v;                     // mu5 r>=4 -> 1
    case 15: return (cls === 'mu4' && r === 0) ? 1 : v;                    // mu4 r=0 -> 1
    case 16: return (cls === 'mu4' && (r === 1 || r === 3)) ? 0 : v;       // mu4 r in {1,3} -> 0
    case 17: return (cls === 'mu4' && r === 2) ? parp(s) : v;              // mu4 r=2 -> parp
    case 18: return (cls === 'mu3n1' && r === 0) ? 0 : v;                  // mu3n1 r=0 -> 0
    case 19: return (cls === 'mu3n1' && r === 2) ? parp(s) : v;            // mu3n1 r=2 -> parp
    case 20: return (cls === 'mu3n1' && r === 3) ? parp(s) : v;            // mu3n1 r=3 -> parp
    case 21: {
      if (cls === 'mu3R' && r === 0) { const Rn3 = Y.filter(y => y !== 3); return (Rn3.length === 1 && Rn3[0] === 4) ? parp(s) : v; }
      return v;
    }
    case 22: {
      if (cls === 'mu3R' && r === 0) { const Rn3 = Y.filter(y => y !== 3); return (Rn3.length === 1 && Rn3[0] === 4) ? 0 : v; }
      return v;
    }
    case 23: return (cls === 'mu3R' && r === 2) ? parp(s) : v;             // mu3R r=2 -> parp
    case 24: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 3) ? 1 : v;   // mu2 r=0 j=1 mn=3 -> 1
    case 25: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 >= 4) ? 0 : v;    // mu2 r=0 j=1 mn>=4 -> 0
    case 26: return (cls === 'mu2' && r === 0 && j2 >= 2 && sumR2 === 2 * R2.length + 3) ? 0 : v;  // kill E
    case 27: return (cls === 'mu2' && r === 0 && j2 >= 2 && sumR2 !== 2 * R2.length + 3) ? parp(s) : v; // 0-default -> parp
    case 28: return (cls === 'mu2' && r === 1 && j2 === 1) ? parp(s) : v;   // mu2 r=1 j=1 -> parp
  }
  return v;
}
const rows = [];
for (let s = 12; s <= 24; s++) for (const X of partitions(s)) rows.push({ s, X, v: H(s - 4, X, s - 12) });
let allOK = true;
for (let t = 1; t <= 28; t++) {
  let bad = 0, first = null;
  for (const { s, X, v } of rows) {
    if (tampered(s, X, t) !== v) { bad++; if (!first) first = s + ':' + X.join(','); }
  }
  const ok = bad > 0;
  if (!ok) allOK = false;
  console.log('TAMPER ' + (t < 10 ? '0' + t : t) + ': bad=' + bad + (ok ? ' (rejected, first mismatch ' + first + ')' : ' *** NOT REJECTED ***'));
}
console.log(allOK ? 'TAMPER_ALL_REJECTED 28/28' : 'TAMPER_FAILURE');
