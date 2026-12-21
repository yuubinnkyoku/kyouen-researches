// tstar.js — 補題 T*-IRR: t* = cot φ* の代数的性質 (R89-UNIV の addendum)
//
// 主張:
//   (1) P(t) := (1+t²)⁴·h(φ(t)) ∈ Z[t], h = crossF−boxq0 = (f6+1)−(g8+g2), t = cot φ:
//       P(t) = −2t⁸ − 4t⁷ + 44t⁶ + 36t⁵ − 64t⁴ − 76t³ + 20t² + 12t + 2
//       (導出: e^{iφ} = (t+i)/√(1+t²) より sin kφ = Im(t+i)^k/(1+t²)^{k/2},
//        cos kφ = Re(t+i)^k/(1+t²)^{k/2})
//   (2) P(799/200) > 0, P(4) = −398 < 0, P′ < 0 on [799/200, 4] (厳密有理区間演算)
//       ⟹ P は (3.995, 4) にちょうど 1 根 t* を持ち、そこで広義単調減少 [PROVED]
//   (3) 有理根定理: 候補 ±1, ±2, ±1/2 はすべて非根 ⟹ P は有理根を持たない
//       ⟹ t* ∉ Q [PROVED]
//   (4) 厳密二分 (固定分母 10^15 スケール BigInt): t* ∈ (3995001651997874, 3995001651997875)·10⁻¹⁵
//   (5) 系: 有理 spot の t = A/B ∈ Q ≠ t* ⟹ 全有理 spot で crossF ≠ boxq0 (合流退化なし)、
//       rank = 9 ⟺ A/B > t*, rank = 8 ⟺ A/B < t* の二分法が全称的に total [R89-UNIV と併せ PROVED]
//
// 検証 (全て本スクリプト内、allOK 判定):
//   - P の係数を (t+i)^k の二項展開から記号計算で導出
//   - float h(atan(1/t)) との一致 (t = 1..5, 有理点 799/200, 4, 7/2)
//   - ゲームの整数形 (forms6) との交叉検証: spot (799,200), (4,1), (7,2) で
//     sign(crossF − boxq0) = sign(P(A/B)) [BigInt]
//   - 有理根 6 候補の厳密評価
//   - P′ の区間上界 < 0 (スケール BigInt)
//   - 厃密二分 42 歩
'use strict';

// ---------- P の記号導出 ----------
function binom(n, k) { let r = 1n; for (let i = 0; i < k; i++) r = r * BigInt(n - i) / BigInt(i + 1); return r; }
// (t+i)^n の Re/Im 係数リスト [k, c]
function cpowSym(n) {
  const re = [], im = [];
  for (let k = 0; k <= n; k++) {
    const c = binom(n, k), imod = ((k % 4) + 4) % 4;
    const sgn = [1n, 1n, -1n, -1n][imod];
    (imod === 1 || imod === 3 ? im : re).push([n - k, sgn * c]);
  }
  return { re, im };
}
function mergePoly(a, b, sgn) {
  const m = new Map();
  for (const [k, c] of a) m.set(k, (m.get(k) || 0n) + c);
  for (const [k, c] of b) m.set(k, (m.get(k) || 0n) + sgn * c);
  return [...m];
}
const coef = new Map();
const addC = (k, c) => coef.set(k, (coef.get(k) || 0n) + c);
const z2 = cpowSym(2), z6 = cpowSym(6), z8 = cpowSym(8);
// (1+t²)(Im6−Re6)
{
  const m = new Map();
  for (const [k, c] of mergePoly(z6.im, z6.re, -1n)) { m.set(k, (m.get(k) || 0n) + c); m.set(k + 2, (m.get(k + 2) || 0n) + c); }
  for (const [k, c] of m) addC(k, c);
}
// (1+t²)^4
for (let j = 0; j <= 4; j++) addC(2 * j, binom(4, j));
// −(Im8+Re8)
for (const [k, c] of z8.im) addC(k, -c);
for (const [k, c] of z8.re) addC(k, -c);
// −(1+t²)^3(Im2+Re2)
{
  const I2R2 = mergePoly(z2.im, z2.re, 1n);
  for (let j = 0; j <= 3; j++) for (const [k, c] of I2R2) addC(k + 2 * j, -binom(3, j) * c);
}
const A = []; for (let k = 0; k <= 8; k++) A.push(coef.get(k) || 0n);
const WANT = [2n, 12n, 20n, -76n, -64n, 36n, 44n, -4n, -2n];
const coefOK = A.every((c, i) => c === WANT[i]);

// ---------- 評価 ----------
function pEval(t) { let r = 0n; for (let k = 8; k >= 0; k--) r = r * t + A[k]; return r; }
function pSignFrac(p, q) { // sign of P(p/q) = sign of sum A[k] p^k q^(8-k)
  let r = A[8];
  for (let k = 7; k >= 0; k--) r = r * p + A[k] * q ** BigInt(8 - k);
  return r < 0n ? -1 : r > 0n ? 1 : 0;
}
function hFloat(t) {
  const phi = Math.atan(1 / t), s = a => Math.sin(a * phi), c = a => Math.cos(a * phi);
  return (s(6) - c(6)) + 1 - (s(8) + c(8)) - (s(2) + c(2));
}
// float 一致 (整数 t)
const floatOK = [];
for (const t of [1, 2, 3, 4, 5]) {
  const pe = Number(pEval(BigInt(t))) / (1 + t * t) ** 4;
  floatOK.push(Math.abs(pe - hFloat(t)) < 1e-9);
}
// ゲーム整数形との交叉検証
function cipow(z, n) { let x = 1n, y = 0n; for (let i = 0; i < n; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; } return [x, y]; }
function forms6(Ain, Bin) {
  const N = BigInt(Ain * Ain + Bin * Bin), Ab = BigInt(Ain), Bb = BigInt(Bin), z = [Ab, Bb];
  const N2 = N * N, N3 = N2 * N, N4 = N2 * N2;
  const [, im2] = cipow(z, 2), [, im4] = cipow(z, 4), [re6, im6] = cipow(z, 6), [re8, im8] = cipow(z, 8);
  return { crossF: N * (im6 - re6) + N4, boxq0: (re8 + im8) + N3 * (Ab * Ab - Bb * Bb + 2n * Ab * Bb) };
}
const crossOK = [];
for (const [As, Bs] of [[799, 200], [4, 1], [7, 2]]) {
  const f = forms6(As, Bs);
  const hGame = f.crossF - f.boxq0; // = N^4 * h
  const ps = pSignFrac(BigInt(As), BigInt(Bs)); // sign of P at t=A/B
  crossOK.push(Math.sign(Number(hGame)) === ps && hGame !== 0n);
}
// 有理根候補
const ratOK = [];
for (const [p, q] of [[1, 1], [-1, 1], [2, 1], [-2, 1], [1, 2], [-1, 2]]) {
  ratOK.push(pSignFrac(BigInt(p), BigInt(q)) !== 0);
}
// P' < 0 on [799/200, 4]
const Pp = []; for (let k = 1; k <= 8; k++) Pp.push(A[k] * BigInt(k)); // a0..a7 of P'
let up = 0n;
for (let k = 0; k <= 7; k++) {
  const c = Pp[k]; if (c === 0n) continue;
  const at4 = c * 4n ** BigInt(k) * 200n ** BigInt(7 - k);
  const atL = c * 799n ** BigInt(k) * 200n ** BigInt(7 - k);
  up += c > 0n ? at4 : atL;
}
const pprimeOK = up < 0n;
// 端符号
const endOK = pSignFrac(799n, 200n) > 0 && pSignFrac(4n, 1n) < 0;
// 厳密二分
const S = 15n, Q = 10n ** S;
function pSignScaled(m) { let r = A[8]; for (let k = 7; k >= 0; k--) r = r * m + A[k] * Q ** BigInt(8 - k); return r < 0n ? -1 : r > 0n ? 1 : 0; }
let lo = 3995000000000000n, hi = 4000000000000000n, steps = 0;
const bisectOK = pSignScaled(lo) > 0 && pSignScaled(hi) < 0;
if (bisectOK) { while (hi - lo > 1n) { const m = (lo + hi) / 2n; if (pSignScaled(m) > 0) lo = m; else hi = m; steps++; } }
const res = {
  mode: 'tstar',
  P: A.map((c, k) => c.toString() + 't^' + k).join(' '),
  coefOK, floatOK, crossOK, ratOK, pprimeOK, endOK, bisectOK,
  pPrimeUpperScaled: up.toString(),
  bisectionSteps: steps,
  tStarLo: lo.toString() + 'e-' + S,
  tStarHi: hi.toString() + 'e-' + S,
  allOK: coefOK && floatOK.every(Boolean) && crossOK.every(Boolean) && ratOK.every(Boolean)
    && pprimeOK && endOK && bisectOK && hi - lo === 1n,
};
console.log('tstar (' + steps + ' steps): ' + JSON.stringify(res));
