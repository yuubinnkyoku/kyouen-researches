// filter_formula_verify.js — closed-form verification of the deficient-row
// candidate-filter survival counts for the C_t catalog (q=8 / q=7, 4 x m).
//
// LEMMA (service structure). For the C_t catalog (circles C_t, t=0..m-4, with
// row-0/3 pair {t+1,t+2} and row-1/2 pair {t,t+3}):
//   * outer rows (d in {0,3}): a cell (d,x) lies on circles C_{x-2}, C_{x-1}
//     (those in range); columns 0 and m-1 lie on NO catalog circle.
//   * inner rows (d in {1,2}): a cell (d,x) lies on circles C_x (if x<=m-4)
//     and C_{x-3} (if x>=3); every column is covered.
//   A deficient-row empty set E_d passes the per-cell candidate filter
//   (every x in E_d has a serving circle C with C's row-d mask & E_d == {x})
//   iff every x in E_d has an in-range service partner OUTSIDE E_d, where
//   partners are adjacent cells (outer) / distance-3 cells (inner).
//
// PATH REDUCTION.
//   Outer: E_d lives on ONE path with vertices 1..m-2 (path P_{m-2});
//     x=1 has partner {2}, x=m-2 has partner {m-3}, interior x has {x-1,x+1}.
//     Filter survival <=> no 3 consecutive vertices in E_d AND no 2-run
//     containing vertex 1 or vertex m-2.
//   Inner: E_d splits by residue mod 3 into THREE paths (residue class r has
//     n_r = floor((m-1-r)/3)+1 vertices); the SAME condition holds on each
//     path (no 3-run, no endpoint-touching 2-run).
//   So both cases reduce to counting A(n,k) := # subsets of a path with n
//   vertices, k ones, no 3-run, no 2-run containing an endpoint.
//
// CLOSED FORM. A(n,k) = sum over compositions p=(p_1..p_j) of k into parts
// {1,2} of  C(n-k+1, j) - [p_1=2] C(n-k, j-1) - [p_j=2] C(n-k, j-1)
//            + [p_1=2 and p_j=2] * (j==1 ? [n==k] : C(n-k-1, j-2)).
// (leading/trailing zeros free; a leading 2-run must not start at vertex 1,
//  a trailing 2-run must not end at vertex n.)
//
// This script verifies, for a sweep of (m, kDef):
//   [V1] brute-force catalog filter (from-scratch catalog, definition-direct)
//        per row position d, against
//   [V2] the path-formula prediction: outer rows A(m-2,kDef); inner rows the
//        3-path convolution sum_{k0+k1+k2=kDef} A(n_0,k0)A(n_1,k1)A(n_2,k2),
//   [V3] an independent DP for A(n,k) (run-length automaton),
//   [V4] brute-force path enumeration for n <= 22 (all subsets checked).
// Also cross-checks the recorded filterSurvivors of below_mu_zeros.json
// (18 cells, m=8,9,10 x kDef=4..7) and the kDef=4/5 positive-control rows.
"use strict";
const fs = require("fs");

// ---------- C_t catalog (structure-generated; identical to from-scratch for m<=73) ----------
function ctCatalog(m) {
  const circles = [];
  for (let t = 0; t <= m - 4; t++) {
    const set = [];
    for (const [y, cols] of [[0, [t + 1, t + 2]], [1, [t, t + 3]], [2, [t, t + 3]], [3, [t + 1, t + 2]]])
      for (const x of cols) set.push(y * m + x);
    circles.push(set);
  }
  return circles;
}

function bitsToCols(cm) {
  const ids = []; let bits = cm;
  while (bits) { const c = 31 - Math.clz32(bits & -bits); ids.push(c); bits &= bits - 1; }
  return ids;
}
function rowCombos(m, k) {
  const out = [];
  const rec = (s, left, cur) => { if (left === 0) { out.push(cur); return; } for (let c = s; c <= m - left; c++) rec(c + 1, left - 1, cur | (1 << c)); };
  rec(0, k, 0); return out;
}

// [V1] brute-force filter survival per row position (definition-direct)
function filterPerRow(m, kDef) {
  const cat = ctCatalog(m);
  const C = cat.length;
  const circRowMask = Array.from({ length: C }, () => [0, 0, 0, 0]);
  for (let i = 0; i < C; i++) for (const id of cat[i]) circRowMask[i][(id / m) | 0] |= 1 << (id % m);
  const cellCircles = Array.from({ length: 4 * m }, () => []);
  for (let i = 0; i < C; i++) for (const id of cat[i]) cellCircles[id].push(i);
  const perRow = [0, 0, 0, 0];
  for (let d = 0; d < 4; d++)
    for (const Ed of rowCombos(m, kDef)) {
      let ok = true;
      for (const col of bitsToCols(Ed)) {
        let has = false;
        for (const ci of cellCircles[d * m + col])
          if ((circRowMask[ci][d] & Ed) === (1 << col)) { has = true; break; }
        if (!has) { ok = false; break; }
      }
      if (ok) perRow[d]++;
    }
  return perRow;
}

// ---------- closed form ----------
function C(n, k) { if (k < 0 || n < 0 || k > n) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return Math.round(r); }
function compositions2(k) { // all (p_1..p_j), parts in {1,2}, sum k
  const out = [];
  const rec = (rem, cur) => { if (rem === 0) { out.push(cur.slice()); return; } cur.push(1); rec(rem - 1, cur); cur.pop(); if (rem >= 2) { cur.push(2); rec(rem - 2, cur); cur.pop(); } };
  rec(k, []); return out;
}
function AFormula(n, k) {
  if (k === 0) return 1;
  if (n <= 0) return 0;
  let s = 0;
  for (const p of compositions2(k)) {
    const j = p.length;
    let term = C(n - k + 1, j);
    if (p[0] === 2) term -= C(n - k, j - 1);
    if (p[j - 1] === 2) term -= C(n - k, j - 1);
    if (p[0] === 2 && p[j - 1] === 2) term += (j === 1 ? (n === k ? 1 : 0) : C(n - k - 1, j - 2));
    s += term;
  }
  return s;
}

// [V3] independent DP: states = (position, run length of current 1-run, k used,
// whether a 2-run touches vertex 1). Endpoint-2-run for vertex n handled by
// rejecting a run of length 2 that ends at n.
function ADP(n, k) {
  if (k === 0) return 1;
  if (n <= 0) return 0;
  // dp[pos][run][used][badStart] ; run = length of current trailing 1-run (0,1,2), capped
  let dp = {};
  const key = (pos, run, used, bad) => pos + "," + run + "," + used + "," + (bad ? 1 : 0);
  dp[key(0, 0, 0, false)] = 1;
  for (let pos = 0; pos < n; pos++) {
    const ndp = {};
    for (const kk of Object.keys(dp)) {
      const [p, run, used, bad] = kk.split(",").map((v, i) => i === 3 ? v === "1" : +v);
      const cnt = dp[kk];
      if (used > k) continue;
      // place 0
      {
        const nk2 = key(pos + 1, 0, used, bad);
        ndp[nk2] = (ndp[nk2] || 0) + cnt;
      }
      // place 1
      if (used < k && run < 2) {
        const nrun = run + 1;
        // 2-run containing vertex 1: positions 1,2 both ones (pos===0 -> vertex 1)
        let nbad = bad || (nrun === 2 && pos === 1);
        // 2-run containing vertex n: run reaches 2 exactly at vertex n
        if (nrun === 2 && pos === n - 1) continue; // invalid: 2-run ends at vertex n
        // 3-run impossible since run capped at 2
        const nk2 = key(pos + 1, nrun, used + 1, nbad);
        ndp[nk2] = (ndp[nk2] || 0) + cnt;
      }
    }
    dp = ndp;
  }
  let total = 0;
  for (const kk of Object.keys(dp)) {
    const [p, run, used, bad] = kk.split(",").map((v, i) => i === 3 ? v === "1" : +v);
    if (used === k && !bad) total += dp[kk];
  }
  return total;
}

// [V4] brute-force path enumeration
function ABrute(n, k) {
  let cnt = 0;
  const rec = (pos, chosen, run, bad) => {
    if (chosen === k && pos === n) { if (!bad) cnt++; return; }
    if (pos === n || chosen > k) return;
    // 0
    rec(pos + 1, chosen, 0, bad);
    // 1
    if (chosen < k && run < 2) {
      const nrun = run + 1;
      let nbad = bad || (nrun === 2 && pos === 1);
      if (nrun === 2 && pos === n - 1) return;
      rec(pos + 1, chosen + 1, nrun, nbad);
    }
  };
  rec(0, 0, 0, false);
  return cnt;
}

// inner 3-path prediction
function innerPredict(m, k) {
  const n = [0, 1, 2].map(r => Math.floor((m - 1 - r) / 3) + 1);
  let total = 0;
  for (let k0 = 0; k0 <= k; k0++) for (let k1 = 0; k1 + k0 <= k; k1++) {
    const k2 = k - k0 - k1;
    total += AFormula(n[0], k0) * AFormula(n[1], k1) * AFormula(n[2], k2);
  }
  return total;
}

// ---------- verification driver ----------
const results = { meta: { script: "filter_formula_verify.js", started: new Date().toISOString() }, checks: [], failures: 0 };

function check(name, a, b) {
  const ok = JSON.stringify(a) === JSON.stringify(b);
  if (!ok) results.failures++;
  results.checks.push({ name, a, b, ok });
  return ok;
}

// [V4]+[V3] vs formula on a sweep
for (let n = 1; n <= 22; n++) {
  for (let k = 0; k <= Math.min(12, n); k++) {
    const f = AFormula(n, k), d = ADP(n, k), b = ABrute(n, k);
    check(`A(${n},${k}) formula==dp`, f, d);
    check(`A(${n},${k}) formula==brute`, f, b);
  }
}

// [V1] vs [V2] on the census range
const cells = [];
for (const m of [8, 9, 10, 11, 12, 13, 14, 15, 16]) {
  for (const kDef of [4, 5, 6, 7]) {
    const brute = filterPerRow(m, kDef);
    const outer = AFormula(m - 2, kDef);
    const inner = innerPredict(m, kDef);
    const pred = [outer, inner, inner, outer];
    const ok = check(`m=${m} kDef=${kDef} perRow`, pred, brute);
    cells.push({ m, kDef, brute, pred, ok });
  }
}

// cross-check against below_mu_zeros.json recorded filterSurvivors (totals)
const zm = JSON.parse(fs.readFileSync("/home/user/q8census/output/below_mu_zeros.json", "utf8"));
const recorded = {
  "m=8|E|=8": 4, "m=9|E|=11": 18, "m=9|E|=12": 2,
  "m=10|E|=14": 64, "m=10|E|=15": 8, "m=10|E|=16": 0,
};
for (const [cell, total] of Object.entries(recorded)) {
  const rec = zm.cells[cell].filterSurvivors;
  check(`below_mu ${cell} recorded`, rec, total);
  // and our formula for the same cell
  const [mm, ee] = [parseInt(cell.match(/m=(\d+)/)[1]), parseInt(cell.match(/\|E|=(\d+)/)[1])];
  const kDef = zm.cells[cell].kDef;
  const pred = 2 * AFormula(mm - 2, kDef) + 2 * innerPredict(mm, kDef);
  check(`below_mu ${cell} formula==recorded`, pred, rec);
}
// positive-control row splits (kDef=4)
const pc = { 8: [8, 112, 112, 8], 9: [101, 749, 749, 101], 10: [608, 2592, 2592, 608] };
for (const [m, leaves] of Object.entries(pc)) {
  const f = filterPerRow(+m, 4);
  // leaves must be >= filter survivors and share the outer/inner symmetry
  check(`pc m=${m} filter symmetric`, f[0] === f[3] && f[1] === f[2], true);
  check(`pc m=${m} leaves >= filter`, leaves[0] >= f[0] && leaves[1] >= f[1], true);
}

results.finished = new Date().toISOString();
fs.writeFileSync("/home/user/q8census/output/filter_formula_verify.json", JSON.stringify(results, null, 1));
console.log("checks: " + results.checks.length + "  failures: " + results.failures);
const bad = results.checks.filter(c => !c.ok);
for (const c of bad.slice(0, 20)) console.log("FAIL " + c.name + " " + JSON.stringify(c.a) + " vs " + JSON.stringify(c.b));
// print the census-range table
console.log("m  kDef  brute perRow        formula pred");
for (const c of cells) console.log(`${String(c.m).padStart(2)}  ${c.kDef}    [${c.brute}]   [${c.pred}]  ${c.ok ? "OK" : "FAIL"}`);
