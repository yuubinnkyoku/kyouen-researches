// scan-cand.js - DD recurrence candidate scan for the fire census extension
// to j <= 1e8 (K2759 next-task 3, candidate route).
//
// eps(j) := frac(alpha* j + c0), epsj := eps(j)*j. Candidates: epsj < THRESH
// (THRESH = 3.0; the band theory puts all fires at epsj < gamma - d2/j +
// O(j^-2) < 0.9400001, and the DD full scan certified unconditionally that
// all fires with j <= 2e7 have epsj < 0.94 - so 3.0 carries a 3.2x slack).
//
// The recurrence runs in double-double (two_sum-based dd_add/dd_sub, ~106
// bit): e_{j+1} = frac(e_j + B) with B = frac(alpha*) = alpha* - 4 (exact in
// doubles: 4 is a power of two). Accumulated error: |ALPHA DD resid| ~1.3e-32
// per step + dd_add rounding ~1.3e-32 per step => |e error| <= 2.6e-32 * j;
// at j = 1e8 that is 2.6e-24, i.e. epsj error <= 2.6e-16. Threshold decisions
// are exact for all candidates (nearest candidate to the threshold is orders
// of magnitude away; the verifier recomputes epsj in 60 digits anyway).
//
// Regression: the 42 bandwin-0630z candidates (epsj < 2.5, j <= 2e7) must all
// be present; the recorded 60-digit epsj values of the far-branch list and
// the census events are re-checked by the Python verifier.
//
// Deterministic (no time/randomness in the scan itself). Usage:
//   node scan-cand.js 100000000
'use strict';

const ALPHA_HI = 4.383785948634059;
const ALPHA_LO = -2.4033680713446957e-16;
const C0_HI = 7.081159000130846;
const C0_LO = -3.6082509595467837e-16;
const B_HI = ALPHA_HI - 4;   // exact (subtracting 4, a power of two)
const B_LO = ALPHA_LO;

function two_sum(a, b) {
  const s = a + b;
  const v = s - a;
  const err = (a - (s - v)) + (b - v);
  return [s, err];
}
function dd_add(A, B) {
  const s1 = two_sum(A[0], B[0]);
  const s2 = two_sum(s1[1], B[1]);
  const s3 = two_sum(s2[0], A[1]);
  return two_sum(s1[0], s3[0]);
}
function dd_neg(A) { return [-A[0], -A[1]]; }
function dd_sub(A, B) { return dd_add(A, dd_neg(B)); }
const ONE_DD = [1, 0];

// bandwin-0630z mode-2 candidates (epsj < 2.5, j <= 2e7), 42 j values
const KNOWN42 = new Set([1, 2, 3, 4, 5, 6, 8, 13, 26, 39, 52, 65, 78, 91, 177,
  190, 276, 375, 560, 745, 930, 2509, 2694, 5013, 7517, 10021, 12525, 52404,
  54908, 57412, 117323, 182242, 247161, 961270, 1026189, 1091108, 1156027,
  2781506, 4406985, 7593024, 12404542, 15590581]);

function scan(J1, J0report) {
  const THRESH = 3.0;
  const B = [B_HI, B_LO];
  let e = dd_sub([C0_HI, C0_LO], [7, 0]);   // frac(c0) at j = 0
  const cands = [];   // [j, e_hi, e_lo, epsj]
  let nAll = 0;
  for (let j = 1; j <= J1; j++) {
    e = dd_add(e, B);
    if (e[0] >= 1) e = dd_sub(e, ONE_DD);
    if (e[0] * j < THRESH) {
      // full-DD epsj for the record
      const epsj = e[0] * j + e[1] * j;
      cands.push([j, e[0], e[1], epsj]);
      nAll++;
    }
  }
  const out = [];
  out.push(`J1=${J1} THRESH=${THRESH} candidates total: ${nAll}`);
  // regression: known 42 present?
  const found = new Set(cands.map(c => c[0]));
  const missing = [...KNOWN42].filter(j => !found.has(j));
  out.push(`regression: known42 present: ${missing.length === 0 ? 'ALL 42/42 PASS' : 'MISSING ' + JSON.stringify(missing)}`);
  const extra = cands.filter(c => c[0] <= 2e7 && !KNOWN42.has(c[0]));
  out.push(`extra candidates j<=2e7 (2.5 <= epsj < 3.0 expected): ${extra.length} ${JSON.stringify(extra.map(c => [c[0], +c[3].toFixed(9)]))}`);
  const newDom = cands.filter(c => c[0] > J0report);
  out.push(`new-domain candidates (j > ${J0report}): ${newDom.length}`);
  for (const c of newDom) {
    out.push(`CAND j=${c[0]} e_hi=${c[1].toPrecision(17)} e_lo=${c[2].toExponential(17)} epsj_dd=${c[3].toPrecision(17)}`);
  }
  // all candidates j <= 2e7 with epsj values (for the Python value regression)
  for (const c of cands.filter(c => c[0] <= 2e7)) {
    out.push(`OLD j=${c[0]} epsj_dd=${c[3].toPrecision(17)}`);
  }
  return out.join('\n');
}

const J1 = parseInt(process.argv[2] || '100000000', 10);
const res = scan(J1, 20000000);
console.log(res);
