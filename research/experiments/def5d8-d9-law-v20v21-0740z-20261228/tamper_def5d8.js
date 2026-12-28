'use strict';
// TAMPER battery (self-contained): single-branch mutations of the DEF5-D8
// claim, checked against engine values regenerated in-process (s=13..28).
// Each tampered claim MUST mismatch somewhere (bad>0): every branch is load-bearing.
const { H } = require('./engine.js');
const { def5d8claim: base } = require('./claims_def5d8.js');
const par = (s) => 2 * (1 - (s % 2));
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
    cls = mu >= 4 ? 'mu4' : 'mu' + mu;
  }
  const R2 = Y.filter(y => y !== 2);
  const j2 = Y.length - R2.length;
  const mn2 = R2.length ? R2[R2.length - 1] : 0;
  const n3R = R2.filter(y => y === 3).length;
  const QR = R2.filter(y => y !== 3);
  switch (t) {
    case 1: return cls === 'ones' ? 0 : v;                                        // ones -> 0
    case 2: return (cls === 'm1' && Y[0] === 2) ? 0 : v;                          // m1 m=2 -> 0
    case 3: return (cls === 'm1' && Y[0] !== 2 && r === 0) ? 1 : v;               // m1 r=0 -> 1
    case 4: return (cls === 'm1' && Y[0] !== 2 && r === 1) ? 0 : v;              // m1 r=1 -> 0
    case 5: return (cls === 'm1' && Y[0] !== 2 && r === 2) ? 1 : v;              // m1 r=2 -> 1
    case 6: return (cls === 'm1' && Y[0] !== 2 && r === 3) ? 0 : v;               // m1 r=3 -> 0
    case 7: return (cls === 'm1' && Y[0] !== 2 && r >= 4) ? 1 : v;                // m1 r>=4 -> 1
    case 8: return (cls === 'p2' && r === 0) ? 1 : v;                             // p2 r=0 -> 1
    case 9: return (cls === 'p2' && r === 3) ? 0 : v;                             // p2 r=3 -> 0
    case 10: return (cls === 'p2' && r !== 0 && r !== 3) ? 1 : v;                  // p2 else -> 1
    case 11: return (cls === 'p3' && r === 2) ? 1 : v;                            // p3 r=2 -> 1
    case 12: return (cls === 'p3' && r === 3) ? 0 : v;                            // p3 r=3 -> 0
    case 13: return (cls === 'p3' && r !== 2 && r !== 3) ? 1 : v;                  // p3 else -> 1
    case 14: return (cls === 'mu4' && r === 0 && mn2 === 4) ? 0 : v;               // mu4 r=0 mn=4 -> 0
    case 15: return (cls === 'mu4' && r === 0 && mn2 >= 5) ? 1 : v;               // mu4 r=0 mn>=5 -> 1
    case 16: return (cls === 'mu4' && r === 1) ? 0 : v;                           // mu4 r=1 -> 0
    case 17: return (cls === 'mu4' && r === 2) ? 1 : v;                           // mu4 r=2 -> 1
    case 18: return (cls === 'mu4' && r === 3) ? 0 : v;                           // mu4 r=3 -> 0
    case 19: return (cls === 'mu4' && r >= 4) ? 1 : v;                            // mu4 r>=4 -> 1
    case 20: return (cls === 'mu3' && r === 0 && n3R === 1) ? 0 : v;              // mu3 r=0 n3=1 -> 0
    case 21: {                                                                    // mu3 r=0 Q=[4] -> 0
      if (cls === 'mu3' && r === 0 && n3R >= 2 && QR.length === 1 && QR[0] === 4) return 0;
      return v;
    }
    case 22: return (cls === 'mu3' && r === 1) ? 1 : v;                           // mu3 r=1 -> 1
    case 23: return (cls === 'mu3' && r === 2) ? 1 : v;                           // mu3 r=2 -> 1
    case 24: return (cls === 'mu3' && r === 3) ? 0 : v;                           // mu3 r=3 -> 0
    case 25: return (cls === 'mu3' && r >= 4) ? 1 : v;                            // mu3 r>=4 -> 1
    case 26: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 >= 4) ? 0 : v;   // mu2 r=0 j=1 mn>=4 -> 0
    case 27: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 3) ? 1 : v;   // mu2 r=0 j=1 mn=3 -> 1
    case 28: return (cls === 'mu2' && r === 0 && j2 >= 2) ? 1 : v;                 // mu2 r=0 j>=2 -> 1
    case 29: return (cls === 'mu2' && r === 1 && j2 === 1) ? 1 : v;                // mu2 r=1 j=1 -> 1
    case 30: {                                                                    // mu2 r=1 R=[3] -> 1
      if (cls === 'mu2' && r === 1 && j2 >= 2 && R2.length === 1 && R2[0] === 3) return 1;
      return v;
    }
    case 31: {                                                                    // mu2 r=1 j>=2 non-R=[3] -> 1
      if (cls === 'mu2' && r === 1 && j2 >= 2) {
        const ex = (R2.length === 1 && R2[0] === 3);
        return ex ? v : 1;
      }
      return v;
    }
    case 32: return (cls === 'mu2' && r === 2) ? 1 : v;                            // mu2 r=2 -> 1
    case 33: return (cls === 'mu2' && r === 3) ? 0 : v;                           // mu2 r=3 -> 0
    case 34: return (cls === 'mu2' && r >= 4) ? 1 : v;                            // mu2 r>=4 -> 1
    case 35: {                                                                    // extend mu3 Q=[4] exception to Q=[5]
      if (cls === 'mu3' && r === 0 && n3R >= 2 && QR.length === 1 && (QR[0] === 4 || QR[0] === 5)) return 1;
      return v;
    }
    case 36: {                                                                    // extend mu2 r=1 R=[3] exception to any mn=3
      if (cls === 'mu2' && r === 1 && j2 >= 2 && mn2 === 3) return 0;
      return v;
    }
    case 37: {                                                                    // extend mu2 r=1 R=[3] exception to R=[5]
      if (cls === 'mu2' && r === 1 && j2 >= 2 && R2.length === 1 && (R2[0] === 3 || R2[0] === 5)) return 0;
      return v;
    }
    default: throw new Error('bad t');
  }
}
const rows = [];
for (let s = 13; s <= 28; s++) for (const X of partitions(s)) rows.push({ s, X, ev: H(s - 5, X, s - 13) });
let allDetected = true;
for (let t = 1; t <= 37; t++) {
  let bad = 0, first = '';
  for (const w of rows) {
    if (tampered(w.s, w.X, t) !== w.ev) { bad++; if (!first) first = 's=' + w.s + ' X=' + w.X.join(','); }
  }
  const ok = bad > 0;
  if (!ok) allDetected = false;
  console.log('TAMPER t=' + t + ' bad=' + bad + (ok ? ' DETECTED' : ' *** NOT DETECTED ***') + (first ? ' first=' + first : ''));
}
console.log('TAMPER_ALL=' + (allDetected ? 'PASS' : 'FAIL') + ' rows=' + rows.length + ' t=1..37');
