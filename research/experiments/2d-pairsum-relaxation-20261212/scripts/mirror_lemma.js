'use strict';
// mirror_lemma.js — NUMERICAL VERIFICATION of the 2+1+1 mirror-product
// collinearity lemma:
//   Points (c1,y),(c1,y'),(c2,z_a),(c3,z_b) on the a x b grid (z in [0,b-1]),
//   c1,c2,c3 pairwise distinct, y != y', are CONCYCLIC iff the three points
//     (c1, y*y' - c1*c1),
//     (c2, z_a*(s-z_a) - c2*c2),
//     (c3, z_b*(s-z_b) - c3*c3),   s = y + y',
//   are COLLINEAR in the (x,u) plane.
// (They can never be collinear as grid points: the line through the two
//  same-column points is vertical and misses other columns.)
// Verification: exhaustive over small boards + randomized larger boards,
// cross-checked against both published ablib predicates.
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function mirrorConcyclic(c1, y, yp, c2, za, c3, zb) {
  const s = y + yp;
  const P = [[c1, y * yp - c1 * c1], [c2, za * (s - za) - c2 * c2], [c3, zb * (s - zb) - c3 * c3]];
  // 3-point collinearity
  const area = (P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[2][0] - P[0][0]) * (P[1][1] - P[0][1]);
  return area === 0;
}

let checked = 0, agree = 0, disagree = 0;
const badCases = [];
function check(c1, y, yp, c2, za, c3, zb) {
  if (c1 === c2 || c1 === c3 || c2 === c3) return;
  if (y === yp) return;
  const pts = [[c1, y, 0], [c1, yp, 0], [c2, za, 0], [c3, zb, 0]];
  const ref = forbidden4(pts[0], pts[1], pts[2], pts[3]);
  const ref2 = forbidden4_rat(pts[0], pts[1], pts[2], pts[3]);
  if (ref !== ref2) { badCases.push({ type: 'predicate-mismatch', c1, y, yp, c2, za, c3, zb }); return; }
  const mir = mirrorConcyclic(c1, y, yp, c2, za, c3, zb);
  checked++;
  if (mir === ref) agree++;
  else { disagree++; if (badCases.length < 20) badCases.push({ type: 'lemma-mismatch', c1, y, yp, c2, za, c3, zb, ref, mir }); }
}

// Exhaustive small board: columns 0..4, z 0..6
for (let c1 = 0; c1 <= 4; c1++) for (let c2 = 0; c2 <= 4; c2++) for (let c3 = 0; c3 <= 4; c3++) {
  for (let y = 0; y <= 6; y++) for (let yp = 0; yp <= 6; yp++) for (let za = 0; za <= 6; za++) for (let zb = 0; zb <= 6; zb++) {
    check(c1, y, yp, c2, za, c3, zb);
  }
}
// Randomized larger: columns 0..30, z 0..40
let seed = 987654321;
function rnd() { seed = (1103515245 * seed + 12345) & 0x7fffffff; return seed; }
for (let t = 0; t < 200000; t++) {
  const c1 = rnd() % 31, c2 = rnd() % 31, c3 = rnd() % 31;
  const y = rnd() % 41, yp = rnd() % 41, za = rnd() % 41, zb = rnd() % 41;
  check(c1, y, yp, c2, za, c3, zb);
}
console.log(`checked=${checked} agree=${agree} disagree=${disagree}`);
if (badCases.length) console.log('BAD:', JSON.stringify(badCases.slice(0, 5), null, 1));
else console.log('MIRROR LEMMA VERIFIED (both predicates, exhaustive 5x7 board + 200k random 31x41 samples)');
