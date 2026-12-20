// tstar8p.js — s=8 ep+ の交差 h = cross − apex2 の t=cot φ 整数多項式化と t* 無理数性
//
// 主張 (addendum-tstar8p.md):
//   T*-IRR: P_h(t) := (1+t²)^5·h(φ)|_{t=cot φ} = 2t(t−1)·q8(t) ∈ Z[t],
//     q8(t) = t⁸ − 12t⁶ − 48t⁵ − 26t⁴ − 32t³ − 12t² + 16t + 1 は有理根を持たない
//     (有理根定理: q8 は原始で lead=1 → 候補 ±1、q8(1) = −112 ≠ 0, q8(−1) = 16 ≠ 0)。
//     交差 t* = cot φ* ∈ (24/5, 29/6) (spot (24,5) h<0 / (29,6) h>0 の BigInt 挟み込み) は
//     q8 の実根 ⟹ t* は無理数 [PROVED]。
//   NO-TIE: 有理 spot A/B で cross = apex2 ⟺ P_h(A/B)·B^10 = 0 ⟺ A/B ∈ {0, 1}。
//     窓 t ∈ [cot(π/15), cot(π/16)] ⊂ (4.70, 5.03) に 0, 1 は入らない
//     ⟹ 有理 spot では cross ≠ apex2 (11 値は常に distinct) [PROVED]。
//
// 検証: (1) P_h の記号導出 (z^k 展開) とゲーム整数形との 15 spot exact 一致
//       (2) 因数分解 2t(t−1)q8 の係数比較 exact
//       (3) 有理根定理の候補全数評価
//       (4) 挟み込み spot の述語 (sOf=8, ep+, gcd) と h 符号の BigInt 検証
//       (5) float 二分による t* 参考値
'use strict';
const fs = require('fs');

// ---- 記号多項式 (A,B) 2 変数、単項式 [i,j] = A^i B^j ----
function pmul(p, q) {
  const out = new Map();
  for (const [k1, c1] of p) for (const [k2, c2] of q) {
    const k = (k1[0] + k2[0]) + ',' + (k1[1] + k2[1]);
    out.set(k, (out.get(k) || 0n) + c1 * c2);
  }
  return [...out.entries()].filter(([, c]) => c !== 0n).map(([ks, c]) => [ks.split(',').map(Number), c]);
}
function padd(p, q) {
  const m = new Map(p.map(([k, c]) => [k.join(','), c]));
  for (const [k, c] of q) { const ks = k.join(','); m.set(ks, (m.get(ks) || 0n) + c); }
  return [...m.entries()].filter(([, c]) => c !== 0n).map(([ks, c]) => [ks.split(',').map(Number), c]);
}
function psub(p, q) {
  const m = new Map(p.map(([k, c]) => [k.join(','), c]));
  for (const [k, c] of q) { const ks = k.join(','); m.set(ks, (m.get(ks) || 0n) - c); }
  return [...m.entries()].filter(([, c]) => c !== 0n).map(([ks, c]) => [ks.split(',').map(Number), c]);
}
function pmulC(p, c) { return c === 0n ? [] : p.map(([k, v]) => [k, v * c]); }
function ppow(base, n) { let r = [[[0, 0], 1n]]; for (let i = 0; i < n; i++) r = pmul(r, base); return r; }
// z^k = (A+Bi)^k の [Re, Im] (k=2,4,8)
function zpowRI(a) {
  const re = new Map(), im = new Map();
  let binom = 1n;
  for (let k = 0; k <= a; k++) {
    const term = [a - k, k];
    const imod = ((k % 4) + 4) % 4;
    const tgt = (imod === 0 || imod === 2) ? re : im;
    const s = (imod === 0 || imod === 1) ? 1n : -1n;
    tgt.set(term, (tgt.get(term) || 0n) + s * binom);
    binom = binom * BigInt(a - k) / BigInt(k + 1);
  }
  return {
    re: [...re.entries()].filter(([, c]) => c !== 0n),
    im: [...im.entries()].filter(([, c]) => c !== 0n),
  };
}
// M·cross − M·apex2 (M = N^5): cross_int = N·RP8 − N⁴·IMRE2, apex2_int = 2N³·Im(z⁴)
const Np = [[[2, 0], 1n], [[0, 2], 1n]];
const N1 = ppow(Np, 1), N3 = ppow(Np, 3), N4 = ppow(Np, 4);
const z2 = zpowRI(2), z4 = zpowRI(4), z8 = zpowRI(8);
const IMRE2 = psub(z2.im, z2.re), RP8 = padd(z8.re, z8.im);
const crossInt = psub(pmul(N1, RP8), pmul(N4, IMRE2));
const apex2Int = pmulC(pmul(N3, z4.im), 2n);
const hPoly = psub(crossInt, apex2Int); // 斉次 deg 10
// t 多項式へ (B=1): [i,j] → t^i
const coeffs = new Array(11).fill(0n);
for (const [[i, j], c] of hPoly) {
  if (i + j !== 10) throw new Error('non-homogeneous');
  coeffs[i] += c;
}
// ---- 因数分解 2t(t−1)q8 ----
const Q8 = [1n, 16n, -12n, -32n, -26n, -48n, -12n, 0n, 1n]; // q8 の t^0..t^8 係数
// 2t(t−1)q8 を展開
function expandTTm1Q8() {
  // (t^2 − t)·q8
  const out = new Array(11).fill(0n);
  for (let d = 0; d <= 8; d++) {
    out[d + 2] += Q8[d];
    out[d + 1] -= Q8[d];
  }
  for (let d = 0; d <= 10; d++) out[d] *= 2n;
  return out;
}
const fact = expandTTm1Q8();
const factOK = fact.every((c, i) => c === coeffs[i]);
// ---- ゲーム整数照合 ----
function cipow(z, a) { let re = 1n, im = 0n; const [rb, ib] = z; for (let i = 0; i < a; i++) { const nr = re * rb - im * ib, ni = re * ib + im * rb; re = nr; im = ni; } return [re, im]; }
function gameH(A, B) {
  const N = BigInt(A * A + B * B), z = [BigInt(A), BigInt(B)];
  const [, im2] = cipow(z, 2), [, im4] = cipow(z, 4), [re8, im8] = cipow(z, 8), [re2] = cipow(z, 2);
  const cross = N * (re8 + im8) - N ** 4n * (im2 - re2);
  const apex2 = 2n * N ** 3n * im4;
  return cross - apex2;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
// s=8 ep+ spot (B≤40, A≤400) を 15 個選ぶ
const spots = [];
for (let B = 1; B <= 40 && spots.length < 15; B++) for (let A = B + 1; A <= 400 && spots.length < 15; A++) {
  if (gcd(A, B) !== 1 || sOf(A, B) !== 8) continue;
  if (cipow([BigInt(A), BigInt(B)], 8)[0] >= 0n) continue;
  spots.push([A, B]);
}
const match = spots.map(([A, B]) => {
  let pv = 0n;
  for (let d = 0; d <= 10; d++) pv += coeffs[d] * BigInt(A) ** BigInt(d) * BigInt(B) ** BigInt(10 - d);
  const g = gameH(A, B);
  return { A, B, poly: pv.toString(), game: g.toString(), ok: pv === g };
});
// ---- 有理根定理 ----
// P_h の有理根: t=0 (c0=0), t=1 (合成除法で確認)。q8 の候補 ±1。
function evalPoly(cs, tNum, tDen) {
  const deg = cs.length - 1;
  let v = 0n;
  for (let d = 0; d <= deg; d++) v += cs[d] * tNum ** BigInt(d) * tDen ** BigInt(deg - d);
  return v;
}
const q8At1 = evalPoly(Q8, 1n, 1n), q8Atm1 = evalPoly(Q8, -1n, 1n);
// P_h の t=1 根: 係数和
const phAt1 = coeffs.reduce((s, c) => s + c, 0n);
const phAt0 = coeffs[0];
// ---- 挟み込み spot ----
const lo = { A: 24, B: 5 }, hi = { A: 29, B: 6 };
const loH = gameH(24, 5), hiH = gameH(29, 6);
const loPred = gcd(24, 5) === 1 && sOf(24, 5) === 8 && cipow([24n, 5n], 8)[0] < 0n;
const hiPred = gcd(29, 6) === 1 && sOf(29, 6) === 8 && cipow([29n, 6n], 8)[0] < 0n;
// ---- float 二分 (参考値) ----
function hFloat(t) { const phi = Math.atan(1 / t); const s = a => Math.sin(a * phi), c = a => Math.cos(a * phi);
  const cross = (s(8) + c(8)) - (s(2) - c(2)), apex2 = (s(4) - c(4)) + (s(4) + c(4));
  return cross - apex2; }
let a = 4.8, b = 29 / 6;
for (let i = 0; i < 200; i++) { const m = (a + b) / 2; if (hFloat(m) > 0) b = m; else a = m; }
const tstarFloat = (a + b) / 2;
// ---- 窓の t 範囲 (float 参考) ----
const tWindow = [1 / Math.tan(Math.PI / 15), 1 / Math.tan(Math.PI / 16)];
const res = {
  mode: 'tstar8p',
  Ph_coeffs_t0_to_t10: coeffs.map(c => c.toString()),
  factorization: '2t(t-1)q8', factOK,
  q8_coeffs_t0_to_t8: Q8.map(c => c.toString()),
  q8_at_1: q8At1.toString(), q8_at_m1: q8Atm1.toString(),
  Ph_at_0: phAt0.toString(), Ph_at_1: phAt1.toString(),
  rationalRootsOfPh: [0, 1],
  q8RationalRoots: [],
  gameMatch: { spots: match.length, allOK: match.every(m => m.ok) },
  matchSample: match.slice(0, 5),
  bracket: {
    lowT: { A: 24, B: 5, t: '24/5', hSign: loH > 0n ? 1 : -1, predicatesOK: loPred },
    hiT: { A: 29, B: 6, t: '29/6', hSign: hiH > 0n ? 1 : -1, predicatesOK: hiPred },
    window_t: tWindow,
    contains01: false,
  },
  tstarFloat,
  conclusions: {
    TstarIRR: factOK && q8At1 !== 0n && q8Atm1 !== 0n && loH < 0n && hiH > 0n && loPred && hiPred,
    NoTie: factOK && phAt0 === 0n && phAt1 === 0n && q8At1 !== 0n && q8Atm1 !== 0n,
  },
};
res.allOK = res.conclusions.TstarIRR && res.conclusions.NoTie && res.gameMatch.allOK;
fs.mkdirSync('outputs', { recursive: true });
fs.writeFileSync('outputs/r12-tstar8p.json', JSON.stringify(res, null, 1));
console.log(JSON.stringify({ allOK: res.allOK, factOK, gameMatch: res.gameMatch, q8At1: res.q8_at_1, q8Atm1: res.q8_at_m1, loH: loH.toString(), hiH: hiH.toString(), tstarFloat, TstarIRR: res.conclusions.TstarIRR, NoTie: res.conclusions.NoTie }));
