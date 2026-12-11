#!/usr/bin/env node
// eps2_asymptotic.js — 完全閉形式 ε₂(m)（IE 第2レベル相対補正、regime 2）の
// 漸近展開の厳密決定: BigInt 有理級数演算による Laurent 係数の exact 導出 + 数値交差検証
//
//   ε₂(m) = −[c14·R14 + c15·R15 + c16·R16]/N
//   R14 = 10⁴/((m−2)⁴(m−3)²), R15 = 4·10⁴/((m−2)⁴(m−3)³), R16 = 1.6·10⁵/((m−2)⁴(m−3)⁴)
//   c14 = 10m−866, c15 = 40m−3376, c16 = (9/2)m²−(997/2)m+15417, N = 3m−149
//   （線形領域 m ≥ 147; c16 は C(N,2)−c14−c15 の展開。t16 項の x 級数は
//    4.8·x²·(c16/N)·A·D で、c16/N = (3/2)m·(1−(997/9)x+3426x²)·E から導出）
//
//   x = 1/m として g(x) := ε₂·m⁶/(−10⁵/3) = E·A·P と書け、
//     E = (1−(149/3)x)⁻¹, A = (1−2x)⁻⁴,
//     P = (1−(433/5)x)·B + 16x·(1−(422/5)x)·C + [(36/5)x−(3988/5)x²+(123336/5)x³]·D
//     B = (1−3x)⁻², C = (1−3x)⁻³, D = (1−3x)⁻⁴
//   （P の各項は t14, t15, t16 の (3/10⁵)·m⁶ 規格化: t16·m⁶·(3/10⁵)
//     = [(36/5)x−(3988/5)x²+(123336/5)x³]·E·A·D（c16/N = (3/2)m·(1−(997/9)x+3426x²)·E）
//
//   g(x) = 1 + a·x + b·x² + e3·x³ + O(x⁴) の a, b, e3 を厳密に計算する。
//   主張: a = 4/15, b = −126727/45, e3 = −21473432/135。
//   K2053 T3 (k=2) との関係: c₂ = 116/5 = a + 344/15（344/15 は
//   ε_model = −K(m)B(m)/N(m) 内部の 1/m 係数 −344/15 の符号反転分）。

// ---- BigInt 有理数 ----
const F = (n, d = 1n) => ({ n, d });
function fadd(a, b) { return F(a.n * b.d + b.n * a.d, a.d * b.d); }
function fsub(a, b) { return F(a.n * b.d - b.n * a.d, a.d * b.d); }
function fmul(a, b) { return F(a.n * b.n, a.d * b.d); }
function fdiv(a, b) { return F(a.n * b.d, a.d * b.n); }
function fsimp(a) { const g = (x, y) => y === 0n ? x : g(y, x % y); const d = g(a.n < 0n ? -a.n : a.n, a.d); return F(a.n / d, a.d / d); }
function feq(a, b) { return a.n * b.d === b.n * a.d; }
function fstr(a, digits = 20) {
  const s = a.n < 0n ? "-" : ""; const n = a.n < 0n ? -a.n : a.n;
  const ip = n / a.d; const fp = (n % a.d) * 10n ** BigInt(digits + 8) / a.d;
  const fps = fp.toString().padStart(digits + 8, "0").slice(0, digits);
  return s + ip.toString() + "." + fps;
}
const R = (p, q) => F(BigInt(p), BigInt(q)); // 有理数リテラル

// ---- 有理係数ベキ級数（長さ 4: [x⁰..x³]）----
const sAdd = (u, v) => u.map((c, i) => fadd(c, v[i]));
const sSub = (u, v) => u.map((c, i) => fsub(c, v[i]));
const sMul = (u, v) => { const r = Array(4).fill(F(0n)); for (let i = 0; i < 4; i++) for (let j = 0; i + j < 4; j++) r[i + j] = fadd(r[i + j], fmul(u[i], v[j])); return r; };
const sScale = (c, u) => u.map(x => fmul(c, x));
// (1 − t·x)⁻ⁿ = Σ C(n+k−1, k)·(t·x)^k
const geom = (t, n) => { let binom = 1n; const r = []; for (let k = 0; k < 4; k++) { r.push(fsimp(fmul(R(binom, 1n), F(BigInt(t) ** BigInt(k), 1n)))); binom = binom * BigInt(n + k) / BigInt(k + 1); } return r; };
// (1 − t·x)·u
const sOneMinus = (t, u) => sSub(u, sScale(F(BigInt(t), 1n), [F(0n), ...u.slice(0, 3)]));

// ---- 級数構築 ----
// (1 − (p/q)x)⁻^n の係数: c_k = C(n+k−1,k)·p^k/q^k
function geomR(t /* [p,q] */, n) {
  // (1 − (p/q)x)⁻^n の係数: c_k = C(n+k−1,k)·p^k/q^k
  let binom = 1n; const r = [];
  for (let k = 0; k < 4; k++) {
    r.push(fsimp(fmul(R(binom, 1n), F(BigInt(t[0]) ** BigInt(k), BigInt(t[1]) ** BigInt(k)))));
    binom = binom * BigInt(n + k) / BigInt(k + 1);
  }
  return r;
}
const Es = geomR([149, 3], 1);
const As = geom(2, 4);
const Bs = geom(3, 2);
const Cs = geom(3, 3);
const Ds = geom(3, 4);

// P = (1−(433/5)x)·B + 16x·(1−(422/5)x)·C + [(36/5)x−(3988/5)x²+(123336/5)x³]·D
const P1 = sSub(Bs, sScale(F(433n, 5n), [F(0n), ...Bs.slice(0, 3)])); // (1−(433/5)x)·B
const P2 = sMul([F(0n), R(16, 1), F(0n), F(0n)], sSub(Cs, sScale(F(422n, 5n), [F(0n), ...Cs.slice(0, 3)]))); // 16x(1−(422/5)x)C
const t16series = [F(0n), F(36n, 5n), F(-3988n, 5n), F(123336n, 5n)];
const P3 = sMul(t16series, Ds);
const Ps = sAdd(sAdd(P1, P2), P3);

// g = E·A·P
const gSeries = sMul(sMul(Es, As), Ps);
const [g0, g1, g2, g3] = gSeries.map(fsimp);

console.log("=== ε₂ 閉形式の Laurent 展開（厳密・BigInt 有理級数） ===");
console.log("g(x) = ε₂·m⁶/(−10⁵/3) = 1 + a/m + b/m² + e3/m³ + O(m⁻⁴)");
console.log("  g0 =", fstr(g0), " (=1 か: " + feq(g0, F(1n)) + ")");
console.log("  a  =", fstr(g1, 16), " (= 4/15 か: " + feq(g1, F(4n, 15n)) + ")");
console.log("  b  =", fstr(g2, 16), " (= −126727/45 か: " + feq(g2, F(-126727n, 45n)) + ")");
console.log("  e3 =", fstr(g3, 16), " (= −21473432/135 か: " + feq(g3, F(-21473432n, 135n)) + ")");

// ---- 数値交差検証: 巨大 m で gExact と比較 ----
function gExact(m) {
  const N = 3n * m - 149n;
  const c14 = 10n * m - 866n;
  const c15 = 40n * m - 3376n;
  const c16 = (N * (N - 1n)) / 2n - c14 - c15;
  const m6 = m ** 6n;
  const t14 = F(10000n * c14 * m6, (m - 2n) ** 4n * (m - 3n) ** 2n * N);
  const t15 = F(40000n * c15 * m6, (m - 2n) ** 4n * (m - 3n) ** 3n * N);
  const t16 = F(160000n * c16 * m6, (m - 2n) ** 4n * (m - 3n) ** 4n * N);
  const eps2m6 = fsimp(fsub(F(0n), fadd(fadd(t14, t15), t16)));
  return fdiv(eps2m6, F(-100000n, 3n));
}
console.log("\n=== 数値交差検証（gExact との差 = O(m⁻⁴)） ===");
for (const M of [1000000n, 10000000n, 100000000n]) {
  const g = gExact(M);
  const pred = fadd(F(1n), fadd(fdiv(g1, F(M, 1n)), fadd(fdiv(g2, F(M * M, 1n)), fdiv(g3, F(M ** 3n, 1n)))));
  const diff = fsimp(fsub(g, pred));
  const ad = fsimp(F(diff.n < 0n ? -diff.n : diff.n, diff.d));
  const sci = (fr) => { const v = Number(fr.n) / Number(fr.d); return v.toExponential(6); };
  console.log(`  m=${M}: |g_exact − g_series| = ${sci(ad)}  (m⁴·diff = ${sci(fsimp(F(ad.n * M ** 4n, ad.d)))}, 定数に収束なら O(m⁻⁴) 確認)`);
}

// ---- K2053 T3 (k=2) との整合 ----
console.log("\n=== K2053 T3 (k=2) との整合 ===");
console.log("  ε_model 内部 1/m 係数: −433/5 + 149/3 + 14 = " + fstr(fsimp(F(-433n * 3n + 149n * 5n + 14n * 15n, 15n)), 10), "= −344/15");
console.log("  a + 344/15 = 4/15 + 344/15 = 348/15 = 116/5 (= K2053 c₂) か: " + feq(F(348n, 15n), F(116n, 5n)));

// ---- ε₂ の閉形式値（正部込み・regime 2） ----
const eps2 = (m) => {
  const pos = (x) => Math.max(0, x);
  const N = 3 * m - 149;
  const c14 = pos(m - 4) + pos(m - 6) + 2 * pos(m - 79) + 2 * pos(m - 92) + 2 * pos(m - 127) + 2 * pos(m - 130);
  const c15 = 24 * pos(m - 73) + 4 * pos(m - 74) + 4 * pos(m - 75) + 2 * pos(m - 108) + 2 * pos(m - 124) + 2 * pos(m - 136) + 2 * pos(m - 146);
  const c16 = (N * (N - 1)) / 2 - c14 - c15;
  return -(c14 * 1e4 / ((m - 2) ** 4 * (m - 3) ** 2) + c15 * 4e4 / ((m - 2) ** 4 * (m - 3) ** 3) + c16 * 1.6e5 / ((m - 2) ** 4 * (m - 3) ** 4)) / N;
};
console.log("\n=== ε₂(m) 閉形式値（正部込み・regime 2） ===");
for (const m of [73, 100, 147, 500, 1000, 2000, 2773]) {
  console.log(`  m=${m}: ε₂ = ${eps2(m).toExponential(12)}  ε₂·m⁶ = ${(eps2(m) * m ** 6).toFixed(3)}`);
}
