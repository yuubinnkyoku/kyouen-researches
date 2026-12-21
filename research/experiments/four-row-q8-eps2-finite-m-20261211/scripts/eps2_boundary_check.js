#!/usr/bin/env node
// eps2_boundary_check.js — 閉形式計数 c14/c15/c16 を K1689 データ範囲外の点で
// カタログ直接全ペア列挙と照合する（m=1500, 2772, 2773 — regime 2 の全域）
// カタログ: L (1,3,3,1), A (35,51,63,73), B (73,63,51,35) — K0317 分類（regime 2 で完全）
const Cn = (n, k) => { if (k < 0 || k > n) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; };
const pos = (x) => Math.max(0, x);

function buildCatalog(m) {
  const cs = [];
  const add = (t, w, smin) => { const smax = 2 * (m - 1) - Math.max(...w); for (let S = smin; S <= smax; S += 2) cs.push({ t, S, w }); };
  add("L", [1, 3, 3, 1], 3);
  add("A", [35, 51, 63, 73], 73);
  add("B", [73, 63, 51, 35], 73);
  return cs;
}
function closedCounts(m) {
  const N = (m - 3) + 2 * (m - 73);
  const c14 = pos(m - 4) + pos(m - 6) + 2 * pos(m - 79) + 2 * pos(m - 92) + 2 * pos(m - 127) + 2 * pos(m - 130);
  const c15 = 24 * pos(m - 73) + 4 * pos(m - 74) + 4 * pos(m - 75) + 2 * pos(m - 108) + 2 * pos(m - 124) + 2 * pos(m - 136) + 2 * pos(m - 146);
  const c16 = (N * (N - 1)) / 2 - c14 - c15;
  return { N, c14, c15, c16 };
}

for (const m of [1500, 2772, 2773]) {
  const t0 = Date.now();
  const cs = buildCatalog(m);
  const N = cs.length;
  const cf = closedCounts(m);
  if (N !== cf.N) { console.error(`m=${m}: N mismatch enum=${N} cf=${cf.N}`); process.exit(1); }
  // per-u-sum class counts via enumeration
  const cnt = new Map(); // key "sumU|u-vector" -> count
  for (let i = 0; i < N; i++) {
    const c1 = cs[i];
    for (let j = i + 1; j < N; j++) {
      const c2 = cs[j];
      let shared = 0; const u = [0, 0, 0, 0];
      for (let r = 0; r < 4; r++) {
        const a0 = (c1.S - c1.w[r]) / 2, a1 = (c1.S + c1.w[r]) / 2;
        const b0 = (c2.S - c2.w[r]) / 2, b1 = (c2.S + c2.w[r]) / 2;
        const s = (a0 === b0 ? 1 : 0) + (a0 === b1 ? 1 : 0) + (a1 === b0 ? 1 : 0) + (a1 === b1 ? 1 : 0);
        shared += s; u[r] = 4 - s;
      }
      const su = u[0] + u[1] + u[2] + u[3];
      const key = su + "|" + u.join(",");
      cnt.set(key, (cnt.get(key) || 0) + 1);
    }
  }
  let e14 = 0, e15 = 0, e16 = 0, eOther = 0;
  for (const [key, c] of cnt) {
    const su = Number(key.split("|")[0]);
    if (su === 14) e14 += c; else if (su === 15) e15 += c; else if (su === 16) e16 += c; else eOther += c;
  }
  const ok = e14 === cf.c14 && e15 === cf.c15 && e16 === cf.c16 && eOther === 0;
  console.log(`m=${m}: N=${N} (pairs ${(N * (N - 1) / 2)}) ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  console.log(`  c14: enum=${e14} cf=${cf.c14} ${e14 === cf.c14 ? "OK" : "MISMATCH"}`);
  console.log(`  c15: enum=${e15} cf=${cf.c15} ${e15 === cf.c15 ? "OK" : "MISMATCH"}`);
  console.log(`  c16: enum=${e16} cf=${cf.c16} ${e16 === cf.c16 ? "OK" : "MISMATCH"}`);
  console.log(`  shared>=3: ${eOther} ${eOther === 0 ? "OK" : "FOUND!"}`);
  // δ₂ の閉形式値（regime 2 境界での ε₂ 予測）
  const C34 = Cn(m - 3, 4), C43 = Cn(m - 4, 3);
  const d2 = cf.c14 * C34 * C34 * C43 * C43 + cf.c15 * C34 * C43 ** 3 + cf.c16 * C43 ** 4;
  const d1 = N * Cn(m - 2, 5) ** 4;
  console.log(`  ε₂(閉形式) = ${(-d2 / d1).toExponential(12)}  ε₂·m⁶ = ${(-d2 / d1 * m ** 6).toFixed(3)}`);
  if (!ok) { console.error("MISMATCH at m=" + m); process.exit(1); }
}
console.log("\nAll boundary checks passed: closed-form counts exact at m=1500, 2772, 2773 (regime 2 full range).");
