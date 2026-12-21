// r12cert.js — 定理 R12-UNIV: s=8, ep>0 (Re(z^8)<0) の全有理 spot で q0 rank = 12 exactly
//
// 主張 (窓 (π/16, π/15]; s=8 かつ ep+ の有理 spot の φ=atan(B/A) はすべてこの窓に落ちる):
//   (1) box_q0 未満の達成 box 値は exactly 11 値:
//       D=g6−g10, minV=f10−g10, F4=f8−f4, far=g6−f4, near=f10−f4, mv2=g4−f4,
//       apex2=f4+g4, cross=g8−f2, crossF=f8−f2, cf2=f6+1, X=g2+g10
//       (M=N^5 正規化; 原子 f_a=sin(aφ)−cos(aφ), g_a=sin(aφ)+cos(aφ), a∈{2,..,10}, 定数 1)
//   (2) 値鎖: D < minV < F4 < far < near < mv2 < min(apex2,cross) < max(apex2,cross)
//       < crossF < cf2 < X < boxq0 (apex2×cross は窓内で 1 交差、他は全窓不変)
//   ⟹ rank(boxq0) = 12 exactly (交差は rank に影響しない — 11 値すべてが全窓で boxq0 未満)
//   (3) h := cross−apex2 は窓上厳密単調減少 (h' < 0)、h(π/16) > 0、h(π/15) < 0
//       ⟹ 交差 φ* は窓内にちょうど 1 つ。t* = cot φ* ∈ (24/5, 29/6) (境界 spot 検証)
//   (4) 構造恒等式: minV−D = near−far (= −2Re(z^8)(A²−B²−2AB), EMIRROR と整合)
//
// 左端 φ0 = π/16 は退化点 (8φ0 = π/2, Re(z^8)=0): D=minV=β, far=near=g2, mv2=apex2=√2,
//   cross=crossF=cf2=1−f2(φ0), X=boxq0=g2−f2(φ0) が縮退。区別は C1>0 のテイラーで処理。
//   φ0 の原子値は 4 次体 Q(√2, β) (β=√(2−√2)) に落ちる — 厳密 4 次体演算を実装
//   (厳密ゼロは係数ゼロで判定、符号は適応精度区間評価で厳密判定)。
//
// 認証 2 段階 (r4cert/r89cert と同一枠組、左端 strip は右からの接近):
//   (i) strip (φ0, φ0+ε0]: φ0 での Q(√2,β) 正確テイラー (C0..C3) と
//       |T^{(m)}| ≤ B_m = 1.42·Σ|c_k|·a_k^m (|f_a|,|g_a| ≤ √2 < 1.42) による ε0 構成。
//       GE (T>0): C0>0 / C0=0∧C1>0 / C0=C1=0∧C2>0 / C0=C1=C2=0∧C3>0 (LE は符号反転)
//   (ii) interior [φ0+εbar, π/15]: 共有適応分割木 + 2^256 scaled BigInt 区間演算
//       + Maclaurin 厳密区間 + π = 4(atan(1/2)+atan(1/3)) 厳密区間。
//
// cited 依存: なし (A0 が ep+ 側 SHARP-core 相当を直接認証。K2681/K2685/K2686/K2689/K2690
//   の整数形とは polyid で照合)。
//
// modes: enum | sweep | polyid | certify | all
const fs = require('fs');
const { model_points, box5, cipow } = require('./model.js');

// ---------------- scaled fixed-point (2^256) ----------------
const SH = 256n;
const SC = 1n << SH;
const ONE = SC;
function smulLo(a, b) { return (a * b) >> SH; }
function smulHi(a, b) { const p = a * b; return (p % SC === 0n) ? (p >> SH) : ((p >> SH) + 1n); }
function sdivLo(a, b) { return (a << SH) / b; }
function sdivHi(a, b) { const p = (a << SH); const q = p / b; return (p % b === 0n) ? q : q + 1n; }
function sdivSLo(a, b) { return a / b; }
function sdivSHi(a, b) { return (a % b === 0n) ? (a / b) : (a / b + 1n); }
function sabs(a) { return a < 0n ? -a : a; }
function sgn(a) { return a < 0n ? -1 : a > 0n ? 1 : 0; }
function floorDiv(a, b) { const q = a / b; return (a % b !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
function ceilDiv(a, b) { const q = a / b; return (a % b !== 0n && ((a < 0n) === (b < 0n))) ? q + 1n : q; }
function isqrt(n) { // floor sqrt for n ≥ 0
  if (n < 2n) return n;
  let x = 1n << (BigInt(n.toString(2).length) / 2n + 1n);
  while (true) {
    const y = (x + n / x) >> 1n;
    if (y >= x) break;
    x = y;
  }
  return x;
}

// ---------------- Maclaurin 厳密区間 ----------------
const FACT = [1n];
for (let i = 1n; i <= 40n; i++) FACT.push(FACT[Number(i) - 1] * i);
function powEnc(xlo, xhi, k) {
  let lo = ONE, hi = ONE;
  for (let i = 0; i < k; i++) { lo = smulLo(lo, xlo); hi = smulHi(hi, xhi); }
  return { lo, hi };
}
function altSeriesEnc(xlo, xhi, nterms, off) {
  let lo = 0n, hi = 0n;
  for (let k = 0; k < nterms; k++) {
    const p = powEnc(xlo, xhi, 2 * k + off);
    const d = FACT[2 * k + off];
    const tlo = sdivSLo(p.lo, d), thi = sdivSHi(p.hi, d);
    if (k % 2 === 0) { lo += tlo; hi += thi; } else { lo -= thi; hi -= tlo; }
  }
  const rem = sdivSHi(powEnc(xlo, xhi, 2 * nterms + off).hi, FACT[2 * nterms + off]);
  return { lo: lo - rem, hi: hi + rem };
}
function sinEnc(xlo, xhi) { return altSeriesEnc(xlo, xhi, 13, 1); }
function cosEnc(xlo, xhi) { return altSeriesEnc(xlo, xhi, 13, 0); }
function atanEnc(x, nterms) {
  let lo = 0n, hi = 0n;
  for (let k = 0; k < nterms; k++) {
    const p = powEnc(x, x, 2 * k + 1);
    const d = BigInt(2 * k + 1);
    const tlo = sdivSLo(p.lo, d), thi = sdivSHi(p.hi, d);
    if (k % 2 === 0) { lo += tlo; hi += thi; } else { lo -= thi; hi -= tlo; }
  }
  const rem = sdivSHi(powEnc(x, x, 2 * nterms + 1).hi, BigInt(2 * nterms + 1));
  return { lo: lo - rem, hi: hi + rem };
}

// ---------------- 4 次体 Q(√2, β), β = √(2−√2) ----------------
// element {n:[n0,n1,n2,n3], d} = (n0 + n1√2 + n2β + n3β√2)/d
function q4(n0, n1, n2, n3, d) { return { n: [BigInt(n0), BigInt(n1), BigInt(n2), BigInt(n3)], d: BigInt(d) }; }
function q4add(a, b) {
  const d = a.d * b.d;
  return { n: a.n.map((x, i) => x * b.d + b.n[i] * a.d), d };
}
function q4sub(a, b) {
  const d = a.d * b.d;
  return { n: a.n.map((x, i) => x * b.d - b.n[i] * a.d), d };
}
function q4neg(a) { return { n: a.n.map(x => -x), d: a.d }; }
function q4eq(a, b) {
  const c = q4sub(a, b);
  return c.n.every(x => x === 0n);
}
function q4isZero(a) { return a.n.every(x => x === 0n); }
// 基底掛け算表: e0=1, e1=√2, e2=β, e3=β√2
const MT = [
  [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
  [[0, 1, 0, 0], [2, 0, 0, 0], [0, 0, 0, 1], [0, 0, 2, 0]],
  [[0, 0, 1, 0], [0, 0, 0, 1], [2, -1, 0, 0], [-2, 2, 0, 0]],
  [[0, 0, 0, 1], [0, 0, 2, 0], [-2, 2, 0, 0], [4, -2, 0, 0]],
];
function q4mul(a, b) {
  const dn = a.d * b.d;
  const out = [0n, 0n, 0n, 0n];
  for (let i = 0; i < 4; i++) {
    if (a.n[i] === 0n) continue;
    for (let j = 0; j < 4; j++) {
      if (b.n[j] === 0n) continue;
      const t = MT[i][j];
      for (let k = 0; k < 4; k++) if (t[k]) out[k] += a.n[i] * b.n[j] * BigInt(t[k]);
    }
  }
  return { n: out, d: dn };
}
function q4mulInt(a, m) { return { n: a.n.map(x => x * BigInt(m)), d: a.d }; }
// 精度 2^p での区間評価 (厳密)
function q4interval(a, p) {
  const SCp = 1n << BigInt(p);
  // √2·SCp ∈ [s, s+1]
  const s = isqrt(2n * SCp * SCp);
  const slo = s, shi = s + 1n;
  // β·SCp: β² = 2−√2; y = (2−√2)SCp² ∈ [2SCp²−shi·SCp, 2SCp²−slo·SCp]
  const ylo = 2n * SCp * SCp - shi * SCp;
  const yhi = 2n * SCp * SCp - slo * SCp;
  const blo = isqrt(ylo);
  const bhi = isqrt(yhi) + 1n;
  // β√2·SCp ∈ [smulLo(blo,slo), smulHi(bhi,shi)]
  const tlo = (blo * slo) >> BigInt(p);
  const thi = ((bhi * shi) >> BigInt(p)) + 1n;
  const X = [SCp, slo, blo, tlo];
  const Y = [SCp, shi, bhi, thi];
  let numLo = 0n, numHi = 0n;
  for (let k = 0; k < 4; k++) {
    if (a.n[k] === 0n) continue;
    numLo += a.n[k] > 0n ? a.n[k] * X[k] : a.n[k] * Y[k];
    numHi += a.n[k] > 0n ? a.n[k] * Y[k] : a.n[k] * X[k];
  }
  return { lo: floorDiv(numLo, a.d), hi: ceilDiv(numHi, a.d) };
}
function q4sign(a) {
  if (q4isZero(a)) return 0;
  for (const p of [256, 512, 1024, 2048]) {
    const iv = q4interval(a, p);
    if (iv.lo > 0n) return 1;
    if (iv.hi < 0n) return -1;
  }
  throw new Error('q4sign: unresolved sign (height too large?)');
}
function q4posLowerScaled(a) { // 正の要素の scaled 下界
  for (const p of [256, 512, 1024]) {
    const iv = q4interval(a, p);
    if (iv.lo > 0n) return iv.lo * (SC >> BigInt(p));
  }
  throw new Error('q4posLower: not positive');
}
function q4absUpperScaled(a) {
  const iv = q4interval(a, 256);
  const m = sabs(iv.lo) > sabs(iv.hi) ? sabs(iv.lo) : sabs(iv.hi);
  return m + 1n;
}

// ---------------- 原子・φ0 テーブル ----------------
const ATOM_A = [2, 2, 4, 4, 6, 6, 8, 8, 10, 10, 0];
const NATOM = 11;
const SQRT2 = q4(0, 1, 0, 0, 1);
const BETA = q4(0, 0, 1, 0, 1);
const s8 = q4mul(BETA, q4(1, 0, 0, 0, 2));     // sin(π/8) = β/2
const c8 = q4(0, 0, 1, 1, 2);                     // cos(π/8) = β(1+√2)/2 = (β+β√2)/2
const VAL0 = [
  q4sub(s8, c8),  // 0: f2
  q4add(s8, c8),  // 1: g2
  q4(0, 0, 0, 0, 1), // 2: f4 = sin(π/4)−cos(π/4) = 0
  SQRT2,          // 3: g4 = √2
  q4sub(c8, s8),  // 4: f6 = sin(3π/8)−cos(3π/8) = c8−s8
  q4add(c8, s8),  // 5: g6 = c8+s8
  q4(1, 0, 0, 0, 1), // 6: f8 = 1
  q4(1, 0, 0, 0, 1), // 7: g8 = 1
  q4add(c8, s8),  // 8: f10 = sin(5π/8)−cos(5π/8) = c8+s8 = g6
  q4sub(c8, s8),  // 9: g10 = c8−s8 = f6
  q4(1, 0, 0, 0, 1), // 10: const1
];
// 導関数表 (再帰): DER[m][k], f_a の m 階微分 = a·DER[m−1][g_a], g_a = −a·DER[m−1][f_a]
const DER = [VAL0];
for (let m = 1; m <= 4; m++) {
  const row = new Array(NATOM);
  for (let k = 0; k < NATOM; k++) {
    const a = ATOM_A[k];
    if (a === 0) { row[k] = q4(0, 0, 0, 0, 1); continue; }
    if (k % 2 === 0) row[k] = q4mulInt(DER[m - 1][k + 1], a);   // f: a·(前階の g)
    else row[k] = q4mulInt(q4neg(DER[m - 1][k - 1]), a);        // g: −a·(前階の f)
  }
  DER.push(row);
}
// テーブル自己検証 (一致しなければ例外)
(function tableGuards() {
  const Z = q4(0, 0, 0, 0, 1);
  if (!q4isZero(VAL0[2])) throw new Error('guard: f4(phi0) != 0');
  if (!q4eq(VAL0[6], VAL0[7])) throw new Error('guard: f8 != g8 at phi0');
  if (!q4eq(VAL0[8], VAL0[5])) throw new Error('guard: f10 != g6 at phi0');
  if (!q4eq(VAL0[9], VAL0[4])) throw new Error('guard: g10 != f6 at phi0');
  if (!q4eq(VAL0[4], q4neg(VAL0[0]))) throw new Error('guard: f6 != -f2 at phi0');
  if (!q4eq(VAL0[5], VAL0[1])) throw new Error('guard: g6 != g2 at phi0');
  // s8² + c8² = 1, 2 s8 c8 = √2/2
  const s2 = q4mul(s8, s8), c2 = q4mul(c8, c8);
  if (!q4eq(q4add(s2, c2), q4(1, 0, 0, 0, 1))) throw new Error('guard: s8^2+c8^2 != 1');
  if (!q4eq(q4mulInt(q4mul(s8, c8), 2), q4(0, 1, 0, 0, 2))) throw new Error('guard: 2 s8 c8 != sqrt2/2');
  // β² = 2−√2
  if (!q4eq(q4mul(BETA, BETA), q4sub(q4(2, 0, 0, 0, 1), SQRT2))) throw new Error('guard: beta^2 != 2-sqrt2');
})();

// ---------------- 境界 ----------------
const BOUNDS_C = {
  D:     [0, 0, 0, 0, 0, 1, 0, 0, 0, -1, 0],  // g6−g10 = 2 sin2φ·f8
  minV:  [0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0],   // f10−g10 = −2cos10φ
  F4:    [0, 0, -1, 0, 0, 0, 1, 0, 0, 0, 0],   // f8−f4 = 2 sin2φ·g6
  far:   [0, 0, -1, 0, 0, 1, 0, 0, 0, 0, 0],   // g6−f4 = 2 cos5φ·g1  (E2)
  near:  [0, 0, -1, 0, 0, 0, 0, 0, 1, 0, 0],   // f10−f4 = 2 sin3φ·g7 (E1)
  mv2:   [0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0],   // g4−f4 = 2 cos4φ
  apex2: [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0],    // f4+g4 = 2 sin4φ
  cross: [-1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],    // g8−f2
  crossF: [-1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],   // f8−f2
  cf2:   [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],    // f6+1
  X:     [0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0],    // g2+g10 = 2 cos4φ·g6
  boxq0: [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0],    // f10+g10 = 2 sin10φ
};
const BOUND_LIST = Object.keys(BOUNDS_C);

// 式 (11-vec 係数) の φ0 での m 階微分 (Q(√2,β))
function exprQ4(c, m) {
  let v = q4(0, 0, 0, 0, 1);
  for (let k = 0; k < NATOM; k++) {
    if (c[k] === 0) continue;
    const t = DER[m][k];
    if (c[k] > 0) for (let i = 0; i < c[k]; i++) v = q4add(v, t);
    else for (let i = 0; i < -c[k]; i++) v = q4sub(v, t);
  }
  return v;
}
function exprBScaled(c, m) { // |T^{(m)}| ≤ 1.42·Σ|c_k|·a_k^m
  let s = 0n;
  for (let k = 0; k < NATOM - 1; k++) {
    if (c[k] === 0) continue;
    let am = 1n; for (let i = 0; i < m; i++) am *= BigInt(ATOM_A[k]);
    s += BigInt(Math.abs(c[k])) * am;
  }
  return sdivHi(s * 142n, 100n);
}
function cvDeriv(c) { // d/dφ: f_a → a·g_a (slot k→k+1), g_a → −a·f_a (k→k−1)
  const out = new Array(NATOM).fill(0);
  for (let k = 0; k < NATOM; k++) {
    if (c[k] === 0 || ATOM_A[k] === 0) continue;
    const a = ATOM_A[k];
    if (k % 2 === 0) out[k + 1] += c[k] * a;
    else out[k - 1] -= c[k] * a;
  }
  return out;
}

// ---------------- 点・値型・集合 ----------------
function pointVT(i) {
  if (i === 0) return [10 * 2 + 0, 10 * 2 + 1]; // apex+: u=−1, v=+1
  if (i === 1) return [10 * 2 + 1, 10 * 2 + 0]; // apex−: u=+1, v=−1
  const r = Math.floor((i + 2) / 4), t = i - (4 * r - 2);
  const fa = (r - 1) * 2, ga = (r - 1) * 2 + 1;
  switch (t) {
    case 0: return [ga * 2 + 0, fa * 2 + 0]; // a: u=−g v=−f
    case 1: return [fa * 2 + 0, ga * 2 + 0]; // b: u=−f v=−g
    case 2: return [fa * 2 + 1, ga * 2 + 1]; // c: u=+f v=+g
    case 3: return [ga * 2 + 1, fa * 2 + 1]; // d: u=+g v=+f
  }
}
const PT_LABELS = ['apex+', 'apex-'];
for (let r = 1; r <= 5; r++) for (const t of ['a', 'b', 'c', 'd']) PT_LABELS.push(t + '(' + r + ')');
function vtCoeff(v) { const c = new Array(NATOM).fill(0); c[Math.floor(v / 2)] = (v % 2 === 0) ? -1 : 1; return c; }
function diffCoeff(vi, vj) { return vtCoeff(vi).map((x, k) => x - vtCoeff(vj)[k]); }

const NPTS = 22;
const SETS = [];
for (let a = 0; a < 18; a++) for (let b = a + 1; b < 19; b++)
  for (let c = b + 1; c < 20; c++) for (let d = c + 1; d < 21; d++)
    for (let e = d + 1; e < 22; e++) {
      const idx = [a, b, c, d, e];
      const seen = new Set();
      const pairCVs = [];
      for (let ci = 0; ci < 5; ci++) for (let cj = 0; cj < 5; cj++) {
        if (ci === cj) continue;
        const [ui, vi] = pointVT(idx[ci]), [uj, vj] = pointVT(idx[cj]);
        for (const cv of [diffCoeff(ui, uj), diffCoeff(vi, vj)]) {
          const key = cv.join(',');
          if (!seen.has(key)) { seen.add(key); pairCVs.push(cv); }
        }
      }
      SETS.push({ idx, pairCVs, sig: [...seen].sort().join('|') });
    }

// 達成族 (explore8b.js で全列挙・12 spot 不変性確認済み; enum モードで 150 spot 再検証)
const FAM = {
  D: [[10,11,14,15,18],[10,11,14,15,19],[12,13,16,17,20],[12,13,16,17,21]],
  minV: [[10,11,14,18,19],[10,11,15,18,19],[10,14,15,18,19],[11,14,15,18,19],[12,13,16,20,21],[12,13,17,20,21],[12,16,17,20,21],[13,16,17,20,21]],
  F4: [[6,10,14,15,19],[7,11,14,15,18],[8,12,16,17,21],[9,13,16,17,20]],
  far: [[6,10,11,14,15],[6,10,11,14,19],[6,10,11,15,19],[6,11,14,15,19],[7,10,11,14,15],[7,10,11,14,18],[7,10,11,15,18],[7,10,14,15,18],[8,12,13,16,17],[8,12,13,16,21],[8,12,13,17,21],[8,13,16,17,21],[9,12,13,16,17],[9,12,13,16,20],[9,12,13,17,20],[9,12,16,17,20]],
  near: [[6,10,11,14,18],[6,10,11,15,18],[6,10,11,18,19],[6,10,14,15,18],[6,10,14,18,19],[6,10,15,18,19],[6,11,14,15,18],[6,11,14,18,19],[6,11,15,18,19],[6,14,15,18,19],[7,10,11,14,19],[7,10,11,15,19],[7,10,11,18,19],[7,10,14,15,19],[7,10,14,18,19],[7,10,15,18,19],[7,11,14,15,19],[7,11,14,18,19],[7,11,15,18,19],[7,14,15,18,19],[8,12,13,16,20],[8,12,13,17,20],[8,12,13,20,21],[8,12,16,17,20],[8,12,16,20,21],[8,12,17,20,21],[8,13,16,17,20],[8,13,16,20,21],[8,13,17,20,21],[8,16,17,20,21],[9,12,13,16,21],[9,12,13,17,21],[9,12,13,20,21],[9,12,16,17,21],[9,12,16,20,21],[9,12,17,20,21],[9,13,16,17,21],[9,13,16,20,21],[9,13,17,20,21],[9,16,17,20,21]],
  mv2: [[6,7,10,11,14],[6,7,10,11,15],[6,7,10,11,18],[6,7,10,11,19],[6,7,10,14,15],[6,7,10,14,18],[6,7,10,14,19],[6,7,10,15,18],[6,7,10,15,19],[6,7,10,18,19],[6,7,11,14,15],[6,7,11,14,18],[6,7,11,14,19],[6,7,11,15,18],[6,7,11,15,19],[6,7,11,18,19],[6,7,14,15,18],[6,7,14,15,19],[6,7,14,18,19],[6,7,15,18,19],[8,9,12,13,16],[8,9,12,13,17],[8,9,12,13,20],[8,9,12,13,21],[8,9,12,16,17],[8,9,12,16,20],[8,9,12,16,21],[8,9,12,17,20],[8,9,12,17,21],[8,9,12,20,21],[8,9,13,16,17],[8,9,13,16,20],[8,9,13,16,21],[8,9,13,17,20],[8,9,13,17,21],[8,9,13,20,21],[8,9,16,17,20],[8,9,16,17,21],[8,9,16,20,21],[8,9,17,20,21]],
  apex2: [[0,2,4,6,8],[1,3,5,7,9]],
  cross: [[2,6,10,15,19],[3,7,11,14,18],[4,8,12,17,21],[5,9,13,16,20]],
  crossF: [[2,6,10,14,15],[2,6,10,14,19],[2,6,14,15,19],[2,10,14,15,19],[3,7,11,14,15],[3,7,11,15,18],[3,7,14,15,18],[3,11,14,15,18],[4,8,12,16,17],[4,8,12,16,21],[4,8,16,17,21],[4,12,16,17,21],[5,9,13,16,17],[5,9,13,17,20],[5,9,16,17,20],[5,13,16,17,20]],
  cf2: [[0,2,6,10,19],[0,4,8,12,21],[1,3,7,11,18],[1,5,9,13,20]],
  X: [[0,2,4,6,19],[0,2,4,8,21],[1,3,5,7,18],[1,3,5,9,20]],
  boxq0: [[0,2,4,19,21],[1,3,5,18,20]],
};
function setKey(idx) { return idx.join(','); }
const FAM_SET_INDEX = new Map();
for (const [nm, fams] of Object.entries(FAM)) for (const ix of fams) FAM_SET_INDEX.set(setKey(ix), nm);

// ---------------- strip 認証 (cv × 境界 × 方向) ----------------
let Wsc = 0n;
const stripCache = new Map();
function stripCert(cv, boundName, dir) {
  const key = cv.join(',') + '|' + boundName + '|' + dir;
  let out = stripCache.get(key);
  if (out) return out;
  const bc = BOUNDS_C[boundName];
  const c = cv.map((x, k) => x - bc[k]);
  if (c.every(x => x === 0)) {
    out = { identity: true, eps0: Wsc };
  } else {
    const C0 = exprQ4(c, 0), C1 = exprQ4(c, 1), C2 = exprQ4(c, 2), C3 = exprQ4(c, 3);
    const B = exprBScaled(c, 2), B3 = exprBScaled(c, 3), B4 = exprBScaled(c, 4);
    const s0 = q4sign(C0), s1 = q4sign(C1), s2 = q4sign(C2), s3 = q4sign(C3);
    let eps0 = 0n, how = 'none';
    if (dir === 'GE') {
      if (s0 > 0) {
        const den = 2n * q4absUpperScaled(C1) + B;
        eps0 = den === 0n ? Wsc : sdivLo(q4posLowerScaled(C0), den);
        how = 'C0>0';
      } else if (s0 === 0 && s1 > 0) {
        eps0 = B === 0n ? Wsc : sdivLo(q4posLowerScaled(C1), B);
        how = 'C0=0,C1>0';
      } else if (s0 === 0 && s1 === 0 && s2 > 0) {
        eps0 = B3 === 0n ? Wsc : sdivLo(q4posLowerScaled(C2) * 3n, 2n * B3);
        how = 'C0=C1=0,C2>0';
      } else if (s0 === 0 && s1 === 0 && s2 === 0 && s3 > 0) {
        eps0 = B4 === 0n ? Wsc : sdivLo(q4posLowerScaled(C3) * 3n, B4);
        how = 'C0=C1=C2=0,C3>0';
      }
    } else { // LE
      if (s0 < 0) {
        const den = 2n * q4absUpperScaled(C1) + B;
        eps0 = den === 0n ? Wsc : sdivLo(q4posLowerScaled(q4neg(C0)), den);
        how = 'C0<0';
      } else if (s0 === 0 && s1 < 0) {
        eps0 = B === 0n ? Wsc : sdivLo(q4posLowerScaled(q4neg(C1)), B);
        how = 'C0=0,C1<0';
      } else if (s0 === 0 && s1 === 0 && s2 < 0) {
        eps0 = B3 === 0n ? Wsc : sdivLo(q4posLowerScaled(q4neg(C2)) * 3n, 2n * B3);
        how = 'C0=C1=0,C2<0';
      } else if (s0 === 0 && s1 === 0 && s2 === 0 && s3 < 0) {
        eps0 = B4 === 0n ? Wsc : sdivLo(q4posLowerScaled(q4neg(C3)) * 3n, B4);
        how = 'C0=C1=C2=0,C3<0';
      }
    }
    if (eps0 > Wsc) eps0 = Wsc;
    out = { identity: false, eps0, how };
  }
  stripCache.set(key, out);
  return out;
}

// ---------------- interior: 共有分割木 ----------------
let PIe, PHI0e, Re;
function initConstants() {
  const a12 = atanEnc(ONE / 2n, 140);
  const a13 = atanEnc(ONE / 3n, 100);
  const q = { lo: (a12.lo + a13.lo) * 4n, hi: (a12.hi + a13.hi) * 4n };
  PIe = q;
  PHI0e = { lo: sdivSLo(q.lo, 16n), hi: sdivSHi(q.hi, 16n) };
  Re = { lo: sdivSLo(q.lo, 15n), hi: sdivSHi(q.hi, 15n) };
  Wsc = Re.hi - PHI0e.lo;
}
const nodeCache = new Map();
function nodeAtoms(lo, hi) {
  const key = lo.toString() + ':' + hi.toString();
  let e = nodeCache.get(key);
  if (e) return e;
  const atoms = [];
  for (let k = 0; k < NATOM - 1; k += 2) {
    const av = BigInt(ATOM_A[k]);
    const alo = av * lo, ahi = av * hi;
    const s = sinEnc(alo, ahi), c = cosEnc(alo, ahi);
    atoms[k] = { lo: s.lo - c.hi, hi: s.hi - c.lo };
    atoms[k + 1] = { lo: s.lo + c.lo, hi: s.hi + c.hi };
  }
  atoms[NATOM - 1] = { lo: ONE, hi: ONE };
  const bounds = {};
  for (const bn of BOUND_LIST) {
    const c = BOUNDS_C[bn];
    let blo = 0n, bhi = 0n;
    for (let k = 0; k < NATOM; k++) {
      if (c[k] === 0) continue;
      if (c[k] > 0) { blo += atoms[k].lo; bhi += atoms[k].hi; }
      else { blo -= atoms[k].hi; bhi -= atoms[k].lo; }
    }
    bounds[bn] = { lo: blo, hi: bhi };
  }
  e = { atoms, bounds };
  nodeCache.set(key, e);
  return e;
}
const nodeCertCache = new Map();
function nodeCert(lo, hi, cv, boundName, dir) {
  const nk = lo.toString() + ':' + hi.toString();
  const key = nk + '|' + cv.join(',') + '|' + boundName + '|' + dir;
  let v = nodeCertCache.get(key);
  if (v !== undefined) return v;
  const bc = BOUNDS_C[boundName];
  if (cv.every((x, k) => x === bc[k])) { v = true; }
  else {
    const { atoms, bounds } = nodeAtoms(lo, hi);
    let dlo = 0n, dhi = 0n;
    for (let k = 0; k < NATOM; k++) {
      if (cv[k] === 0) continue;
      if (cv[k] > 0) { dlo += atoms[k].lo; dhi += atoms[k].hi; }
      else { dlo -= atoms[k].hi; dhi -= atoms[k].lo; }
    }
    const b = bounds[boundName];
    v = (dir === 'GE') ? (dlo >= b.hi) : (dhi <= b.lo);
  }
  nodeCertCache.set(key, v);
  return v;
}
function exprPosOn(lo, hi, c, depth) {
  const { atoms } = nodeAtoms(lo, hi);
  let dlo = 0n;
  for (let k = 0; k < NATOM; k++) {
    if (c[k] === 0) continue;
    if (c[k] > 0) dlo += atoms[k].lo; else dlo -= atoms[k].hi;
  }
  if (dlo > 0n) return true;
  if (depth >= 40) return false;
  const mid = (lo + hi) / 2n;
  return exprPosOn(lo, mid, c, depth + 1) && exprPosOn(mid, hi, c, depth + 1);
}
function exprNegOn(lo, hi, c, depth) {
  const { atoms } = nodeAtoms(lo, hi);
  let dhi = 0n;
  for (let k = 0; k < NATOM; k++) {
    if (c[k] === 0) continue;
    if (c[k] > 0) dhi += atoms[k].hi; else dhi -= atoms[k].lo;
  }
  if (dhi < 0n) return true;
  if (depth >= 40) return false;
  const mid = (lo + hi) / 2n;
  return exprNegOn(lo, mid, c, depth + 1) && exprNegOn(mid, hi, c, depth + 1);
}

// ---------------- certify モード ----------------
function certifyMode() {
  initConstants();
  const t0 = Date.now();
  // gap 条件 (順序非依存の 3 項選言で apex2×cross 交差を処理):
  //   A0: box ≥ D (大域最小)
  //   A1..A5: 標準 gap (D|minV|F4|far|near|mv2)
  //   S1..S4: 交差対応 (導出は proof.md §5)
  //   A9..A11: crossF|cf2|X|boxq0
  const CONDS = [
    { name: 'A0', R: ['D'], L: [] },
    { name: 'A1', R: ['minV'], L: ['D'] },
    { name: 'A2', R: ['F4'], L: ['minV'] },
    { name: 'A3', R: ['far'], L: ['F4'] },
    { name: 'A4', R: ['near'], L: ['far'] },
    { name: 'A5', R: ['mv2'], L: ['near'] },
    { name: 'S1', R: ['apex2', 'cross'], L: ['mv2'] },
    { name: 'S2', R: ['cross', 'crossF'], L: ['apex2'] },
    { name: 'S3', R: ['apex2', 'crossF'], L: ['cross'] },
    { name: 'S4', R: ['crossF'], L: ['apex2', 'cross'] },
    { name: 'A9', R: ['cf2'], L: ['crossF'] },
    { name: 'A10', R: ['X'], L: ['cf2'] },
    { name: 'A11', R: ['boxq0'], L: ['X'] },
  ];
  // タスク: (signature, cond) に dedupe (同一 pair-cv 集合の set は box 挙動が同一)
  const sigIndex = new Map(); // sig -> [setIdx...]
  for (let si = 0; si < SETS.length; si++) {
    if (!sigIndex.has(SETS[si].sig)) sigIndex.set(SETS[si].sig, []);
    sigIndex.get(SETS[si].sig).push(si);
  }
  const sigList = [...sigIndex.keys()];
  const tasks = []; // {sigIdx, name, R, L}
  for (let gi = 0; gi < sigList.length; gi++) {
    for (const c of CONDS) tasks.push({ gi, name: c.name, R: c.R, L: c.L });
  }
  const ACHtasks = [];
  for (let si = 0; si < SETS.length; si++) {
    const fam = FAM_SET_INDEX.get(setKey(SETS[si].idx));
    if (fam) ACHtasks.push({ si, fam });
  }
  // 1) strip coverage per task
  const noStrip = [];
  const cov = new Array(tasks.length).fill(0n);
  const howCount = {};
  for (let ti = 0; ti < tasks.length; ti++) {
    const T = tasks[ti];
    const S = SETS[sigIndex.get(sigList[T.gi])[0]];
    let c = 0n;
    for (const Rn of T.R) {
      for (const cv of S.pairCVs) {
        const cert = stripCert(cv, Rn, 'GE');
        if (cert.identity) { c = Wsc; break; }
        if (cert.eps0 > c) c = cert.eps0;
      }
      if (c === Wsc) break;
    }
    if (c < Wsc) {
      let best = c;
      for (const Ln of T.L) {
        let leCov = null, leDead = false;
        for (const cv of S.pairCVs) {
          const cert = stripCert(cv, Ln, 'LE');
          if (cert.identity) continue;
          howCount[cert.how] = (howCount[cert.how] || 0) + 1;
          if (cert.eps0 === 0n) { leDead = true; break; }
          if (leCov === null || cert.eps0 < leCov) leCov = cert.eps0;
        }
        if (!leDead) {
          const lc = (leCov === null) ? Wsc : leCov;
          if (lc > best) best = lc;
        }
        if (best === Wsc) break;
      }
      c = best;
    }
    cov[ti] = c;
    if (c === 0n) noStrip.push(ti);
  }
  // ACH タスクの coverage (LE のみ)
  const achCov = new Array(ACHtasks.length).fill(0n);
  for (let ai = 0; ai < ACHtasks.length; ai++) {
    const S = SETS[ACHtasks[ai].si];
    let leCov = null;
    for (const cv of S.pairCVs) {
      const cert = stripCert(cv, ACHtasks[ai].fam, 'LE');
      if (cert.identity) continue;
      if (cert.eps0 === 0n) { leCov = 0n; break; }
      if (leCov === null || cert.eps0 < leCov) leCov = cert.eps0;
    }
    achCov[ai] = (leCov === null) ? Wsc : leCov;
  }
  // 2) εbar
  let epsbar = Wsc;
  for (const c of cov) if (c < epsbar) epsbar = c;
  for (const c of achCov) if (c < epsbar) epsbar = c;
  // 3) interior phase
  const rootLo = PHI0e.lo + epsbar, rootHi = Re.hi;
  const DEPTH_CAP = 40, NODE_BUDGET = 300000;
  let maxDepth = 0, totalNodes = 0;
  function certifyGapTask(ti, lo, hi, depth, budget) {
    const T = tasks[ti];
    const S = SETS[sigIndex.get(sigList[T.gi])[0]];
    totalNodes++;
    if (depth > maxDepth) maxDepth = depth;
    for (const cv of S.pairCVs) for (const Rn of T.R) if (nodeCert(lo, hi, cv, Rn, 'GE')) return true;
    for (const Ln of T.L) {
      let le = true;
      for (const cv of S.pairCVs) if (!nodeCert(lo, hi, cv, Ln, 'LE')) { le = false; break; }
      if (le) return true;
    }
    if (depth >= DEPTH_CAP || budget.used >= NODE_BUDGET) return false;
    const mid = (lo + hi) / 2n;
    budget.used += 2;
    return certifyGapTask(ti, lo, mid, depth + 1, budget) || certifyGapTask(ti, mid, hi, depth + 1, budget);
  }
  function certifyAchTask(ai, lo, hi, depth, budget) {
    const S = SETS[ACHtasks[ai].si];
    totalNodes++;
    if (depth > maxDepth) maxDepth = depth;
    let le = true;
    for (const cv of S.pairCVs) if (!nodeCert(lo, hi, cv, ACHtasks[ai].fam, 'LE')) { le = false; break; }
    if (le) return true;
    if (depth >= DEPTH_CAP || budget.used >= NODE_BUDGET) return false;
    const mid = (lo + hi) / 2n;
    budget.used += 2;
    return certifyAchTask(ai, lo, mid, depth + 1, budget) || certifyAchTask(ai, mid, hi, depth + 1, budget);
  }
  const taskFail = [];
  for (let ti = 0; ti < tasks.length; ti++) {
    if (cov[ti] === 0n) { taskFail.push({ task: tasks[ti].name, sig: sigList[tasks[ti].gi].slice(0, 80), phase: 'strip' }); continue; }
    const ok = certifyGapTask(ti, rootLo, rootHi, 0, { used: 0 });
    if (!ok) taskFail.push({ task: tasks[ti].name, sig: sigList[tasks[ti].gi].slice(0, 80), phase: 'interval' });
    if ((ti & 1023) === 0) console.error('gap task ' + ti + '/' + tasks.length + ' nodes=' + totalNodes);
  }
  const achFail = [];
  for (let ai = 0; ai < ACHtasks.length; ai++) {
    if (achCov[ai] === 0n) { achFail.push({ fam: ACHtasks[ai].fam, labs: SETS[ACHtasks[ai].si].idx.join(','), phase: 'strip' }); continue; }
    const ok = certifyAchTask(ai, rootLo, rootHi, 0, { used: 0 });
    if (!ok) achFail.push({ fam: ACHtasks[ai].fam, labs: SETS[ACHtasks[ai].si].idx.join(','), phase: 'interval' });
  }
  // 4) 恒等式 pair (族の達成の ≥ 方向)
  const achIdent = [];
  for (const { si, fam } of ACHtasks) {
    const bc = BOUNDS_C[fam];
    const has = SETS[si].pairCVs.some(cv => cv.every((x, k) => x === bc[k]));
    achIdent.push({ fam, hasIdentityPair: has });
  }
  // 5) 区別不等式 12 本 (窓全体)
  const distIneqs = [];
  const PAIRS = [
    ['minVgtD', 'minV', 'D'], ['F4gtminV', 'F4', 'minV'], ['fargtF4', 'far', 'F4'],
    ['neargtfar', 'near', 'far'], ['mv2gtnear', 'mv2', 'near'], ['apex2gtmv2', 'apex2', 'mv2'],
    ['crossgtmv2', 'cross', 'mv2'], ['crossFgtapex2', 'crossF', 'apex2'], ['crossFgtcross', 'crossF', 'cross'],
    ['cf2gtcrossF', 'cf2', 'crossF'], ['Xgtcf2', 'X', 'cf2'], ['boxq0gtX', 'boxq0', 'X'],
  ];
  for (const [nm, b1, b2] of PAIRS) {
    const c = BOUNDS_C[b1].map((x, k) => x - BOUNDS_C[b2][k]);
    const C0 = exprQ4(c, 0), C1 = exprQ4(c, 1), C2 = exprQ4(c, 2), C3 = exprQ4(c, 3);
    const B = exprBScaled(c, 2), B3 = exprBScaled(c, 3), B4 = exprBScaled(c, 4);
    const s0 = q4sign(C0), s1 = q4sign(C1), s2 = q4sign(C2), s3 = q4sign(C3);
    let epsStrip = 0n, note = '';
    if (s0 > 0) {
      const den = 2n * q4absUpperScaled(C1) + B;
      epsStrip = den === 0n ? Wsc : sdivLo(q4posLowerScaled(C0), den);
      note = 'C0>0';
    } else if (s0 === 0 && s1 > 0) {
      epsStrip = B === 0n ? Wsc : sdivLo(q4posLowerScaled(C1), B);
      note = 'C0=0,C1>0';
    } else if (s0 === 0 && s1 === 0 && s2 > 0) {
      epsStrip = B3 === 0n ? Wsc : sdivLo(q4posLowerScaled(C2) * 3n, 2n * B3);
      note = 'C0=C1=0,C2>0';
    } else if (s0 === 0 && s1 === 0 && s2 === 0 && s3 > 0) {
      epsStrip = B4 === 0n ? Wsc : sdivLo(q4posLowerScaled(C3) * 3n, B4);
      note = 'C0=C1=C2=0,C3>0';
    } else { distIneqs.push({ name: nm, ok: false, note: 'strip fail' }); continue; }
    if (epsStrip > Wsc) epsStrip = Wsc;
    const ok = exprPosOn(PHI0e.lo + epsStrip, Re.hi, c, 0);
    distIneqs.push({ name: nm, ok: ok && epsStrip > 0n, note, epsStrip: epsStrip.toString() });
  }
  // 6) h = cross − apex2 の単調性・端符号・交差
  const hcv = BOUNDS_C.cross.map((x, k) => x - BOUNDS_C.apex2[k]);
  const hprime = cvDeriv(hcv);
  const hMonoNeg = exprNegOn(PHI0e.lo, Re.hi, hprime, 0); // h' < 0 全窓
  const hLeftPos = exprPosOn(PHI0e.lo, PHI0e.lo + (ONE >> 12n), hcv, 0); // h > 0 左端近傍
  const hRightNeg = exprNegOn(Re.hi - (ONE >> 12n), Re.hi, hcv, 0); // h < 0 右端近傍
  const hLeftField = (() => { const v = exprQ4(hcv, 0); return { sign: q4sign(v) }; })();
  // 7) t* 挟み込み (境界 spot の BigInt 検証) [COMPUTED]
  const tstar = tstarBracket();
  const res = {
    mode: 'certify',
    window: '(pi/16, pi/15]',
    sets: SETS.length,
    signatures: sigList.length,
    gapTasks: tasks.length,
    achTasks: ACHtasks.length,
    stripHowCounts: howCount,
    noStripCount: noStrip.length,
    epsbar: epsbar.toString(),
    rootWidth: (rootHi - rootLo).toString(),
    gapTaskOK: tasks.length - taskFail.length,
    gapTaskFail: taskFail.slice(0, 20),
    achTaskOK: ACHtasks.length - achFail.length,
    achTaskFail: achFail.slice(0, 20),
    achIdentityAllPresent: achIdent.every(a => a.hasIdentityPair),
    achIdentCount: achIdent.length,
    distIneqs,
    hMonoNeg, hLeftPos, hRightNeg, hLeftSign: hLeftField.sign,
    tstar,
    maxDepth, totalNodes,
    nodeCacheSize: nodeCache.size, nodeCertCacheSize: nodeCertCache.size,
    allOK: taskFail.length === 0 && achFail.length === 0 && noStrip.length === 0
      && achIdent.every(a => a.hasIdentityPair) && distIneqs.every(g => g.ok)
      && hMonoNeg && hLeftPos && hRightNeg && hLeftField.sign > 0,
  };
  return { res, elapsed: Date.now() - t0 };
}

// t* = cot φ* の挟み込み: φ > φ* 側 (t < t*) では h < 0、φ < φ* 側 (t > t*) では h > 0
function tstarBracket() {
  function check(A, B) {
    if (gcd(A, B) !== 1) return { A, B, err: 'gcd' };
    if (sOf(A, B) !== 8) return { A, B, err: 'sOf=' + sOf(A, B) };
    if (epSign(A, B) !== 1) return { A, B, err: 'ep' };
    const f = forms8(A, B);
    const h = f.cross - f.apex2;
    return { A, B, t: (A / B).toString(), hSign: h > 0n ? 1 : -1 };
  }
  const lowT = check(24, 5);  // t = 4.8 < t* → φ > φ* → h < 0 期待
  const hiT = check(29, 6);   // t = 29/6 ≈ 4.8333 > t* → φ < φ* → h > 0 期待
  const ok = lowT.hSign === -1 && hiT.hSign === 1;
  return { lowT, hiT, bracket: ok ? 't* in (24/5, 29/6)' : 'FAIL' };
}

// ---------------- spot helpers / 整数形 ----------------
function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
function epSign(A, B) { return cipow([BigInt(A), BigInt(B)], 8)[0] < 0n ? 1 : -1; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function forms8(A, B) {
  const N = BigInt(A * A + B * B), Ab = BigInt(A), Bb = BigInt(B);
  const z = [Ab, Bb];
  const N2 = N * N, N3 = N2 * N, N4 = N2 * N2, N5 = N4 * N;
  const [re2, im2] = cipow(z, 2), [re4, im4] = cipow(z, 4), [re6, im6] = cipow(z, 6), [re8, im8] = cipow(z, 8), [re10, im10] = cipow(z, 10);
  const IMRE2 = im2 - re2, IMRE4 = im4 - re4, IMRE6 = im6 - re6, IMRE8 = im8 - re8, IMRE10 = im10 - re10;
  const RP2 = re2 + im2, RP4 = re4 + im4, RP6 = re6 + im6, RP8 = re8 + im8, RP10 = re10 + im10;
  return {
    D: N2 * RP6 - RP10,
    minV: IMRE10 - RP10,
    F4: N * IMRE8 - N3 * IMRE4,
    far: N2 * RP6 - N3 * IMRE4,
    near: IMRE10 - N3 * IMRE4,
    mv2: N3 * RP4 - N3 * IMRE4,
    apex2: N3 * IMRE4 + N3 * RP4,
    cross: N * RP8 - N4 * IMRE2,
    crossF: N * IMRE8 - N4 * IMRE2,
    cf2: N2 * IMRE6 + N5,
    X: N4 * RP2 + RP10,
    boxq0: IMRE10 + RP10,
  };
}

// ---------------- enum モード ----------------
function enumMode() {
  const spots = [];
  for (let B = 1; B <= 40; B++) for (let A = B + 1; A <= 400; A++) {
    if (gcd(A, B) !== 1 || sOf(A, B) !== 8) continue;
    if (epSign(A, B) !== 1) continue;
    spots.push([A, B]);
  }
  const res = { spots: 0, valsOK: 0, achOK: 0, rank12: 0, orderOK: 0, dMinOK: 0, total45: 0, fail: [] };
  const NAMES = BOUND_LIST;
  for (const [A, B] of spots) {
    const f = forms8(A, B);
    const pts = model_points(5, A, B);
    const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
    const counts = new Map(), ach = [];
    for (let a = 0; a < 18; a++) for (let b = a + 1; b < 19; b++)
      for (let c = b + 1; c < 20; c++) for (let d = c + 1; d < 21; d++)
        for (let e = d + 1; e < 22; e++) {
          let ulo = U[a], uhi = U[a], vlo = V[a], vhi = V[a];
          for (const i of [b, c, d, e]) {
            if (U[i] < ulo) ulo = U[i]; if (U[i] > uhi) uhi = U[i];
            if (V[i] < vlo) vlo = V[i]; if (V[i] > vhi) vhi = V[i];
          }
          const bx = (uhi - ulo) > (vhi - vlo) ? (uhi - ulo) : (vhi - vlo);
          counts.set(bx, (counts.get(bx) || 0) + 1);
          ach.push([bx, [a, b, c, d, e]]);
        }
    const vals = [...counts.keys()].sort((x, y) => (x < y ? -1 : x > y ? 1 : 0));
    res.spots++;
    const below = vals.filter(v => v < f.boxq0);
    const expBelow = NAMES.filter(nm => nm !== 'boxq0').map(nm => f[nm]);
    const vOK = below.length === 11 && below.every((v, i) => v === [...expBelow].sort((x, y) => (x < y ? -1 : x > y ? 1 : 0))[i]);
    if (vOK) res.valsOK++;
    const sig = ix => ix.join(',');
    let aOK = true;
    for (const [nm, fam] of Object.entries(FAM)) {
      const got = ach.filter(([v]) => v === f[nm]).map(([, ix]) => sig(ix)).sort();
      const exp = fam.map(ix => sig(ix)).sort();
      if (got.length !== exp.length || got.some((x, i) => x !== exp[i])) aOK = false;
    }
    if (aOK) res.achOK++;
    if (below.length === 11) res.rank12++;
    // 値鎖 (交差両側対応)
    const leftSide = f.cross > f.apex2; // h > 0 → φ < φ*
    const chain = leftSide
      ? ['D', 'minV', 'F4', 'far', 'near', 'mv2', 'apex2', 'cross', 'crossF', 'cf2', 'X', 'boxq0']
      : ['D', 'minV', 'F4', 'far', 'near', 'mv2', 'cross', 'apex2', 'crossF', 'cf2', 'X', 'boxq0'];
    let oOK = true;
    for (let i = 0; i + 1 < chain.length; i++) if (!(f[chain[i]] < f[chain[i + 1]])) oOK = false;
    if (oOK) res.orderOK++;
    if (vals[0] === f.D) res.dMinOK++;
    if (vals.length === 45) res.total45++;
    if (!vOK || !aOK || !oOK) res.fail.push([A, B]);
  }
  res.allOK = res.spots > 0 && res.valsOK === res.spots && res.achOK === res.spots && res.rank12 === res.spots
    && res.orderOK === res.spots && res.dMinOK === res.spots && res.total45 === res.spots && res.fail.length === 0;
  return res;
}

// ---------------- sweep モード ----------------
function sweepMode() {
  const res = { n: 0, pin: 0, order: 0, crossAbove: 0, crossBelow: 0 };
  for (let B = 1; B <= 60; B++) for (let A = B + 1; A <= 1200; A++) {
    if (gcd(A, B) !== 1 || sOf(A, B) !== 8) continue;
    if (epSign(A, B) !== 1) continue;
    const f = forms8(A, B);
    const pts = model_points(5, A, B);
    let p = true;
    for (const [nm, fam] of Object.entries(FAM)) for (const ix of fam) if (box5(pts, ix) !== f[nm]) p = false;
    const leftSide = f.cross > f.apex2;
    const chain = leftSide
      ? ['D', 'minV', 'F4', 'far', 'near', 'mv2', 'apex2', 'cross', 'crossF', 'cf2', 'X', 'boxq0']
      : ['D', 'minV', 'F4', 'far', 'near', 'mv2', 'cross', 'apex2', 'crossF', 'cf2', 'X', 'boxq0'];
    let o = true;
    for (let i = 0; i + 1 < chain.length; i++) if (!(f[chain[i]] < f[chain[i + 1]])) o = false;
    res.n++;
    if (p) res.pin++;
    if (o) res.order++;
    if (leftSide) res.crossAbove++; else res.crossBelow++;
  }
  res.allOK = res.n > 0 && res.pin === res.n && res.order === res.n;
  return res;
}

// ---------------- polyid モード ----------------
function polyAdd(p, q) {
  const m = new Map(p.map(([k, c]) => [k.join(','), c]));
  for (const [k, c] of q) { const ks = k.join(','); m.set(ks, (m.get(ks) || 0n) + c); }
  return [...m.entries()].filter(([, c]) => c !== 0n).map(([ks, c]) => [ks.split(',').map(Number), c]);
}
function polySub(p, q) {
  const m = new Map(p.map(([k, c]) => [k.join(','), c]));
  for (const [k, c] of q) { const ks = k.join(','); m.set(ks, (m.get(ks) || 0n) - c); }
  return [...m.entries()].filter(([, c]) => c !== 0n).map(([ks, c]) => [ks.split(',').map(Number), c]);
}
function polyMul(p, q) {
  const out = new Map();
  for (const [k1, c1] of p) for (const [k2, c2] of q) {
    const k = (k1[0] + k2[0]) + ',' + (k1[1] + k2[1]);
    out.set(k, (out.get(k) || 0n) + c1 * c2);
  }
  return [...out.entries()].filter(([, c]) => c !== 0n).map(([ks, c]) => [ks.split(',').map(Number), c]);
}
function polyMulC(p, c) { return p.map(([k, v]) => [k, v * c]); }
function polyPow(base, n) {
  let r = [[[0, 0], 1n]];
  for (let i = 0; i < n; i++) r = polyMul(r, base);
  return r;
}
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
  return { re: [...re.entries()].filter(([, c]) => c !== 0n), im: [...im.entries()].filter(([, c]) => c !== 0n) };
}
function zpowCIS(sgn, a) {
  const re = new Map(), im = new Map();
  let binom = 1n;
  for (let k = 0; k <= a; k++) {
    const term = [a - k, k];
    const imod = ((k % 4) + 4) % 4;
    const tgt = (imod === 0 || imod === 2) ? re : im;
    let s = (imod === 0 || imod === 1) ? 1n : -1n;
    if (k % 2 === 1) s *= sgn;
    tgt.set(term, (tgt.get(term) || 0n) + s * binom);
    binom = binom * BigInt(a - k) / BigInt(k + 1);
  }
  return { re: [...re.entries()].filter(([, c]) => c !== 0n), im: [...im.entries()].filter(([, c]) => c !== 0n) };
}
function polyIdMode() {
  const Np = [[[2, 0], 1n], [[0, 2], 1n]];
  const N1 = polyPow(Np, 1), N2 = polyPow(Np, 2), N3 = polyPow(Np, 3), N4 = polyPow(Np, 4), N5 = polyPow(Np, 5);
  const AB = [[[1, 1], 1n]];
  const z2 = zpowRI(2), z4 = zpowRI(4), z6 = zpowRI(6), z8 = zpowRI(8), z10 = zpowRI(10);
  const IMRE = z => polySub(z.im, z.re);
  const RP = z => polyAdd(z.re, z.im);
  const checks = [];
  const eq = (nm, x, y) => checks.push({ name: nm, zero: polySub(x, y).length === 0 });
  // (1) D = N²[Re+Im](z⁶) − [Re+Im](z¹⁰) = 2·Im(z²)·[Im−Re](z⁸)   (2 sin2φ·f8)
  eq('D-collapse', polySub(polyMul(N2, RP(z6)), RP(z10)), polyMulC(polyMul(z2.im, IMRE(z8)), 2n));
  // (2) minV = [Im−Re](z¹⁰) − [Re+Im](z¹⁰) = −2Re(z¹⁰)
  eq('minV', polySub(IMRE(z10), RP(z10)), polyMulC(z10.re, -2n));
  // (3) F4 = N[Im−Re](z⁸) − N³[Im−Re](z⁴) = 4AB·N·[Re+Im](z⁶)  (K2686 ep+ 形)
  eq('F4', polySub(polyMul(N1, IMRE(z8)), polyMul(N3, IMRE(z4))), polyMul(polyMul(AB, N1), polyMulC(RP(z6), 4n)));
  // (4) mv2 = N³([Re+Im](z⁴)−[Im−Re](z⁴)) = 2N³Re(z⁴)
  eq('mv2', polySub(polyMul(N3, RP(z4)), polyMul(N3, IMRE(z4))), polyMulC(polyMul(N3, z4.re), 2n));
  // (5) apex2 = N³([Im−Re](z⁴)+[Re+Im](z⁴)) = 2N³Im(z⁴)
  eq('apex2', polyAdd(polyMul(N3, IMRE(z4)), polyMul(N3, RP(z4))), polyMulC(polyMul(N3, z4.im), 2n));
  // (6) X = N⁴[Re+Im](z²) + [Re+Im](z¹⁰) = 2·Re(z⁴)·[Re+Im](z⁶)   (2 cos4φ·g6)
  eq('X-collapse', polyAdd(polyMul(N4, RP(z2)), RP(z10)), polyMulC(polyMul(z4.re, RP(z6)), 2n));
  // (7) boxq0 = [Im−Re](z¹⁰)+[Re+Im](z¹⁰) = 2Im(z¹⁰)  (K2685 QG)
  eq('boxq0', polyAdd(IMRE(z10), RP(z10)), polyMulC(z10.im, 2n));
  // (8) EMIRROR: near−far = −2Re(z⁸)·(A²−B²−2AB)
  {
    const far_ = polySub(polyMul(N2, RP(z6)), polyMul(N3, IMRE(z4)));
    const near_ = polySub(IMRE(z10), polyMul(N3, IMRE(z4)));
    const lhs = polySub(near_, far_);
    const quad = polySub(polyAdd([[[2, 0], 1n]], polyMulC(AB, -2n)), [[[0, 2], 1n]]); // A²−2AB−B²
    eq('EMIRROR', lhs, polyMulC(polyMul(z8.re, quad), -2n));
  }
  // (9) 構造恒等式: minV−D = near−far (両辺 = −2Re(z⁸)(A²−B²−2AB))
  {
    const D_ = polySub(polyMul(N2, RP(z6)), RP(z10));
    const minV_ = polySub(IMRE(z10), RP(z10));
    const far_ = polySub(polyMul(N2, RP(z6)), polyMul(N3, IMRE(z4)));
    const near_ = polySub(IMRE(z10), polyMul(N3, IMRE(z4)));
    eq('minVminusD-eq-nearminusfar', polySub(polySub(minV_, D_), polySub(near_, far_)), []);
  }
  // (10) rung lemma (k=5): rc[r] = (A−Bi)^{5+r}(A+Bi)^{5−r}, 点 (u,v) の原子表現
  for (let r = 1; r <= 5; r++) {
    const w1 = zpowCIS(-1n, 5 + r);
    const w2 = zpowCIS(1n, 5 - r);
    const rcRe = polySub(polyMul(w1.re, w2.re), polyMul(w1.im, w2.im));
    const rcIm = polyAdd(polyMul(w1.re, w2.im), polyMul(w1.im, w2.re));
    const P = polyMul(polyPow(Np, 5 - r), IMRE(zpowRI(2 * r)));
    const Q = polyMul(polyPow(Np, 5 - r), RP(zpowRI(2 * r)));
    const ImRe = polySub(rcIm, rcRe), ImReS = polyAdd(rcIm, rcRe);
    const neg = p => polyMulC(p, -1n);
    const eqz = (x, y) => polySub(x, y).length === 0;
    checks.push({ name: 'u(a' + r + ')', zero: eqz(ImRe, neg(Q)) });
    checks.push({ name: 'v(a' + r + ')', zero: eqz(ImReS, neg(P)) });
    checks.push({ name: 'u(b' + r + ')', zero: eqz(ImReS, neg(P)) });
    checks.push({ name: 'v(b' + r + ')', zero: eqz(ImRe, neg(Q)) });
    checks.push({ name: 'u(c' + r + ')', zero: eqz(neg(ImReS), P) });
    checks.push({ name: 'v(c' + r + ')', zero: eqz(neg(ImRe), Q) });
    checks.push({ name: 'u(d' + r + ')', zero: eqz(neg(ImRe), Q) });
    checks.push({ name: 'v(d' + r + ')', zero: eqz(neg(ImReS), P) });
  }
  return { mode: 'polyid', checks, allOK: checks.every(c => c.zero) };
}

// ---------------- main ----------------
const mode = process.argv[2] || 'all';
fs.mkdirSync('outputs', { recursive: true });
function emit(name, obj) {
  const s = JSON.stringify(obj, null, 1);
  fs.writeFileSync(name, s);
  return s.length;
}
if (mode === 'enum' || mode === 'all') {
  const r = enumMode();
  emit('outputs/r12-enum.json', r);
  console.log('enum:', JSON.stringify({ ...r, fail: r.fail.slice(0, 5) }));
}
if (mode === 'sweep' || mode === 'all') {
  const r = sweepMode();
  emit('outputs/r12-sweep.json', r);
  console.log('sweep:', JSON.stringify(r));
}
if (mode === 'polyid' || mode === 'all') {
  const r = polyIdMode();
  emit('outputs/r12-polyid.json', r);
  console.log('polyid:', JSON.stringify({ allOK: r.allOK, n: r.checks.length, bad: r.checks.filter(c => !c.zero).map(c => c.name) }));
}
if (mode === 'certify' || mode === 'all') {
  const { res, elapsed } = certifyMode();
  emit('outputs/r12-certify.json', res);
  console.log('certify (' + elapsed + 'ms):', JSON.stringify(res));
}
