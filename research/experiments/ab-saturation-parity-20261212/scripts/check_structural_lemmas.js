// check_structural_lemmas.js — machine verification of the quad classification
// lemmas used by the engine (see kit README for the paper proofs).
//
// L1 (2+2 characterization): for two distinct columns at horizontal distance d
//     and heights a1<a2, b1<b2, the 2+2 quad is concyclic (hence forbidden)
//     iff a1+a2 = b1+b2.  (Equal-difference configurations form a non-cyclic
//     parallelogram unless the sums also match, i.e. a rectangle.)
//     Verified by exhaustive predicate testing against the independent
//     3D predicates forbidden4 / forbidden4_rat.
//
// L2 (2+1+1 coplanarity factorization): with two stones (z1,z2) in column c1
//     and single stones in distinct columns c2,c3, the 4-point coplanarity
//     determinant factors as +-(z2-z1)*Delta(feet), so coplanarity requires
//     the three feet to be collinear (z2!=z1). Hence non-wall 2+1+1 quads
//     are never forbidden.  Verified by exhaustive small-box enumeration.
//
// L3 (3+1): three stones on a vertical line + one stone in another column is
//     never forbidden.  Verified by exhaustive small-box enumeration.
'use strict';
const { forbidden4, forbidden4_rat, dsq3 } = require('./ablib.js');

let bad = 0, checked = 0;

// ---- L1: exhaustive 2+2 test over a 2x2 foot box, all height pairs ----
{
  const feet = [[0, 0], [0, 1], [1, 0], [1, 1]];
  for (const f1 of feet) for (const f2 of feet) {
    if (f1 === f2) continue;
    for (let a1 = 0; a1 < 6; a1++) for (let a2 = a1 + 1; a2 < 7; a2++)
      for (let b1 = 0; b1 < 6; b1++) for (let b2 = b1 + 1; b2 < 7; b2++) {
        const P = [[f1[0], f1[1], a1], [f1[0], f1[1], a2], [f2[0], f2[1], b1], [f2[0], f2[1], b2]];
        const p = forbidden4(...P), r = forbidden4_rat(...P);
        const byLemma = (a1 + a2 === b1 + b2);
        checked++;
        if (p !== byLemma || r !== byLemma || p !== r) {
          bad++;
          if (bad <= 5) console.log('L1 VIOLATION', JSON.stringify({ f1, f2, a1, a2, b1, b2, p, r, byLemma }));
        }
      }
  }
  console.log(`L1 (2+2 iff equal pair sums): checked=${checked} bad=${bad}`);
}

// ---- L2: exhaustive 2+1+1 over a 3x3 foot box, small heights ----
{
  const feet = [];
  for (let x = 0; x < 3; x++) for (let y = 0; y < 3; y++) feet.push([x, y]);
  let c2 = 0, b2n = 0;
  for (const f1 of feet) for (const f2 of feet) for (const f3 of feet) {
    if (f1 === f2 || f1 === f3 || f2 === f3) continue;
    // feet collinear?
    const cross = (f2[0]-f1[0])*(f3[1]-f1[1]) - (f2[1]-f1[1])*(f3[0]-f1[0]);
    if (cross === 0) continue; // wall case: forbidden quads possible there
    for (let z1 = 0; z1 < 4; z1++) for (let z2 = z1+1; z2 < 5; z2++)
      for (let y1 = 0; y1 < 5; y1++) for (let y2 = 0; y2 < 5; y2++) {
        const P = [[f1[0], f1[1], z1], [f1[0], f1[1], z2], [f2[0], f2[1], y1], [f3[0], f3[1], y2]];
        c2++;
        if (forbidden4(...P) || forbidden4_rat(...P)) { b2n++; if (b2n <= 5) console.log('L2 VIOLATION', JSON.stringify({ f1, f2, f3, z1, z2, y1, y2 })); }
      }
  }
  console.log(`L2 (non-wall 2+1+1 never forbidden): checked=${c2} bad=${b2n}`);
}

// ---- L3: exhaustive 3+1 over a 3x3 foot box, small heights ----
{
  const feet = [];
  for (let x = 0; x < 3; x++) for (let y = 0; y < 3; y++) feet.push([x, y]);
  let c3 = 0, b3n = 0;
  for (const f1 of feet) for (const f2 of feet) {
    if (f1 === f2) continue;
    for (let z1 = 0; z1 < 5; z1++) for (let z2 = z1+1; z2 < 6; z2++) for (let z3 = z2+1; z3 < 7; z3++)
      for (let y = 0; y < 7; y++) {
        const P = [[f1[0], f1[1], z1], [f1[0], f1[1], z2], [f1[0], f1[1], z3], [f2[0], f2[1], y]];
        c3++;
        if (forbidden4(...P) || forbidden4_rat(...P)) { b3n++; if (b3n <= 5) console.log('L3 VIOLATION', JSON.stringify({ f1, f2, z1, z2, z3, y })); }
      }
  }
  console.log(`L3 (3+1 never forbidden): checked=${c3} bad=${b3n}`);
}

console.log(bad + b2n + b3n === 0 ? 'ALL STRUCTURAL LEMMA CHECKS PASS' : 'FAILURES PRESENT');
process.exit(bad + b2n + b3n === 0 ? 0 : 1);
