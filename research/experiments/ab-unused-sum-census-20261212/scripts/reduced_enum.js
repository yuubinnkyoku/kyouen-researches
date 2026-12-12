#!/usr/bin/env node
// reduced_enum.js — complete enumeration of column-full witnesses in the
// (2,2) box via the exact combinatorial reduction.
//
// Reduction (exact for B(2,2,m), q=4):
//   - 4 columns sit at the corners of a unit square; 3+1 and 4+0 quads are
//     never forbidden; 2+2 quads are forbidden iff pair sums collide
//     (excluded by distinctness); 2+1+1 quads need 3 collinear column feet
//     — impossible among square corners; 1+1+1+1 quads: coplanar iff
//     z_A+z_D = z_B+z_C (opposite corners), concyclic iff additionally
//     rectangle, which solves to exactly:
//       (h_A = h_B and h_C = h_D)  or  (h_A = h_C and h_B = h_D).
//   So a column-full witness is exactly: 4 height-triples with all 12 pair
//   sums distinct and
//       C1: (A∩B = ∅) or (C∩D = ∅)
//       C2: (A∩C = ∅) or (B∩D = ∅)
//   (height-set intersections; A,B,C,D are the four corner columns).
//
// This enumerates ALL such witnesses for a given m and reports, for every
// achievable unused-sum set: count, sum-of-heights parity histogram, and one
// example. Sound and complete (exhaustive over the reduced space).
//
// usage: node reduced_enum.js <m>
'use strict';
const m = +process.argv[2];
if (!(m >= 3)) { console.error('usage: node reduced_enum.js <m>'); process.exit(2); }
const W = 2 * m - 3;

// options: 3-subsets of [0,m-1]
const opts = [];
for (let z1 = 0; z1 < m; z1++)
  for (let z2 = z1 + 1; z2 < m; z2++)
    for (let z3 = z2 + 1; z3 < m; z3++)
      opts.push({ mask: (1 << z1) | (1 << z2) | (1 << z3), sums: [z1 + z2, z1 + z3, z2 + z3], zsum: z1 + z2 + z3 });
const n = opts.length;

// sum-used bitmasks (W <= 62 for m <= 32)
function sumBits(o) { let b = 0; for (const s of o.sums) b |= (1 << s); return b; }
const bits = opts.map(sumBits);

const results = new Map(); // key: sorted unused tuple -> {count, zsumOdd, zsumEven, example}
let total = 0;

function record(ia, ib, ic, id) {
  const used = bits[ia] | bits[ib] | bits[ic] | bits[id];
  const unused = [];
  for (let s = 1; s <= W; s++) if (!((used >>> s) & 1)) unused.push(s);
  if (unused.length !== W - 12) return; // must be column-full with distinct sums (guaranteed by pruning, but assert)
  const key = unused.join(',');
  const zsum = opts[ia].zsum + opts[ib].zsum + opts[ic].zsum + opts[id].zsum;
  let r = results.get(key);
  if (!r) { r = { count: 0, zsumOdd: 0, zsumEven: 0, example: [ia, ib, ic, id] }; results.set(key, r); }
  r.count++;
  if (zsum % 2) r.zsumOdd++; else r.zsumEven++;
  total++;
}

// enumerate with pruning: sums must be globally distinct
for (let ia = 0; ia < n; ia++) {
  const A = opts[ia];
  for (let ib = 0; ib < n; ib++) {
    if (bits[ib] & bits[ia]) continue;
    const B = opts[ib];
    const abShared = (A.mask & B.mask) !== 0;
    for (let ic = 0; ic < n; ic++) {
      if (bits[ic] & (bits[ia] | bits[ib])) continue;
      const C = opts[ic];
      // C1 first half check: if A∩B ≠ ∅ then C∩D must = ∅ (checked at D);
      // C2 first half: if A∩C ≠ ∅ then B∩D must = ∅ (checked at D)
      const acShared = (A.mask & C.mask) !== 0;
      for (let id = 0; id < n; id++) {
        if (bits[id] & (bits[ia] | bits[ib] | bits[ic])) continue;
        const D = opts[id];
        if (abShared && ((C.mask & D.mask) !== 0)) continue; // C1
        if (acShared && ((B.mask & D.mask) !== 0)) continue; // C2
        record(ia, ib, ic, id);
      }
    }
  }
}

// assemble output
const Wtot = W * (W + 1) / 2;
const out = [];
for (const [key, r] of results) {
  const unused = key.split(',').map(Number);
  const sumMod2 = unused.reduce((x, y) => x + y, 0) % 2;
  out.push({
    unused, count: r.count, zsumOdd: r.zsumOdd, zsumEven: r.zsumEven,
    unusedSumMod2: sumMod2, slackParityOK: sumMod2 === (Wtot % 2),
    exampleCols: r.example.map(i => opts[i].mask),
  });
}
out.sort((x, y) => y.count - x.count);
const allParityOK = out.every(o => o.slackParityOK);
console.log(JSON.stringify({
  m, W, slack: W - 12, options: n, totalWitnesses: total,
  distinctUnusedSets: out.length, allSlackParityOK: allParityOK,
  zsumParity: { allOdd: out.every(o => o.zsumEven === 0), allEven: out.every(o => o.zsumOdd === 0) },
  sets: out,
}, null, 1));
