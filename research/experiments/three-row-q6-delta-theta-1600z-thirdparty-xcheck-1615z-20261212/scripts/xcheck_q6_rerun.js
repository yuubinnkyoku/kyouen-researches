// xcheck_q6_rerun.js — third-party rerun of the published q6_delta_theta.js
// verification (kit three-row-q6-delta-theta-1600z-20261212), parts A/B/C/E/F.
// The computation below is a faithful port of the published script's logic
// (transported to this file; the published script itself is pinned by sha256
// af6d7b94... in the published kit MANIFEST). It recomputes every field of
// parts A/B/C/E/F from the published input table and compares them
// field-by-field against the published output JSON.
// Usage: node xcheck_q6_rerun.js <input.json> <published_output.json> <out.json>
'use strict';
const fs = require('fs');

function enumerateSolutions(maxSpan) {
  const sols = [];
  for (let U = 1; U <= maxSpan; U++) for (let W = 1; W <= maxSpan; W++) {
    if ((U + W) % 2 === 1) continue;
    const t = (U * U + W * W + 8) / 2;
    const V = Math.round(Math.sqrt(t));
    if (V >= 1 && V * V === t && V <= maxSpan && Math.max(U, V, W) <= maxSpan) sols.push({ U, V, W });
  }
  return sols;
}
function enumerateCircles(m) {
  const sols = enumerateSolutions(m - 1);
  const circles = [];
  let formulaSum = 0;
  for (const { U, V, W } of sols) {
    const mx = Math.max(U, V, W);
    formulaSum += m - mx;
    const start = (mx % 2 === U % 2) ? mx : mx + 1;
    for (let cx2 = start; cx2 <= 2 * (m - 1) - mx; cx2 += 2)
      circles.push([[(cx2 - U) / 2, (cx2 + U) / 2], [(cx2 - V) / 2, (cx2 + V) / 2], [(cx2 - W) / 2, (cx2 + W) / 2]]);
  }
  return { circles, formulaSum, nSols: sols.length };
}
function intersect2(a, b) { let c = 0; if (a[0] === b[0] || a[0] === b[1]) c++; if (a[1] === b[0] || a[1] === b[1]) c++; return c; }
function binom(n, k) { if (k < 0 || n < k) return 0n; let num = 1n, den = 1n; for (let i = 0n; i < BigInt(k); i++) { num *= BigInt(n) - i; den *= i + 1n; } return num / den; }

function runXcheck(inputText, publishedOutputText) {
  const pub = JSON.parse(inputText);
  const pubOut = JSON.parse(publishedOutputText);
  const rows = pub.rows;

  // Part A: template count vs published N(m)
  const A = { allMatch: true, nPoints: 0, failures: [] };
  for (const r of rows) {
    A.nPoints++;
    const { circles, formulaSum } = enumerateCircles(r.m);
    if (!(circles.length === r.N && formulaSum === r.N)) { A.allMatch = false; A.failures.push({ m: r.m, templateN: circles.length, formulaN: formulaSum, publishedN: r.N }); }
  }
  // Part B: delta1 closed form vs published first_order_frac
  const B = { allMatch: true, nPoints: rows.length, maxRel: 0, failures: [] };
  for (const r of rows) {
    const mine = r.N * (20 / (r.m * (r.m - 1))) ** 3;
    const rel = Math.abs(mine - r.first_order_frac) / Math.max(1e-300, r.first_order_frac);
    if (rel > B.maxRel) B.maxRel = rel;
    if (rel > 1e-9) { B.allMatch = false; B.failures.push({ m: r.m, mine, pub: r.first_order_frac, rel }); }
  }
  // Part C: exact IE2 + Bonferroni integer sandwich
  const C = { allOk: true, nPoints: 0, failures: [], trend: [] };
  for (const r of rows) {
    const m = r.m;
    const { circles } = enumerateCircles(m);
    const n = circles.length;
    const okL1 = n === r.ie_levels[1];
    const tbl = {};
    for (let u0 = 2; u0 <= 4; u0++) for (let u1 = 2; u1 <= 4; u1++) for (let u2 = 2; u2 <= 4; u2++)
      tbl[u0 * 100 + u1 * 10 + u2] = binom(m - u0, 5 - u0) * binom(m - u1, 5 - u1) * binom(m - u2, 5 - u2);
    let pairCount = 0, delta2C = 0n;
    for (let i = 0; i < n; i++) { const Ac = circles[i];
      for (let j = i + 1; j < n; j++) { const Bc = circles[j];
        const u0 = 4 - intersect2(Ac[0], Bc[0]), u1 = 4 - intersect2(Ac[1], Bc[1]), u2 = 4 - intersect2(Ac[2], Bc[2]);
        if (u0 > 5 || u1 > 5 || u2 > 5) continue;
        pairCount++; delta2C += tbl[u0 * 100 + u1 * 10 + u2];
      } }
    const okL2 = pairCount === r.ie_levels[2];
    const Cb = binom(m, 5) ** 3n;
    const bad = Cb - BigInt(r.F);
    const d1C = BigInt(n) * binom(m - 2, 3) ** 3n;
    const lowerOk = d1C - delta2C <= bad, upperOk = bad <= d1C;
    const ok = okL1 && okL2 && lowerOk && upperOk;
    if (!ok) { C.allOk = false; C.failures.push({ m }); }
    C.nPoints++;
    if ([10, 20, 30, 40, 50, 60, 100].includes(m)) {
      const d1f = Number(d1C) / Number(Cb), d2f = Number(delta2C) / Number(Cb);
      C.trend.push({ m, n, pairCount, pubL2: r.ie_levels[2], okL1, okL2, lowerOk, upperOk, ok, d2_over_d1: d2f / d1f });
    }
  }
  // Part E: incidence identities + pair classes
  const E = { structOk: true, all: [] };
  for (let m = 5; m <= 100; m++) {
    const { circles } = enumerateCircles(m);
    const n = circles.length;
    const byCell = new Map();
    circles.forEach((c, ci) => c.forEach((pair, y) => { for (const x of pair) { const k = y * 1000 + x; if (!byCell.has(k)) byCell.set(k, []); byCell.get(k).push(ci); } }));
    let sumP = 0, maxP = 0;
    for (const lst of byCell.values()) { sumP += lst.length; if (lst.length > maxP) maxP = lst.length; }
    const cellPairMap = new Map();
    for (const c of circles) { const cells = []; c.forEach((pair, y) => { cells.push([pair[0], y], [pair[1], y]); });
      for (let i = 0; i < 6; i++) for (let j = i + 1; j < 6; j++) { const k1 = cells[i][1] * 1000 + cells[i][0], k2 = cells[j][1] * 1000 + cells[j][0]; const kk = k1 < k2 ? k1 * 1000000 + k2 : k2 * 1000000 + k1; cellPairMap.set(kk, (cellPairMap.get(kk) || 0) + 1); } }
    let sumPQ = 0, maxPQ = 0;
    for (const v of cellPairMap.values()) { sumPQ += v; if (v > maxPQ) maxPQ = v; }
    const idP = sumP === 6 * n, idPQ = sumPQ === 15 * n;
    const tCount = [0, 0, 0, 0];
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
      const t = intersect2(circles[i][0], circles[j][0]) + intersect2(circles[i][1], circles[j][1]) + intersect2(circles[i][2], circles[j][2]);
      if (t > 2) E.structOk = false;
      tCount[t]++;
    }
    E.all.push({ m, n, maxC6P: maxP, maxC6PQ: maxPQ, idP, idPQ, t0: tCount[0], t1: tCount[1], t2: tCount[2] });
    if (!idP || !idPQ) E.structOk = false;
  }
  // Part F: trends + supply sanity
  const F = { trend: [], supply: [], thetaSanity: [] };
  for (const r of rows) { if (![20, 30, 40, 50, 60, 80, 100].includes(r.m)) continue;
    F.trend.push({ m: r.m, N: r.N, N_over_m2: r.N / (r.m * r.m), delta_m4: r.deficiency_frac * r.m ** 4, d1_m4: r.first_order_frac * r.m ** 4, ratio: r.ratio_def_to_first_order }); }
  for (const N of [100, 500, 1000, 5000]) { const S = enumerateSolutions(N).length; F.supply.push({ N, S, S_over_N: S / N }); }
  for (const m of [40, 60, 100]) { const { circles } = enumerateCircles(m); const S_half = enumerateSolutions(Math.floor((m - 1) / 2)).length; const S_full = enumerateSolutions(m - 1).length;
    F.thetaSanity.push({ m, N6: circles.length, lowerStep: Math.floor((m - 1) / 2) * S_half, upperStep: m * S_full }); }

  // ---- field-by-field comparison against the published output ----
  const diffs = [];
  const cmp = (path, a, b) => { if (JSON.stringify(a) !== JSON.stringify(b)) diffs.push({ path, mine: a, pub: b }); };
  cmp("partA.allMatch", A.allMatch, pubOut.partA_template_vs_published_N.allMatch);
  cmp("partA.nPoints", A.nPoints, pubOut.partA_template_vs_published_N.nPoints);
  cmp("partA.failures", A.failures, pubOut.partA_template_vs_published_N.failures);
  cmp("partB.allMatch", B.allMatch, pubOut.partB_delta1_closed_form.allMatch);
  cmp("partB.maxRel", B.maxRel, pubOut.partB_delta1_closed_form.maxRel);
  cmp("partB.failures", B.failures, pubOut.partB_delta1_closed_form.failures);
  cmp("partC.allOk", C.allOk, pubOut.partC_exact_ie2_bonferroni.allOk);
  cmp("partC.nPoints", C.nPoints, pubOut.partC_exact_ie2_bonferroni.nPoints);
  cmp("partC.failures", C.failures, pubOut.partC_exact_ie2_bonferroni.failures);
  cmp("partC.trend", C.trend, pubOut.partC_exact_ie2_bonferroni.trend);
  cmp("partE.structOk", E.structOk, pubOut.partE_pair_classes.structOk);
  cmp("partE.sample", E.all.filter(x => [20, 40, 60, 80, 100].includes(x.m)), pubOut.partE_pair_classes.sample);
  const myGrowth = E.all.filter(x => x.m >= 20).map(x => ({ m: x.m, t2_over_m3: x.t2 / x.m ** 3, t1_over_m4: x.t1 / x.m ** 4, t0_over_m4: x.t0 / x.m ** 4, maxC6PQ_over_m: x.maxC6PQ / x.m, maxC6P_over_m2: x.maxC6P / x.m ** 2 }));
  cmp("partE.growth", myGrowth, pubOut.partE_pair_classes.growth);
  cmp("partF", F, pubOut.partF_trends);
  return {
    verdict: diffs.length === 0 ? "RERUN-OK" : "RERUN-BAD",
    nDiffs: diffs.length,
    diffs,
    recomputed: {
      partA: { allMatch: A.allMatch, nPoints: A.nPoints },
      partB: { allMatch: B.allMatch, maxRel: B.maxRel },
      partC: { allOk: C.allOk, nPoints: C.nPoints, trend: C.trend },
      partE: { structOk: E.structOk },
      partF: F
    }
  };
}

if (require.main === module) {
  const [inputPath, pubOutPath, outPath] = process.argv.slice(2);
  const res = runXcheck(fs.readFileSync(inputPath, 'utf8'), fs.readFileSync(pubOutPath, 'utf8'));
  fs.writeFileSync(outPath, JSON.stringify(res, null, 1) + "\n");
  console.log(res.verdict + " nDiffs=" + res.nDiffs);
  process.exit(res.nDiffs === 0 ? 0 : 1);
}
module.exports = { runXcheck };
