'use strict';
// TAMPER battery (self-contained): single-branch mutations of the DEF4-D7
// claim, checked against engine values regenerated in-process (s=11..28).
// Each tampered claim MUST mismatch somewhere (bad>0): every branch is load-bearing.
const { H } = require('./engine.js');
const { def4d7claim: base } = require('./claims_def4d7.js');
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
    cls = 'mu' + (mu >= 4 ? 4 : mu); // mu4/mu5 unified in D7 law
    if (mu === 3) cls = 'mu3';
  }
  const R2 = Y.filter(y => y !== 2);
  const j2 = Y.length - R2.length;
  const mn2 = R2.length ? R2[R2.length - 1] : 0;
  switch (t) {
    case 1: return cls === 'ones' ? parp(s) : v;                          // ones -> parp
    case 2: return cls === 'ones' ? 1 : v;                                // ones -> 1
    case 3: return (cls === 'm1' && Y[0] === 3) ? parp(s) : v;            // m1 m=3 -> parp
    case 4: return (cls === 'm1' && Y[0] === 3) ? 0 : v;                  // m1 m=3 -> 0
    case 5: return (cls === 'm1' && Y[0] !== 3 && r === 0) ? 0 : v;        // m1 r=0 -> 0
    case 6: return (cls === 'm1' && Y[0] !== 3 && r === 1) ? 1 : v;        // m1 r=1 -> 1
    case 7: return (cls === 'm1' && Y[0] !== 3 && r === 2) ? 0 : v;        // m1 r=2 -> 0
    case 8: return (cls === 'm1' && Y[0] !== 3 && r >= 3) ? 1 : v;         // m1 r>=3 -> 1
    case 9: return (cls === 'p2' && Y.length === 2) ? parp(s) : v;         // p2 j=2 -> parp
    case 10: return (cls === 'p2' && Y.length >= 3 && r <= 2) ? parp(s) : v; // p2 j>=3 r<=2 -> parp
    case 11: return (cls === 'p2' && Y.length >= 3 && r >= 3) ? 1 : v;     // p2 j>=3 r>=3 -> 1
    case 12: return (cls === 'p3' && r === 0) ? parp(s) : v;              // p3 r=0 -> parp
    case 13: return (cls === 'p3' && r === 2) ? parp(s) : v;              // p3 r=2 -> parp
    case 14: return (cls === 'p3' && r !== 0 && r !== 2) ? 1 : v;         // p3 else -> 1
    case 15: return (cls === 'mu4' && r === 0) ? 0 : v;                    // mu4/5 r=0 -> 0
    case 16: return (cls === 'mu4' && r === 1) ? 1 : v;                    // mu4/5 r=1 -> 1
    case 17: return (cls === 'mu4' && r === 2) ? 0 : v;                    // mu4/5 r=2 -> 0
    case 18: return (cls === 'mu4' && r >= 3) ? 1 : v;                     // mu4/5 r>=3 -> 1
    case 19: return (cls === 'mu3' && r === 2) ? parp(s) : v;              // mu3 r=2 -> parp
    case 20: return (cls === 'mu3' && r !== 2) ? 1 : v;                   // mu3 else -> 1
    case 21: return (cls === 'mu2' && (r === 1 || r === 2)) ? parp(s) : v; // mu2 r{1,2} -> parp
    case 22: return (cls === 'mu2' && r >= 3) ? 1 : v;                    // mu2 r>=3 -> 1
    case 23: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 3 && s % 2 === 1) ? 0 : v; // j=1 2-layer -> 0
    case 24: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 3) ? 2 : v; // j=1 drop s-odd gate
    case 25: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 >= 4 && s % 2 === 1) ? 2 : v; // j=1 mn>=4 -> 2
    case 26: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 !== 3) ? 1 : v; // j=1 else -> 1
    case 27: {                                                            // j>=2 tight -> 1
      if (cls === 'mu2' && r === 0 && j2 >= 2) {
        const tight = (R2.length === 1 && R2[0] === 4) || (R2.length === 2 && R2[0] === 3 && R2[1] === 3);
        return tight ? 1 : v;
      }
      return v;
    }
    case 28: {                                                            // j>=2 non-tight -> 0
      if (cls === 'mu2' && r === 0 && j2 >= 2) {
        const tight = (R2.length === 1 && R2[0] === 4) || (R2.length === 2 && R2[0] === 3 && R2[1] === 3);
        return tight ? v : 0;
      }
      return v;
    }
    case 29: {                                                            // extend tight to R=[5]
      if (cls === 'mu2' && r === 0 && j2 >= 2) {
        const tight = (R2.length === 1 && R2[0] === 5) || (R2.length === 1 && R2[0] === 4) || (R2.length === 2 && R2[0] === 3 && R2[1] === 3);
        return tight ? 0 : 1;
      }
      return v;
    }
    default: throw new Error('bad t');
  }
}
const rows = [];
for (let s = 11; s <= 28; s++) for (const X of partitions(s)) rows.push({ s, X, ev: H(s - 4, X, s - 11) });
let allDetected = true;
for (let t = 1; t <= 29; t++) {
  let bad = 0, first = '';
  for (const w of rows) {
    if (tampered(w.s, w.X, t) !== w.ev) { bad++; if (!first) first = 's=' + w.s + ' X=' + w.X.join(','); }
  }
  const ok = bad > 0;
  if (!ok) allDetected = false;
  console.log('TAMPER t=' + t + ' bad=' + bad + (ok ? ' DETECTED' : ' *** NOT DETECTED ***') + (first ? ' first=' + first : ''));
}
console.log('TAMPER_ALL=' + (allDetected ? 'PASS' : 'FAIL') + ' rows=' + rows.length + ' t=1..29');
