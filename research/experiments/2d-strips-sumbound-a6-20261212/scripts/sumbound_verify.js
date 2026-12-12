// sumbound_verify.js — machine verification of Lemma S (pair-sum pigeonhole)
// for the 2D strip capacity cap(a,b) of the q=4 curve game.
//
// Lemma S (paper): in a valid set (no 4 concyclic / 4 collinear) on a x b:
//  (R) each column holds <= min(3,b) points (4 in a column = 4 collinear).
//  (E) any two columns each holding >=2 points: their pair sums cannot coincide
//      (2+2 split with z1+z2 = z3+z4 <=> concyclic; 2+2 collinear impossible).
//      All pair sums lie in [1, 2b-3] (z1<z2 => z1+z2 >= 1, <= (b-2)+(b-1)).
//      => sum over columns of C(k_x,2) <= 2b-3.
//  Minimizing sum C(k_x,2) at T points over a columns with k_x <= min(3,b):
//      T<=a: 0 ; a<T<=2a: T-a ; 2a<T<=3a: 2T-3a.
//  Closed form (min(a,b) >= 2):
//      cap(a,b) <= B(a,b) = min(3a, 3b, a+2b-3, b+2a-3,
//                               floor((3a+2b-3)/2), floor((3b+2a-3)/2))
//  (a=1 or b=1 rows are exact: cap(1,b)=min(b,3).)
//
// This script verifies, against the PUBLISHED engines' ground truth:
//  A. equivalence (E) on several boards: every forbidden quad with a 2+2
//     column split has equal pair sums and is concyclic (not collinear);
//     every 2+2 combo with equal pair sums appears in the engine's quad list.
//  B. B(a,b) >= cap for all 38 published exact values (else the lemma is
//     falsified); reports tight cases and improvements over the old bound
//     3*min(a,b) (Lemma R).
//  C. prints the key corollaries.
'use strict';
const { genQuads2d } = require('./twod_capacity3.js');

// ---- A. equivalence check -------------------------------------------------
function equivCheck(a, b) {
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const qset = new Set(quads.map(q => q.join(',')));
  let bad = 0, two2 = 0, two2eq = 0, eqNotQuad = 0, quadNotEq = 0, two2col = 0;
  // every forbidden quad with 2+2 split
  for (const [i, j, k, l] of quads) {
    const cols = [Math.floor(i / b), Math.floor(j / b), Math.floor(k / b), Math.floor(l / b)];
    const cnt = new Map();
    for (const c of cols) cnt.set(c, (cnt.get(c) || 0) + 1);
    const sizes = [...cnt.values()].sort((x, y) => y - x);
    if (sizes[0] === 2 && sizes.length === 2) {
      two2++;
      // pair sums
      const byCol = new Map();
      for (const p of [i, j, k, l]) {
        const c = Math.floor(p / b);
        if (!byCol.has(c)) byCol.set(c, []);
        byCol.get(c).push(p % b);
      }
      const [cA, cB] = [...byCol.keys()];
      const [z1, z2] = byCol.get(cA), [z3, z4] = byCol.get(cB);
      const sA = z1 + z2, sB = z3 + z4;
      if (sA === sB) two2eq++; else quadNotEq++;
      // collinear check for 2+2 (should be impossible)
      const P = [[cA, z1], [cA, z2], [cB, z3], [cB, z4]];
      const ux = P[1][0] - P[0][0], uy = P[1][1] - P[0][1];
      const cr = (q) => ux * (q[1] - P[0][1]) - uy * (q[0] - P[0][0]);
      if (cr(P[2]) === 0 && cr(P[3]) === 0) two2col++;
    }
  }
  // every equal-sum 2+2 combo must be a forbidden quad
  for (let x1 = 0; x1 < a; x1++) for (let x2 = x1 + 1; x2 < a; x2++) {
    for (let z1 = 0; z1 < b; z1++) for (let z2 = z1 + 1; z2 < b; z2++) {
      const sA = z1 + z2;
      for (let z3 = 0; z3 < b; z3++) for (let z4 = z3 + 1; z4 < b; z4++) {
        if (z3 + z4 !== sA) continue;
        const quad = [x1 * b + z1, x1 * b + z2, x2 * b + z3, x2 * b + z4].sort((p, q) => p - q);
        if (!qset.has(quad.join(','))) { eqNotQuad++; if (eqNotQuad <= 3) console.log('  EQ-NOT-QUAD', a, b, quad); }
      }
    }
  }
  if (quadNotEq || eqNotQuad || two2col) bad++;
  return { a, b, nCol, nCirc, two2, two2eq, quadNotEq, eqNotQuad, two2col, bad };
}

// ---- B. bound vs published values -----------------------------------------
function B(a, b) {
  return Math.min(3 * a, 3 * b, a + 2 * b - 3, b + 2 * a - 3,
    Math.floor((3 * a + 2 * b - 3) / 2), Math.floor((3 * b + 2 * a - 3) / 2));
}
const published = [
  [1, 1, 1], [1, 2, 2], [1, 3, 3], [1, 4, 3],
  [2, 2, 3], [2, 3, 4], [2, 4, 5], [2, 5, 6], [2, 6, 6], [2, 7, 6], [2, 8, 6], [2, 9, 6], [2, 10, 6], [2, 12, 6],
  [3, 3, 5], [3, 4, 6], [3, 5, 7], [3, 6, 8], [3, 7, 9], [3, 8, 9],
  [4, 4, 7], [4, 5, 9], [4, 6, 9], [4, 7, 10],
  [5, 5, 9], [5, 6, 10], [6, 6, 11],
  // K2156 exact values
  [4, 8, 11], [4, 9, 12], [5, 7, 11], [5, 8, 12], [5, 9, 13], [5, 10, 14], [5, 11, 14], [5, 12, 15],
  [6, 7, 13], [6, 8, 13], [7, 7, 14],
];

function main() {
  console.log('== A. 2+2 <=> equal pair sums, cross-checked against genQuads2d ==');
  let badA = 0;
  for (const [a, b] of [[2, 5], [3, 7], [4, 9], [5, 12], [6, 9], [7, 7]]) {
    const r = equivCheck(a, b);
    console.log(`(${a},${b}): quads nCol=${r.nCol} nCirc=${r.nCirc} | 2+2 quads=${r.two2} (all equal-sum: ${r.two2eq === r.two2}, collinear: ${r.two2col}) | equal-sum combos not in quads: ${r.eqNotQuad} | 2+2 quads with unequal sums: ${r.quadNotEq}`);
    badA += r.bad;
  }
  console.log(`A: ${badA === 0 ? 'ALL OK' : 'BAD=' + badA}`);

  console.log('\n== B. bound vs published exact values ==');
  let viol = 0, tight = 0, improved = 0;
  for (const [a, b, cap] of published) {
    if (a === 1 || b === 1) {
      const ex = Math.min(a, b, 3) === cap || Math.min(Math.max(a, b), 3) === cap;
      console.log(`(${a},${b}): cap=${cap} a=1-row exact: ${ex ? 'OK' : 'BAD'}`);
      if (!ex) viol++;
      continue;
    }
    const bb = B(a, b), old = 3 * Math.min(a, b);
    if (bb < cap) { viol++; console.log(`(${a},${b}): VIOLATION cap=${cap} > B=${bb}`); }
    if (bb === cap) tight++;
    if (bb < old) improved++;
  }
  console.log(`B: violations=${viol} tight=${tight} improvedOver3min=${improved} of ${published.length}`);

  console.log('\n== C. corollaries ==');
  console.log(`(6,9): B=${B(6, 9)} (old 3min=18) -> cap(6,9) in [14,${B(6, 9)}]`);
  console.log(`(6,10): B=${B(6, 10)} -> cap(6,10) <= ${B(6, 10)} < 18 => position(6) >= 11`);
  for (const b of [11, 12, 13, 14]) console.log(`(6,${b}): B=${B(6, b)} ${B(6, b) >= 18 ? '(18 allowed)' : '(18 IMPOSSIBLE)'}`);
  console.log(`diagonal: cap(a,a) <= floor((5a-3)/2): a=6:${B(6, 6)} a=7:${B(7, 7)} a=8:${B(8, 8)} a=9:${B(9, 9)} a=10:${B(10, 10)} a=11:${B(11, 11)} a=12:${B(12, 12)}`);
  console.log(`position(a) >= ceil((3a+3)/2): a=6:11 a=7:12 a=8:14 a=9:15 a=10:17`);
  process.exit(viol || badA ? 1 : 0);
}
main();
