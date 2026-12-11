#!/usr/bin/env node
// skeleton_verify.js — 9/1 族の閉形式・型計数公式・census 骨格の厳密検証（BigInt・依存なし）
//
// 前提（出版済み）:
//   - q48 レポート (2026-10-03): 9/1 族の構成。u_n + v_n√10 = (19+6√10)^n,
//     弦長 (a,b,c,d) = (9v−u, 3u−v, 3u+v, u+9v), 初出列数 = d+1。
//   - q48-pell-foliation レポート (2026-10-15): foliation 正規形
//     a = AL−(3B/g)M, b = (A/g)M−BL, c = (A/g)M+BL, d = AL+(3B/g)M,
//     P=A²−B², Q=(A²−9B²)/g², QM²−PL²=8。9/1: (A,B,g)=(9,1,3), P=80, Q=8。
//   - K0317 第2/3ラウンド: 12型 census (s₁ ≤ 5.8×10⁹, 2実装)・全6族の単元決定。
//
// 本キットの新規主張:
//   T1 閉形式: a_n=⌊γε^n⌋, b_n=⌊με^n⌋+1, c_n=⌊νε^n⌋+1, d_n=⌊αε^n⌋
//      γ=(9−√10)/(2√10), μ=(3√10−1)/(2√10), ν=(3√10+1)/(2√10), α=(9+√10)/(2√10)
//   T2 型計数: N(X) = #{n≥1 : d_n ≤ X} = ⌊log((X+1)/α)/log ε⌋（整数 X ≥ 0 で厳密）
//   T3 骨格: census 完全性 (≤5,766,072,157) と F5/F6/F8/F10/F11 次世代封鎖
//      (10^73/10^127/10^14534371/10^247903/10^3228634 台) の下で
//      T(L) = 6 + N(L) + S(L)（S(L)=新シード族の寄与, S=0 for L ≤ census 境界）
//   T4 構造: seed (L,M)=(6,19)=ε¹ ⟹ 軌道=単元群 ⟨ε⟩。ℤ[8√10] の単元群=⟨ε⁴⟩
//      （foliation-D-step の軌道は4疎）。Q 奇数の6族は自己増殖不能。
//   T5 回文型の一意性: (1,3,3,1) のみ。
//   事前登録: n=9..12 の型・d₃・初出。
//   Erratum (K0317): n=7/n=8 の「初出」は s₁ の値だった。
'use strict';
const B = BigInt;
const crypto = require('crypto');
function isqrt(v) {
  if (v < 2n) return v;
  let x = 1n << BigInt(Math.ceil(v.toString(2).length / 2));
  while (true) { const y = (x + v / x) >> 1n; if (y >= x) break; x = y; }
  while (x * x > v) x -= 1n;
  while ((x + 1n) * (x + 1n) <= v) x += 1n;
  return x;
}
function sha256(s) { return crypto.createHash('sha256').update(s).digest('hex'); }
let BAD = 0;
function chk(cond, label) {
  if (!cond) { console.log('FAIL: ' + label); BAD++; }
}

// ---------- ε^n 表 (X=M_n, Y=L_n), ε=19+6√10 ----------
const NMAX = 32;
const EX = [], EY = [];
{ let x = 1n, y = 0n; // ε^0
  for (let k = 0; k <= NMAX; k++) { EX[k] = x; EY[k] = y; const nx = x * 19n + y * 60n, ny = x * 6n + y * 19n; x = nx; y = ny; } }

// 弦長（q48 構成）: (9v−u, 3u−v, 3u+v, u+9v), u=M_n, v=L_n
function chord(n) { const u = EX[n], v = EY[n]; return [9n * v - u, 3n * u - v, 3n * u + v, u + 9n * v]; }

// ---------- V0: Pell・偶奇・3v<u<4v・第2差分・円 ----------
console.log('== V0: ε^n 基本性质 (n=1..' + NMAX + ') ==');
for (let n = 1; n <= NMAX; n++) {
  const u = EX[n], v = EY[n];
  chk(u * u - 10n * v * v === 1n, 'V0 pell n=' + n);
  chk(u % 2n === 1n && v % 2n === 0n, 'V0 parity n=' + n);
  chk(3n * v < u && u < 4n * v, 'V0 3v<u<4v n=' + n);
  const [a, b, c, d] = chord(n);
  chk(a * a - 2n * b * b + c * c === -8n && b * b - 2n * c * c + d * d === -8n, 'V0 2ndDiff n=' + n);
  chk(0n < a && a < b && b < c && c < d, 'V0 increasing n=' + n);
  chk([a, b, c, d].every(s => s % 2n === 1n), 'V0 odd n=' + n);
  // 円方程式 x²+y²−dx+Cy+E=0, C=(a²−b²)/4−1, E=(d²−a²)/4
  const C = (a * a - b * b) / 4n - 1n, E = (d * d - a * a) / 4n;
  let onCircle = true;
  for (let h = 0n; h < 4n; h++) {
    const sh = [a, b, c, d][Number(h)];
    for (const sign of [-1n, 1n]) {
      const x = (d + sign * sh) / 2n; // 左点 (d−sh)/2・右点 (d+sh)/2（全弦長奇数なので整数）
      if (x * x + h * h - d * x + C * h + E !== 0n) onCircle = false;
    }
  }
  chk(onCircle, 'V0 circle n=' + n);
}
console.log('V0 done');

// ---------- V1: 閉形式（4弦長の floor 公式）----------
// coef·ε^n を (P + Q√10)/20 で表す（Q>0）。floor((P+Q√10)/20) = (P+isqrt(10Q²))//20
//（0<frac(Q√10)<1 は (P+⌊Q√10⌋) mod 20 ≤ 19 なので 20 の境界を跨がない）
// a: γ=(9−√10)/(2√10)=(−10+9√10)/20 → γε^n=(−10X+90Y + (9X−10Y)√10)/20
// b: μ=(3√10−1)/(2√10)=(30−√10)/20 → με^n=(30X−10Y + (30Y−X)√10)/20
// c: ν=(3√10+1)/(2√10)=(30+√10)/20 → νε^n=(30X+10Y + (30Y+X)√10)/20
// d: α=(9+√10)/(2√10)=(10+9√10)/20 → αε^n=(10X+90Y + (9X+10Y)√10)/20
console.log('== V1: 閉形式 d_n=⌊αε^n⌋ 等 (n=1..' + (NMAX - 2) + ') ==');
function floorPQ(P, Q) { // floor((P+Q√10)/20), Q>0
  return (P + isqrt(10n * Q * Q)) / 20n;
}
// 0 < (P+Q√10)/20 < C の厳密判定（Q>0）
function posLT(P, Q, C) {
  if (Q <= 0n) return false;
  const posOK = (P > 0n && P * P > 10n * Q * Q) || (P >= 0n && P * P > 10n * Q * Q);
  const posOK2 = P >= 0n ? P * P > 10n * Q * Q : false; // P+Q√10>0 ⟺ P≥0 ∨ P²<10Q² は誤り; 正: P>0∧P²>10Q² ∨ P≥0... 実は P+Q√10>0 ⟺ (P≥0) ∨ (P<0 ∧ P²<10Q²)
  return posOK2;
}
// conj 値 (P−Q√10)/20 が開区間 (lo, hi)（整数 lo<hi）に入る厳密判定（Q>0）
//   lo < (P−Q√10)/20 ⟺ 20lo < P − Q√10 ⟺ Q√10 < P−20lo ⟺ (P−20lo > 0) ∧ 10Q² < (P−20lo)²
//   (P−Q√10)/20 < hi ⟺ P − Q√10 < 20hi ⟺ (P−20hi < 0) ∨ 10Q² > (P−20hi)²
function conjInRange(P, Q, lo, hi) {
  if (Q <= 0n) return false;
  const plo = P - 20n * lo, phi = P - 20n * hi;
  const loOK = plo > 0n && 10n * Q * Q < plo * plo;
  const hiOK = phi < 0n || 10n * Q * Q > phi * phi;
  return loOK && hiOK;
}
for (let n = 1; n <= NMAX - 2; n++) {
  const X = EX[n], Y = EY[n];
  const [a, b, c, d] = chord(n);
  // a = ⌊γε^n⌋ ⟸ γε^n = (Pa+Qa√10)/20, conj = (Pa−Qa√10)/20 ∈ (−1, 0)
  const Pa = -10n * X + 90n * Y, Qa = 9n * X - 10n * Y;
  chk(Qa > 0n, 'V1 Qa>0 n=' + n);
  chk(floorPQ(Pa, Qa) === a, 'V1 a floor n=' + n);
  chk(conjInRange(Pa, Qa, -1n, 0n), 'V1 a conj∈(−1,0) n=' + n);
  // b = ⌊με^n⌋+1 ⟸ με^n = (Pb+Qb√10)/20, conj = (Pb−Qb√10)/20 ∈ (0, 1)
  const Pb = 30n * X - 10n * Y, Qb = 30n * Y - X;
  chk(Qb > 0n, 'V1 Qb>0 n=' + n);
  chk(floorPQ(Pb, Qb) + 1n === b, 'V1 b floor n=' + n);
  chk(conjInRange(Pb, Qb, 0n, 1n), 'V1 b conj∈(0,1) n=' + n);
  // c = ⌊νε^n⌋+1
  const Pc = 30n * X + 10n * Y, Qc = 30n * Y + X;
  chk(Qc > 0n, 'V1 Qc>0 n=' + n);
  chk(floorPQ(Pc, Qc) + 1n === c, 'V1 c floor n=' + n);
  chk(conjInRange(Pc, Qc, 0n, 1n), 'V1 c conj∈(0,1) n=' + n);
  // d = ⌊αε^n⌋ ⟸ αε^n = (Pd+Qd√10)/20, conj = (Pd−Qd√10)/20 ∈ (−1, 0)
  const Pd = 10n * X + 90n * Y, Qd = 9n * X + 10n * Y;
  chk(Qd > 0n, 'V1 Qd>0 n=' + n);
  chk(floorPQ(Pd, Qd) === d, 'V1 d floor n=' + n);
  chk(conjInRange(Pd, Qd, -1n, 0n), 'V1 d conj∈(−1,0) n=' + n);
  // 恒等: d = Pd/10（d_n = M+9L の代数的確認）
  chk(Pd === 10n * d, 'V1 d identity n=' + n);
}
console.log('V1 done');

// ---------- V2: 型計数公式 ----------
// 補題: d_k ≤ X ⟺ ε^k < (X+1)/α ⟺ (71Y_k < 18(X+1)) ∧ (71X_k+20(X+1))² < 10(18(X+1)−71Y_k)²
//   導出: (X+1)/α = (X+1)(18√10−20)/71。
console.log('== V2: 型計数公式 ==');
function lemA(k, X) { // d_k ≤ X の右辺同値
  const A = 71n * EX[k] + 20n * (X + 1n);
  const coef = 18n * (X + 1n) - 71n * EY[k];
  if (coef <= 0n) return false;
  return A * A < 10n * coef * coef;
}
const D = []; for (let n = 1; n <= NMAX - 2; n++) D[n] = chord(n)[3];
// 単調性
for (let n = 1; n + 1 <= NMAX - 2; n++) chk(D[n] < D[n + 1], 'V2 mono n=' + n);
// 同値性の全検査
{ let cnt = 0;
  const Xs = [];
  for (let j = 1; j <= 26; j++) { Xs.push(D[j] - 1n, D[j], D[j] + 1n); }
  Xs.push(0n, 1n, 2n, 72n, 73n, 74n, 5766072156n, 5766072157n, 5766072158n,
    218958897996n, 218958897997n, 218958897998n, 100000000000n, 1000000000000n);
  for (const X of Xs) for (let k = 1; k <= 26; k++) {
    chk((D[k] <= X) === lemA(k, X), 'V2 equiv X=' + X + ' k=' + k); cnt++;
  }
  console.log('V2 equivalence pairs checked: ' + cnt);
  // N(X) の直接値 vs 公式（公式 = max{k: lemA(k,X)}, 直接 = #{k: D[k] ≤ X}）
  let cnt2 = 0;
  for (const X of Xs) {
    let direct = 0n; for (let k = 1; k <= 26; k++) if (D[k] <= X) direct++;
    let f = 0; for (let k = 1; k <= 26; k++) if (lemA(k, X)) f = k;
    chk(B(f) === direct, 'V2 count X=' + X); cnt2++;
  }
  console.log('V2 count checks: ' + cnt2);
}
// 浮動小数点による公式の独立確認（参考値）: N(X) = floor(log((X+1)/α)/log ε)
{ const alpha = (9 + Math.sqrt(10)) / (2 * Math.sqrt(10)), eps = 19 + 6 * Math.sqrt(10);
  for (const X of [73n, 2773n, 5766072157n, 218958897997n, 1000000000000n, 10n ** 18n]) {
    const Xn = Number(X);
    const f = Math.floor(Math.log((Xn + 1) / alpha) / Math.log(eps));
    let direct = 0; for (let k = 1; k <= 26; k++) if (D[k] <= X) direct++;
    chk(f === direct, 'V2 float-vs-exact X=' + X + ' float=' + f + ' exact=' + direct);
  } }
console.log('V2 done');

// ---------- V3: σ_n の幾何級数閉形式と C8 の 9/1 部分 ----------
// S_n = Σ_{k=1}^n ε^k = (ε^{n+1}−ε)/(ε−1), 1/(ε−1) = (√10−3)/6
console.log('== V3: σ_n 幾何閉形式 ==');
for (let n = 1; n <= 26; n++) {
  let Sx = 0n, Sy = 0n;
  for (let k = 1; k <= n; k++) { Sx += EX[k]; Sy += EY[k]; }
  // (ε^{n+1}−ε)(√10−3)/6 = ((X'−19)+(Y'−6)√10)(√10−3)/6
  const Xp = EX[n + 1] - 19n, Yp = EY[n + 1] - 6n;
  const numX = Xp * (-3n) + Yp * 10n, numY = Xp - 3n * Yp; // (numX+numY√10)/6
  chk(numX % 6n === 0n && numY % 6n === 0n, 'V3 div6 n=' + n);
  chk(numX / 6n === Sx && numY / 6n === Sy, 'V3 geometric n=' + n);
  // σ_n = Sx + 9Sy = Σ(X_k + 9Y_k) = Σ d_k
  let sig = 0n; for (let k = 1; k <= n; k++) sig += D[k];
  chk(Sx + 9n * Sy === sig, 'V3 sigma n=' + n);
  // C8^{9/1} regime: d_n < m ≤ d_{n+1} ⟹ 2(nm−σ_n) = Σ_{k≤n} 2(m−d_k)
  if (n + 1 <= NMAX - 2) {
    for (const m of [D[n] + 1n, (D[n] + 1n + D[n + 1]) / 2n, D[n + 1]]) {
      let lhs = 2n * (B(n) * m - sig);
      let rhs = 0n; for (let k = 1; k <= n; k++) rhs += 2n * (m - D[k]);
      chk(lhs === rhs, 'V3 C8regime n=' + n + ' m=' + m);
    }
  }
}
console.log('V3 done');

// ---------- V4: erratum 検証（n=7/8 の初出）----------
console.log('== V4: n=7/8 erratum ==');
{
  const t7 = chord(7), t8 = chord(8);
  const pub7 = [105097193639n, 152789440335n, 188795672739n, 218958897997n];
  const pub8 = [3990925724687n, 5801975169651n, 7169263811475n, 8314672051729n];
  const eqArr = (p, q) => p.length === q.length && p.every((x, i) => x === q[i]);
  chk(eqArr(t7, pub7), 'V4 n=7 type');
  chk(eqArr(t8, pub8), 'V4 n=8 type');
  chk(t7[3] + 1n === 218958897998n, 'V4 n=7 firstBoard');
  chk(t8[3] + 1n === 8314672051730n, 'V4 n=8 firstBoard');
  // 出版「初出」値が実は s₁ (=a_n) だったことの確認
  chk(t7[0] === 105097193639n, 'V4 n=7 published value was s1');
  chk(Number(t8[0]) > 3.99e12 && Number(t8[0]) < 4.0e12, 'V4 n=8 published value was s1 scale');
  // (M,L) の確認
  chk(EX[7] === 56930852179n && EY[7] === 18003116202n, 'V4 n=7 (M,L)');
  console.log('V4: n=7 s1=' + t7[0] + ' d3=' + t7[3] + ' firstBoard=' + (t7[3] + 1n));
  console.log('V4: n=8 s1=' + t8[0] + ' d3=' + t8[3] + ' firstBoard=' + (t8[3] + 1n));
}
console.log('V4 done');

// ---------- V5: 事前登録 n=9..12 ----------
console.log('== V5: 事前登録 n=9..12 ==');
const prereg = [];
for (let n = 9; n <= 12; n++) {
  const t = chord(n);
  const rec = { n, a: t[0].toString(), b: t[1].toString(), c: t[2].toString(), d: t[3].toString(),
    d3: t[3].toString(), firstBoard: (t[3] + 1n).toString(),
    d3digits: t[3].toString().length, sha256: sha256(t.map(x => x.toString()).join(',')) };
  prereg.push(rec);
  console.log('n=' + n + ' (' + rec.a + ',' + rec.b + ',' + rec.c + ',' + rec.d + ') d3digits=' + rec.d3digits + ' firstBoard=' + rec.firstBoard + ' sha256=' + rec.sha256.slice(0, 16) + '…');
}
require('fs').writeFileSync(__dirname + '/../output/prereg_n9_n12.json', JSON.stringify(prereg, null, 1));

// ---------- V6: 回文型の一意性 ----------
console.log('== V6: 回文型 (1,3,3,1) の一意性 ==');
{
  // (w,x,x,w): x²−w²=8 ⟺ (x−w)(x+w)=8。全偶・全奇の構造確認も。
  let sols = 0;
  for (let x = 1; x <= 4000; x += 2) for (let w = 1; w < x; w += 2) if (x * x - w * w === 8) { sols++; chk(w === 1 && x === 3, 'V6 pal sol'); }
  chk(sols === 1, 'V6 unique palindromic (exhaustive w,x odd ≤ 4000)');
  // 全偶弦長の不可能性（K2140 アメンド 4 (a) の紙証明の機械交叉検証）:
  // (a,b,c,d)=(2a',2b',2c',2d') ⟹ a'²−2b'²+c'²=−2, b'²−2c'²+d'²=−2
  // （正しくは −2。+2 にしていた旧版はバグで、K2140 アメンド 4(a) の
  //  mod 8/16 紙証明（t_1 偶: t_0²+t_2²≡6 mod 8 不可、t_1 奇: t_3²≡5,13 mod 16 不可）
  //  と矛盾する「解」を出していた。正しい系の解は 0 個であることを確認する。）
  let evenSols = 0;
  for (let a = 1; a <= 60; a++) for (let b = 1; b <= 60; b++) {
    const c2 = 2 * b * b - a * a - 2; if (c2 <= 0) continue; const c = Math.round(Math.sqrt(c2));
    if (c < 1 || c * c !== c2 || c > 60) continue;
    const d2 = 2 * c * c - b * b - 2; if (d2 <= 0) continue; const d = Math.round(Math.sqrt(d2));
    if (d < 1 || d * d !== d2 || d > 60) continue;
    evenSols++;
  }
  console.log('V6: half-scale (−2)-system solutions (a,b,c,d≤60): ' + evenSols + '（K2140 アメンド 4(a) 紙証明どおり 0 であるべき）');
  chk(evenSols === 0, 'V6 no half-scale solutions (machine check of K2140 amend 4(a) paper proof)');
}
console.log('V6 done');

// ---------- V7: 構造（自己増殖族）----------
console.log('== V7: 9/1 = foliation (9,1,3), 単元群構造 ==');
{
  // 正規形
  const A = 9n, Bb = 1n, g = 3n, L = 6n, M = 19n;
  const P = A * A - Bb * Bb, Q = (A * A - 9n * Bb * Bb) / (g * g);
  chk(P === 80n && Q === 8n, 'V7 P,Q');
  chk(Q * M * M - P * L * L === 8n, 'V7 QM²−PL²=8');
  chk(M * M - 10n * L * L === 1n, 'V7 reduced Pell');
  chk(M === EX[1] && L === EY[1], 'V7 seed=ε¹');
  const Dv = P * Q;
  chk(Dv === 640n, 'V7 D=640');
  chk(isqrt(Dv) * isqrt(Dv) !== Dv, 'V7 D nonsquare');
  // D=640=8²·10 ⟹ ℤ[√640]=ℤ[8√10] ⊂ ℤ[√10]
  // 連分数による D=640 の基本単元
  function pellFund(Dp) {
    const a0 = isqrt(Dp);
    let m = 0n, den = 1n, a = a0;
    let p1 = 1n, p = a, q1 = 0n, q = 1n;
    while (p * p - Dp * q * q !== 1n) {
      m = den * a - m; den = (Dp - m * m) / den; a = (a0 + m) / den;
      const p2 = p1; p1 = p; p = a * p + p2;
      const q2 = q1; q1 = q; q = a * q + q2;
    }
    return [p, q];
  }
  const [U640, V640] = pellFund(640n);
  chk(U640 * U640 - 640n * V640 * V640 === 1n, 'V7 unit640 norm');
  chk(U640 === EX[4], 'V7 unit640 = ε⁴ (M part)');
  chk(8n * V640 === EY[4], 'V7 unit640 = ε⁴ (L part: 8V=L₄)');
  console.log('V7: fundamental unit of D=640: U=' + U640 + ' V=' + V640 + ' = ε⁴ ✓ (⟨ε⁴⟩ generates units of ℤ[8√10])');
  // L_n ≡ 0 (mod 8) ⟺ 4|n（mod-8 サイクル (3,6)→(1,4)→(3,2)→(1,0)）
  for (let n = 1; n <= 24; n++) {
    const cond = (EY[n] % 8n === 0n);
    chk(cond === (n % 4 === 0), 'V7 L_n≡0 mod8 ⟺ 4|n, n=' + n);
  }
  // 6族の非自己増殖性: Q 奇数 ⟹ 8Q の2進付値が3（奇数）⟹ 平方でない
  const fams = [
    ['F5', 2173n, 1885n, 16097n, 17283n],
    ['F6', 2665n, 1513n, 18791n, 24939n],
    ['F8', 31247717425n, 18350252593n, 223n, 291n],
    ['F10', 384506569n, 312506569n, 10583n, 11739n],
    ['F11', 93706829905n, 52497070033n, 3577n, 4779n],
  ];
  for (const [nm, P2, Q2, L2, M2] of fams) {
    chk(Q2 * M2 * M2 - P2 * L2 * L2 === 8n, 'V7 ' + nm + ' QM²−PL²=8');
    chk(Q2 % 2n === 1n && M2 % 2n === 1n, 'V7 ' + nm + ' Q,M odd');
    const eightQ = 8n * Q2;
    chk(isqrt(eightQ) * isqrt(eightQ) !== eightQ, 'V7 ' + nm + ' 8Q nonsquare');
  }
  chk(isqrt(64n) * isqrt(64n) === 64n, 'V7 9/1 8Q=64 square');
  console.log('V7: 6 seed families: Q,M odd, 8Q nonsquare ⟹ 軌道要素は最大秩序の単元になり得ない（v₂(8Q)=3）');
}
console.log('V7 done');

// ---------- V8: 自己増殖可能な傾きの (u,v) 分類と掃引（改訂版） ----------
// g=3, 8Q=s² ⟹ Q=8u²v², (A',B) = (2u²+v², v²−2u²) [case1] or (u²+2v², 2v²−u²) [case2]
// 簡約単元方程式: (uvM)²−D''L²=1, D''=(u²+v²)(4u²+v²) [case1] / (u²+v²)(u²+4v²) [case2]
// 有効性: 3(A+B)/(A+3B) < √(P/Q) < min(A/B, 3(A−B)/(A−3B))
//
// 局所障害補題（紙証明・全称）: 可解 ⟹ uv は奇数かつ uv の各素因子 p は p ≡ 1 (mod 4)。
//  証明: p | uv, p ∤ もう一方（原始性）。x²−D''y²=1, x≡0 (mod p) ⟹ −D''y²≡1 (mod p)。
//  p | y なら x²≡1 (mod p) で x≢0 と矛盾するので p∤y。case1 p|u: D''≡v⁴ (mod p)、
//  case1 p|v: D''≡4u⁴、case2 p|u: D''≡4v⁴、case2 p|v: D''≡u⁴ (mod p)。
//  いずれも −D'' ≡ (平方)⁻¹·(−1) ⟹ −1 が QR (mod p) ⟹ p ≡ 1 (mod 4)。
//  p=2: x 偶 ⟹ x²≡0 (mod 4) ⟹ D''y²≡3 (mod 4) が必要だが、u,v の各奇偶組合せで
//  D''≡0 or 1 (mod 4)（case1: u偶v奇→1, u奇v偶→0; case2: u偶v奇→0, u奇v偶→1）なので矛盾。
console.log('== V8: self-seeding slope sweep (u,v ≤ 24, exact solvability via mod-w unit orbits) ==');
// CF 周期（Number・状態は小整数で厳密）
function pellPeriodN(Dp) {
  const a0 = Math.floor(Math.sqrt(Dp));
  let m = 0, den = 1, a = a0, T = 0;
  do { m = den * a - m; den = (Dp - m * m) / den; a = Math.floor((a0 + m) / den); T++; } while (a !== 2 * a0);
  return T;
}
// 基本単元 mod w（CF 漸化式を mod w で走らせる——Number で厳密・オーバーフローなし）
// 基本単元 = (p_idx, q_idx), idx = T−1 (T 偶) / 2T−1 (T 奇)。ノルムは (−1)^idx = +1（定理）。
function unitModW(Dp, T, w) {
  const a0 = Math.floor(Math.sqrt(Dp));
  const idx = (T % 2 === 0) ? T - 1 : 2 * T - 1;
  let m = 0, den = 1, a = a0;
  let pm1 = 1 % w, p = a0 % w, qm1 = 0, q = 1 % w;
  for (let k = 1; k <= idx; k++) {
    m = den * a - m; den = (Dp - m * m) / den; a = Math.floor((a0 + m) / den);
    const np = (a * p + pm1) % w, nq = (a * q + qm1) % w;
    pm1 = p; p = np; qm1 = q; q = nq;
  }
  return [p, q];
}
// 軌道探索: η^k mod w の x ≡ 0 となる最小 k ≥ 1（純周期的・サイクル検出付き）
function orbitMinK(w, Dp, x1, y1) {
  Dp = Dp % w;
  if (w === 1) return 1; // 自明: すべての単元が x≡0 (mod 1)。最小非自明 k=1
  let x = 1 % w, y = 0, k = 0;
  const seen = new Uint8Array(w * w);
  const cap = 4 * w * w + 16;
  while (k <= cap) {
    k++;
    const nx = (x1 * x + Dp * y1 * y) % w, ny = (x1 * y + y1 * x) % w;
    x = nx; y = ny;
    if (x === 0) return k;
    const idx = x * w + y;
    if (seen[idx]) return null; // サイクル完結 → 不成立
    seen[idx] = 1;
  }
  return null;
}
// 基本単元の BigInt 材料化（idx ≤ 限界のとき）
function pellFundBig(Dp, T, cap) {
  const a0 = isqrt(Dp);
  const idx = (T % 2n === 0n) ? T - 1n : 2n * T - 1n;
  if (idx > BigInt(cap)) return null;
  let m = 0n, den = 1n, a = a0;
  let pm1 = 1n, p = a0, qm1 = 0n, q = 1n;
  for (let k = 1n; k <= idx; k++) {
    m = den * a - m; den = (Dp - m * m) / den; a = (a0 + m) / den;
    const np = a * p + pm1, nq = a * q + qm1;
    pm1 = p; p = np; qm1 = q; q = nq;
  }
  return [p, q];
}
// ℤ[√D] での冪: (x,y)^k
function unitPow(x, y, k, Dp) {
  let rx = 1n, ry = 0n, bx = x, by = y, kk = k;
  while (kk > 0n) {
    if (kk & 1n) { const nx = rx * bx + Dp * ry * by; const ny = rx * by + ry * bx; rx = nx; ry = ny; }
    kk >>= 1n;
    if (kk > 0n) { const nx = bx * bx + Dp * by * by; const ny = 2n * bx * by; bx = nx; by = ny; }
  }
  return [rx, ry];
}
function gcdN(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function smallestFactor(n) { for (let p = 2; p * p <= n; p++) if (n % p === 0) return p; return n; }
function localOK(uv) { // 局所障害補題の判定（紙証明の予測側）
  if (uv % 2 === 0) return false;
  let n = uv;
  while (n > 1) { const p = smallestFactor(n); if (p % 4 !== 1) return false; do { n /= p; } while (n % p === 0); }
  return true;
}
{
  const results = [];
  const UV = 24;
  for (let u = 1; u <= UV; u++) for (let v = 1; v <= UV; v++) {
    if (gcdN(u, v) !== 1) continue;
    for (const cs of [1, 2]) {
      let Ap, Bb;
      if (cs === 1) { Ap = 2 * u * u + v * v; Bb = v * v - 2 * u * u; }
      else { Ap = u * u + 2 * v * v; Bb = 2 * v * v - u * u; }
      if (Bb <= 0) continue;
      if (gcdN(Ap, Bb) !== 1) continue;
      const A = 3 * Ap, B2 = Bb;
      if (A <= 3 * B2) continue; // A > 3B 必要
      const Q = Ap * Ap - Bb * Bb, P = A * A - B2 * B2;
      if (Q !== 8 * u * u * v * v) continue; // パラメータ化の検証
      const Dpp = P / 8;
      const r = Math.floor(Math.sqrt(Dpp)); if (r * r === Dpp) continue; // D'' 非平方
      const valid1 = P * B2 * B2 < Q * A * A;
      const valid2 = P * (A - 3 * B2) * (A - 3 * B2) < 9 * Q * (A - B2) * (A - B2);
      const valid3 = 9 * Q * (A + B2) * (A + B2) < P * (A + 3 * B2) * (A + 3 * B2);
      const valid = valid1 && valid2 && valid3;
      const w = u * v;
      const lok = localOK(w);
      let solvable = null, kmin = null, T = null, seedInfo = null, note = '';
      if (valid) {
        T = pellPeriodN(Dpp);
        const [x1, y1] = unitModW(Dpp, T, w);
        // ノルムの mod w 検証（定理: ノルム = +1）
        const Dw = Dpp % w; const nchk = (((x1 * x1) % w) + w - (((Dw * ((y1 * y1) % w)) % w)) % w) % w;
        if (nchk !== 1 % w) { throw new Error('unitModW norm check failed for D2=' + Dpp); }
        kmin = orbitMinK(w, Dpp, x1, y1);
        solvable = kmin !== null;
        if (!solvable && lok) note = 'unsolvable despite localOK';
        if (solvable && !lok) { throw new Error('LOCAL LEMMA VIOLATED: u=' + u + ' v=' + v + ' case=' + cs); }
        if (solvable) {
          // seed 材料化（サイズが許すとき）
          const fund = pellFundBig(BigInt(Dpp), BigInt(T), 20000);
          if (fund) {
            const [hx, hy] = fund;
            const estDigits = Number(kmin) * (hx.toString().length + 1);
            if (estDigits <= 300000) {
              const [X, Y] = unitPow(hx, hy, BigInt(kmin), BigInt(Dpp));
              if (X % BigInt(w) !== 0n) throw new Error('materialized unit fails x≡0 mod w');
              const M0 = X / BigInt(w), L0 = Y;
              const t = [BigInt(A) * L0 - BigInt(B2) * M0, BigInt(A / 3) * M0 - BigInt(B2) * L0, BigInt(A / 3) * M0 + BigInt(B2) * L0, BigInt(A) * L0 + BigInt(B2) * M0];
              const okType = t[0] > 0n && t[0] < t[1] && t[1] < t[2] && t[2] < t[3] && t.every(s => s % 2n === 1n) &&
                t[0] * t[0] - 2n * t[1] * t[1] + t[2] * t[2] === -8n && t[1] * t[1] - 2n * t[2] * t[2] + t[3] * t[3] === -8n;
              seedInfo = { k: kmin, M: M0.toString(), L: L0.toString(), type: t.map(x => x.toString()), validType: okType, d3digits: t[3].toString().length };
            } else { note = 'solvable k=' + kmin + ' seed ~' + estDigits + ' digits (not materialized)'; }
          } else { note = 'solvable k=' + kmin + ' CF period too long for materialization (T=' + T + ')'; }
        }
      }
      results.push({ u, v, case: cs, A, B: B2, Q, Dpp, valid, localOK: lok, solvable, kmin, T, seedInfo, note });
    }
  }
  const validOnes = results.filter(r => r.valid);
  const solvableOnes = validOnes.filter(r => r.solvable);
  console.log('V8: candidates (8Q square, primitive, A>3B, D2 nonsquare): ' + results.length + ', valid: ' + validOnes.length);
  console.log('V8: local-lemma-predicted solvable (uv odd, primes≡1 mod4): ' + validOnes.filter(r => r.localOK).length + ' → exact orbit decision:');
  for (const r of validOnes) {
    if (r.localOK || r.solvable) console.log('  (u,v,case)=(' + r.u + ',' + r.v + ',' + r.case + ') (A,B)=(' + r.A + ',' + r.B + ') D2=' + r.Dpp + ' T=' + r.T + ' localOK=' + r.localOK + ' solvable=' + r.solvable + (r.kmin !== null ? ' kmin=' + r.kmin : '') + (r.seedInfo ? ' seed(d3digits=' + r.seedInfo.d3digits + ', validType=' + r.seedInfo.validType + ')' : (r.note ? ' [' + r.note + ']' : '')));
  }
  console.log('V8: exact solvable count: ' + solvableOnes.length + ' / valid ' + validOnes.length + ' (u,v ≤ ' + UV + ')');
  require('fs').writeFileSync(__dirname + '/../output/selfseed_sweep.json', JSON.stringify({ note: 'u,v<=' + UV + ', both cases, primitive, A>3B, exact solvability via mod-w unit orbits, local lemma cross-checked', valid: validOnes }, null, 1));
  // (9,1) が case2 (1,1) として現れ、seed が有効であること
  const nine = validOnes.find(r => r.u === 1 && r.v === 1 && r.case === 2);
  chk(nine != null && nine.A === 9 && nine.B === 1, 'V8 (9,1) in sweep');
  chk(nine && nine.solvable === true && nine.kmin === 1, 'V8 (9,1) solvable k=1');
  if (nine && nine.seedInfo) {
    chk(nine.seedInfo.validType === true, 'V8 (9,1) seed valid');
    chk(nine.seedInfo.type.join(',') === '35,51,63,73', 'V8 (9,1) seed type = (35,51,63,73)');
  }
  // 局所補題の交叉検証: localOK=false の候補は全て orbit でも不成立（紙証明の機械確認）
  for (const r of validOnes) if (!r.localOK) chk(r.solvable === false, 'V8 local lemma cross-check (u,v,case)=(' + r.u + ',' + r.v + ',' + r.case + ')');
}
console.log('V8 done');

// ---------- V8b: 拡張掃引 u,v ≤ 100 ----------
// 非 localOK は局所補題（紙証明・全称）で不成立確定。localOK のみ軌道で厳密決定。
// 軌道は純周期的（写像は det≡1 (mod w) で全単射）なので (1,0) への帰還まで反復。
console.log('== V8b: extended sweep (u,v ≤ 100) ==');
{
  const results = [];
  const UV = 100;
  for (let u = 1; u <= UV; u++) for (let v = 1; v <= UV; v++) {
    if (gcdN(u, v) !== 1) continue;
    for (const cs of [1, 2]) {
      let Ap, Bb;
      if (cs === 1) { Ap = 2 * u * u + v * v; Bb = v * v - 2 * u * u; }
      else { Ap = u * u + 2 * v * v; Bb = 2 * v * v - u * u; }
      if (Bb <= 0) continue;
      if (gcdN(Ap, Bb) !== 1) continue;
      const A = 3 * Ap, B2 = Bb;
      if (A <= 3 * B2) continue;
      const Q = Ap * Ap - Bb * Bb, P = A * A - B2 * B2;
      if (Q !== 8 * u * u * v * v) continue;
      const Dpp = P / 8;
      const r = Math.floor(Math.sqrt(Dpp)); if (r * r === Dpp) continue;
      const valid1 = P * B2 * B2 < Q * A * A;
      const valid2 = P * (A - 3 * B2) * (A - 3 * B2) < 9 * Q * (A - B2) * (A - B2);
      const valid3 = 9 * Q * (A + B2) * (A + B2) < P * (A + 3 * B2) * (A + 3 * B2);
      if (!(valid1 && valid2 && valid3)) continue;
      const w = u * v;
      const lok = localOK(w);
      let solvable, kmin = null, T = null, note = '';
      if (!lok) { solvable = false; note = 'by local lemma (paper proof)'; }
      else {
        T = pellPeriodN(Dpp);
        const [x1, y1] = unitModW(Dpp, T, w);
        const Dw = Dpp % w; const nchk = (((x1 * x1) % w) + w - (((Dw * ((y1 * y1) % w)) % w)) % w) % w;
        if (nchk !== 1 % w) throw new Error('unitModW norm check failed D2=' + Dpp);
        let x = 1 % w, y = 0, k = 0, found = null;
        const cap = 2000000;
        do {
          k++;
          const nx = (x1 * x + Dw * y1 * y) % w, ny = (x1 * y + y1 * x) % w;
          x = nx; y = ny;
          if (x === 0) { found = k; break; }
        } while ((x !== 1 % w || y !== 0) && k < cap);
        if (found !== null) { solvable = true; kmin = found; }
        else if (k >= cap) { solvable = 'cap'; note = 'orbit cap reached'; }
        else { solvable = false; note = 'orbit closed without x≡0'; }
      }
      results.push({ u, v, case: cs, A, B: B2, Dpp, localOK: lok, solvable, kmin, T, note });
    }
  }
  const solv = results.filter(r => r.solvable === true);
  console.log('V8b: valid candidates (u,v ≤ 100): ' + results.length + ', localOK: ' + results.filter(r => r.localOK).length + ', exactly solvable: ' + solv.length);
  for (const r of results.filter(r => r.localOK)) {
    console.log('  (u,v,case)=(' + r.u + ',' + r.v + ',' + r.case + ') (A,B)=(' + r.A + ',' + r.B + ') D2=' + r.Dpp + ' T=' + r.T + ' solvable=' + r.solvable + (r.kmin !== null ? ' kmin=' + r.kmin : '') + (r.note ? ' [' + r.note + ']' : ''));
  }
  chk(solv.length === 5 && solv.some(r => r.u === 1 && r.v === 1 && r.case === 2), 'V8b exactly 5 solvable within u,v ≤ 100: (9,1) + 4 new (materialized & verified separately)');
  require('fs').writeFileSync(__dirname + '/../output/selfseed_sweep_100.json', JSON.stringify({ note: 'u,v<=100, lemma+orbit exact decision', valid: results }, null, 1));
}
console.log('V8b done');

console.log(BAD === 0 ? 'ALL PASS (BAD=0)' : 'BAD=' + BAD);
process.exit(BAD === 0 ? 0 : 1);
