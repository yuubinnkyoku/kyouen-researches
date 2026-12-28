'use strict';
// TAMPER battery: 24 single-branch mutations of the DEF3-D8 claim.
// Each tampered claim MUST mismatch the census somewhere (bad>0), showing
// the law is not vacuous and every branch is load-bearing.
const fs = require('fs');
const { def3d8claim: base, par } = require('./claims_def3d8.js');
const parp = (s) => 2 * (s % 2);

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
  const R3 = Y.filter(y => y !== 3);
  const isR3 = R2.length === 1 && R2[0] === 3;
  const isR4 = R3.length === 1 && R3[0] === 4;
  switch (t) {
    case 1: return cls === 'ones' ? 1 : v;                                   // ones: par -> 1
    case 2: return (cls === 'm1' && Y[0] === 2) ? 0 : v;                     // m1 m=2: 1 -> 0
    case 3: return (cls === 'm1' && Y[0] >= 3 && (r === 1 || r === 3)) ? 0 : v;   // r in {1,3} -> 0
    case 4: return (cls === 'm1' && Y[0] >= 3 && (r === 0 || r === 2)) ? 1 : v;   // r in {0,2} -> 1
    case 5: return (cls === 'm1' && Y[0] >= 3 && r >= 4) ? parp(s) : v;      // r>=4: par -> parp
    case 6: return (cls === 'p2' && j2 <= 3) ? 1 : v;                         // p2 j<=3: par -> 1
    case 7: return (cls === 'p2' && j2 >= 4 && (r === 1 || r === 2)) ? (r % 2) : v; // -> def
    case 8: return (cls === 'p2' && j2 >= 4 && r === 0) ? par(s) : v;        // r=0: 0 -> par
    case 9: return (cls === 'p2' && j2 >= 4 && r === 3) ? par(s) : v;         // r=3: 1 -> par
    case 10: return (cls === 'p3' && (r === 2 || r === 3)) ? par(s) : v;      // -> par
    case 11: return (cls === 'p3' && !(r === 2 || r === 3)) ? (r % 2) : v;   // -> def
    case 12: return (cls === 'mu5' && (r === 1 || r === 3)) ? 0 : v;
    case 13: return (cls === 'mu5' && (r === 0 || r === 2)) ? 1 : v;
    case 14: return (cls === 'mu5' && r >= 4) ? 1 : v;
    case 15: return (cls === 'mu4' && r === 0) ? 0 : v;                      // mu4 r=0: par -> 0
    case 16: return (cls === 'mu3n1' && r === 0) ? par(s) : v;               // 1 -> par
    case 17: return (cls === 'mu3n1' && r === 1) ? 1 : v;                    // par -> 1
    case 18: return (cls === 'mu3R' && r === 0 && isR4) ? par(s) : v;        // R=[4]: 1 -> par
    case 19: return (cls === 'mu3R' && r === 0 && !isR4) ? 1 : v;            // par -> 1
    case 20: return (cls === 'mu3R' && r === 1) ? 1 : v;                     // par -> 1
    case 21: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 3) ? 1 : v;    // par -> 1
    case 22: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 >= 4) ? par(s) : v; // 1 -> par
    case 23: return (cls === 'mu2' && r === 0 && j2 >= 2) ? par(s) : v;       // 0 -> par
    case 24: {
      if (cls === 'mu2' && r === 1) {
        if (j2 === 1) return par(s);                 // 0 -> par
        if (isR3) return par(s);                      // 0 -> par
        return 0;                                      // par -> 0
      }
      return v;
    }
  }
  return v;
}

const lines = fs.readFileSync('/tmp/cens_d3d8_11_24.jsonl', 'utf8').trim().split('\n');
const rows = lines.map(ln => { const o = JSON.parse(ln); return { s: o.s, X: o.X.split(',').map(Number), v: o.v }; });
let allOK = true;
for (let t = 1; t <= 24; t++) {
  let bad = 0, first = null;
  for (const { s, X, v } of rows) {
    if (tampered(s, X, t) !== v) { bad++; if (!first) first = s + ':' + X.join(','); }
  }
  const ok = bad > 0;
  if (!ok) allOK = false;
  console.log('TAMPER ' + (t < 10 ? '0' + t : t) + ': bad=' + bad + (ok ? ' (rejected, first mismatch ' + first + ')' : ' *** NOT REJECTED ***'));
}
console.log(allOK ? 'TAMPER_ALL_REJECTED 24/24' : 'TAMPER_FAILURE');
