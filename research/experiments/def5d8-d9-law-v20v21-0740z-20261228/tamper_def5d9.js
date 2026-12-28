'use strict';
// TAMPER battery (self-contained): single-branch mutations of the DEF5-D9
// claim, checked against engine values regenerated in-process (s=14..28).
// Each tampered claim MUST mismatch somewhere (bad>0): every branch is load-bearing.
const { H } = require('./engine.js');
const { def5d9claim: base } = require('./claims_def5d9.js');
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
    case 3: return (cls === 'm1' && Y[0] === 3) ? 1 : v;                          // m1 m=3 -> 1
    case 4: return (cls === 'm1' && Y[0] >= 4 && r === 0) ? 0 : v;               // m1 m>=4 r=0 -> 0
    case 5: return (cls === 'm1' && Y[0] >= 4 && r === 1) ? 1 : v;               // m1 m>=4 r=1 -> 1
    case 6: return (cls === 'm1' && Y[0] >= 4 && r === 2) ? 0 : v;               // m1 m>=4 r=2 -> 0
    case 7: return (cls === 'm1' && Y[0] >= 4 && r === 3) ? 1 : v;               // m1 m>=4 r=3 -> 1
    case 8: return (cls === 'm1' && Y[0] >= 4 && r >= 4) ? 0 : v;               // m1 m>=4 r>=4 -> 0
    case 9: return (cls === 'p2' && j2 === 2) ? 1 : v;                            // p2 j=2 -> 1
    case 10: return (cls === 'p2' && j2 >= 3 && r === 0) ? 0 : v;                // p2 j>=3 r=0 -> 0
    case 11: return (cls === 'p2' && j2 >= 3 && r === 1) ? 1 : v;                // p2 j>=3 r=1 -> 1
    case 12: return (cls === 'p2' && j2 >= 3 && r === 2) ? 1 : v;                // p2 j>=3 r=2 -> 1
    case 13: return (cls === 'p2' && j2 >= 3 && r === 3) ? 1 : v;                // p2 j>=3 r=3 -> 1
    case 14: return (cls === 'p2' && j2 >= 3 && r >= 4) ? 0 : v;                 // p2 j>=3 r>=4 -> 0
    case 15: return (cls === 'p3' && r === 3) ? 1 : v;                            // p3 r=3 -> 1
    case 16: return (cls === 'p3' && r !== 3) ? 0 : v;                            // p3 else -> 0
    case 17: return (cls === 'mu4' && r === 0 && mn2 === 4 && R2.every(y => y === 4)) ? 1 : v; // mu4 r=0 [4^k] -> 1
    case 18: return (cls === 'mu4' && r === 0 && mn2 === 4 && !R2.every(y => y === 4)) ? 1 : v; // mu4 r=0 mn=4 else -> 1
    case 19: return (cls === 'mu4' && r === 0 && mn2 >= 5) ? 0 : v;               // mu4 r=0 mn>=5 -> 0
    case 20: return (cls === 'mu4' && r === 1 && mn2 === 4) ? 1 : v;              // mu4 r=1 mn=4 -> 1
    case 21: return (cls === 'mu4' && r === 1 && mn2 >= 5) ? 1 : v;               // mu4 r=1 mn>=5 -> 1
    case 22: return (cls === 'mu4' && r === 2) ? 0 : v;                          // mu4 r=2 -> 0
    case 23: return (cls === 'mu4' && r === 3) ? 1 : v;                           // mu4 r=3 -> 1
    case 24: return (cls === 'mu4' && r >= 4) ? 0 : v;                            // mu4 r>=4 -> 0
    case 25: return (cls === 'mu3' && r === 0 && n3R === 1 && QR[QR.length - 1] === 4) ? 1 : v; // mu3 r=0 n3=1 minQ=4 -> 1
    case 26: return (cls === 'mu3' && r === 0 && n3R === 1 && QR[QR.length - 1] >= 5) ? 1 : v; // mu3 r=0 n3=1 minQ>=5 -> 1
    case 27: {                                                                    // mu3 r=0 Q=[4,4] -> 1
      if (cls === 'mu3' && r === 0 && n3R >= 2 && QR.length === 2 && QR[0] === 4 && QR[1] === 4) return 1;
      return v;
    }
    case 28: {                                                                    // mu3 r=0 Q=[5] -> 1
      if (cls === 'mu3' && r === 0 && n3R >= 2 && QR.length === 1 && QR[0] === 5) return 1;
      return v;
    }
    case 29: {                                                                    // mu3 r=0 n3>=2 else -> 0
      if (cls === 'mu3' && r === 0 && n3R >= 2) {
        const ex = (QR.length === 2 && QR[0] === 4 && QR[1] === 4) || (QR.length === 1 && QR[0] === 5);
        return ex ? v : 0;
      }
      return v;
    }
    case 30: return (cls === 'mu3' && r === 3) ? 1 : v;                           // mu3 r=3 -> 1
    case 31: return (cls === 'mu3' && r !== 0 && r !== 3) ? 0 : v;                // mu3 r=1,2,>=4 -> 0
    case 32: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 3) ? 0 : v;  // mu2 r=0 j=1 mn=3 -> 0
    case 33: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 4) ? 1 : v;  // mu2 r=0 j=1 mn=4 -> 1
    case 34: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 >= 5) ? 1 : v;   // mu2 r=0 j=1 mn>=5 -> 1
    case 35: return (cls === 'mu2' && r === 0 && j2 >= 2) ? 0 : v;                // mu2 r=0 j>=2 -> 0
    case 36: return (cls === 'mu2' && r === 1 && j2 === 1) ? 0 : v;               // mu2 r=1 j=1 -> 0
    case 37: {                                                                    // mu2 r=1 R=[4] -> 0
      if (cls === 'mu2' && r === 1 && j2 >= 2 && R2.length === 1 && R2[0] === 4) return 0;
      return v;
    }
    case 38: {                                                                    // mu2 r=1 R=[3,3] -> 0
      if (cls === 'mu2' && r === 1 && j2 >= 2 && R2.length === 2 && R2[0] === 3 && R2[1] === 3) return 0;
      return v;
    }
    case 39: {                                                                    // mu2 r=1 else par -> 1
      if (cls === 'mu2' && r === 1 && j2 >= 2) {
        const ex = (R2.length === 1 && R2[0] === 4) || (R2.length === 2 && R2[0] === 3 && R2[1] === 3);
        return ex ? v : 1;
      }
      return v;
    }
    case 40: return (cls === 'mu2' && r === 2) ? 1 : v;                          // mu2 r=2 par -> 1
    case 41: return (cls === 'mu2' && r === 3) ? 1 : v;                           // mu2 r=3 par -> 1
    case 42: return (cls === 'mu2' && r >= 4) ? 0 : v;                           // mu2 r>=4 -> 0
    case 43: {                                                                    // extend mu4 r=0 [4^k] to all mn=4
      if (cls === 'mu4' && r === 0 && mn2 === 4) return 0;
      return v;
    }
    case 44: {                                                                    // extend mu3 Q=[4,4]/Q=[5] exceptions to Q=[4]
      if (cls === 'mu3' && r === 0 && n3R >= 2 && QR.length === 1 && QR[0] === 4) return par(s);
      return v;
    }
    case 45: {                                                                    // extend mu2 r=1 R=[4] to R=[5]
      if (cls === 'mu2' && r === 1 && j2 >= 2 && R2.length === 1 && R2[0] === 5) return 1;
      return v;
    }
    case 46: {                                                                    // extend mu2 r=1 R=[3,3] to any R=[k,3]
      if (cls === 'mu2' && r === 1 && j2 >= 2 && R2.length === 2 && R2[1] === 3) return 1;
      return v;
    }
    case 47: {                                                                    // extend mu3 n3=1 min(Q)=4 to min(Q)=5
      if (cls === 'mu3' && r === 0 && n3R === 1 && QR[QR.length - 1] === 5) return par(s);
      return v;
    }
    default: throw new Error('bad t');
  }
}
const rows = [];
for (let s = 14; s <= 28; s++) for (const X of partitions(s)) rows.push({ s, X, ev: H(s - 5, X, s - 14) });
let allDetected = true;
for (let t = 1; t <= 47; t++) {
  let bad = 0, first = '';
  for (const w of rows) {
    if (tampered(w.s, w.X, t) !== w.ev) { bad++; if (!first) first = 's=' + w.s + ' X=' + w.X.join(','); }
  }
  const ok = bad > 0;
  if (!ok) allDetected = false;
  console.log('TAMPER t=' + t + ' bad=' + bad + (ok ? ' DETECTED' : ' *** NOT DETECTED ***') + (first ? ' first=' + first : ''));
}
console.log('TAMPER_ALL=' + (allDetected ? 'PASS' : 'FAIL') + ' rows=' + rows.length + ' t=1..47');
