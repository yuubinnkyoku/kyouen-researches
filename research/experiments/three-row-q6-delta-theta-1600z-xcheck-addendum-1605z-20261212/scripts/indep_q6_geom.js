// indep_q6_geom.js — 独立第3実装による three-row-q6-delta-theta-1600z キットの第三者検証
// 出版 q6_delta_theta.js とコード共有ゼロ。方法も異なる:
//   - 原子列挙: Diophantine テンプレートではなく、3行から1点ずつ選ぶ C(3;1,1,1) 型 triple の
//     外接円を直接計算し、「各行のもう一方の交点」を中心の反射 x' = 2cx − x で求める幾何法。
//     6点円（行形状 (2,2,2)）だけを原子として収集・dedup（各原子は8 triple から到達可能）。
//   - テンプレート側も K2043 の式 2V²=U²+W²+8 と「左端 ≥ 0・右端 ≤ m−1・積分中心条件」から
//     自力で再導出（cx2 ≡ U mod 2・mx ≤ cx2 ≤ 2(m−1)−mx・個数 m−mx）。
// 検証軸:
//   G1: 幾何 N(m) vs 出版 N(m)（m=5..100 全96点）
//   G2: 幾何原子集合 vs 再導出テンプレート集合の完全一致（m=5..12）+ 計数公式 Σ(m−max)（全点）
//   G3: IE2 ペア寄与 BigInt・pairCount == ie_levels[2] == C(N,2)・Bonferroni サンドイッチ
//   G4: incidence 恒等式 Σ_P c6(P)=6N・Σ_{P<Q} c6(P,Q)=15N・t ≤ 2
//   G5: F(m) 総当たり（m=5..10・bitmask）vs 出版 F
//   G6: 供給 S(N)（V外側列挙・出版とは逆順）vs 出版値
//   G7: 入力フィールド整合（D=C(m,5)³・deficiency/first_order/ratio・ie_levels[1]=N）
'use strict';
const fs = require('fs');
const path = require('path');

const pub = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'input', 'f3xm_q6_m5_100_published.json'), 'utf8'));
const rows = pub.rows;

// ---------- 幾何原子列挙 ----------
// triple: p0=(x0,0), p1=(x1,1), p2=(x2,2)。外接円中心 C=(Nx/(2c), Ny/(2c))。
//   A = p1−p0, B = p2−p0, u = |p1|²−|p0|², v = |p2|²−|p0|², c = Ax*By − Ay*Bx (≠0)
//   2A·C = u, 2B·C = v  →  Nx = u*By − Ay*v, Ny = Ax*v − u*Bx, cx = Nx/(2c), cy = Ny/(2c)
// 行 y の既知交点 x に対し、もう一方は x' = 2cx − x = Nx/c − x（整数判定は c | Nx）。
function geomAtoms(m) {
  const seen = new Set();
  const atoms = [];
  for (let x0 = 0; x0 < m; x0++) {
    const p0x = x0, p0y = 0, p0n = x0 * x0;
    for (let x1 = 0; x1 < m; x1++) {
      const Ax = x1 - x0, Ay = 1;
      const u = (x1 * x1 + 1) - p0n;
      for (let x2 = 0; x2 < m; x2++) {
        const Bx = x2 - x0, By = 2;
        const c = Ax * By - Ay * Bx; // = 2Ax − (x2−x0)
        if (c === 0) continue; // 共線
        const v = (x2 * x2 + 4) - p0n;
        const Nx = u * By - Ay * v; // = 2u − v
        if (Nx % c !== 0) continue; // 行0の反射点が非整数 → 行0は1点のみ → 原子でない
        const cx2 = Nx / c; // = 2cx（整数）
        // 行0の反射点
        const r0b = cx2 - x0;
        if (r0b === x0 || r0b < 0 || r0b >= m) continue;
        // 行1: 既知点 x1、もう一方 = 2cx − x1 = cx2 − x1 … だが注意: 2cx = Nx/c = cx2
        const r1b = cx2 - x1;
        if (r1b === x1 || r1b < 0 || r1b >= m) continue;
        // 行2: 既知点 x2
        const r2b = cx2 - x2;
        if (r2b === x2 || r2b < 0 || r2b >= m) continue;
        // 6点集合の canonical key（行ごとに sorted pair）
        const a = [
          [Math.min(x0, r0b), Math.max(x0, r0b)],
          [Math.min(x1, r1b), Math.max(x1, r1b)],
          [Math.min(x2, r2b), Math.max(x2, r2b)],
        ];
        const key = a.map((p) => p[0] + ',' + p[1]).join(';');
        if (!seen.has(key)) { seen.add(key); atoms.push(a); }
      }
    }
  }
  return atoms;
}

// ---------- テンプレート再導出（K2043 式から自力で）----------
// 2V² = U² + W² + 8, U,V,W ≥ 1 同パリティ, max ≤ m−1。
// 円は行 r の2点の列を (cx2−span)/2, (cx2+span)/2 に持つ（span = U,V,W, cx2 = 2·中心x）。
// 盤内条件: (cx2−mx)/2 ≥ 0 かつ (cx2+mx)/2 ≤ m−1 → mx ≤ cx2 ≤ 2(m−1)−mx。
// 積分条件: (cx2−U)/2 ∈ Z → cx2 ≡ U ≡ mx (mod 2)。
function templateSolutions(maxSpan) {
  const sols = [];
  for (let V = 1; V <= maxSpan; V++) {
    for (let U = 1; U <= maxSpan; U++) {
      if ((U - V) % 2 !== 0) continue; // 同パリティ（2V²=U²+W²+8 から強制）
      const t = 2 * V * V - 8 - U * U; // = W²
      if (t < 1) continue;
      const W = Math.round(Math.sqrt(t));
      if (W * W !== t || W < 1 || W > maxSpan) continue;
      if (Math.max(U, V, W) > maxSpan) continue;
      sols.push([U, V, W]);
    }
  }
  return sols;
}
function templateAtoms(m) {
  const sols = templateSolutions(m - 1);
  const atoms = [];
  let formulaSum = 0;
  for (const [U, V, W] of sols) {
    const mx = Math.max(U, V, W);
    formulaSum += m - mx;
    for (let cx2 = mx; cx2 <= 2 * (m - 1) - mx; cx2 += 2) {
      // cx2 ≡ mx ≡ U (mod 2) はループの step 2 と開始値 mx で保証
      atoms.push([
        [(cx2 - U) / 2, (cx2 + U) / 2],
        [(cx2 - V) / 2, (cx2 + V) / 2],
        [(cx2 - W) / 2, (cx2 + W) / 2],
      ]);
    }
  }
  return { atoms, formulaSum, nSols: sols.length };
}

// ---------- BigInt 二項 ----------
function binom(n, k) {
  if (k < 0 || n < k) return 0n;
  let r = 1n;
  for (let i = 0n; i < BigInt(k); i++) r = (BigInt(n) - i) * r / (i + 1n);
  return r;
}

// ---------- 実行 ----------
const G = { g1: [], g2: [], g3: [], g4: [], g5: [], g6: [], g7: [] };
let okCount = 0, badCount = 0;
function flag(ok, label) { if (ok) okCount++; else { badCount++; console.log('BAD: ' + label); } }

// G1 + G2 + G3 + G4 (m=5..100)
const atomsByM = new Map();
for (const r of rows) {
  const m = r.m;
  const geo = geomAtoms(m);
  atomsByM.set(m, geo);
  const g1ok = geo.length === r.N;
  flag(g1ok, `G1 m=${m} geomN=${geo.length} pubN=${r.N}`);
  G.g1.push({ m, geomN: geo.length, pubN: r.N, ok: g1ok });

  // G2: テンプレート再導出との比較（全部で実行・集合比較は m ≤ 12）
  const { atoms: tat, formulaSum, nSols } = templateAtoms(m);
  const gkey = (a) => a.map((p) => p[0] + ',' + p[1]).join(';');
  const gset = new Set(geo.map(gkey));
  const tset = new Set(tat.map(gkey));
  let missing = 0, extra = 0;
  if (m <= 12) {
    for (const k of tset) if (!gset.has(k)) missing++;
    for (const k of gset) if (!tset.has(k)) extra++;
  }
  const g2ok = tat.length === geo.length && formulaSum === geo.length && (m > 12 || (missing === 0 && extra === 0));
  flag(g2ok, `G2 m=${m} templateN=${tat.length} formulaSum=${formulaSum} geomN=${geo.length} missing=${missing} extra=${extra}`);
  G.g2.push({ m, templateN: tat.length, formulaSum, geomN: geo.length, nSols, missing, extra, ok: g2ok });

  // G3: IE2 + Bonferroni
  const n = geo.length;
  const C53 = binom(m, 5);
  const D = C53 ** 3n;
  const pubD = BigInt(r.total_C_m5_3);
  const dOk = D === pubD;
  const bad = D - BigInt(r.F);
  const d1C = BigInt(n) * binom(m - 2, 3) ** 3n;
  // ペア: u_r = 4 − overlap_r, クラス集計で BigInt 加算を削減
  const classCount = new Map();
  let pairCount = 0;
  for (let i = 0; i < n; i++) {
    const A = geo[i];
    for (let j = i + 1; j < n; j++) {
      const B = geo[j];
      // 行ごとの overlap（各円は各行2点）
      let o0 = 0, o1 = 0, o2 = 0;
      if (A[0][0] === B[0][0] || A[0][0] === B[0][1]) o0++;
      if (A[0][1] === B[0][0] || A[0][1] === B[0][1]) o0++;
      if (A[1][0] === B[1][0] || A[1][0] === B[1][1]) o1++;
      if (A[1][1] === B[1][0] || A[1][1] === B[1][1]) o1++;
      if (A[2][0] === B[2][0] || A[2][0] === B[2][1]) o2++;
      if (A[2][1] === B[2][0] || A[2][1] === B[2][1]) o2++;
      const kk = (4 - o0) * 100 + (4 - o1) * 10 + (4 - o2);
      classCount.set(kk, (classCount.get(kk) || 0) + 1);
      pairCount++;
    }
  }
  const tbl = {};
  for (let u0 = 2; u0 <= 4; u0++) for (let u1 = 2; u1 <= 4; u1++) for (let u2 = 2; u2 <= 4; u2++)
    tbl[u0 * 100 + u1 * 10 + u2] = binom(m - u0, 5 - u0) * binom(m - u1, 5 - u1) * binom(m - u2, 5 - u2);
  let delta2C = 0n;
  for (const [kk, cnt] of classCount) delta2C += tbl[kk] * BigInt(cnt);
  const lowerOk = d1C - delta2C <= bad;
  const upperOk = bad <= d1C;
  const pubL2 = r.ie_levels[2];
  const pubL1 = r.ie_levels[1];
  const pairOk = pairCount === pubL2 && pairCount === (n * (n - 1)) / 2;
  const l1Ok = pubL1 === n;
  const g3ok = dOk && lowerOk && upperOk && pairOk && l1Ok;
  flag(g3ok, `G3 m=${m} D-ok=${dOk} lower=${lowerOk} upper=${upperOk} pair=${pairCount}/${pubL2} L1=${l1Ok}`);
  const d1f = Number(d1C) / Number(D), d2f = Number(delta2C) / Number(D);
  G.g3.push({ m, n, pairCount, pubL2, pubL1, D_ok: dOk, lowerOk, upperOk, ok: g3ok, d2_over_d1: d2f / d1f });

  // G4: incidence（m ≤ 100 で毎回は重いので m ∈ {20,40,60,80,100} + 小m）
  if ([5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 80, 100].includes(m)) {
    const byCell = new Map(), byCellPair = new Map();
    for (const a of geo) {
      const cells = [];
      for (let rr = 0; rr < 3; rr++) { cells.push([a[rr][0], rr], [a[rr][1], rr]); }
      for (const [x, y] of cells) {
        const k = y * 10000 + x;
        byCell.set(k, (byCell.get(k) || 0) + 1);
      }
      for (let i = 0; i < 6; i++) for (let j = i + 1; j < 6; j++) {
        const k1 = cells[i][1] * 10000 + cells[i][0], k2 = cells[j][1] * 10000 + cells[j][0];
        const kk = Math.min(k1, k2) * 100000000 + Math.max(k1, k2);
        byCellPair.set(kk, (byCellPair.get(kk) || 0) + 1);
      }
    }
    let sumP = 0, maxP = 0, sumPQ = 0, maxPQ = 0;
    for (const v of byCell.values()) { sumP += v; if (v > maxP) maxP = v; }
    for (const v of byCellPair.values()) { sumPQ += v; if (v > maxPQ) maxPQ = v; }
    const idP = sumP === 6 * n, idPQ = sumPQ === 15 * n;
    // t 分類
    let t0 = 0, t1 = 0, t2 = 0, tBad = 0;
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
      let t = 0;
      for (let rr = 0; rr < 3; rr++) {
        const A = geo[i][rr], B = geo[j][rr];
        let o = 0;
        if (A[0] === B[0] || A[0] === B[1]) o++;
        if (A[1] === B[0] || A[1] === B[1]) o++;
        t += o;
      }
      if (t === 0) t0++; else if (t === 1) t1++; else if (t === 2) t2++; else tBad++;
    }
    const g4ok = idP && idPQ && tBad === 0;
    flag(g4ok, `G4 m=${m} idP=${idP} idPQ=${idPQ} tBad=${tBad}`);
    G.g4.push({ m, n, idP, idPQ, maxC6P: maxP, maxC6PQ: maxPQ, t0, t1, t2, tBad, ok: g4ok });
  }
}

// G5: F(m) 総当たり（m=5..10）
for (const r of rows) {
  const m = r.m;
  if (m > 10) break;
  const geo = atomsByM.get(m);
  // 各行の5列部分集合を bitmask で列挙
  const subs = [];
  const rec = (start, depth, mask) => {
    if (depth === 5) { subs.push(mask); return; }
    for (let x = start; x < m; x++) rec(x + 1, depth + 1, mask | (1 << x));
  };
  rec(0, 0, 0);
  const atomMasks = geo.map((a) => [
    (1 << a[0][0]) | (1 << a[0][1]),
    (1 << a[1][0]) | (1 << a[1][1]),
    (1 << a[2][0]) | (1 << a[2][1]),
  ]);
  let F = 0;
  for (const s0 of subs) for (const s1 of subs) for (const s2 of subs) {
    let contains = false;
    for (const [am0, am1, am2] of atomMasks) {
      if ((s0 & am0) === am0 && (s1 & am1) === am1 && (s2 & am2) === am2) { contains = true; break; }
    }
    if (!contains) F++;
  }
  const ok = BigInt(F) === BigInt(r.F);
  flag(ok, `G5 m=${m} bruteF=${F} pubF=${r.F}`);
  G.g5.push({ m, bruteF: F, pubF: r.F, nCombos: subs.length ** 3, ok });
}

// G6: 供給 S(N)（V外側・出版の U/W 外側と逆順）
for (const N of [100, 500, 1000, 5000]) {
  let S = 0;
  for (let V = 1; V <= N; V++) {
    const Umax = Math.min(N, Math.floor(Math.sqrt(2 * V * V - 9)));
    for (let U = 1; U <= Umax; U++) {
      if ((U - V) % 2 !== 0) continue;
      const t = 2 * V * V - 8 - U * U;
      if (t < 1) continue;
      const W = Math.round(Math.sqrt(t));
      if (W * W === t && W >= 1 && W <= N) S++;
    }
  }
  G.g6.push({ N, S });
}

// G7: フィールド整合
for (const r of rows) {
  const m = r.m;
  const D = BigInt(r.total_C_m5_3);
  const F = BigInt(r.F);
  const dOk = D === binom(m, 5) ** 3n;
  const defOk = Math.abs(r.deficiency_frac - Number(D - F) / Number(D)) <= 1e-12 * Math.max(1, r.deficiency_frac);
  const fo = r.N * (20 / (m * (m - 1))) ** 3;
  const foOk = Math.abs(fo - r.first_order_frac) <= 1e-9 * Math.max(fo, r.first_order_frac);
  const ratioOk = Math.abs(r.ratio_def_to_first_order - r.deficiency_frac / r.first_order_frac) <= 1e-9;
  const ok = dOk && defOk && foOk && ratioOk;
  flag(ok, `G7 m=${m} D=${dOk} def=${defOk} fo=${foOk} ratio=${ratioOk}`);
  G.g7.push({ m, ok, dOk, defOk, foOk, ratioOk });
}
// G6 出版値比較
const pubSupply = { 100: 48, 500: 232, 1000: 494, 5000: 2456 };
for (const g of G.g6) flag(g.S === pubSupply[g.N], `G6 N=${g.N} S=${g.S} pub=${pubSupply[g.N]}`);

const summary = { ok: okCount, bad: badCount, verdict: badCount === 0 ? 'ALL-PASS' : 'FAIL' };
const out = { summary, G };
fs.writeFileSync(path.join(__dirname, '..', 'output', 'indep_q6_geom.json'), JSON.stringify(out, null, 1));
console.log('INDEP_Q6_GEOM OK=' + okCount + ' BAD=' + badCount + ' → ' + summary.verdict);
