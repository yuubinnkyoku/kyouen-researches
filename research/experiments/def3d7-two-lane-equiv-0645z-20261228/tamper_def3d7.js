'use strict';
// TAMPER battery (self-contained): 28 single-branch mutations of the DEF3-D7
// claim, checked against engine values regenerated in-process (s=10..24).
// Each tampered claim MUST mismatch somewhere (bad>0): the law is not
// vacuous and every branch is load-bearing.
const { H } = require('./engine.js');
const { def3d7claim: base } = require('./claims_def3d7.js');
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
  }
  const R2 = Y.filter(y => y !== 2);
  const j2 = Y.length - R2.length;
  const mn2 = R2.length ? R2[R2.length - 1] : 0;
  const Rk = R2.join(',');
  switch (t) {
    case 1: return cls === 'ones' ? par(s) : v;                          // ones 0->par
    case 2: return cls === 'ones' ? 1 : v;                                // ones 0->1
    case 3: return (cls === 'm1' && r === 0) ? 0 : v;                     // m1 r=0 1->0
    case 4: return (cls === 'm1' && r === 1) ? 1 : v;                     // m1 r=1 0->1
    case 5: return (cls === 'm1' && r === 2) ? 0 : v;                     // m1 r=2 1->0
    case 6: return (cls === 'm1' && Y[0] === 3) ? par(s) : v;            // m1 m=3 1->par
    case 7: return (cls === 'm1' && r >= 3 && Y[0] !== 3) ? 1 : v;       // m1 default par->1
    case 8: return (cls === 'p2' && Y.length === 2) ? par(s) : v;        // p2 j=2 1->par
    case 9: return (cls === 'p2' && r <= 2) ? par(s) : v;                // p2 r<=2 1->par
    case 10: return (cls === 'p2' && r >= 3 && Y.length !== 2) ? 1 : v;  // p2 default par->1
    case 11: return (cls === 'p3' && r === 0) ? par(s) : v;               // p3 r=0 0->par
    case 12: return (cls === 'p3' && r === 2) ? par(s) : v;               // p3 r=2 1->par
    case 13: return (cls === 'p3' && r !== 0 && r !== 2) ? 1 : v;        // p3 default par->1
    case 14: return (cls === 'mu5' && r === 0) ? 0 : v;                   // mu5 r=0 1->0
    case 15: return (cls === 'mu5' && r === 1) ? 1 : v;                   // mu5 r=1 0->1
    case 16: return (cls === 'mu5' && r === 2) ? 0 : v;                   // mu5 r=2 1->0
    case 17: return (cls === 'mu5' && r >= 3) ? 1 : v;                    // mu5 default par->1
    case 18: return (cls === 'mu4' && r === 0) ? 0 : v;                   // mu4 r=0 1->0
    case 19: return (cls === 'mu4' && r >= 3) ? 1 : v;                    // mu4 default par->1
    case 20: return (cls === 'mu3' && r === 2) ? par(s) : v;              // mu3 r=2 1->par
    case 21: return (cls === 'mu3' && r !== 2) ? 1 : v;                  // mu3 default par->1
    case 22: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 === 3) ? 0 : v;   // mu2 r=0 j=1 mn=3 par->0
    case 23: return (cls === 'mu2' && r === 0 && j2 === 1 && mn2 >= 4) ? par(s) : v; // mu2 r=0 j=1 mn>=4 0->par
    case 24: return (cls === 'mu2' && r === 0 && j2 >= 2 && (Rk === '3,3' || Rk === '4')) ? 1 : v; // tight 2->1
    case 25: return (cls === 'mu2' && r === 0 && j2 >= 2 && Rk !== '3,3' && Rk !== '4') ? par(s) : v; // default 1->par
    case 26: return (cls === 'mu2' && (r === 1 || r === 2)) ? par(s) : v; // mu2 r in {1,2} 1->par
    case 27: return (cls === 'mu2' && r >= 3) ? 1 : v;                    // mu2 r>=3 par->1
    case 28: return parp(s) === 0 && v === 0 ? 2 : (parp(s) === 2 && v === 2 ? 0 : v); // global par->parp on 0/2
  }
  return v;
}
function main() {
  const fams = [];
  for (let s = 10; s <= 24; s++) for (const X of partitions(s)) fams.push([s, X]);
  const vals = fams.map(([s, X]) => H(s - 3, X, s - 10));
  let allRejected = true;
  for (let t = 1; t <= 28; t++) {
    let bad = 0, first = null;
    for (let i = 0; i < fams.length; i++) {
      const [s, X] = fams[i];
      if (tampered(s, X, t) !== vals[i]) { bad++; if (!first) first = s + ':' + X.join(','); }
    }
    console.log('TAMPER ' + t + ': bad=' + bad + (bad > 0 ? ' (rejected, first mismatch ' + first + ')' : ' (NOT DETECTED!)'));
    if (bad === 0) allRejected = false;
  }
  console.log(allRejected ? 'TAMPER_ALL_REJECTED 28/28' : 'TAMPER_FAILURE');
}
main();
