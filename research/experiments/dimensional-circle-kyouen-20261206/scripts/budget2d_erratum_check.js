// budget2d_erratum_check.js
// Erratum verifier for the 2D budget theorem published as K1758.
//
// The published statement claimed K_2D(a,m) <= min(3a, 3m, m + min(2a-3, m)).
// The proof step "2t+u is maximized at t=0, u=min(2a-3,m)" is wrong when
// 2a-3 > m: the LP max of f = 2t+u subject to 3t+u <= B, t+u <= M is
//   f_max(B,M) = min(B, 2M, floor((B+M)/2)),
// which is strictly larger than min(B,M) in that regime. Consequently the
// published bound is NOT proven by the budget argument there, and it is
// factually FALSE in the wide orientation: e.g. K_2D(10,5) = K_2D(5,10) = 14
// (complete B&B, this round) exceeds the published bound min(30,15,10)=10.
//
// Corrected (fully proven) statement, both orientations by transpose symmetry:
//   K_2D(a,m) <= min(3a, 3m,
//                    m + min(2a-3, 2m, floor((2a-3+m)/2)),
//                    a + min(2m-3, 2a, floor((2m-3+a)/2)))
// In the tall regime 2a-3 <= m this equals the published bound, so all
// applications of this round (values with m >= a) are unaffected.
//
// Checks:
//  V1: brute-force LP max over integer (t,u) vs the closed form, B,M <= 60.
//  V2: corrected bound >= known exact value for every known box in BOTH
//      orientations (including the universal families).
//  V3: old bound falsification census: every known box where the published
//      bound (in either orientation) is below the exact value.

function fmaxBrute(B, M) {
  let best = 0;
  for (let t = 0; t <= M; t++) {
    for (let u = 0; t + u <= M; u++) {
      if (3 * t + u <= B) { const f = 2 * t + u; if (f > best) best = f; }
    }
  }
  return best;
}
function fmaxFormula(B, M) {
  return Math.min(B, 2 * M, Math.floor((B + M) / 2));
}
function boundCorrected(a, m) {
  const t1 = m + Math.min(2 * a - 3, 2 * m, Math.floor((2 * a - 3 + m) / 2));
  const t2 = a + Math.min(2 * m - 3, 2 * a, Math.floor((2 * m - 3 + a) / 2));
  return Math.min(3 * a, 3 * m, t1, t2);
}
function boundOld(a, m) {
  return Math.min(3 * a, 3 * m, m + Math.min(2 * a - 3, m));
}

// Known exact values (finite complete computations, published):
// K1744 family: K_2D(2,m) = 3,4,5,6 for m=2,3,4,>=5 (universal closure).
// K1654 family: K_2D(3,m) = min(m+2, 9) (universal).
// This round: K_2D(4,m)=12 for m>=9 (universal closure); finite values below.
const known = [];
function add(a, m, v, src) { known.push({ a, m, v, src }); }
for (let m = 2; m <= 12; m++) add(2, m, m === 2 ? 3 : m === 3 ? 4 : m === 4 ? 5 : 6, 'K1744');
for (let m = 3; m <= 12; m++) add(3, m, Math.min(m + 2, 9), 'K1654');
add(4, 4, 7, 'r7-recal'); add(4, 5, 9, 'K1743'); add(4, 6, 9, 'r7-bb');
add(4, 7, 10, 'r7-bb'); add(4, 8, 11, 'r7-bb'); add(4, 9, 12, 'r7-bb');
for (let m = 10; m <= 14; m++) add(4, m, 12, 'r7-universal');
add(5, 5, 9, 'r7-recal'); add(5, 6, 10, 'r7-bb'); add(5, 7, 11, 'r6-bb');
add(5, 8, 12, 'r6-bb'); add(5, 9, 13, 'r7-bb'); add(5, 10, 14, 'r7-bb');
add(6, 6, 11, 'r7-bb'); add(6, 7, 13, 'r7-bb'); add(6, 8, 13, 'r7-bb');

const report = { v1_pass: true, v1_cases: 0, v1_mismatches: [],
  v2_pass: true, v2_violations: [], v2_boxes: 0, v2_tight: [],
  v3_falsifications: [], summary: {} };

// V1: LP closed form vs brute force
for (let B = 1; B <= 60; B++) {
  for (let M = 1; M <= 60; M++) {
    report.v1_cases++;
    const bf = fmaxBrute(B, M), fm = fmaxFormula(B, M);
    if (bf !== fm) { report.v1_pass = false; report.v1_mismatches.push({ B, M, bf, fm }); }
  }
}

// V2/V3: both orientations of every known box
for (const k of known) {
  for (const [a, m] of [[k.a, k.m], [k.m, k.a]]) {
    report.v2_boxes++;
    const bc = boundCorrected(a, m);
    if (bc < k.v) { report.v2_pass = false; report.v2_violations.push({ a, m, v: k.v, corrected: bc }); }
    else if (bc === k.v) report.v2_tight.push(a + 'x' + m);
    const bo = boundOld(a, m);
    if (bo < k.v) report.v3_falsifications.push({ a, m, v: k.v, old_bound: bo, src: k.src });
  }
}

report.summary = {
  v1: report.v1_pass ? 'PASS (' + report.v1_cases + ' (B,M) cases, closed form f_max=min(B,2M,floor((B+M)/2)) confirmed)' : 'FAIL',
  v2: report.v2_pass ? 'PASS (' + report.v2_boxes + ' orientation-boxes, corrected bound sound everywhere, tight at ' + report.v2_tight.length + ')' : 'FAIL',
  v3_falsification_count: report.v3_falsifications.length,
  v3_note: 'every entry falsifies the published bound min(3a,3m,m+min(2a-3,m))',
  corrected_statement: 'K_2D(a,m) <= min(3a,3m, m+min(2a-3,2m,floor((2a-3+m)/2)), a+min(2m-3,2a,floor((2m-3+a)/2)))',
  tall_regime_note: 'when 2a-3 <= m the corrected bound equals the published bound; all round-7 values (m>=a) are unaffected'
};
console.log(JSON.stringify(report, null, 1));
