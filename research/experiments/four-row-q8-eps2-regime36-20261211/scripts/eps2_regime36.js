#!/usr/bin/env node
// eps2_regime36.js — 4×m・q=8: ε₂ 閉形式の regime 3..6 への拡張 + K2053 T2/T3 の検証
//
// 前提（K0317 census）: 4×m・q=8 の 8点円は 11 型（局所 L + 増加 5 型と鏡像 5 型）。
//   円は (型, S) で特定される: S = 2×中心列（奇数）, 行 r の 2 点は ((S−w_r)/2, r), ((S+w_r)/2, r)。
//   S ∈ [max(w), 2m−2−max(w)]（刻み 2）→ 型あたり max(0, m−max(w)) 個。
//   N(m) = Σ型 max(0, m−W) = (2k−1)m + ν_k（regime k）。
//
// Part A（代数）: 型対 × オフセット代数で c14/c15/c16 の完全閉形式を導出。
//   2 円 (i,S),(j,S') の行 r での点共有 ⟺ |S−S'| ∈ {|w_r−w'_r|, w_r+w'_r|}（同型は |d|=2w_r、d≠0）。
//   ペア数 count(m,i,j,d) = #{S: S∈R_i, S−d∈R_j} = max(0, m−a), a=(max(Wi,Wj−d)+max(Wi,Wj+d))/2。
//   したがって各 (型対,|d|,符号) はちょうど1個の [m−a]₊ 項。
//   u-vector: 2共有 → {3,3,4,4}（行 {0,3} または {1,2}）、1共有 → {3,4,4,4}、分離 → {4,4,4,4}。
//   per-pair IE 因子（行独立性）: Π_r C(m−u_r,7−u_r)/C(m,7)。
//     2共有: C(m−3,4)²C(m−4,3)²/C(m,7)⁴ = R14·C(m−2,5)⁴/C(m,7)⁴
//     1共有: C(m−3,4)C(m−4,3)³/C(m,7)⁴ = R15·C(m−2,5)⁴/C(m,7)⁴
//     分離:  C(m−4,3)⁴/C(m,7)⁴          = R16·C(m−2,5)⁴/C(m,7)⁴
//   ε₂(m) = −[c14·R14+c15·R15+c16·R16]/N。
// Part B（直接列挙）: regime 3 のサンプル m で円を直接生成し全ペア列挙（IE エンジン非依存）。
// Part C（Laurent）: BigInt 厳密級数で ε₂·m⁶ = −C_k(1+a_k/m+b_k/m²+e_k/m³+…) を計算。
// Part D（K2053 整合）: c_k = a_k − i_k（i_k = ε_model·m⁶ の内部 1/m 係数）と
//   T3 の閉形式 16(k−1)+4(2k−1)²/(4k−3) を比較。T2 の C_k = 10⁴·α14/γ と比較。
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
const REGIME_END = [73, 2773, 105301, 1067653, 1893727, 2000001]; // k=1..6, k=6 は census 上限
const activeTypes = k => Array.from({ length: 2 * k - 1 }, (_, i) => i);
const circleCount = (m, i) => Math.max(0, m - W[i]);

// ---------- Part A: 型対×オフセット代数 ----------
function sharedRowsAtAbsD(i, j, ad) {
  const rows = [];
  for (let r = 0; r < 4; r++) {
    const wi = TYPES[i].w[r], wj = TYPES[j].w[r];
    if (i === j) { if (ad === 2 * wi) rows.push(r); }
    else {
      if (wi !== wj && ad === Math.abs(wi - wj)) rows.push(r);
      if (ad === wi + wj) rows.push(r);
    }
  }
  return rows;
}
function algebraTerms(k) {
  const types = activeTypes(k), terms = [];
  for (let a = 0; a < types.length; a++) for (let b = a; b < types.length; b++) {
    const i = types[a], j = types[b];
    const cand = new Set();
    for (let r = 0; r < 4; r++) {
      const wi = TYPES[i].w[r], wj = TYPES[j].w[r];
      if (i === j) cand.add(2 * wi);
      else { if (wi !== wj) cand.add(Math.abs(wi - wj)); cand.add(wi + wj); }
    }
    for (const ad of cand) {
      if (ad === 0) continue;
      const rows = sharedRowsAtAbsD(i, j, ad);
      const s = rows.length;
      if (s === 0) continue;
      if (s >= 3) throw new Error(`3+ shared: ${TYPES[i].name}-${TYPES[j].name} |d|=${ad} rows=${rows}`);
      if (s === 2) {
        const ok = ((rows[0] === 0 && rows[1] === 3) || (rows[0] === 1 && rows[1] === 2));
        if (!ok) throw new Error(`2-shared rows not {0,3}/{1,2}: ${TYPES[i].name}-${TYPES[j].name} |d|=${ad} rows=${rows}`);
      }
      const signs = (i === j) ? [ad] : [ad, -ad];
      for (const d of signs) {
        const br = (Math.max(W[i], W[j] - d) + Math.max(W[i], W[j] + d)) / 2;
        if (!Number.isInteger(br)) throw new Error(`non-integer breakpoint ${TYPES[i].name}-${TYPES[j].name} d=${d}`);
        terms.push({ pair: TYPES[i].name + (i === j ? "" : "-" + TYPES[j].name), absd: ad, d, s, rows: rows.join(","), a: br, cls: s === 2 ? 14 : 15 });
      }
    }
  }
  return terms;
}
function evalTerms(terms, m) {
  let c14 = 0, c15 = 0;
  for (const t of terms) { const c = Math.max(0, m - t.a); if (t.cls === 14) c14 += c; else c15 += c; }
  return { c14, c15 };
}
function aggregate(terms) {
  const by = new Map();
  for (const t of terms) {
    const key = t.cls + ":" + t.a;
    by.set(key, (by.get(key) || 0) + 1);
  }
  return [...by.entries()].map(([k, c]) => ({ cls: +k.split(":")[0], a: +k.split(":")[1], coeff: c }))
    .sort((x, y) => x.cls - y.cls || x.a - y.a);
}
function linearForm(terms, regimeEnd) {
  // regime 内で活性な項のみ（a ≤ regimeEnd）で α·m+β を組む
  let a14 = 0n, b14 = 0n, a15 = 0n, b15 = 0n, inactive = 0;
  for (const t of terms) {
    if (t.a > regimeEnd) { inactive++; continue; }
    if (t.cls === 14) { a14 += 1n; b14 -= BigInt(t.a); }
    else { a15 += 1n; b15 -= BigInt(t.a); }
  }
  return { a14, b14, a15, b15, inactive, maxA: Math.max(...terms.filter(t => t.a <= regimeEnd).map(t => t.a), 0) };
}

// ---------- Part B: 直接全ペア列挙 ----------
function direct(m, k, { filtered = true } = {}) {
  const types = activeTypes(k), NT = types.length;
  const S = [], TI = [], R0 = [], R1 = [], R2 = [], R3 = [];
  for (const i of types) {
    for (let s = W[i]; s <= 2 * m - 2 - W[i]; s += 2) {
      S.push(s); TI.push(i);
      R0.push(TYPES[i].w[0]); R1.push(TYPES[i].w[1]); R2.push(TYPES[i].w[2]); R3.push(TYPES[i].w[3]);
    }
  }
  const N = S.length;
  const nExpect = types.reduce((s, i) => s + circleCount(m, i), 0);
  if (N !== nExpect) throw new Error(`N mismatch m=${m}: ${N} vs ${nExpect}`);
  // 型対ごとのオフセット集合（フィルタ用; 共有⟹|d|∈オフセットは初等）
  const offs = [];
  for (let a = 0; a < NT; a++) for (let b = 0; b < NT; b++) {
    const i = types[a], j = types[b], st = new Set();
    for (let r = 0; r < 4; r++) {
      const wi = TYPES[i].w[r], wj = TYPES[j].w[r];
      if (i === j) st.add(2 * wi);
      else { if (wi !== wj) st.add(Math.abs(wi - wj)); st.add(wi + wj); }
    }
    offs[a * NT + b] = st;
  }
  let c14 = 0, c15 = 0, bad3 = 0, badRows = 0, candidates = 0;
  for (let u = 0; u < N; u++) {
    const Su = S[u], tu = TI[u];
    const ua0 = Su - R0[u], ua1 = Su + R0[u], ub0 = Su - R1[u], ub1 = Su + R1[u];
    const uc0 = Su - R2[u], uc1 = Su + R2[u], ud0 = Su - R3[u], ud1 = Su + R3[u];
    for (let v = u + 1; v < N; v++) {
      const Sv = S[v];
      if (filtered) {
        const tv = TI[v];
        if (!offs[tu * NT + tv].has(Math.abs(Su - Sv))) continue;
      }
      candidates++;
      const va0 = Sv - R0[v], va1 = Sv + R0[v];
      const s0 = (ua0 === va0 ? 1 : 0) + (ua0 === va1 ? 1 : 0) + (ua1 === va0 ? 1 : 0) + (ua1 === va1 ? 1 : 0);
      const vb0 = Sv - R1[v], vb1 = Sv + R1[v];
      const s1 = (ub0 === vb0 ? 1 : 0) + (ub0 === vb1 ? 1 : 0) + (ub1 === vb0 ? 1 : 0) + (ub1 === vb1 ? 1 : 0);
      const vc0 = Sv - R2[v], vc1 = Sv + R2[v];
      const s2 = (uc0 === vc0 ? 1 : 0) + (uc0 === vc1 ? 1 : 0) + (uc1 === vc0 ? 1 : 0) + (uc1 === vc1 ? 1 : 0);
      const vd0 = Sv - R3[v], vd1 = Sv + R3[v];
      const s3 = (ud0 === vd0 ? 1 : 0) + (ud0 === vd1 ? 1 : 0) + (ud1 === vd0 ? 1 : 0) + (ud1 === vd1 ? 1 : 0);
      const sh = s0 + s1 + s2 + s3;
      if (sh >= 3) bad3++;
      else if (sh === 2) {
        c14++;
        const rows = [];
        if (s0 === 1) rows.push(0); if (s1 === 1) rows.push(1); if (s2 === 1) rows.push(2); if (s3 === 1) rows.push(3);
        const sameRowDouble = (s0 === 2 || s1 === 2 || s2 === 2 || s3 === 2);
        if (sameRowDouble || rows.length !== 2 || !((rows[0] === 0 && rows[1] === 3) || (rows[0] === 1 && rows[1] === 2))) badRows++;
      }
      else if (sh === 1) c15++;
    }
  }
  return { N, c14, c15, c16: N * (N - 1) / 2 - c14 - c15 - bad3, bad3, badRows, candidates };
}

// ---------- Part C/D: BigInt 厳密 Laurent ----------
const F = (n, d) => ({ n: BigInt(n), d: d === undefined ? 1n : BigInt(d) });
function gcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fsimp(f) { if (f.d === 0n) throw new Error("fraction with zero denominator"); if (f.d < 0n) { f.n = -f.n; f.d = -f.d; } const g = gcd(f.n, f.d) || 1n; if (g > 1n) { f.n /= g; f.d /= g; } return f; }
const fadd = (a, b) => fsimp({ n: a.n * b.d + b.n * a.d, d: a.d * b.d });
const fsub = (a, b) => fsimp({ n: a.n * b.d - b.n * a.d, d: a.d * b.d });
const fmul = (a, b) => fsimp({ n: a.n * b.n, d: a.d * b.d });
const fdiv = (a, b) => fsimp({ n: a.n * b.d, d: a.d * b.n });
const feq = (a, b) => a.n * b.d === b.n * a.d;
function fstr(f, digits = 24) {
  const s = f.n < 0n ? "-" : ""; const n = f.n < 0n ? -f.n : f.n;
  const ip = n / f.d, fp = (n % f.d) * (10n ** BigInt(digits + 8)) / f.d;
  const fps = fp.toString().padStart(digits + 8, "0").slice(0, digits);
  return s + ip.toString() + "." + fps;
}
const L = 9;
const sZero = () => Array.from({ length: L }, () => F(0n));
function smul(a, b) { const r = sZero(); for (let i = 0; i < L; i++) { if (a[i].n === 0n) continue; for (let j = 0; j + i < L; j++) { if (b[j].n === 0n) continue; r[i + j] = fadd(r[i + j], fmul(a[i], b[j])); } } return r; }
function sadd(a, b) { return a.map((x, i) => fadd(x, b[i])); }
function sdiv(a, b) { const r = sZero(); for (let n = 0; n < L; n++) { let acc = a[n]; for (let i = 1; i <= n; i++) acc = fsub(acc, fmul(b[i], r[n - i])); r[n] = fdiv(acc, b[0]); } return r; }
function sscal(a, c) { return a.map(x => fmul(x, c)); }
function binomNeg(c, n) { // (1-cx)^(-n) = Σ_j C(n+j-1,j) (cx)^j
  const nb = BigInt(n);
  const r = sZero(); r[0] = F(1n);
  for (let j = 1; j < L; j++) {
    let coef = F(1n);
    for (let t = 1n; t < nb; t++) coef = fmul(coef, F(BigInt(j) + t, t)); // Π_{t=1..n-1} (j+t)/t = C(n+j-1,j)
    r[j] = fmul(coef, F(BigInt(c) ** BigInt(j), 1n));
  }
  return r;
}
const shift1 = a => [F(0n), ...a.slice(0, L - 1)];

function laurent(k) {
  const types = activeTypes(k);
  const terms = algebraTerms(k);
  const end = REGIME_END[k - 1];
  const lf = linearForm(terms, end);
  const gamma = BigInt(2 * k - 1);
  const nu = BigInt(-types.reduce((s, i) => s + W[i], 0));
  // c16 = (N²−N)/2 − c14 − c15, N = γm+ν → c16·x² (x=1/m):
  const q0 = fdiv(fmul(F(gamma), F(gamma)), F(2n));              // γ²/2
  const q1 = fsub(fdiv(fsub(fmul(F(2n), fmul(F(gamma), F(nu))), F(gamma)), F(2n)), fadd(F(lf.a14), F(lf.a15))); // (2γν−γ)/2 − α14 − α15
  const q2 = fsub(fdiv(fsub(fmul(F(nu), F(nu)), F(nu)), F(2n)), fadd(F(lf.b14), F(lf.b15))); // (ν²−ν)/2 − β14 − β15
  const g14 = smul(binomNeg(2, 4), binomNeg(3, 2));
  const g15 = smul(binomNeg(2, 4), binomNeg(3, 3));
  const g16 = smul(binomNeg(2, 4), binomNeg(3, 4));
  // T(x) = x·S(x), S = c14·R̄14+c15·R̄15+c16·R̄16
  const p14 = [F(lf.a14), F(lf.b14), ...Array(L - 2).fill(0n).map(() => F(0n))];
  const p15 = [F(lf.a15), F(lf.b15), ...Array(L - 2).fill(0n).map(() => F(0n))];
  const p16 = [q0, q1, q2, ...Array(L - 3).fill(0n).map(() => F(0n))];
  const t14 = sscal(smul(p14, g14), F(10000n));
  const t15 = sscal(shift1(smul(p15, g15)), F(40000n));
  const t16 = sscal(shift1(smul(p16, g16), ), F(160000n));
  const T = sadd(sadd(t14, t15), t16);
  const Nser = [F(gamma), F(nu), ...Array(L - 2).fill(0n).map(() => F(0n))];
  const eps = sscal(sdiv(T, Nser), F(-1n));       // ε₂·m⁶ = −T/(γ+νx)
  const epsm = sscal(sdiv(t14, Nser), F(-1n));    // ε_model·m⁶
  const Ck = fmul(F(-1n), eps[0]); // 正値化: ε₂m⁶ = −Ck(1+…)
  const ak = fdiv(eps[1], eps[0]); const bk = fdiv(eps[2], eps[0]); const ek = fdiv(eps[3], eps[0]);
  const ik = fdiv(epsm[1], epsm[0]);
  const ck = fsub(ak, ik);
  const ckT3 = fadd(F(16n * BigInt(k - 1)), fdiv(F(4n * (2n * BigInt(k) - 1n) ** 2n), F(4n * BigInt(k) - 3n)));
  return { k, terms, lf, gamma, nu, eps, epsm, Ck, ak, bk, ek, ik, ck, ckT3 };
}

// 厳密評価と残差チェック
function exactCheck(k, m) {
  const r = laurent(k);
  const { lf, gamma, nu } = r;
  const mB = BigInt(m);
  if (BigInt(m) < BigInt(r.lf.maxA)) throw new Error(`m=${m} below maxA=${r.lf.maxA} for k=${k}`);
  const c14 = lf.a14 * mB + lf.b14, c15 = lf.a15 * mB + lf.b15;
  const N = gamma * mB + nu;
  const c16 = (N * (N - 1n)) / 2n - c14 - c15;
  // ε₂·m⁶ = −[c14·R̄14+c15·R̄15+c16·R̄16], R̄14 = 10⁴m⁶/((m−2)⁴(m−3)²) 等
  const mm2 = mB - 2n, mm3 = mB - 3n, m6 = mB ** 6n;
  const R14 = fdiv(F(10000n * m6), F(mm2 ** 4n * mm3 ** 2n));
  const R15 = fdiv(F(40000n * m6), F(mm2 ** 4n * mm3 ** 3n));
  const R16 = fdiv(F(160000n * m6), F(mm2 ** 4n * mm3 ** 4n));
  const S = fadd(fadd(fmul(F(c14), R14), fmul(F(c15), R15)), fmul(F(c16), R16));
  const exact = fsimp({ n: -S.n * 1n, d: S.d * N });
  // series 予測: −Ck(1+a/m+b/m²+e/m³)
  const { Ck, ak, bk, ek } = r;
  const inv = fdiv(F(1n), F(mB));
  const pred = fmul(F(-1n), fmul(Ck, fadd(fadd(fadd(F(1n), fmul(ak, inv)), fmul(bk, fmul(inv, inv))), fmul(ek, fmul(inv, fmul(inv, inv))))));
  const diff = fsub(exact, pred);
  const diffm4 = fmul(diff, F(mB ** 4n));
  return { k, m, c14: c14.toString(), c15: c15.toString(), N: N.toString(), exact: fstr(exact, 8), pred: fstr(pred, 8), diff_m4: fstr(diffm4, 6) };
}

// ---------- 実行 ----------
const out = { date: "2026-12-11", claim: "4xm q8 eps2 closed form regimes 1..6 (K0317 census)" };
console.log("=== Part A: 型対×オフセット代数（項リスト） ===");
out.regimes = [];
for (let k = 1; k <= 6; k++) {
  const terms = algebraTerms(k);
  const agg = aggregate(terms);
  const lfIn = linearForm(terms, REGIME_END[k - 1]);
  const lfFull = linearForm(terms, Infinity);
  console.log(`k=${k}: terms=${terms.length} (c14=${terms.filter(t => t.cls === 14).length}, c15=${terms.filter(t => t.cls === 15).length})`);
  console.log(`  within-regime (a<=${REGIME_END[k - 1]}): alpha14=${lfIn.a14} beta14=${lfIn.b14} alpha15=${lfIn.a15} beta15=${lfIn.b15} inactive=${lfIn.inactive} maxA=${lfIn.maxA}`);
  console.log(`  full (all terms): alpha14=${lfFull.a14} beta14=${lfFull.b14} alpha15=${lfFull.a15} beta15=${lfFull.b15}`);
  out.regimes.push({ k, nTerms: terms.length, aggWithin: aggregate(terms.filter(t => t.a <= REGIME_END[k - 1])), lfWithin: lfIn, lfFull });
}
console.log("\n=== Part B: regime 3 直接全ペア列挙（交差検証） ===");
out.direct = [];
const SAMPLES = [2774, 3002, 3495, 4937, 5547];
for (const m of SAMPLES) {
  const t0 = Date.now();
  const d3 = direct(m, 3, { filtered: true });
  const alg = evalTerms(algebraTerms(3), m);
  const ok = d3.c14 === alg.c14 && d3.c15 === alg.c15 && d3.bad3 === 0 && d3.badRows === 0;
  console.log(`m=${m}: N=${d3.N} pairs=${d3.N * (d3.N - 1) / 2} cand=${d3.candidates} ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  console.log(`  direct: c14=${d3.c14} c15=${d3.c15} c16=${d3.c16} bad3=${d3.bad3} badRows=${d3.badRows}`);
  console.log(`  algebra: c14=${alg.c14} c15=${alg.c15} c16=${d3.N * (d3.N - 1) / 2 - alg.c14 - alg.c15}  ${ok ? "MATCH" : "MISMATCH!"}`);
  out.direct.push({ m, ...d3, algC14: alg.c14, algC15: alg.c15, ok });
  if (!ok) throw new Error("mismatch at m=" + m);
}
// フィルタ未使用の完全独立実行（m=2774）でフィルタ自体を検証
{
  const dUnf = direct(2774, 3, { filtered: false });
  const dF = out.direct.find(o => o.m === 2774);
  const ok = dUnf.c14 === dF.c14 && dUnf.c15 === dF.c15 && dUnf.bad3 === 0;
  console.log(`unfiltered m=2774: c14=${dUnf.c14} c15=${dUnf.c15} bad3=${dUnf.bad3} badRows=${dUnf.badRows} — filter validation ${ok ? "PASS" : "FAIL"}`);
  out.filterValidation = { ...dUnf, ok };
  if (!ok) throw new Error("filter validation failed");
}
console.log("\n=== Part C/D: Laurent 係数と K2053 T2/T3 整合 ===");
out.laurent = [];
for (let k = 1; k <= 6; k++) {
  const r = laurent(k);
  const CkT2 = fdiv(fmul(F(10000n), F(8n * BigInt(k) - 6n)), F(2n * BigInt(k) - 1n));
  const t2ok = feq(r.Ck, CkT2);
  const t3ok = feq(r.ck, r.ckT3);
  console.log(`k=${k}: C_k=${fstr(r.Ck, 4)} (T2 claim ${fstr(CkT2, 4)} ${t2ok ? "MATCH" : "DIFFERS"})`);
  console.log(`  a_k=${fstr(r.ak, 8)} b_k=${fstr(r.bk, 8)} e_k=${fstr(r.ek, 8)}`);
  console.log(`  i_k=${fstr(r.ik, 8)}  c_k=a−i=${fstr(r.ck, 8)} (T3 claim ${fstr(r.ckT3, 8)} ${t3ok ? "MATCH" : "DIFFERS"})`);
  out.laurent.push({
    k, Ck: fstr(r.Ck, 12), ak: fstr(r.ak, 12), bk: fstr(r.bk, 12), ek: fstr(r.ek, 12),
    ik: fstr(r.ik, 12), ck: fstr(r.ck, 12), ckT3: fstr(r.ckT3, 12), t2ok, t3ok,
    ak_frac: `${r.ak.n}/${r.ak.d}`, bk_frac: `${r.bk.n}/${r.bk.d}`, ek_frac: `${r.ek.n}/${r.ek.d}`,
    ck_frac: `${r.ck.n}/${r.ck.d}`, ik_frac: `${r.ik.n}/${r.ik.d}`,
  });
}
console.log("\n=== 厳密評価と残差チェック（O(m⁻⁴)） ===");
out.exact = [];
const MCHECK = { 1: 60, 2: 2500, 3: 100000, 4: 1000000, 5: 1890000, 6: 2000000 };
for (let k = 1; k <= 6; k++) {
  const e = exactCheck(k, MCHECK[k]);
  console.log(`k=${k} m=${e.m}: exact=${e.exact} pred=${e.pred} diff·m⁴=${e.diff_m4}`);
  out.exact.push(e);
}
// k=6 の「census 外全力」版（分類は census までしか保証されない点を注記）
{
  const r = laurent(6);
  const terms = algebraTerms(6), lfFull = linearForm(terms, Infinity);
  console.log(`\nk=6 beyond-census (hypothetical, all ${terms.length} terms active): alpha14=${lfFull.a14} alpha15=${lfFull.a15}`);
  console.log(`  → T2 の −10⁴·42/11 と T3 の 2164/21 は m ≥ 3787455 でしか実現しない（census 外）`);
  out.k6_beyond = { alpha14: lfFull.a14.toString(), alpha15: lfFull.a15.toString(), note: "requires m >= 3787455, outside K0317 census" };
}
const fs = require("fs");
fs.mkdirSync(__dirname + "/../output", { recursive: true });
fs.writeFileSync(__dirname + "/../output/eps2_regime36_summary.json", JSON.stringify(out, (k, v) => typeof v === "bigint" ? v.toString() : v, 2));
console.log("\nwritten: output/eps2_regime36_summary.json");
