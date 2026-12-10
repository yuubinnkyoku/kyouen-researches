// deficiency_q5.js — integer-exact inclusion–exclusion decomposition of the
// deficiency delta(m) = 1 - F(m)/C(m,4)^3 for the 3 x m board, q=5
// (12-stone row-full safe configurations; m>=12 => row-full count is the
// total number of maximal safe configurations by K0071).
//
// Framework (K1671 Lemma A ported to q=5):
//  - A "row-full configuration" places exactly 4 stones in each of the 3 rows
//    (E_r = the m-4 empty cells of row r). Total count D = C(m,4)^3.
//  - A configuration is UNSAFE iff it contains an "atom": a cocircular
//    5-subset of grid points all of whose cells are stoned. (Lines never
//    violate q=5 on 3 rows: horizontal rows hold 4 < 5 stones, non-horizontal
//    lines meet each row in <= 1 point. A circle meets a horizontal line in
//    <= 2 points, so every circle with >= 5 grid points has row shape
//    (2,2,1) or (2,2,2), and every atom (5-subset) has shape exactly (2,2,1).)
//  - For a cell set S with per-row counts c_r(S), the number of row-full
//    configurations containing S is prod_r C(m-c_r, 4-c_r) (0 if c_r > 4).
//    Hence P[S] = prod_r C(m-c_r,4-c_r) / D, and every IE order is an integer
//    over the common denominator D.
//  - delta_1 = sum_atoms P[A] = N5(m) * C(m-2,2)^2 * C(m-1,3) / D
//    (all atoms are (2,2,1): two rows contribute C(m-2,2) each, the singleton
//    row contributes C(m-1,3)). Both the closed form and the direct per-atom
//    sum are computed and asserted equal.
//  - delta_2 = sum_{unordered atom pairs} P[A u B], partitioned by the
//    overlap size t = |A cap B| in {0,1,2,3,4}.
//  - Bonferroni: delta_1 - delta_2 <= delta <= delta_1. When F(m) is known
//    (published K1658/K1679 values or new values passed via --ftable), the
//    exact rational delta = (D - F)/D is checked to lie in the interval.
//
// Usage:
//   node deficiency_q5.js <catalogs.json> <m1,m2,...> [--ftable <json>]
//     --ftable json maps "m" -> "F" (decimal string). For those m the exact
//     Bonferroni containment check runs.
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))['three_row_q5'];
const msArg = process.argv[3].split(',').map(Number);
let FT = null;
const ftIdx = process.argv.indexOf('--ftable');
if (ftIdx !== -1) FT = JSON.parse(fs.readFileSync(process.argv[ftIdx + 1], 'utf8'));

function comb(n, k) { // exact BigInt
  if (k < 0 || k > n) return 0n;
  let r = 1n;
  for (let i = 0n; i < k; i++) r = r * BigInt(n - Number(i)) / (i + 1n);
  return r;
}
function combN(n, k) { // Number version for small values
  if (k < 0 || k > n) return 0;
  let r = 1;
  for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1);
  return r;
}

// atoms from catalog circles: list of {rows: [x-list r0, r1, r2]}
function atomsOf(m) {
  const circles = CAT[String(m)].circles;
  const atoms = [];
  for (const cir of circles) {
    const pts = []; // {r, x}
    for (let r = 0; r < 3; r++) for (const x of cir[r]) pts.push({ r, x });
    const k = pts.length;
    if (k < 5) continue;
    // all 5-subsets
    const idx = [0, 1, 2, 3, 4];
    const rec = (start, depth) => {
      if (depth === 5) {
        const rows = [[], [], []];
        for (const i of idx) rows[pts[i].r].push(pts[i].x);
        atoms.push(rows);
        return;
      }
      for (let i = start; i <= k - (5 - depth); i++) { idx[depth] = i; rec(i + 1, depth + 1); }
    };
    rec(0, 0);
  }
  return atoms;
}

// overlap size and per-row union counts for two atoms (per-row lists are
// sorted and have length <= 2)
function unionCounts(A, B) {
  let inter = 0;
  const c = [0, 0, 0];
  for (let r = 0; r < 3; r++) {
    const a = A[r], b = B[r];
    const set = new Set(a);
    let shared = 0;
    for (const x of b) if (set.has(x)) shared++;
    inter += shared;
    c[r] = a.length + b.length - shared;
  }
  return { inter, c };
}

function probNum(counts, m) { // numerator prod_r C(m-c_r, 4-c_r), BigInt
  let p = 1n;
  for (let r = 0; r < 3; r++) {
    const c = counts[r];
    if (c > 4) return 0n;
    p *= comb(m - c, 4 - c);
  }
  return p;
}

const out = [];
for (const m of msArg) {
  const t0 = Date.now();
  const atoms = atomsOf(m);
  const N = atoms.length;
  // shape check: all atoms (2,2,1)
  let shapeOK = true;
  const shapeCount = {};
  for (const A of atoms) {
    const shape = A.map(l => l.length).sort((a, b) => b - a).join(',');
    shapeCount[shape] = (shapeCount[shape] || 0) + 1;
    if (shape !== '2,2,1') shapeOK = false;
  }
  // delta1: direct sum + closed form
  let S1 = 0n;
  for (const A of atoms) S1 += probNum([A[0].length, A[1].length, A[2].length], m);
  const closed = BigInt(N) * comb(m - 2, 2) * comb(m - 2, 2) * comb(m - 1, 3);
  const d1Match = S1 === closed;
  // delta2 with overlap partition
  let S2 = 0n;
  const byT = { 0: 0n, 1: 0n, 2: 0n, 3: 0n, 4: 0n };
  const pairsByT = { 0: 0, 1: 0, 2: 0, 3: 0, 4: 0 };
  for (let i = 0; i < N - 1; i++) {
    for (let j = i + 1; j < N; j++) {
      const { inter, c } = unionCounts(atoms[i], atoms[j]);
      const t = inter;
      const p = probNum(c, m);
      S2 += p;
      byT[t] += p;
      pairsByT[t]++;
    }
  }
  const D = comb(m, 4) ** 3n;
  // structural identity: t=4 pairs are exactly the pairs of distinct 5-subsets
  // of the same 6-point circle (two distinct circles meet in <= 2 points, so
  // 4 shared points force a common circle, which then holds the 6-point
  // union; conversely each 6-point circle contributes C(6,2)=15 such pairs,
  // each with union = the full (2,2,2) cell set). Hence
  // S2[t=4] == 15 * N6(m) * C(m-2,2)^3 exactly.
  const circles = CAT[String(m)].circles;
  let N5c = 0, N6c = 0;
  for (const cir of circles) {
    const k = cir[0].length + cir[1].length + cir[2].length;
    if (k === 5) N5c++; else if (k === 6) N6c++;
  }
  const s2t4 = byT[4];
  const s2t4_identity = s2t4 === 15n * BigInt(N6c) * comb(m - 2, 2) ** 3n;
  const n5_identity = BigInt(N) === BigInt(N5c) + 6n * BigInt(N6c);
  const rec = {
    m, atoms: N, circles5pt: N5c, circles6pt: N6c, shapeCount, shapeOK,
    D: D.toString(),
    S1: S1.toString(), S1_closed: closed.toString(), delta1_closedForm_match: d1Match,
    S2: S2.toString(),
    S2_by_overlap: Object.fromEntries(Object.entries(byT).map(([k, v]) => [k, v.toString()])),
    pairs_by_overlap: pairsByT,
    S2_t4_identity_match: s2t4_identity,
    N5_identity_match: n5_identity,
    delta1: Number(S1) / Number(D),
    delta2: Number(S2) / Number(D),
  };
  // Bonferroni vs known F
  if (FT && FT[String(m)] !== undefined) {
    const F = BigInt(FT[String(m)]);
    const deltaNum = D - F; // exact numerator of delta
    rec.F = F.toString();
    rec.delta_exact = Number(deltaNum) / Number(D);
    rec.bonferroni_lower_le_delta = (S1 - S2 <= deltaNum);
    rec.delta_le_delta1 = (deltaNum <= S1);
    rec.delta_over_delta1 = Number(deltaNum) / Number(S1);
  }
  rec.ms = Date.now() - t0;
  out.push(rec);
  console.error(JSON.stringify({ m, atoms: N, ms: rec.ms }));
}
// per-row hypergeometric monotonicity for DISJOINT atom pairs (the q=4 lane's
// Lemma: P[A^B] <= P[A]P[B] reduces per row to
// C(m-a-b,4-a-b)*C(m,4) <= C(m-a,4-a)*C(m-b,4-b) for a,b in {0,1,2}).
// Checked exactly (BigInt) for all (a,b) and all m in 4..60.
const mono = [];
let monoOK = true;
for (let mm = 4; mm <= 60; mm++) {
  for (let a = 0; a <= 2; a++) for (let b = 0; b <= 2; b++) {
    const lhs = comb(mm - a - b, 4 - a - b) * comb(mm, 4);
    const rhs = comb(mm - a, 4 - a) * comb(mm - b, 4 - b);
    if (lhs > rhs) { monoOK = false; mono.push({ m: mm, a, b }); }
  }
}
console.log(JSON.stringify({ records: out, disjoint_pair_monotonicity_all_m4_60: monoOK, monotonicity_violations: mono }));
