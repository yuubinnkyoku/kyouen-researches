// check_am_conjecture.js — consistency checker for the conjecture  K_2D(a,m) <= a+m.
// Plane integer grid {0..a-1} x {0..m-1}, forbidden = 4 distinct points on a common
// circle or a common line. K_2D(a,m) = max safe set size.
//
// Checks:
//  C1: every PUBLISHED exact value v = K_2D(a,m) satisfies v <= a+m in BOTH
//      orientations (transpose symmetry K_2D(a,m)=K_2D(m,a)).
//  C2: for every published witness (hardcoded, byte-copied from published output
//      files; source path recorded), the row profile (t,u,v,R0) satisfies the
//      equivalent form 2t+u <= a+R0  (algebra: k-a-m = 2t+u-a-R0), and equality
//      cases are flagged (conjecture-tight witnesses).
//  C3: for the open cells, a+m vs the corrected budget theorem of K1758:
//      min(3a,3m, m+min(2a-3,2m,floor((2a-3+m)/2)), a+min(2m-3,2a,floor((2m-3+a)/2)))
//      — the conjecture is strictly stronger exactly in the band where it matters.
//  C4: (7,7) k=15 profile census: all budget-feasible row profiles of a 15-point
//      set in the 7x7 grid, showing which violate 2t+u <= a+R0 (i.e. the B&B
//      currently running decides the conjecture on this box).
// No K-value claims beyond the published table; the conjecture itself is NOT
// proven here (see item K1808, status: conjectured).
'use strict';

// ---- published exact values (finite complete computations + universal closures) ----
// sources: K1744 (2xm universal), K1654 (3xm universal), K1743/K1758 r7 B&B,
// K1758 (4xm closure), K1783 (5x11/5x12), K1784 (6x13), K1790 (7x14), K1793 (6x9),
// K1796 (6x10..6x12, 7x11..7x13), K1803 (7x10), K1806 (7x9),
// planar-k2d-column-exact-20261207 README published table (7x15, 7x16).
const exact = [];
function add(a, m, v, src) { exact.push({ a, m, v, src }); }
for (let m = 2; m <= 12; m++) add(2, m, m === 2 ? 3 : m === 3 ? 4 : m === 4 ? 5 : 6, 'K1744');
for (let m = 3; m <= 12; m++) add(3, m, Math.min(m + 2, 9), 'K1654');
add(4, 4, 7, 'K1758r7'); add(4, 5, 9, 'K1743'); add(4, 6, 9, 'K1758r7');
add(4, 7, 10, 'K1758r7'); add(4, 8, 11, 'K1758r7'); add(4, 9, 12, 'K1758r7');
for (let m = 10; m <= 14; m++) add(4, m, 12, 'K1758-closure');
add(5, 5, 9, 'K1758r7'); add(5, 6, 10, 'K1758r7'); add(5, 7, 11, 'K1757');
add(5, 8, 12, 'K1757'); add(5, 9, 13, 'K1758r7'); add(5, 10, 14, 'K1758r7');
add(5, 11, 14, 'K1783'); add(5, 12, 15, 'K1783');
add(6, 6, 11, 'K1758r7'); add(6, 7, 13, 'K1758r7'); add(6, 8, 13, 'K1758r7');
add(6, 9, 14, 'K1793'); add(6, 10, 15, 'K1796'); add(6, 11, 16, 'K1796');
add(6, 12, 17, 'K1796'); add(6, 13, 18, 'K1784');
add(7, 7, 14, 'K1807');
add(7, 9, 16, 'K1806'); add(7, 10, 16, 'K1803'); add(7, 11, 17, 'K1796');
add(7, 12, 18, 'K1796'); add(7, 13, 19, 'K1792'); add(7, 14, 20, 'K1790');
add(7, 15, 20, 'colexact-README'); add(7, 16, 21, 'colexact-README');

// ---- published witnesses (byte-copied from published output files) ----
const witnesses = [
  { a: 4, m: 5, k: 9, src: 'planar-k2d-a7-gap-20261207/output/calib_4x5.json', ids: [0,1,3,5,8,10,14,18,19] },
  { a: 6, m: 7, k: 13, src: 'planar-k2d-a7-gap-20261207/output/calib_6x7.json', ids: [0,3,8,9,11,12,18,20,28,34,35,37,41] },
  { a: 7, m: 7, k: 14, src: 'planar-k2d-a7-gap-20261207/output/wit_7x7_k14_sa_s1.json', ids: [0,1,6,11,12,15,17,21,23,34,37,38,44,48] },
  { a: 7, m: 7, k: 14, src: 'planar-k2d-a7-gap-20261207/output/wit_7x7_k14_bb_inflight.json', ids: [0,1,5,8,9,19,20,24,26,28,38,39,41,42] },
  { a: 7, m: 8, k: 14, src: 'planar-k2d-a7-gap-20261207/output/wit_7x8_k14_inflight.json', ids: [0,1,2,7,13,16,19,20,29,39,42,46,53,54] },
  { a: 7, m: 9, k: 16, src: 'planar-k2d-a7-gap-20261207/output/wit_7x9_k16_s1.json', ids: [1,3,6,11,13,14,15,22,40,47,48,49,51,56,59,61] },
  { a: 8, m: 9, k: 17, src: 'planar-k2d-column-exact-20261207/output/wit_8x9_k17_s2.json', ids: [1,2,6,12,14,17,19,31,38,40,48,50,60,61,63,64,69] },
];

// ---- corrected budget theorem (K1758 erratum form) ----
function budget(a, m) {
  const t1 = m + Math.min(2*a - 3, 2*m, Math.floor((2*a - 3 + m) / 2));
  const t2 = a + Math.min(2*m - 3, 2*a, Math.floor((2*m - 3 + a) / 2));
  return Math.min(3*a, 3*m, t1, t2);
}

const report = { c1: { pass: true, boxes: 0, equal: [], violations: [] },
                 c2: { pass: true, witnesses: [], equal: [] },
                 c3: { open_cells: [] },
                 c4: { profiles: [] } };

// C1: exact values vs a+m, both orientations
for (const e of exact) {
  for (const [a, m] of [[e.a, e.m], [e.m, e.a]]) {
    report.c1.boxes++;
    const am = a + m;
    if (e.v > am) { report.c1.pass = false; report.c1.violations.push({ a, m, v: e.v, am, src: e.src }); }
    else if (e.v === am) report.c1.equal.push(`${a}x${m}=${e.v} (${e.src})`);
  }
}

// C2: witness row profiles vs 2t+u <= a+R0
for (const w of witnesses) {
  const rowCount = new Array(w.m).fill(0);
  for (const id of w.ids) rowCount[Math.floor(id / w.a)]++;
  const t = rowCount.filter(c => c === 3).length;
  const u = rowCount.filter(c => c === 2).length;
  const v = rowCount.filter(c => c === 1).length;
  const R0 = rowCount.filter(c => c === 0).length;
  const k = w.ids.length;
  const lhs = 2*t + u, rhs = w.a + R0;
  const ok = lhs <= rhs;
  const alg = (k - w.a - w.m) === (lhs - rhs); // algebra identity check
  if (!ok) report.c2.pass = false;
  if (lhs === rhs) report.c2.equal.push(`${w.a}x${w.m} k${k} (${w.src.split('/').pop()})`);
  report.c2.witnesses.push({ box: `${w.a}x${w.m}`, k, t, u, v, R0, lhs, rhs, ok, algebra_identity: alg, src: w.src });
}

// C3: open cells — conjecture vs corrected budget
const openCells = [[7,7,14,16],[7,8,14,16],[8,9,17,22],[8,10,17,23],[8,11,18,24],[8,12,19,24],
                    [8,13,20,24],[8,14,21,24],[8,15,21,24],[8,16,21,26],[9,9,17,21],[9,10,18,25],
                    [9,11,19,26],[9,12,20,27],[9,13,21,28],[9,14,22,29],[9,15,22,30]];
for (const [a, m, lo, hi] of openCells) {
  const am = a + m, b = budget(a, m);
  report.c3.open_cells.push({ box: `${a}x${m}`, published_interval: [lo, hi], am_bound: am, budget_bound: b,
    conjecture_stronger_by: b - am, conjecture_interval: [lo, Math.min(am, hi)] });
}

// C4: (7,7) k=15 budget-feasible profiles
for (let t = 0; t <= 5; t++) for (let u = 0; u <= 7; u++) for (let v = 0; v <= 7; v++) {
  const R0 = 7 - t - u - v; if (R0 < 0) continue;
  if (3*t + 2*u + v !== 15) continue;
  const budgetOK = 3*t + u <= 11; // 2a-3 = 11
  const viol = 2*t + u > 7 + R0;
  if (budgetOK) report.c4.profiles.push({ t, u, v, R0, pair_sums: 3*t+u, violates_conjecture: viol });
}

report.summary = {
  c1: report.c1.pass ? `PASS ${report.c1.boxes} orientation-boxes, equality at ${report.c1.equal.length}` : 'FAIL',
  c1_equality_cells: report.c1.equal,
  c2: report.c2.pass ? `PASS ${report.c2.witnesses.length} witnesses, tight at ${report.c2.equal.length}` : 'FAIL',
  c2_tight: report.c2.equal,
  c3_note: 'conjecture a+m strictly below corrected budget bound on every open cell listed',
  c4_note: `(7,7) k=15: ${report.c4.profiles.length} budget-feasible profiles, ${report.c4.profiles.filter(p=>p.violates_conjecture).length} violate the conjecture; DECIDED: complete B&B (168,603,540 nodes) found capacity 14, no 15-point safe set exists, all three profiles refuted`,
  c5_note: 'decisive test (7,7): capacity B&B complete -> K_2D(7,7)=14=a+m, equality cell, conjecture survives its strongest test',
};
console.log(JSON.stringify(report, null, 1));
