// q6_delta_theta.js — 3×m・q=6 欠損率 Θ(m⁻⁴) 定理の機械検証
// 定理: δ(m) = Θ(1/m⁴)（無条件）・δ/δ₁ → 1・F = C(m,5)³(1−Θ(m⁻⁴))
// 入力（すべて出版済み）:
//   K2043 円構造定理（6点円 = 2V²=U²+W²+8 テンプレート+平行移動・計数公式 N₆c=Σ(m−max)）
//   K2051 供給線形定理 S(N)=Θ(N)（無条件・Ikehara–Wiener）
//   K1667 F 表 m=5..100（出版 JSON・IE クラスター展開・BigInt 厳密）
// 各 part は有限確認（決定的・単回実行）。11×11 空盤とは無関係。
const fs = require("fs");
const path = require("path");

const pub = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "input", "f3xm_q6_m5_100_published.json"), "utf8"));
const rows = pub.rows;

// ---------- 共通: テンプレート解の列挙 ----------
// 2V² = U² + W² + 8, U,V,W >= 1, max <= maxSpan
function enumerateSolutions(maxSpan) {
  const sols = [];
  for (let U = 1; U <= maxSpan; U++) {
    for (let W = 1; W <= maxSpan; W++) {
      if ((U + W) % 2 === 1) continue; // 混合パリティ不可能（K2043）
      const t = (U * U + W * W + 8) / 2;
      const V = Math.round(Math.sqrt(t));
      if (V >= 1 && V * V === t && V <= maxSpan && Math.max(U, V, W) <= maxSpan) {
        sols.push({ U, V, W });
      }
    }
  }
  return sols;
}

// 6点円（行ごと2列の組）を列挙。U,V,W は同パリティ → cx2 = 2·cx は U と同パリティ。
function enumerateCircles(m) {
  const sols = enumerateSolutions(m - 1);
  const circles = [];
  let formulaSum = 0;
  for (const { U, V, W } of sols) {
    const mx = Math.max(U, V, W);
    formulaSum += m - mx;
    const start = (mx % 2 === U % 2) ? mx : mx + 1;
    for (let cx2 = start; cx2 <= 2 * (m - 1) - mx; cx2 += 2) {
      const r0 = [(cx2 - U) / 2, (cx2 + U) / 2];
      const r1 = [(cx2 - V) / 2, (cx2 + V) / 2];
      const r2 = [(cx2 - W) / 2, (cx2 + W) / 2];
      if (!(Number.isInteger(r0[0]) && Number.isInteger(r1[0]) && Number.isInteger(r2[0]))) {
        throw new Error("non-integer template point");
      }
      circles.push([r0, r1, r2]);
    }
  }
  return { circles, formulaSum, nSols: sols.length };
}

function intersect2(a, b) {
  let c = 0;
  if (a[0] === b[0] || a[0] === b[1]) c++;
  if (a[1] === b[0] || a[1] === b[1]) c++;
  return c;
}

// ---------- Part A: N6c(m) 計数公式 vs 出版 N(m)（96 点） ----------
function partA() {
  const failures = [];
  let n = 0;
  for (const r of rows) {
    n++;
    const { circles, formulaSum } = enumerateCircles(r.m);
    if (!(circles.length === r.N && formulaSum === r.N)) {
      failures.push({ m: r.m, templateN: circles.length, formulaN: formulaSum, publishedN: r.N });
    }
  }
  return { allMatch: failures.length === 0, nPoints: n, failures };
}

// ---------- Part B: δ₁ 閉形式 N·[20/(m(m−1))]³ vs 出版 first_order_frac ----------
// 出版値は N·[C(m−2,3)/C(m,5)]³ の float 経路 — 桁落ち ~1e-12 を許容
function partB() {
  const failures = [];
  let maxRel = 0;
  for (const r of rows) {
    const mine = r.N * (20 / (r.m * (r.m - 1))) ** 3;
    const rel = Math.abs(mine - r.first_order_frac) / Math.max(1e-300, r.first_order_frac);
    if (rel > maxRel) maxRel = rel;
    if (rel > 1e-9) failures.push({ m: r.m, mine, pub: r.first_order_frac, rel });
  }
  return { allMatch: failures.length === 0, nPoints: rows.length, maxRel, failures: failures.slice(0, 5) };
}

// ---------- Part C: 厳密 IE 第2次項 + Bonferroni 整数検査 ----------
function binom(n, k) {
  if (k < 0 || n < k) return 0n;
  let num = 1n, den = 1n;
  for (let i = 0n; i < BigInt(k); i++) { num *= BigInt(n) - i; den *= i + 1n; }
  return num / den;
}
function partC(maxM) {
  const results = [];
  let allOk = true;
  for (const r of rows) {
    const m = r.m;
    if (m > maxM) break;
    const { circles } = enumerateCircles(m);
    const n = circles.length;
    const okL1 = n === r.ie_levels[1];
    // table[u0][u1][u2] = Π_r C(m−u_r, 5−u_r)（BigInt・前計算）
    const tbl = {};
    for (let u0 = 2; u0 <= 4; u0++) for (let u1 = 2; u1 <= 4; u1++) for (let u2 = 2; u2 <= 4; u2++) {
      tbl[u0 * 100 + u1 * 10 + u2] = binom(m - u0, 5 - u0) * binom(m - u1, 5 - u1) * binom(m - u2, 5 - u2);
    }
    let pairCount = 0;
    let delta2C = 0n;
    for (let i = 0; i < n; i++) {
      const A = circles[i];
      for (let j = i + 1; j < n; j++) {
        const B = circles[j];
        const u0 = 4 - intersect2(A[0], B[0]);
        const u1 = 4 - intersect2(A[1], B[1]);
        const u2 = 4 - intersect2(A[2], B[2]);
        if (u0 > 5 || u1 > 5 || u2 > 5) continue; // 構造上起きないはず（u_r <= 4）
        pairCount++;
        delta2C += tbl[u0 * 100 + u1 * 10 + u2];
      }
    }
    const okL2 = pairCount === r.ie_levels[2];
    // Bonferroni 整数検査: δ₁−δ₂ <= δ <= δ₁ （C 倍して整数比較）
    const C = binom(m, 5) ** 3n;
    const bad = C - BigInt(r.F);
    const d1C = BigInt(n) * binom(m - 2, 3) ** 3n;
    const lowerOk = d1C - delta2C <= bad;
    const upperOk = bad <= d1C;
    const ok = okL1 && okL2 && lowerOk && upperOk;
    if (!ok) allOk = false;
    const d1f = Number(d1C) / Number(C);
    const d2f = Number(delta2C) / Number(C);
    results.push({ m, n, pairCount, pubL2: r.ie_levels[2], okL1, okL2, lowerOk, upperOk, ok, d2_over_d1: d2f / d1f });
  }
  return { allOk, nPoints: results.length, failures: results.filter((x) => !x.ok), trend: results.filter((x) => [10, 20, 30, 40, 50, 60, 100].includes(x.m)) };
}

// ---------- Part D: 幾何ブルートフォース vs テンプレート（集合完全一致） ----------
function det4(p, q, r, s) {
  // |x²+y² x y 1| の 4×4 整数行列式（共円判定・3点が非共線なら円の方程式）
  const row = (t) => [t[0] * t[0] + t[1] * t[1], t[0], t[1], 1];
  const M = [row(p), row(q), row(r), row(s)];
  const d3 = (m) =>
    m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) -
    m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) +
    m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
  return (
    M[0][0] * d3([[M[1][1], M[1][2], M[1][3]], [M[2][1], M[2][2], M[2][3]], [M[3][1], M[3][2], M[3][3]]]) -
    M[0][1] * d3([[M[1][0], M[1][2], M[1][3]], [M[2][0], M[2][2], M[2][3]], [M[3][0], M[3][2], M[3][3]]]) +
    M[0][2] * d3([[M[1][0], M[1][1], M[1][3]], [M[2][0], M[2][1], M[2][3]], [M[3][0], M[3][1], M[3][3]]]) -
    M[0][3] * d3([[M[1][0], M[1][1], M[1][2]], [M[2][0], M[2][1], M[2][2]], [M[3][0], M[3][1], M[3][2]]])
  );
}
function partD(maxM) {
  const results = [];
  let allOk = true;
  for (let m = 5; m <= maxM; m++) {
    const pts = [];
    for (let y = 0; y < 3; y++) for (let x = 0; x < m; x++) pts.push([x, y]);
    const nPts = pts.length;
    const atoms = new Set();
    const sel = [0, 0, 0, 0, 0, 0];
    let atomCount = 0;
    let badShape = 0;
    let nCombos = 0;
    const visit = () => {
      nCombos++;
      // 非共線 3 点を探す
      let basis = null;
      for (let a = 0; a < 4 && !basis; a++)
        for (let b = a + 1; b < 5 && !basis; b++)
          for (let c = b + 1; c < 6 && !basis; c++) {
            const P = pts[sel[a]], Q = pts[sel[b]], R = pts[sel[c]];
            const area2 = (P[0] - Q[0]) * (P[1] - R[1]) - (P[1] - Q[1]) * (P[0] - R[0]);
            if (area2 !== 0) basis = [sel[a], sel[b], sel[c]];
          }
      if (!basis) return; // 6点全共線 → 原子でない
      const [ia, ib, ic] = basis;
      for (let d = 0; d < 6; d++) {
        if (sel[d] === ia || sel[d] === ib || sel[d] === ic) continue;
        if (det4(pts[ia], pts[ib], pts[ic], pts[sel[d]]) !== 0) return;
      }
      // 6点共円（真の円）: 行形状確認
      const rc = [0, 0, 0];
      for (const s of sel) rc[pts[s][1]]++;
      if (rc.some((v) => v > 2)) { badShape++; return; }
      atomCount++;
      atoms.add(sel.map((i) => pts[i]).sort((a, b) => a[1] - b[1] || a[0] - b[0]).map((p) => p[0] + ":" + p[1]).join("|"));
    };
    (function rec(start, depth) {
      if (depth === 6) { visit(); return; }
      for (let i = start; i < nPts; i++) { sel[depth] = i; rec(i + 1, depth + 1); }
    })(0, 0);
    // テンプレート側
    const { circles } = enumerateCircles(m);
    const tset = new Set(circles.map((c) => {
      const cells = [];
      c.forEach((pair, y) => { cells.push([pair[0], y], [pair[1], y]); });
      return cells.sort((a, b) => a[1] - b[1] || a[0] - b[0]).map((p) => p[0] + ":" + p[1]).join("|");
    }));
    let missing = 0, extra = 0;
    for (const k of tset) if (!atoms.has(k)) missing++;
    for (const k of atoms) if (!tset.has(k)) extra++;
    const ok = missing === 0 && extra === 0 && atomCount === circles.length && badShape === 0;
    if (!ok) allOk = false;
    results.push({ m, bruteAtoms: atomCount, templateCircles: circles.length, missing, extra, badShape, ok, nCombos });
  }
  return { allOk, results };
}

// ---------- Part E: ペア重複クラス t∈{0,1,2}・incidence 恒等式・経験的増長 ----------
function partE(maxM) {
  const all = [];
  let structOk = true;
  for (let m = 5; m <= maxM; m++) {
    const { circles } = enumerateCircles(m);
    const n = circles.length;
    const byCell = new Map();
    circles.forEach((c, ci) => {
      c.forEach((pair, y) => {
        for (const x of pair) {
          const k = y * 1000 + x;
          if (!byCell.has(k)) byCell.set(k, []);
          byCell.get(k).push(ci);
        }
      });
    });
    let sumP = 0, maxP = 0;
    for (const lst of byCell.values()) { sumP += lst.length; if (lst.length > maxP) maxP = lst.length; }
    // cell-pair → # circles（c₆(P,Q)）: 各円の C(6,2)=15 cell-pair を加算
    const cellPairMap = new Map();
    for (const c of circles) {
      const cells = [];
      c.forEach((pair, y) => { cells.push([pair[0], y], [pair[1], y]); });
      for (let i = 0; i < 6; i++) for (let j = i + 1; j < 6; j++) {
        const k1 = cells[i][1] * 1000 + cells[i][0];
        const k2 = cells[j][1] * 1000 + cells[j][0];
        const kk = k1 < k2 ? k1 * 1000000 + k2 : k2 * 1000000 + k1;
        cellPairMap.set(kk, (cellPairMap.get(kk) || 0) + 1);
      }
    }
    let sumPQ = 0, maxPQ = 0;
    for (const v of cellPairMap.values()) { sumPQ += v; if (v > maxPQ) maxPQ = v; }
    const idP = sumP === 6 * n;
    const idPQ = sumPQ === 15 * n;
    const tCount = [0, 0, 0, 0];
    for (let i = 0; i < n; i++)
      for (let j = i + 1; j < n; j++) {
        const t = intersect2(circles[i][0], circles[j][0]) + intersect2(circles[i][1], circles[j][1]) + intersect2(circles[i][2], circles[j][2]);
        if (t > 2) structOk = false;
        tCount[t]++;
      }
    all.push({ m, n, maxC6P: maxP, maxC6PQ: maxPQ, idP, idPQ, t0: tCount[0], t1: tCount[1], t2: tCount[2] });
    if (!idP || !idPQ) structOk = false;
  }
  return { structOk, all };
}

// ---------- Part F: 傾向表と供給 sanity ----------
function partF() {
  const trend = [];
  for (const r of rows) {
    if (![20, 30, 40, 50, 60, 80, 100].includes(r.m)) continue;
    trend.push({ m: r.m, N: r.N, N_over_m2: r.N / (r.m * r.m), delta_m4: r.deficiency_frac * r.m ** 4, d1_m4: r.first_order_frac * r.m ** 4, ratio: r.ratio_def_to_first_order });
  }
  const supply = [];
  for (const N of [100, 500, 1000, 5000]) {
    const S = enumerateSolutions(N).length;
    supply.push({ N, S, S_over_N: S / N });
  }
  const thetaSanity = [];
  for (const m of [40, 60, 100]) {
    const { circles } = enumerateCircles(m);
    const S_half = enumerateSolutions(Math.floor((m - 1) / 2)).length;
    const S_full = enumerateSolutions(m - 1).length;
    thetaSanity.push({ m, N6: circles.length, lowerStep: Math.floor((m - 1) / 2) * S_half, upperStep: m * S_full });
  }
  return { trend, supply, thetaSanity };
}

// ---------- 実行 ----------
const t0 = Date.now();
const A = partA();
const B = partB();
const tC = Date.now();
const C = partC(100);
const tC2 = Date.now();
const D = partD(12);
const E = partE(100);
const F = partF();
const out = {
  meta: {
    date: "2026-12-12",
    script: "q6_delta_theta.js",
    publishedInput: "research/experiments/three-row-q6-f-table-20261204/output/f3xm_q6_m5_100.json",
    seconds: { partC: (tC2 - tC) / 1000, total: (Date.now() - t0) / 1000 },
  },
  partA_template_vs_published_N: A,
  partB_delta1_closed_form: B,
  partC_exact_ie2_bonferroni: C,
  partD_bruteforce_set_equality: D,
  partE_pair_classes: {
    structOk: E.structOk,
    sample: E.all.filter((x) => [20, 40, 60, 80, 100].includes(x.m)),
    growth: E.all.filter((x) => x.m >= 20).map((x) => ({ m: x.m, t2_over_m3: x.t2 / x.m ** 3, t1_over_m4: x.t1 / x.m ** 4, t0_over_m4: x.t0 / x.m ** 4, maxC6PQ_over_m: x.maxC6PQ / x.m, maxC6P_over_m2: x.maxC6P / x.m ** 2 })),
  },
  partF_trends: F,
};
fs.writeFileSync(path.join(__dirname, "..", "output", "output_q6_delta_theta.json"), JSON.stringify(out, null, 1));
console.log(JSON.stringify({ A: A.allMatch, B: B.allMatch, C: C.allOk, D: D.allOk, E: E.structOk, sec: out.meta.seconds }, null, 1));
