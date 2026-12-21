#!/usr/bin/env node
// eps3_leading_star.js — 4×m・q=8: IE 深さ 3（δ₃）の先頭項の閉形式化
//
// 【今回確定した構造（Part A の全コンボ列挙で機械検証）】
//   2共有ペアは L-L（|d|∈{2,6}）と鏡像対 (X,X̄) のみ。
//   (1) 三角形不在: 3 円がすべて対で 2 点共有する組は全 281,132 ordered
//       コンボ中 0 件。よって 3 円組の |U| ≥ 19（K2053 T2 の ≥18 から厳密化）。
//   (2) さらに |U| = 19 も不存在: 予想された「スター」(X̄; X, X)（X̄ が両 X と
//       2共有、X 同士が 1共有）は、X 同士の 1共有点が常に X̄ の点と一致する
//       （1共有オフセット 2w_r が生じるのはパートナーのオフセットが行 r の
//       差分/和分オフセットのときで、そのとき共有点は X̄ の行 r の点になる）。
//       機械検証: |U|=19 コンボ 0 件、直接列挙（m=500, 2774）でも 0 件。
//       よって min |U| = 20。
//   (3) |U| = 20 の構造クラス: (2,2,0)・(2,1,1)・崩壊スター (2,2,1)（1共有点が
//       アンカー点と一致）。いずれも # ~ O(m)。
//   帰結: δ₃(lead) ~ m·m⁻²⁰ = m⁻¹⁹ → ε₃ = O(m⁻¹²)（K2141 の O(m⁻⁸) から大幅厳密化）。
//   ε·m⁶ = ε₂·m⁶ + O(m⁻⁶) → K2143 の a_k/b_k/e_k は完全 ε·m⁶ の m⁻¹..m⁻³ の厳密係数。
//
// Part A: 全 ordered コンボ (i,j,l,d12,d13) 列挙・三角形不在・|U| 最小化
// Part B: |U|=20 の unordered ターム化（表現多重数 R で割る）・E₃ 厳密分数
// Part C: m=500（regime 2）・m=2774（regime 3）で直接 3 円組列挙による交差検証
"use strict";

const TYPES = [
  { name: "L",  w: [1, 3, 3, 1] },
  { name: "A",  w: [35, 51, 63, 73] },
  { name: "B",  w: [73, 63, 51, 35] },
  { name: "C",  w: [1331, 1935, 2391, 2773] },
  { name: "C2", w: [2773, 2391, 1935, 1331] },
  { name: "D",  w: [50543, 73479, 90795, 105301] },
  { name: "D2", w: [105301, 90795, 73479, 50543] },
  { name: "E",  w: [445465, 715719, 908883, 1067653] },
  { name: "E2", w: [1067653, 908883, 715719, 445465] },
  { name: "F",  w: [98119, 1096275, 1547259, 1893727] },
  { name: "F2", w: [1893727, 1547259, 1096275, 98119] },
];
const W = TYPES.map(t => Math.max(...t.w));
const activeTypes = k => Array.from({ length: 2 * k - 1 }, (_, i) => i);

function signedSharingOffsets(i, j) {
  // (i,j) が共有する |d| と共有点数 s（符号付き: アンカー列挙には S−d と S+d
  // 両側のパートナーが必要なので常に両符号を返す）
  const byAbs = new Map();
  for (let r = 0; r < 4; r++) {
    const wi = TYPES[i].w[r], wj = TYPES[j].w[r];
    if (i === j) { const d = 2 * wi; byAbs.set(d, (byAbs.get(d) || 0) + 1); }
    else {
      if (wi !== wj) { const d = Math.abs(wi - wj); byAbs.set(d, (byAbs.get(d) || 0) + 1); }
      const d = wi + wj; byAbs.set(d, (byAbs.get(d) || 0) + 1);
    }
  }
  const out = [];
  for (const [ad, s] of byAbs) out.push({ d: ad, s }, { d: -ad, s });
  return out;
}

// 実座標で 3 円の u-vector を計算（S に依存しない）
function uVector(i, S1, j, S2, l, S3) {
  const u = [0, 0, 0, 0];
  for (let r = 0; r < 4; r++) {
    const pts = new Set();
    for (const [t, S] of [[i, S1], [j, S2], [l, S3]]) {
      pts.add((S - TYPES[t].w[r]) / 2); pts.add((S + TYPES[t].w[r]) / 2);
    }
    u[r] = pts.size;
  }
  return u;
}
function pairShared(i, S1, j, S2) {
  let s = 0;
  for (let r = 0; r < 4; r++) {
    const a0 = (S1 - TYPES[i].w[r]) / 2, a1 = (S1 + TYPES[i].w[r]) / 2;
    const b0 = (S2 - TYPES[j].w[r]) / 2, b1 = (S2 + TYPES[j].w[r]) / 2;
    s += (a0 === b0 ? 1 : 0) + (a0 === b1 ? 1 : 0) + (a1 === b0 ? 1 : 0) + (a1 === b1 ? 1 : 0);
  }
  return s;
}

// ---------- Part A: 全 ordered コンボ列挙 ----------
console.log("=== Part A: ordered コンボ列挙・三角形不在・|U| 最小化 ===");
const M_BIG = 10000000;
let combos = [], nTri = 0, minU = 99, uDist = new Map();
for (let i = 0; i < 11; i++) {
  for (let j = 0; j < 11; j++) {
    const o12 = signedSharingOffsets(i, j);
    for (let l = 0; l < 11; l++) {
      const o13 = signedSharingOffsets(i, l);
      for (const e12 of o12) for (const e13 of o13) {
        if (j === l && e12.d === e13.d) continue; // 第2=第3 円
        const d23 = e13.d - e12.d;
        let s23 = 0;
        for (let r = 0; r < 4; r++) {
          const wj = TYPES[j].w[r], wl = TYPES[l].w[r];
          if (j === l) { if (Math.abs(d23) === 2 * wj && d23 !== 0) s23++; }
          else {
            if (wj !== wl && Math.abs(d23) === Math.abs(wj - wl)) s23++;
            if (Math.abs(d23) === wj + wl) s23++;
          }
        }
        if (e12.s === 2 && e13.s === 2 && s23 === 2) { nTri++; continue; } // 三角形
        const lo = Math.max(W[i], W[j] + e12.d, W[l] + e13.d);
        // 上側: S ≤ 2m−2−Wi, S ≤ 2m−2−Wj+d12, S ≤ 2m−2−Wl+d13
        //   → hi = 2m−2−max(Wi, Wj−d12, Wl−d13)（K2143 ペア公式の両側 max と同型）
        const wmax = Math.max(W[i], W[j] - e12.d, W[l] - e13.d);
        const hi = 2 * M_BIG - 2 - wmax;
        if (lo > hi) continue;
        const u = uVector(i, lo, j, lo - e12.d, l, lo - e13.d);
        const U = u[0] + u[1] + u[2] + u[3];
        combos.push({ i, j, l, d12: e12.d, d13: e13.d, s12: e12.s, s13: e13.s, s23, u, U, a3: (lo + wmax) / 2 });
        uDist.set(U, (uDist.get(U) || 0) + 1);
        if (U < minU) minU = U;
      }
    }
  }
}
console.log(`ordered combos (anchor shares with both): ${combos.length}`);
console.log(`triangles (2,2,2): ${nTri} — 期待 0`);
console.log(`min |U| = ${minU} — 期待 20`);
console.log("|U| distribution:", JSON.stringify([...uDist.entries()].sort((a, b) => a[0] - b[0])));
const u20 = combos.filter(c => c.U === 20);
console.log(`|U|=20 ordered combos: ${u20.length}`);
const pat20 = new Map();
for (const c of u20) { const p = [c.s12, c.s13, c.s23].sort((a, b) => b - a).join(","); pat20.set(p, (pat20.get(p) || 0) + 1); }
console.log("|U|=20 patterns (s12,s13,s23 desc):", JSON.stringify([...pat20.entries()].sort()));

// ---------- Part B: |U|=20 ターム化と E₃ ----------
console.log("\n=== Part B: |U|=20 unordered ターム・R 分割・E₃ ===");
// 同一 unordered 組は「両隣と共有する頂点」をアンカーとして何通りでも現れる。
// 表現数 R = #(両隣と共有する頂点) で割ってちょうど 1 回にする。
function repCount(s12, s13, s23) {
  return (s12 > 0 && s13 > 0 ? 1 : 0) + (s12 > 0 && s23 > 0 ? 1 : 0) + (s13 > 0 && s23 > 0 ? 1 : 0);
}
const seen = new Set();
const terms20 = [];
for (const c of u20) {
  const key = [c.i, [[c.j, c.d12], [c.l, c.d13]].sort((a, b) => a[0] - b[0] || a[1] - b[1]).map(p => p[0] + ":" + p[1]).join("|")].join("|");
  if (seen.has(key)) continue;
  seen.add(key);
  terms20.push({ ...c, R: repCount(c.s12, c.s13, c.s23) });
}
console.log(`unordered |U|=20 terms: ${terms20.length}`);
const rDist = new Map();
for (const t of terms20) { const p = `pat=${[t.s12, t.s13, t.s23].sort((a, b) => b - a).join(",")},R=${t.R}`; rDist.set(p, (rDist.get(p) || 0) + 1); }
console.log("term classes:", JSON.stringify([...rDist.entries()].sort()));

// BigInt 分数ユーティリティ
const F = (n, d) => ({ n: BigInt(n), d: d === undefined ? 1n : BigInt(d) });
function gcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fsimp(f) { if (f.d < 0n) { f.n = -f.n; f.d = -f.d; } const g = gcd(f.n, f.d) || 1n; if (g > 1n) { f.n /= g; f.d /= g; } return f; }
const fadd = (a, b) => fsimp({ n: a.n * b.d + b.n * a.d, d: a.d * b.d });
const fmul = (a, b) => fsimp({ n: a.n * b.n, d: a.d * b.d });
const fdiv = (a, b) => fsimp({ n: a.n * b.d, d: a.d * b.n });
function fstr(f, digits = 12) { const s = f.n < 0n ? "-" : ""; const n = f.n < 0n ? -f.n : f.n; const ip = n / f.d, fp = (n % f.d) * (10n ** BigInt(digits + 8)) / f.d; return s + ip.toString() + "." + fp.toString().padStart(digits + 8, "0").slice(0, digits); }
function pi7(u) { let p = 1n; for (let j = 0n; j < BigInt(u); j++) p *= (7n - j); return p; }

// ε₃(lead)·m¹² → E₃: δ₃(lead) = Σ [m−a3]+·Π_r Π_{j<u_r}(7−j)/(m−j) / R
//   先頭: m⁻¹⁹·Σ(Π7u/R)、δ₁ = N·[42/(m(m−1))]⁴ ~ γ·42⁴·m⁻⁷
//   E₃ = Σ_active (Π7u)/(R·γ·42⁴)
const REGIME_END = [73, 2773, 105301, 1067653, 1893727, 2000001];
console.log("\nregime 別の先頭定数 E₃ = lim ε₃(lead)·m¹²:");
const regimeTerms = [];
for (let k = 1; k <= 6; k++) {
  const act = activeTypes(k);
  const gamma = 2 * k - 1;
  // 活性条件: 3 型とも regime 内 + a3 < END（a3 = END では計数 [m−a3]+ が
  // regime 内で常に 0、m ≥ a3+1 から活性）
  const terms = terms20.filter(t => act.includes(t.i) && act.includes(t.j) && act.includes(t.l) && t.a3 < REGIME_END[k - 1]);
  let E3 = F(0n);
  for (const t of terms) {
    const P7 = t.u.reduce((p, u) => fmul(p, F(pi7(u))), F(1n));
    E3 = fadd(E3, fdiv(P7, F(BigInt(t.R) * BigInt(gamma) * 42n ** 4n)));
  }
  console.log(`k=${k}: active terms=${terms.length}  E₃=${fstr(E3, 10)} = ${E3.n}/${E3.d}`);
  regimeTerms.push({ k, n: terms.length, E3: `${E3.n}/${E3.d}` });
}

// ---------- Part C: 直接 3 円組列挙（m=500, m=2774） ----------
console.log("\n=== Part C: 直接列挙による交差検証 ===");
function directTriples(m, k) {
  const types = activeTypes(k);
  const circles = [];
  for (const i of types) for (let S = W[i]; S <= 2 * m - 2 - W[i]; S += 2) circles.push({ i, S });
  const N = circles.length;
  const partners = Array.from({ length: N }, () => []);
  for (let u = 0; u < N; u++) {
    const cu = circles[u];
    for (let v = u + 1; v < N; v++) {
      const cv = circles[v];
      if (pairShared(cu.i, cu.S, cv.i, cv.S) > 0) { partners[u].push(v); partners[v].push(u); }
    }
  }
  // 3 円組: 各頂点 u の partner pair から。両隣と共有する頂点をアンカーとする
  // 表現は組ごとに R 個あるので、sorted-index キーで dedup して 1 回だけ処理。
  let bad = 0, u20count = 0;
  const uDistD = new Map(), patDist = new Map();
  const seenT = new Set();
  for (let u = 0; u < N; u++) {
    const ps = partners[u];
    for (let a = 0; a < ps.length; a++) for (let b = a + 1; b < ps.length; b++) {
      const idx = [u, ps[a], ps[b]].sort((x, y) => x - y);
      const key = idx.join(",");
      if (seenT.has(key)) continue;
      // u が両隣と共有していることが partner pair の構成上保証されている。
      // ただし dedup 後のこの表現のアンカーは u とは限らない → 全対の共有を再計算
      const [x, y, z] = idx;
      const sxy = pairShared(circles[x].i, circles[x].S, circles[y].i, circles[y].S);
      const sxz = pairShared(circles[x].i, circles[x].S, circles[z].i, circles[z].S);
      const syz = pairShared(circles[y].i, circles[y].S, circles[z].i, circles[z].S);
      const total = sxy + sxz + syz;
      if (total < 4) { seenT.add(key); continue; } // |U| ≥ 21（先頭項外）
      const uv = uVector(circles[x].i, circles[x].S, circles[y].i, circles[y].S, circles[z].i, circles[z].S);
      const U = uv[0] + uv[1] + uv[2] + uv[3];
      seenT.add(key);
      if (U <= 19) { bad++; continue; } // |U| ≤ 19 は存在しないはず
      uDistD.set(U, (uDistD.get(U) || 0) + 1);
      if (U === 20) {
        u20count++;
        patDist.set([sxy, sxz, syz].sort((p, q) => q - p).join(","), (patDist.get([sxy, sxz, syz].sort((p, q) => q - p).join(",")) || 0) + 1);
      }
    }
  }
  return { N, u20count, bad, uDistD: [...uDistD.entries()].sort((a, b) => a[0] - b[0]), patDist: [...patDist.entries()].sort() };
}
for (const [m, k] of [[500, 2], [2774, 3]]) {
  const t0 = Date.now();
  const r = directTriples(m, k);
  const act = activeTypes(k);
  let pred = 0;
  for (const t of terms20) {
    if (!act.includes(t.i) || !act.includes(t.j) || !act.includes(t.l)) continue;
    pred += Math.max(0, m - t.a3) / t.R;
  }
  const ok = Math.abs(pred - r.u20count) < 1e-6; // /R の浮動小数点誤差を許容
  console.log(`m=${m} k=${k}: N=${r.N} |U|=20 triples(direct)=${r.u20count} bad(U≤19)=${r.bad} ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  console.log(`  direct U-dist(total≥4): ${JSON.stringify(r.uDistD)}  patterns(U=20): ${JSON.stringify(r.patDist)}`);
  console.log(`  algebra Σ[m−a3]+/R = ${pred}  ${ok ? "MATCH" : "MISMATCH!"}`);
}

console.log("\n=== 結論 ===");
console.log(`triangles: ${nTri} / min|U|: ${minU} / |U|=20 terms: ${terms20.length}`);
const out = {
  date: "2026-12-11",
  triangles: nTri, minU, orderedCombos: combos.length,
  uDist: Object.fromEntries([...uDist.entries()].sort((a, b) => a[0] - b[0])),
  pat20: Object.fromEntries(pat20),
  terms20: terms20.map(t => ({ anchor: TYPES[t.i].name, p1: TYPES[t.j].name, p2: TYPES[t.l].name, d12: t.d12, d13: t.d13, s: [t.s12, t.s13, t.s23], R: t.R, a3: t.a3, u: t.u })),
  regimeTerms,
};
require("fs").writeFileSync(__dirname + "/../output/eps3_leading_star.json", JSON.stringify(out, null, 2));
console.log("written: output/eps3_leading_star.json");
