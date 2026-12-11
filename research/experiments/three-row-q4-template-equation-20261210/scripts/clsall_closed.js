#!/usr/bin/env node
// clsall_closed.js: closed form for the canonical span-s class count of the
// (3,3,3) family (three distinguishable rows, each a 3-subset of columns).
//
// Claim (universal, paper proof by inclusion-exclusion):
//   clsAll(s) = C(s+1,3)^3 - 2*C(s,3)^3 + C(s-1,3)^3
// Proof sketch: a canonical span-s class is an ordered triple (A,B,C) of
// 3-subsets of [0,s] whose union has min 0 and max s.
//   |union subset of [0,s]|            = C(s+1,3)^3
//   minus |min >= 1| (union in [1,s])  = C(s,3)^3
//   minus |max <= s-1| (union in [0,s-1]) = C(s,3)^3
//   plus |both| (union in [1,s-1])     = C(s-1,3)^3
// This script machine-checks the identity against every measured clsAll
// value (stream m=13..16 SPANB rows, s=2..15) and prints predictions.
'use strict';

const C3 = (n) => (n < 3 ? 0 : (n * (n - 1) * (n - 2)) / 6);
const clsAllClosed = (s) => C3(s + 1) ** 3 - 2 * C3(s) ** 3 + C3(s - 1) ** 3;

// measured clsAll(s) from published/stream SPANB rows (s = 2..15)
const MEASURED = {
  2: 1, 3: 62, 4: 873, 5: 6064, 6: 27875, 7: 97866, 8: 284347,
  9: 718208, 10: 1628829, 11: 3391750, 12: 6589781, 13: 12089232,
  14: 21132943, 15: 35451794,
};
// optional extra measured points passed as argv: "s=value" pairs
for (const a of process.argv.slice(2)) {
  const m = /^(\d+)=(\d+)$/.exec(a);
  if (m) MEASURED[Number(m[1])] = Number(m[2]);
}

let viol = 0;
console.log('== CLSALL-CLOSED: clsAll(s) = C(s+1,3)^3 - 2C(s,3)^3 + C(s-1,3)^3');
for (const s of Object.keys(MEASURED).map(Number).sort((a, b) => a - b)) {
  const pred = clsAllClosed(s);
  const act = MEASURED[s];
  const ok = pred === act;
  if (!ok) viol++;
  console.log(`  s=${s}: closed=${pred} measured=${act} ${ok ? 'OK' : 'MISMATCH'}`);
}
console.log(`  predictions: s=15 -> ${clsAllClosed(15)}, s=16 -> ${clsAllClosed(16)}, s=20 -> ${clsAllClosed(20)}`);
console.log(viol === 0 ? 'CLSALL-CLOSED ALL PASS' : `CLSALL-CLOSED FAIL (${viol} violations)`);

// --- staircase cross-check: comps(m) reconstructed from the B_c(s) table ---
// B_c(s) table s=2..14 (stream m=15 SPANB, mIndepViol=0 vs m=12/13/14) and
// comps(15) from the same run's STREAM333 row. Independent of the counter's
// internal stairOk check (which lives inside counter333_stream.js).
const B = [
  [0, 400, 2444, 2676, 5210, 5090, 15270, 24952, 17180, 23894, 20532, 40236, 35388],
  [8, 736, 3658, 6512, 12108, 17760, 43076, 66876, 64832, 90876, 86804, 153292, 158300],
  [20, 782, 3558, 8866, 18262, 34750, 68414, 113938, 146034, 214178, 259822, 412110, 476322],
  [6, 84, 558, 1824, 4614, 10116, 18762, 33432, 53046, 84168, 121290, 177876, 241086],
];
const COMPS15 = [761588, 2481094, 5409216, 2042454];
console.log('\n== STAIR15: comps(15) = sum_{s=2..14} (15-s) * B_c(s)');
let sviol = 0;
for (let c = 0; c < 4; c++) {
  let sum = 0;
  for (let i = 0; i < 13; i++) sum += (15 - (i + 2)) * B[c][i];
  const ok = sum === COMPS15[c];
  if (!ok) sviol++;
  console.log(`  comp${c}(15): stair=${sum} stream=${COMPS15[c]} ${ok ? 'OK' : 'MISMATCH'}`);
}
console.log(sviol === 0 ? 'STAIR15 ALL PASS' : `STAIR15 FAIL (${sviol})`);

// --- STAIR16: same cross-check at m=16 with the extended table (s=2..15) ---
const B15 = [54408, 217868, 640278, 334236]; // B_c(15), stream m=16 SPANB
const COMPS16 = [1009268, 3403800, 7806550, 3123552];
const Bfull = [
  B[0].concat([B15[0]]), B[1].concat([B15[1]]),
  B[2].concat([B15[2]]), B[3].concat([B15[3]]),
];
console.log('\n== STAIR16: comps(16) = sum_{s=2..15} (16-s) * B_c(s)');
let sviol16 = 0;
for (let c = 0; c < 4; c++) {
  let sum = 0;
  for (let i = 0; i < 14; i++) sum += (16 - (i + 2)) * Bfull[c][i];
  const ok = sum === COMPS16[c];
  if (!ok) sviol16++;
  console.log(`  comp${c}(16): stair=${sum} stream=${COMPS16[c]} ${ok ? 'OK' : 'MISMATCH'}`);
}
console.log(sviol16 === 0 ? 'STAIR16 ALL PASS' : `STAIR16 FAIL (${sviol16})`);
process.exit(viol === 0 && sviol === 0 && sviol16 === 0 ? 0 : 1);
