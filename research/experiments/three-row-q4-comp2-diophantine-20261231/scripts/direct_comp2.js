// direct_comp2.js
// Direct (third-system) counter for comp2[(2,2,2)] triples in the 3xm q=4
// row-full model (K1671/K2057/K2066/K2068 conventions):
//   atoms = forbidden 4-point sets: 220 (2+2+0, chord-aligned: two points in
//   each of two rows with equal column sums) and 211 (2+1+1, det4=0).
//   comp2[(2,2,2)] = triples {A,B,C} with A,B 220-atoms, C a 211-atom,
//   |A u B u C| = 6, per-row occupancy (2,2,2).
//
// Set-counting reduction (NO unproven structure assumptions; see README):
//   Each row of U = A u B u C has exactly 2 points. A contributes 2 points
//   to each of its 2 rows, so U_r = A_r for both rows of A; likewise U_r =
//   B_r. Two 220-atoms share >= 1 row (2+2 rows among 3). If they shared
//   both rows they would be equal; hence they share exactly one row cr and
//   A_cr = U_cr = B_cr (same point pair). The remaining rows r1 (of A) and
//   r2 (of B) then hold exactly A's and B's second pairs. Chord alignment
//   makes all three column sums equal (k = p+q). C has profile (2,1,1) and
//   C ⊆ U, so C takes both points of U_rho for its 2-point row rho and one
//   point in each other row (4 choices) -> exactly 12 candidate C's per U,
//   each checked by an exact integer det4.
//   Every comp2 triple arises exactly once: cr is the unique shared row of
//   {A,B}; the pair/rows/pairs are determined; C's 2-point row is unique.
//
// Output: JSON per m with comp2 total, per-span instance counts, per-span
// translation-class counts, span-vs-chordsum cross-tab, and reference C(m)
// comparison. Exact integer arithmetic (BigInt determinant).
'use strict';

function det4zeroBigInt(pts) {
  // det of [x^2+y^2, x, y, 1] rows == 0  (concyclic or collinear)
  const rows = pts.map(([x, y]) => [BigInt(x) * BigInt(x) + BigInt(y) * BigInt(y), BigInt(x), BigInt(y), 1n]);
  const [a, b, c, d] = rows;
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0n;
}

// Published reference (round2_identity_check.txt, K2068 kit): C(m)=comp2/36
const REF_C = { 4: 2, 5: 4, 6: 6, 7: 8, 8: 10, 9: 12, 10: 16, 11: 20, 12: 24, 13: 28, 14: 32, 15: 36, 16: 42, 17: 48, 18: 54, 19: 60, 20: 68, 21: 76, 22: 86, 23: 96, 24: 106, 25: 118, 26: 130, 27: 142, 28: 154, 29: 166, 30: 178 };
const K_SET = [3, 9, 15, 19, 21, 24, 33, 35, 37];

function pairsBySum(m) {
  const bySum = new Map();
  for (let a = 0; a < m; a++) for (let b = a + 1; b < m; b++) {
    const k = a + b;
    if (!bySum.has(k)) bySum.set(k, []);
    bySum.get(k).push([a, b]);
  }
  return bySum;
}

function countComp2(m) {
  const bySum = pairsBySum(m);
  let total = 0;
  const spanInst = new Map();   // span -> instances
  const spanClass = new Map();  // span -> Set of translation-normalized desc keys
  const spanK = new Map();      // "span,k" -> instances (chord-sum cross-tab)
  let sumEqSpan = 0, sumNeSpan = 0;
  const rows = [0, 1, 2];
  for (const cr of rows) {
    const [r1, r2] = rows.filter(r => r !== cr);
    for (const [p, q] of (function* () { for (const ps of bySum.values()) for (const pr of ps) yield pr; })()) {
      const k = p + q;
      const PA = bySum.get(k) || [];
      for (const [c, d] of PA) {
        for (const [e, f] of PA) {
          // U: row cr {p,q}, row r1 {c,d}, row r2 {e,f}
          const Ucols = [[p, q], [c, d], [e, f]]; // indexed by row 0,1,2
          const minCol = Math.min(p, q, c, d, e, f);
          const maxCol = Math.max(p, q, c, d, e, f);
          const span = maxCol - minCol;
          // candidate C atoms: 2-point row rho (take both U points), one
          // point in each other row (2x2 choices)
          for (const rho of rows) {
            const [o1, o2] = rows.filter(r => r !== rho);
            for (const s1 of Ucols[o1]) {
              for (const s2 of Ucols[o2]) {
                const Cpts = [[Ucols[rho][0], rho], [Ucols[rho][1], rho], [s1, o1], [s2, o2]];
                if (!det4zeroBigInt(Cpts)) continue;
                total++;
                if (k === span) sumEqSpan++; else sumNeSpan++;
                const kk = span + ',' + k;
                spanK.set(kk, (spanK.get(kk) || 0) + 1);
                if (!spanInst.has(span)) spanInst.set(span, 0);
                spanInst.set(span, spanInst.get(span) + 1);
                // translation-normalised class key (geometry incl. A/B/C roles)
                const desc = rows.map(r => ({
                  u: Ucols[r].map(x => x - minCol).sort((x, y) => x - y),
                  a: r === cr ? [p - minCol, q - minCol].sort((x, y) => x - y) : (r === r1 ? [c - minCol, d - minCol].sort((x, y) => x - y) : []),
                  b: r === cr ? [p - minCol, q - minCol].sort((x, y) => x - y) : (r === r2 ? [e - minCol, f - minCol].sort((x, y) => x - y) : []),
                  c: r === rho ? [Ucols[rho][0] - minCol, Ucols[rho][1] - minCol].sort((x, y) => x - y) : [ (r === o1 ? s1 : s2) - minCol ],
                }));
                const key = JSON.stringify(desc);
                if (!spanClass.has(span)) spanClass.set(span, new Set());
                spanClass.get(span).add(key);
              }
            }
          }
        }
      }
    }
  }
  return { total, spanInst, spanClass, spanK, sumEqSpan, sumNeSpan };
}

function main() {
  const args = process.argv.slice(2);
  const mmin = parseInt(args[0] || '4', 10);
  const mmax = parseInt(args[1] || '12', 10);
  for (let m = mmin; m <= mmax; m++) {
    const t0 = Date.now();
    const { total, spanInst, spanClass, spanK, sumEqSpan, sumNeSpan } = countComp2(m);
    const C = total / 36;
    const refC = REF_C[m];
    const predC = 2 * K_SET.filter(k => k <= m - 1).reduce((s, k) => s + (m - k), 0);
    const spans = [...spanInst.keys()].sort((a, b) => a - b);
    const perSpan = spans.map(s => {
      const inst = spanInst.get(s);
      const cls = spanClass.get(s).size;
      const exp = K_SET.includes(s) ? 72 * (m - s) : 0;
      return { span: s, inst, classes: cls, expected_inst: exp, match: inst === exp && (exp === 0 || cls === 72) };
    });
    const kTab = [...spanK.entries()].map(([kk, n]) => { const [s, k] = kk.split(',').map(Number); return { span: s, k, n }; });
    const rec = {
      m, comp2: total, C, ref_C: refC ?? null, pred_C: predC,
      match_ref: refC === undefined ? null : C === refC,
      match_pred: C === predC,
      sum_eq_span: sumEqSpan, sum_neq_span: sumNeSpan,
      spans: perSpan, all_spans_match: perSpan.every(x => x.match),
      span_k_crosstab_offdiag: kTab.filter(x => x.span !== x.k),
      elapsed_ms: Date.now() - t0,
    };
    console.log(JSON.stringify(rec));
  }
}
main();
