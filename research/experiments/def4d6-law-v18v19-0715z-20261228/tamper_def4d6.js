'use strict';
// TAMPER battery (self-contained): single-branch mutations of the DEF4-D6
// claim, checked against engine values regenerated in-process (s=10..28).
// Each tampered claim MUST mismatch somewhere (bad>0): every branch is load-bearing.
const { H } = require('./engine.js');
const { def4d6claim: base } = require('./claims_def4d6.js');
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
    cls = 'mu' + (mu >= 4 ? 4 : mu);
    if (mu === 3) cls = 'mu3';
  }
  const R2 = Y.filter(y => y !== 2);
  const j2 = Y.length - R2.length;
  switch (t) {
    case 1: return cls === 'ones' ? 0 : v;                                // ones -> 0
    case 2: return (cls === 'm1' && Y[0] === 2) ? parp(s) : v;            // m1 m=2 -> parp
    case 3: return (cls === 'm1' && Y[0] !== 2 && r === 0) ? 1 : v;       // m1 r=0 -> 1
    case 4: return (cls === 'm1' && Y[0] !== 2 && r === 1) ? 0 : v;       // m1 r=1 -> 0
    case 5: return (cls === 'm1' && Y[0] !== 2 && r === 2) ? 1 : v;       // m1 r=2 -> 1
    case 6: return (cls === 'm1' && Y[0] !== 2 && r >= 3) ? 1 : v;        // m1 r>=3 -> 1
    case 7: return cls === 'p2' ? 1 : v;                                  // p2 -> 1
    case 8: return (cls === 'p3' && r === 1) ? parp(s) : v;               // p3 r=1 -> parp
    case 9: return (cls === 'p3' && r === 2) ? parp(s) : v;               // p3 r=2 -> parp
    case 10: return (cls === 'p3' && r !== 1 && r !== 2) ? 1 : v;          // p3 else -> 1
    case 11: return (cls === 'mu4' && r === 0) ? 1 : v;                    // mu4/5 r=0 -> 1
    case 12: return (cls === 'mu4' && r === 1) ? 0 : v;                    // mu4/5 r=1 -> 0
    case 13: return (cls === 'mu4' && r === 2) ? 1 : v;                    // mu4/5 r=2 -> 1
    case 14: return (cls === 'mu4' && r >= 3) ? 1 : v;                     // mu4/5 r>=3 -> 1
    case 15: return (cls === 'mu3' && r === 1) ? parp(s) : v;              // mu3 r=1 -> parp
    case 16: return (cls === 'mu3' && r === 2) ? parp(s) : v;              // mu3 r=2 -> parp
    case 17: return (cls === 'mu3' && r !== 1 && r !== 2) ? 1 : v;         // mu3 else -> 1
    case 18: return (cls === 'mu2' && r === 1) ? 1 : v;                    // mu2 r=1 -> 1
    case 19: return (cls === 'mu2' && r === 2) ? parp(s) : v;              // mu2 r=2 -> parp
    case 20: return (cls === 'mu2' && r >= 3) ? 1 : v;                     // mu2 r>=3 -> 1
    case 21: return (cls === 'mu2' && r === 0 && j2 === 1) ? parp(s) : v;  // mu2 r=0 j=1 -> parp
    case 22: {                                                            // mu2 r=0 j>=2 R=[3] -> parp
      if (cls === 'mu2' && r === 0 && j2 >= 2 && R2.length === 1 && R2[0] === 3) return parp(s);
      return v;
    }
    case 23: {                                                            // mu2 r=0 j>=2 non-R=[3] -> 1
      if (cls === 'mu2' && r === 0 && j2 >= 2) {
        const ex = (R2.length === 1 && R2[0] === 3);
        return ex ? v : 1;
      }
      return v;
    }
    case 24: {                                                            // extend R=[3] exception to R=[4]
      if (cls === 'mu2' && r === 0 && j2 >= 2) {
        const ex = (R2.length === 1 && (R2[0] === 3 || R2[0] === 4));
        return ex ? 1 : parp(s);
      }
      return v;
    }
    default: throw new Error('bad t');
  }
}
const rows = [];
for (let s = 10; s <= 28; s++) for (const X of partitions(s)) rows.push({ s, X, ev: H(s - 4, X, s - 10) });
let allDetected = true;
for (let t = 1; t <= 24; t++) {
  let bad = 0, first = '';
  for (const w of rows) {
    if (tampered(w.s, w.X, t) !== w.ev) { bad++; if (!first) first = 's=' + w.s + ' X=' + w.X.join(','); }
  }
  const ok = bad > 0;
  if (!ok) allDetected = false;
  console.log('TAMPER t=' + t + ' bad=' + bad + (ok ? ' DETECTED' : ' *** NOT DETECTED ***') + (first ? ' first=' + first : ''));
}
console.log('TAMPER_ALL=' + (allDetected ? 'PASS' : 'FAIL') + ' rows=' + rows.length + ' t=1..24');
