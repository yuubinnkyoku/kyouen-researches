// indep_pigeon.mjs — INDEPENDENT re-implementation of the residue-pigeonhole
// feasibility check, structurally different from modpigeon.mjs:
//   * triple counts are computed by EXPLICIT EXPANSION of the residue
//     multiset into an element array and a triple index loop (no closed-form
//     multiplicity formulas, no C(a,b));
//   * distributions are enumerated by an ITERATIVE ODOMETER over residues
//     (last residue = leftover), iterating residues in REVERSE order in the
//     check;
//   * the per-residue inequality is evaluated as (q - r) % q instead of
//     (-r + 2q) % q.
// Claims list is hardcoded below (0200z session kills + feasible sanities +
// real-witness sanity). A claim passes when the feasible-distribution count
// matches the expected value exactly.
// Usage: node indep_pigeon.mjs
'use strict';

function boardCounts(n, q) { // different construction: count via floor ranges
  const B = new Array(q).fill(0);
  for (let p = -n; p <= n; p++) B[((p % q) + q) % q]++;
  return B;
}
function tripleCountsExpanded(c, q) { // explicit expansion + index triple loop
  const els = [];
  for (let r = 0; r < q; r++) for (let i = 0; i < c[r]; i++) els.push(r);
  const t = new Array(q).fill(0);
  const m = els.length;
  for (let i = 0; i < m; i++)
    for (let j = i + 1; j < m; j++)
      for (let l = j + 1; l < m; l++)
        t[(els[i] + els[j] + els[l]) % q]++;
  return t;
}
function countFeasible(n, k, q) { // iterative odometer over residues 0..q-2
  const B = boardCounts(n, q);
  const total = B.reduce((a, b) => a + b, 0);
  if (total - k > k * (k - 1) * (k - 2) / 6) return -1; // plain pigeonhole marker
  const c = new Array(q).fill(0);
  let nfeas = 0;
  // odometer over residues 0..q-2; residue q-1 gets the leftover
  let idx = 0;
  let remaining = k;
  // recursive is cleaner for correctness; use explicit stack-free recursion
  (function rec(r, rem) {
    if (r === q - 1) {
      if (rem > B[r]) return;
      c[r] = rem;
      const tri = tripleCountsExpanded(c, q);
      let ok = true;
      for (let s = q - 1; s >= 0; s--) { // REVERSE order check
        const ext = B[s] - c[s];
        const need = tri[(q - s) % q];
        if (ext > need) { ok = false; break; }
      }
      if (ok) nfeas++;
      c[r] = 0;
      return;
    }
    const hi = Math.min(rem, B[r]);
    for (let v = hi; v >= 0; v--) { // DESCENDING placement order
      c[r] = v;
      rec(r + 1, rem - v);
    }
    c[r] = 0;
  })(0, k);
  return nfeas;
}

// claims: [k, n, q, expectedFeasibleCount, label]
const claims = [
  [11, 87, 4, 0, 'KILL k=11 n=87 q=4'],
  [12, 115, 14, 0, 'KILL k=12 n=115 q=14'],
  [13, 148, 2, 0, 'KILL k=13 n=148 q=2'],
  [13, 149, 2, 0, 'KILL k=13 n=149 q=2'],
  [14, 187, 6, 0, 'KILL k=14 n=187 q=6'],
  [14, 188, 3, 0, 'KILL k=14 n=188 q=3'],
  [15, 233, 2, 0, 'KILL k=15 n=233 q=2'],
  [15, 234, 2, 0, 'KILL k=15 n=234 q=2'],
  [17, 346, 2, 0, 'KILL k=17 n=346 q=2'],
  [17, 347, 2, 0, 'KILL k=17 n=347 q=2'],
  [17, 348, 2, 0, 'KILL k=17 n=348 q=2'],
  [18, 416, 3, 0, 'KILL k=18 n=416 q=3'],
  [20, 578, 9, 0, 'KILL k=20 n=578 q=9'],
  [20, 579, 3, 0, 'KILL k=20 n=579 q=3'],
  [21, 673, 2, 0, 'KILL k=21 n=673 q=2'],
  [21, 674, 2, 0, 'KILL k=21 n=674 q=2'],
  [21, 675, 2, 0, 'KILL k=21 n=675 q=2'],
  // feasible sanities (must have >0 feasible distributions)
  [11, 86, 13, null, 'FEASIBLE k=11 n=86 q=13 (>0)'],
  [12, 114, 16, null, 'FEASIBLE k=12 n=114 q=16 (>0)'],
  [16, 287, 12, null, 'FEASIBLE k=16 n=287 q=12 (>0)'],
  [19, 493, 11, null, 'FEASIBLE k=19 n=493 q=11 (>0)'],
  [9, 43, 13, null, 'FEASIBLE k=9 n=43 q=13 (>0)'],
  [9, 44, 13, null, 'FEASIBLE k=9 n=44 q=13 (>0)'],
];
let fails = 0;
for (const [k, n, q, exp, label] of claims) {
  const got = countFeasible(n, k, q);
  let ok;
  if (exp === null) ok = got > 0;
  else ok = got === exp;
  if (!ok) fails++;
  console.log(`${label}: indep count=${got}${exp === null ? '' : ` (expected ${exp})`} [${ok ? 'OK' : '*** MISMATCH ***'}]`);
}
// real-witness sanity at a few q
const w32 = [-20, -10, -7, -4, -3, -1, 1, 19, 32];
const w40 = [-24, -15, -12, -4, -1, 0, 1, 6, 32, 34];
function witnessFeasible(w, n, q) {
  const B = boardCounts(n, q);
  const c = new Array(q).fill(0);
  for (const x of w) c[((x % q) + q) % q]++;
  const tri = tripleCountsExpanded(c, q);
  for (let s = q - 1; s >= 0; s--) if (B[s] - c[s] > tri[(q - s) % q]) return false;
  return true;
}
for (const [label, w, n] of [['n32-9pt', w32, 32], ['n40-10pt', w40, 40]]) {
  const bad = [];
  for (let q = 2; q <= 21; q++) if (!witnessFeasible(w, n, q)) bad.push(q);
  if (bad.length) fails++;
  console.log(`sanity ${label}: infeasible-q list = [${bad}] (empty = pass)`);
}
console.log(`# indep_pigeon: total failures: ${fails}`);
process.exitCode = fails ? 1 : 0;
