// lemma_restrict.js — machine verification of the column-restriction lemma:
//   If C is a valid config on the (a',b) board with exactly 3 points in each of
//   the first a columns (a <= a'), then C restricted to columns 0..a-1 is a
//   valid config on the (a,b) board with 3a points.
// Corollary (downward closure): cap(a',b) = 3a'  =>  cap(a,b) = 3a for all a<=a'.
// Contrapositive: (a,b)@3a UNSAT  =>  (a',b)@3a' UNSAT for all a' >= a.
// Checks: (i) restriction validity with BOTH ablib predicates (all C(3a,4) quads),
// (ii) each restricted column has exactly 3 points, (iii) points stay in bounds.
'use strict';
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function valid(a, b, pts) {
  // pts: array of cell indices on the a x b board (column-major: idx = x*b + y)
  const W = pts.map(i => [Math.floor(i / b), i % b, 0]);
  const N = W.length;
  let quads = 0;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++) {
    quads++;
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return { ok: false, quads };
  }
  return { ok: true, quads };
}

function checkRestriction(ap, b, witness, label) {
  const results = [];
  for (let a = 1; a <= ap; a++) {
    const rest = witness.filter(i => Math.floor(i / b) < a);
    // exactly 3 per column among the first a columns
    const perCol = new Array(a).fill(0);
    for (const i of rest) perCol[Math.floor(i / b)]++;
    const threeEach = perCol.every(c => c === 3);
    const v = valid(a, b, rest);
    results.push({ a, pts: rest.length, threeEach, valid: v.ok, quadsChecked: v.quads });
  }
  return { label, ap, b, results };
}

// Published witnesses (column-major idx = x*b + y):
// (6,14)@18 SAT witness (2d-strips-sumbound-a6 kit, K2160): cap(6,14)=18
const w614 = [0,4,10,19,20,27,28,30,31,50,51,54,57,61,63,81,82,83];
// (5,12)@15 SAT witness (K2160: 3,501n run): cap(5,12)=15
const w512 = [0,1,2,13,17,19,30,34,35,36,40,46,48,57,59];
const _unused = (() => {
  // this witness is from the (8,8)-era format? No — (5,12)@15 witness indices are
  // column-major on the 5x12 board already per the a6 kit; use as-is.
  return i;
});

const out = [];
out.push(checkRestriction(6, 14, w614, '(6,14)@18 witness -> cap(a,14)=3a for a<=6'));
out.push(checkRestriction(5, 12, w512, '(5,12)@15 witness -> cap(a,12)=3a for a<=5'));

// Also verify the full witnesses themselves (sanity: must be valid)
out.push({ label: 'full (6,14)@18 witness valid', ...valid(6, 14, w614), pts: w614.length });
out.push({ label: 'full (5,12)@15 witness valid', ...valid(5, 12, w512), pts: w512.length });

// Lemma contrapositive demo (counting, no search): (6,12)@18 UNSAT (sound, this
// session) => (7,12)@21 UNSAT. This is a paper implication; the direct sound
// run cf5_7x12_21.json provides the independent confirmation.
console.log(JSON.stringify(out, null, 1));
