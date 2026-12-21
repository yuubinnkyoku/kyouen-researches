// r89cert.js — 定理 R89-UNIV: s=6, ep<0 (Re(z^6)>0) の全有理 spot で q0 rank = 8 or 9 exactly
//
// 主張 (窓 (π/13, π/12); s=6 かつ ep− の有理 spot の φ=atan(B/A) はすべてこの窓に落ちる):
//   (1) A0: 全集合 S で box(S) ≥ f8f4 (f8f4 = f8−f4 が大域最小; 4 集合で達成)
//   (2) gap カスケード A1..A8: box < boxq0 ⟹ box ∈ {f8f4, minV, X, apex2, near, sr1, far, crossF}
//   (3) 区別不等式 9 本: D < f8f4 < minV < X < apex2 < near < sr1 < far < crossF, far < boxq0
//   (4) h := crossF−boxq0 は窓上で厳密単調増加 (h' = 6g6+8f8+2f2 > 0)、
//       h(π/13) < 0、h(π/12) = 2−√3 > 0 ⟹ 交差 φ* は窓内にちょうど 1 つ
//   ⟹ rank(boxq0) = 8 (φ > φ* 側) or 9 (φ < φ* 側)
//   (5) 達成: 各値は FAM の集合でちょうど達成 (ACH: ∀pairs ≤ 値 + identity pair で ≥)
//   (6) D = g4−g8 は ep<0 で不達成: D < f8f4 (区別 9 本目) + A0 より [PROVED]
//       (ep>0 では D が最小達成値 — K2680/K2681 SHARP-core; ep<0 では f8f4 が交代)
//
// 境界 (M-normalized, M=N^4): f8f4=f8−f4, minV=g4−f4 (=2cos4φ), X=g6−f2, apex2=f4+g4,
//   near=f8−f2 (=E1), sr1=g2−f2, far=g4−f2 (=E2=F4(ep<0) 補題の s=6 実例), crossF=f6+1,
//   boxq0=g8+g2, (D=g4−g8 は参照用)
// 値鎖: f8f4 < minV < X < apex2 < near < sr1 < far < crossF; far < boxq0; crossF×boxq0 は1交差
//
// 認証 2 段階 (窓の右端 φ0=π/12 に strip):
//   (i) strip (φ0−ε0, φ0): φ0 での Q(√3) 正確テイラー (左からの接近: T(φ0−δ) = C0 − C1δ + C2δ²/2 − C3δ³/6 + …)
//       GE case: C0>0 / C0=0∧C1<0 / C0=C1=0∧C2>0 / C0=C1=C2=0∧C3<0
//       LE case: C0<0 / C0=0∧C1>0 / C2<0 / C3>0
//       |T''| ≤ B = 1.42·Σ|c_k|·a_k², |T'''| ≤ B3, |T''''| ≤ B4 (|f|,|g| ≤ √2 < 1.42)
//   (ii) interior [π/13, φ0−εbar]: 共有適応分割木 + 2^256 scaled BigInt 区間演算
//       + Maclaurin 厳密区間 + π = 4(atan(1/2)+atan(1/3)) 厳密区間。
//
// cited 依存: なし (A0 が ep<0 側の SHARP-core 相当を直接認証; K2686 の E1/E2/F4ep− 整数形と一致は polyid で照合)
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

// ---------------- Q(√3) 厳密計算 ----------------
function q3f(n, d, n2, d2) { return { p: [BigInt(n), BigInt(d)], q: [BigInt(n2), BigInt(d2)] }; }
const Q3ZERO = () => q3f(0, 1, 0, 1);
function fracAdd(a, b) { return [a[0] * b[1] + b[0] * a[1], a[1] * b[1]]; }
function fracSub(a, b) { return [a[0] * b[1] - b[0] * a[1], a[1] * b[1]]; }
function fracNeg(a) { return [-a[0], a[1]]; }
function q3add(a, b) { return { p: fracAdd(a.p, b.p), q: fracAdd(a.q, b.q) }; }
function q3sub(a, b) { return { p: fracSub(a.p, b.p), q: fracSub(a.q, b.q) }; }
function q3neg(a) { return { p: fracNeg(a.p), q: fracNeg(a.q) }; }
function q3sign(a) {
  const ps = sgn(a.p[0]), qs = sgn(a.q[0]);
  if (ps === 0 && qs === 0) return 0;
  if (ps >= 0 && qs >= 0) return 1;
  if (ps <= 0 && qs <= 0) return -1;
  const p2 = a.p[0] * a.p[0] * a.q[1] * a.q[1];
  const q2 = a.q[0] * a.q[0] * a.p[1] * a.p[1] * 3n;
  if (p2 > q2) return ps > 0 ? 1 : -1;
  if (p2 < q2) return ps > 0 ? -1 : 1;
  return 0;
}
function q3posLowerScaled(a) {
  const P = a.p[0] * a.q[1], Q = a.q[0] * a.p[1], D = a.p[1] * a.q[1];
  const num = sabs(P * P - 3n * Q * Q);
  const den = (sabs(P) + 2n * sabs(Q)) * D;
  if (den === 0n) throw new Error('q3posLower: zero denom');
  return sdivLo(num, den);
}
function q3absUpperScaled(a) {
  const P = a.p[0] * a.q[1], Q = a.q[0] * a.p[1], D = a.p[1] * a.q[1];
  return sdivHi(sabs(P) + 2n * sabs(Q), D);
}

// ---------------- 原子・境界 ----------------
// atom idx: 0:f2 1:g2 2:f4 3:g4 4:f6 5:g6 6:f8 7:g8 8:const1
const ATOM_A = [2, 2, 4, 4, 6, 6, 8, 8, 0];
// φ0 = π/12 での値 (Q√3)
const VAL0 = [
  q3f(1, 2, -1, 2),  // f2 = (1−√3)/2
  q3f(1, 2, 1, 2),   // g2 = (1+√3)/2
  q3f(-1, 2, 1, 2),  // f4 = (√3−1)/2
  q3f(1, 2, 1, 2),   // g4 = (1+√3)/2
  q3f(1, 1, 0, 1),   // f6 = 1
  q3f(1, 1, 0, 1),   // g6 = 1
  q3f(1, 2, 1, 2),   // f8 = (1+√3)/2
  q3f(-1, 2, 1, 2),  // g8 = (√3−1)/2
  q3f(1, 1, 0, 1),   // const1
];
// 導関数 (φ0): d/dφ f(aφ) = a·g(aφ), d/dφ g(aφ) = −a·f(aφ)
const DER0 = [
  q3f(1, 1, 1, 1),   // f2' = 2g2 = 1+√3
  q3f(-1, 1, 1, 1),  // g2' = −2f2 = √3−1
  q3f(2, 1, 2, 1),   // f4' = 4g4 = 2(1+√3)
  q3f(2, 1, -2, 1),  // g4' = −4f4 = 2(1−√3)
  q3f(6, 1, 0, 1),   // f6' = 6g6 = 6
  q3f(-6, 1, 0, 1),  // g6' = −6f6 = −6
  q3f(-4, 1, 4, 1),  // f8' = 8g8 = 4(√3−1)
  q3f(-4, 1, -4, 1), // g8' = −8f8 = −4(1+√3)
  q3f(0, 1, 0, 1),   // const' = 0
];
// 3 階導関数 (φ0): f''' = −a³·g, g''' = +a³·f
const THR0 = [
  q3f(-4, 1, -4, 1),  // f2''' = −8·g2 = −4(1+√3)
  q3f(4, 1, -4, 1),   // g2''' = +8·f2 = 4(1−√3)
  q3f(-32, 1, -32, 1), // f4''' = −64·g4 = −32(1+√3)
  q3f(32, 1, -32, 1), // g4''' = +64·f4 = 32(√3−1)
  q3f(-216, 1, 0, 1), // f6''' = −216·g6 = −216
  q3f(216, 1, 0, 1),  // g6''' = +216·f6 = 216
  q3f(-256, 1, 256, 1), // f8''' = −512·g8 = −256(√3−1)
  q3f(256, 1, 256, 1), // g8''' = +512·f8 = 256(1+√3)
  q3f(0, 1, 0, 1),    // const''' = 0
];
const BOUNDS = {
  f8f4:  { c: [0, 0, -1, 0, 0, 0, 1, 0, 0] },
  minV:  { c: [0, 0, -1, 1, 0, 0, 0, 0, 0] },
  X:     { c: [-1, 0, 0, 0, 0, 1, 0, 0, 0] },
  apex2: { c: [0, 0, 1, 1, 0, 0, 0, 0, 0] },
  near:  { c: [-1, 0, 0, 0, 0, 0, 1, 0, 0] },
  sr1:   { c: [-1, 1, 0, 0, 0, 0, 0, 0, 0] },
  far:   { c: [-1, 0, 0, 1, 0, 0, 0, 0, 0] },
  crossF:{ c: [0, 0, 0, 0, 1, 0, 0, 0, 1] },
  boxq0: { c: [0, 1, 0, 0, 0, 0, 0, 1, 0] },
  D:     { c: [0, 0, 0, 1, 0, 0, 0, -1, 0] },
};
const BOUND_LIST = ['f8f4', 'minV', 'X', 'apex2', 'near', 'sr1', 'far', 'crossF', 'boxq0'];

function exprQ3(c, table) {
  let v = Q3ZERO();
  for (let k = 0; k < 9; k++) {
    if (c[k] === 0) continue;
    const t = table[k];
    if (c[k] > 0) for (let i = 0; i < c[k]; i++) v = q3add(v, t);
    else for (let i = 0; i < -c[k]; i++) v = q3sub(v, t);
  }
  return v;
}
function exprBScaled(c) {
  let s = 0n;
  for (let k = 0; k < 8; k++) s += BigInt(Math.abs(c[k])) * BigInt(ATOM_A[k] * ATOM_A[k]);
  return sdivHi(s * 142n, 100n);
}
function exprB3Scaled(c) {
  let s = 0n;
  for (let k = 0; k < 8; k++) s += BigInt(Math.abs(c[k])) * BigInt(ATOM_A[k] ** 3);
  return sdivHi(s * 142n, 100n);
}
function exprB4Scaled(c) {
  let s = 0n;
  for (let k = 0; k < 8; k++) s += BigInt(Math.abs(c[k])) * BigInt(ATOM_A[k] ** 4);
  return sdivHi(s * 142n, 100n);
}

// ---------------- 点・値型・集合 ----------------
function pointVT(i) {
  if (i === 0) return [8 * 2 + 0, 8 * 2 + 1]; // apex+: u=−1, v=+1
  if (i === 1) return [8 * 2 + 1, 8 * 2 + 0]; // apex−: u=+1, v=−1
  const r = Math.floor((i + 2) / 4), t = i - (4 * r - 2);
  const fa = (r - 1) * 2, ga = (r - 1) * 2 + 1;
  switch (t) {
    case 0: return [ga * 2 + 0, fa * 2 + 0]; // a: u=−g v=−f
    case 1: return [fa * 2 + 0, ga * 2 + 0]; // b: u=−f v=−g
    case 2: return [fa * 2 + 1, ga * 2 + 1]; // c: u=+f v=+g
    case 3: return [ga * 2 + 1, fa * 2 + 1]; // d: u=+g v=+f
  }
}
const PT_LABELS = ['apex+', 'apex-', 'a(1)', 'b(1)', 'c(1)', 'd(1)', 'a(2)', 'b(2)', 'c(2)', 'd(2)',
  'a(3)', 'b(3)', 'c(3)', 'd(3)', 'a(4)', 'b(4)', 'c(4)', 'd(4)'];
function vtCoeff(v) {
  const c = new Array(9).fill(0);
  c[Math.floor(v / 2)] = (v % 2 === 0) ? -1 : 1;
  return c;
}
function diffCoeff(vi, vj) { return vtCoeff(vi).map((x, k) => x - vtCoeff(vj)[k]); }

const N = 18;
const SETS = [];
for (let a = 0; a < 14; a++) for (let b = a + 1; b < 15; b++)
  for (let c = b + 1; c < 16; c++) for (let d = c + 1; d < 17; d++)
    for (let e = d + 1; e < 18; e++) {
      const idx = [a, b, c, d, e];
      const pairCVs = [];
      for (let ci = 0; ci < 5; ci++) for (let cj = 0; cj < 5; cj++) {
        if (ci === cj) continue;
        const [ui, vi] = pointVT(idx[ci]), [uj, vj] = pointVT(idx[cj]);
        pairCVs.push(diffCoeff(ui, uj));
        pairCVs.push(diffCoeff(vi, vj));
      }
      SETS.push({ idx, pairCVs });
    }

// 達成族 (famex.js: 14 spot 共通の完全リスト; enum モードで全 spot 再検証)
const FAM = {
  f8f4: [[6, 10, 11, 14, 15], [7, 10, 11, 14, 15], [8, 12, 13, 16, 17], [9, 12, 13, 16, 17]],
  minV: [[6, 7, 10, 11, 14], [6, 7, 10, 11, 15], [6, 7, 10, 14, 15], [6, 7, 11, 14, 15],
    [8, 9, 12, 13, 16], [8, 9, 12, 13, 17], [8, 9, 12, 16, 17], [8, 9, 13, 16, 17]],
  X: [[2, 6, 10, 11, 15], [3, 7, 10, 11, 14], [4, 8, 12, 13, 17], [5, 9, 12, 13, 16]],
  apex2: [[0, 2, 4, 6, 8], [1, 3, 5, 7, 9]],
  near: [[2, 10, 11, 14, 15], [2, 6, 10, 11, 14], [2, 6, 10, 14, 15], [2, 6, 11, 14, 15],
    [3, 10, 11, 14, 15], [3, 7, 10, 11, 15], [3, 7, 10, 14, 15], [3, 7, 11, 14, 15],
    [4, 12, 13, 16, 17], [4, 8, 12, 13, 16], [4, 8, 12, 16, 17], [4, 8, 13, 16, 17],
    [5, 12, 13, 16, 17], [5, 9, 12, 13, 17], [5, 9, 12, 16, 17], [5, 9, 13, 16, 17]],
  sr1: [[2, 3, 10, 11, 14], [2, 3, 10, 11, 15], [2, 3, 10, 14, 15], [2, 3, 11, 14, 15],
    [4, 5, 12, 13, 16], [4, 5, 12, 13, 17], [4, 5, 12, 16, 17], [4, 5, 13, 16, 17]],
  far: [[2, 3, 6, 10, 11], [2, 3, 6, 10, 14], [2, 3, 6, 10, 15], [2, 3, 6, 11, 14], [2, 3, 6, 11, 15], [2, 3, 6, 14, 15], [2, 3, 6, 7, 10], [2, 3, 6, 7, 11], [2, 3, 6, 7, 14], [2, 3, 6, 7, 15], [2, 3, 7, 10, 11], [2, 3, 7, 10, 14], [2, 3, 7, 10, 15], [2, 3, 7, 11, 14], [2, 3, 7, 11, 15], [2, 3, 7, 14, 15], [2, 6, 7, 10, 11], [2, 6, 7, 10, 14], [2, 6, 7, 10, 15], [2, 6, 7, 11, 14], [2, 6, 7, 11, 15], [2, 6, 7, 14, 15], [2, 7, 10, 11, 14], [2, 7, 10, 11, 15], [2, 7, 10, 14, 15], [2, 7, 11, 14, 15], [3, 6, 10, 11, 14], [3, 6, 10, 11, 15], [3, 6, 10, 14, 15], [3, 6, 11, 14, 15], [3, 6, 7, 10, 11], [3, 6, 7, 10, 14], [3, 6, 7, 10, 15], [3, 6, 7, 11, 14], [3, 6, 7, 11, 15], [3, 6, 7, 14, 15], [4, 5, 8, 12, 13], [4, 5, 8, 12, 16], [4, 5, 8, 12, 17], [4, 5, 8, 13, 16], [4, 5, 8, 13, 17], [4, 5, 8, 16, 17], [4, 5, 8, 9, 12], [4, 5, 8, 9, 13], [4, 5, 8, 9, 16], [4, 5, 8, 9, 17], [4, 5, 9, 12, 13], [4, 5, 9, 12, 16], [4, 5, 9, 12, 17], [4, 5, 9, 13, 16], [4, 5, 9, 13, 17], [4, 5, 9, 16, 17], [4, 8, 9, 12, 13], [4, 8, 9, 12, 16], [4, 8, 9, 12, 17], [4, 8, 9, 13, 16], [4, 8, 9, 13, 17], [4, 8, 9, 16, 17], [4, 9, 12, 13, 16], [4, 9, 12, 13, 17], [4, 9, 12, 16, 17], [4, 9, 13, 16, 17], [5, 8, 12, 13, 16], [5, 8, 12, 13, 17], [5, 8, 12, 16, 17], [5, 8, 13, 16, 17], [5, 8, 9, 12, 13], [5, 8, 9, 12, 16], [5, 8, 9, 12, 17], [5, 8, 9, 13, 16], [5, 8, 9, 13, 17], [5, 8, 9, 16, 17]],
  crossF: [[0, 2, 6, 10, 15], [0, 4, 8, 12, 17], [1, 3, 7, 11, 14], [1, 5, 9, 13, 16]],
  boxq0: [[0, 2, 4, 15, 17], [0, 2, 4, 6, 15], [0, 2, 4, 8, 17], [1, 3, 5, 14, 16], [1, 3, 5, 7, 14], [1, 3, 5, 9, 16]],
};
function setKey(idx) { return idx.join(','); }
const FAM_SET_INDEX = new Map();
for (const [nm, fams] of Object.entries(FAM)) for (const ix of fams) FAM_SET_INDEX.set(setKey(ix), nm);

// ---------------- strip 認証 (右端 φ0=π/12 への左からのテイラー) ----------------
let Wsc = 0n;
const stripCache = new Map();
function stripCert(cv, boundName, dir) {
  const key = cv.join(',') + '|' + boundName + '|' + dir;
  let out = stripCache.get(key);
  if (out) return out;
  const bc = BOUNDS[boundName].c;
  const c = cv.map((x, k) => x - bc[k]);
  if (c.every(x => x === 0)) {
    out = { identity: true, eps0: Wsc, how: 'identity' };
  } else {
    const C0 = exprQ3(c, VAL0), C1 = exprQ3(c, DER0);
    const B = exprBScaled(c);
    const s0 = q3sign(C0), s1 = q3sign(C1);
    let eps0 = 0n, how = 'none';
    if (dir === 'GE') {
      // T(φ0−δ) = C0 − C1δ + T''δ²/2 − T'''δ³/6 + … ≥ 0 を保証
      if (s0 > 0) {
        const r0 = q3posLowerScaled(C0);
        const c1hi = q3absUpperScaled(C1);
        if (2n * c1hi + B === 0n) { eps0 = Wsc; how = 'C0>0,const'; } // T ≡ C0 > 0 (定数式)
        else { eps0 = sdivLo(r0, 2n * c1hi + B); how = 'C0>0'; }
      } else if (s0 === 0 && s1 < 0) {
        if (B === 0n) { eps0 = Wsc; how = 'C0=0,C1<0,lin'; } // T = |C1|δ > 0 ∀δ>0
        else { eps0 = sdivLo(q3posLowerScaled(q3neg(C1)), B); how = 'C0=0,C1<0'; }
      } else if (s0 === 0 && s1 === 0) {
        const c2v = []; for (let k = 0; k < 9; k++) c2v.push(-c[k] * ATOM_A[k] * ATOM_A[k]);
        const C2 = exprQ3(c2v, VAL0);
        if (q3sign(C2) > 0) {
          const B3 = exprB3Scaled(c);
          eps0 = sdivLo(q3posLowerScaled(C2) * 3n, 2n * B3);
          how = 'C0=C1=0,C2>0';
        } else if (q3sign(C2) === 0) {
          const C3 = exprQ3(c, THR0);
          if (q3sign(C3) < 0) {
            const B4 = exprB4Scaled(c);
            eps0 = sdivLo(q3posLowerScaled(q3neg(C3)) * 4n, B4);
            how = 'C0=C1=C2=0,C3<0';
          }
        }
      }
    } else { // LE: T(φ0−δ) ≤ 0
      if (s0 < 0) {
        const r0 = q3posLowerScaled(q3neg(C0));
        const c1hi = q3absUpperScaled(C1);
        if (2n * c1hi + B === 0n) { eps0 = Wsc; how = 'C0<0,const'; }
        else { eps0 = sdivLo(r0, 2n * c1hi + B); how = 'C0<0'; }
      } else if (s0 === 0 && s1 > 0) {
        if (B === 0n) { eps0 = Wsc; how = 'C0=0,C1>0,lin'; }
        else { eps0 = sdivLo(q3posLowerScaled(C1), B); how = 'C0=0,C1>0'; }
      } else if (s0 === 0 && s1 === 0) {
        const c2v = []; for (let k = 0; k < 9; k++) c2v.push(-c[k] * ATOM_A[k] * ATOM_A[k]);
        const C2 = exprQ3(c2v, VAL0);
        if (q3sign(C2) < 0) {
          const B3 = exprB3Scaled(c);
          eps0 = sdivLo(q3posLowerScaled(q3neg(C2)) * 3n, 2n * B3);
          how = 'C0=C1=0,C2<0';
        } else if (q3sign(C2) === 0) {
          const C3 = exprQ3(c, THR0);
          if (q3sign(C3) > 0) {
            const B4 = exprB4Scaled(c);
            eps0 = sdivLo(q3posLowerScaled(C3) * 4n, B4);
            how = 'C0=C1=C2=0,C3>0';
          }
        }
      }
    }
    if (eps0 > Wsc) eps0 = Wsc;
    out = { identity: false, eps0, how };
  }
  stripCache.set(key, out);
  return out;
}

// ---------------- interval phase: 共有分割木 ----------------
let PIe, PHI0e, Le;
function initConstants() {
  const a12 = atanEnc(ONE / 2n, 140);
  const a13 = atanEnc(ONE / 3n, 100);
  const q = { lo: (a12.lo + a13.lo) * 4n, hi: (a12.hi + a13.hi) * 4n };
  PIe = q;
  PHI0e = { lo: sdivSLo(q.lo, 12n), hi: sdivSHi(q.hi, 12n) };
  Le = { lo: sdivSLo(q.lo, 13n), hi: sdivSHi(q.hi, 13n) };
  Wsc = PHI0e.hi - Le.lo;
}
const nodeCache = new Map();
function nodeAtoms(lo, hi) {
  const key = lo.toString() + ':' + hi.toString();
  let e = nodeCache.get(key);
  if (e) return e;
  const atoms = [];
  for (let k = 0; k < 8; k += 2) {
    const av = BigInt(ATOM_A[k]);
    const alo = av * lo, ahi = av * hi;
    const s = sinEnc(alo, ahi), c = cosEnc(alo, ahi);
    atoms[k] = { lo: s.lo - c.hi, hi: s.hi - c.lo };
    atoms[k + 1] = { lo: s.lo + c.lo, hi: s.hi + c.hi };
  }
  atoms[8] = { lo: ONE, hi: ONE };
  const bounds = {};
  for (const bn of BOUND_LIST) {
    const c = BOUNDS[bn].c;
    let blo = 0n, bhi = 0n;
    for (let k = 0; k < 9; k++) {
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
  const bc = BOUNDS[boundName].c;
  if (cv.every((x, k) => x === bc[k])) { v = true; }
  else {
    const { atoms, bounds } = nodeAtoms(lo, hi);
    let dlo = 0n, dhi = 0n;
    for (let k = 0; k < 9; k++) {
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

// ---------------- certify モード ----------------
function certifyMode() {
  initConstants();
  const t0 = Date.now();
  // gap 条件 (R は配列可: ∃pair ≥ R1 ∨ ∃pair ≥ R2; L は LE 境界, null で GE のみ)
  const CONDS = [
    { name: 'A0', R: 'f8f4', L: null },
    { name: 'A1', R: 'minV', L: 'f8f4' },
    { name: 'A2', R: 'X', L: 'minV' },
    { name: 'A3', R: 'apex2', L: 'X' },
    { name: 'A4', R: 'near', L: 'apex2' },
    { name: 'A5', R: 'sr1', L: 'near' },
    { name: 'A6', R: 'far', L: 'sr1' },
    { name: 'A7', R: ['crossF', 'boxq0'], L: 'far' },
    { name: 'A8', R: 'boxq0', L: 'crossF' },
  ];
  const tasks = [];
  for (let si = 0; si < SETS.length; si++) {
    for (const c of CONDS) tasks.push({ si, name: c.name, R: c.R, L: c.L });
    const fam = FAM_SET_INDEX.get(setKey(SETS[si].idx));
    if (fam) tasks.push({ si, name: 'ACH-' + fam, R: null, L: fam });
  }
  // 1) strip coverage per task
  const noStrip = [];
  const cov = new Array(tasks.length).fill(0n);
  const howCount = {};
  for (let ti = 0; ti < tasks.length; ti++) {
    const T = tasks[ti], S = SETS[T.si];
    const Rlist = Array.isArray(T.R) ? T.R : (T.R ? [T.R] : []);
    let geCov = 0n;
    for (const cv of S.pairCVs) {
      for (const R of Rlist) {
        const cert = stripCert(cv, R, 'GE');
        if (cert.identity) { geCov = Wsc; break; }
        if (cert.eps0 > geCov) geCov = cert.eps0;
      }
      if (geCov === Wsc) break;
    }
    let leCov = null, leDead = false;
    if (T.L !== null) {
      for (const cv of S.pairCVs) {
        const cert = stripCert(cv, T.L, 'LE');
        if (cert.identity) continue;
        howCount[cert.how] = (howCount[cert.how] || 0) + 1;
        if (cert.eps0 === 0n) { leDead = true; break; } // LE 分岐は strip で不成立 (GE 分岐のみで担保)
        if (leCov === null || cert.eps0 < leCov) leCov = cert.eps0;
      }
    }
    // 条件は (GE: ∃pair ≥ R) ∨ (LE: ∀pairs ≤ L) の選言。strip coverage = 2 分岐の max。
    let c;
    if (T.L === null) c = geCov;
    else if (leDead) c = geCov;
    else c = (leCov === null) ? Wsc : (leCov > geCov ? leCov : geCov);
    cov[ti] = c;
    if (c === 0n) noStrip.push(ti);
  }
  // 2) εbar
  let epsbar = Wsc;
  for (const c of cov) if (c < epsbar) epsbar = c;
  // 3) interior phase
  const rootLo = Le.lo, rootHi = PHI0e.hi - epsbar;
  const DEPTH_CAP = 40, NODE_BUDGET = 300000;
  let maxDepth = 0, totalNodes = 0;
  function certifyTask(ti, lo, hi, depth, budget) {
    const T = tasks[ti], S = SETS[T.si];
    totalNodes++;
    if (depth > maxDepth) maxDepth = depth;
    const Rlist = Array.isArray(T.R) ? T.R : (T.R ? [T.R] : []);
    for (const cv of S.pairCVs) {
      for (const R of Rlist) if (nodeCert(lo, hi, cv, R, 'GE')) return true;
    }
    if (T.L !== null) {
      let le = true;
      for (const cv of S.pairCVs) if (!nodeCert(lo, hi, cv, T.L, 'LE')) { le = false; break; }
      if (le) return true;
    }
    if (depth >= DEPTH_CAP || budget.used >= NODE_BUDGET) return false;
    const mid = (lo + hi) / 2n;
    budget.used += 2;
    return certifyTask(ti, lo, mid, depth + 1, budget) || certifyTask(ti, mid, hi, depth + 1, budget);
  }
  const taskFail = [];
  for (let ti = 0; ti < tasks.length; ti++) {
    if (cov[ti] === 0n) { taskFail.push({ ti, labs: SETS[tasks[ti].si].idx.map(i => PT_LABELS[i]).join('+'), task: tasks[ti].name, phase: 'strip' }); continue; }
    const ok = certifyTask(ti, rootLo, rootHi, 0, { used: 0 });
    if (!ok) taskFail.push({ ti, labs: SETS[tasks[ti].si].idx.map(i => PT_LABELS[i]).join('+'), task: tasks[ti].name, phase: 'interval' });
    if ((ti & 8191) === 0) console.error('task ' + ti + '/' + tasks.length + ' nodes=' + totalNodes);
  }
  // 4) identity pair (族の達成の ≥ 方向)
  const achIdent = [];
  for (let si = 0; si < SETS.length; si++) {
    const fam = FAM_SET_INDEX.get(setKey(SETS[si].idx));
    if (!fam) continue;
    const bc = BOUNDS[fam].c;
    const has = SETS[si].pairCVs.some(cv => cv.every((x, k) => x === bc[k]));
    achIdent.push({ fam, hasIdentityPair: has });
  }
  // 5) 区別不等式 9 本 (窓全体)
  const distIneqs = [];
  const PAIRS = [
    ['f8f4gtD', 'f8f4', 'D'], ['minVgtf8f4', 'minV', 'f8f4'], ['XgtminV', 'X', 'minV'],
    ['apex2gtX', 'apex2', 'X'], ['neargtapex2', 'near', 'apex2'], ['sr1gtnear', 'sr1', 'near'],
    ['fargtsr1', 'far', 'sr1'], ['crossFgtfar', 'crossF', 'far'], ['boxq0gtfar', 'boxq0', 'far'],
  ];
  for (const [nm, b1, b2] of PAIRS) {
    const c = BOUNDS[b1].c.map((x, k) => x - BOUNDS[b2].c[k]);
    const C0 = exprQ3(c, VAL0), C1 = exprQ3(c, DER0), B = exprBScaled(c);
    const s0 = q3sign(C0), s1 = q3sign(C1);
    let epsStrip = 0n, note = '';
    if (s0 > 0) {
      const den = 2n * q3absUpperScaled(C1) + B;
      if (den === 0n) { epsStrip = Wsc; note = 'C0>0,const'; }
      else { epsStrip = sdivLo(q3posLowerScaled(C0), den); note = 'C0>0'; }
    } else if (s0 === 0 && s1 < 0) {
      if (B === 0n) { epsStrip = Wsc; note = 'C0=0,C1<0,lin'; }
      else { epsStrip = sdivLo(q3posLowerScaled(q3neg(C1)), B); note = 'C0=0,C1<0'; }
    } else if (s0 === 0 && s1 === 0) {
      const c2v = []; for (let k = 0; k < 9; k++) c2v.push(-c[k] * ATOM_A[k] * ATOM_A[k]);
      const C2 = exprQ3(c2v, VAL0);
      if (q3sign(C2) > 0) {
        epsStrip = sdivLo(q3posLowerScaled(C2) * 3n, 2n * exprB3Scaled(c));
        note = 'C0=C1=0,C2>0';
      }
    } else { distIneqs.push({ name: nm, ok: false, note: 'strip fail' }); continue; }
    if (epsStrip > Wsc) epsStrip = Wsc;
    const ok = exprPosOn(Le.lo, PHI0e.hi - epsStrip, c, 0);
    distIneqs.push({ name: nm, ok: ok && epsStrip > 0n, note, epsStrip: epsStrip.toString() });
  }
  // 6) h = crossF − boxq0 の単調性・端符号
  const cCross = BOUNDS.crossF.c.map((x, k) => x - BOUNDS.boxq0.c[k]);
  const monoOK = exprPosOn(Le.lo, PHI0e.hi, [2, 0, 0, 0, 0, 6, 8, 0, 0], 0); // h' = 6g6+8f8+2f2 > 0
  const leftNeg = exprNegOn(Le.lo, Le.lo + (ONE >> 12n), cCross, 0); // h < 0 左端近傍
  const C0right = exprQ3(cCross, VAL0); // h(π/12) = 2−√3
  const rightPos = q3sign(C0right) > 0;
  const res = {
    mode: 'certify',
    window: '(pi/13, pi/12)',
    sets: SETS.length,
    tasks: tasks.length,
    stripHowCounts: howCount,
    noStripCount: noStrip.length,
    noStripSample: noStrip.slice(0, 10).map(ti => ({ labs: SETS[tasks[ti].si].idx.map(i => PT_LABELS[i]).join('+'), task: tasks[ti].name })),
    epsbar: epsbar.toString(),
    rootWidth: (rootHi - rootLo).toString(),
    taskOK: tasks.length - taskFail.length,
    taskFailCount: taskFail.length,
    taskFailSample: taskFail.slice(0, 20),
    achIdentityAllPresent: achIdent.every(a => a.hasIdentityPair),
    achIdentCount: achIdent.length,
    distIneqs,
    hMonoOK: monoOK,
    hLeftNeg: leftNeg,
    hRightVal: '2-sqrt3',
    hRightPos: rightPos,
    maxDepth, totalNodes,
    nodeCacheSize: nodeCache.size, nodeCertCacheSize: nodeCertCache.size,
    allOK: taskFail.length === 0 && noStrip.length === 0 && achIdent.every(a => a.hasIdentityPair)
      && distIneqs.every(g => g.ok) && monoOK && leftNeg && rightPos,
  };
  return { res, elapsed: Date.now() - t0 };
}
function exprPosOn(lo, hi, c, depth) {
  const { atoms } = nodeAtoms(lo, hi);
  let dlo = 0n;
  for (let k = 0; k < 9; k++) {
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
  for (let k = 0; k < 9; k++) {
    if (c[k] === 0) continue;
    if (c[k] > 0) dhi += atoms[k].hi; else dhi -= atoms[k].lo;
  }
  if (dhi < 0n) return true;
  if (depth >= 40) return false;
  const mid = (lo + hi) / 2n;
  return exprNegOn(lo, mid, c, depth + 1) && exprNegOn(mid, hi, c, depth + 1);
}

// ---------------- enum モード ----------------
function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
function epSign(A, B) { return cipow([BigInt(A), BigInt(B)], 6)[0] < 0n ? 1 : -1; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function forms6(A, B) {
  const N = BigInt(A * A + B * B), Ab = BigInt(A), Bb = BigInt(B);
  const z = [Ab, Bb];
  const N2 = N * N, N3 = N2 * N, N4 = N2 * N2;
  const [re2, im2] = cipow(z, 2), [re4, im4] = cipow(z, 4), [re6, im6] = cipow(z, 6), [re8, im8] = cipow(z, 8);
  const IMRE2 = im2 - re2, IMRE4 = im4 - re4, IMRE6 = im6 - re6, IMRE8 = im8 - re8;
  const RP2 = re2 + im2, RP4 = re4 + im4, RP6 = re6 + im6, RP8 = re8 + im8;
  return {
    f8f4: IMRE8 - N2 * IMRE4,
    minV: 2n * N2 * re4,
    X: N * RP6 - N3 * IMRE2,
    apex2: 2n * N2 * im4,
    near: IMRE8 - N3 * IMRE2,
    sr1: 2n * N3 * re2,
    far: N2 * RP4 - N3 * IMRE2,
    crossF: N * IMRE6 + N4,
    boxq0: RP8 + N3 * (Ab * Ab - Bb * Bb + 2n * Ab * Bb),
    D: 4n * Ab * Bb * IMRE6,
  };
}
function enumMode() {
  const spots = [];
  for (let B = 1; B <= 40; B++) for (let A = B + 1; A <= 400; A++) {
    if (gcd(A, B) !== 1 || sOf(A, B) !== 6) continue;
    if (epSign(A, B) !== -1) continue;
    spots.push([A, B]);
  }
  const res = { spots: 0, valsOK: 0, achOK: 0, rank8: 0, rank9: 0, orderOK: 0, dUnach: 0, distinctTotal: 0, fail: [] };
  const distCounts = new Map();
  for (const [A, B] of spots) {
    const f = forms6(A, B);
    const pts = model_points(4, A, B);
    const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
    const counts = new Map(), ach = [];
    for (let a = 0; a < 14; a++) for (let b = a + 1; b < 15; b++)
      for (let c = b + 1; c < 16; c++) for (let d = c + 1; d < 17; d++)
        for (let e = d + 1; e < 18; e++) {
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
    res.distinctTotal += vals.length;
    distCounts.set(vals.length, (distCounts.get(vals.length) || 0) + 1);
    // vals below boxq0 === 期待リスト
    const below = vals.filter(v => v < f.boxq0);
    const expect = [f.f8f4, f.minV, f.X, f.apex2, f.near, f.sr1, f.far];
    if (f.crossF < f.boxq0) expect.push(f.crossF);
    const vOK = below.length === expect.length && below.every((v, i) => v === expect[i]);
    if (vOK) res.valsOK++;
    // rank(boxq0) = boxq0 以下の達成値数 (boxq0 自身を含む): below 8 値 (crossF<boxq0) → 9, 7 値 → 8
    if (below.length === 8) res.rank9++;
    else if (below.length === 7) res.rank8++;
    // 族の完全一致
    const sig = ix => ix.join(',');
    let aOK = true;
    for (const [nm, fam] of Object.entries(FAM)) {
      const got = ach.filter(([v]) => v === f[nm]).map(([, ix]) => sig(ix)).sort();
      const exp = fam.map(ix => sig(ix)).sort();
      if (got.length !== exp.length || got.some((x, i) => x !== exp[i])) aOK = false;
    }
    if (aOK) res.achOK++;
    // D 不達成
    if (!counts.has(f.D)) res.dUnach++;
    // 順序鎖
    const o = f.D < f.f8f4 && f.f8f4 < f.minV && f.minV < f.X && f.X < f.apex2 && f.apex2 < f.near
      && f.near < f.sr1 && f.sr1 < f.far && f.far < f.crossF && f.far < f.boxq0
      && (f.crossF < f.boxq0 || f.boxq0 < f.crossF);
    if (o) res.orderOK++;
    if (!vOK || !aOK || !o || counts.has(f.D)) res.fail.push([A, B]);
  }
  res.distinctValCounts = [...distCounts.entries()].map(([k, v]) => k + 'x' + v);
  res.allOK = res.spots > 0 && res.valsOK === res.spots && res.achOK === res.spots
    && res.rank8 + res.rank9 === res.spots && res.orderOK === res.spots && res.dUnach === res.spots
    && res.fail.length === 0;
  return res;
}

// ---------------- sweep モード ----------------
function sweepMode() {
  const res = { n: 0, pin: 0, order: 0, crossBelow: 0, crossAbove: 0 };
  for (let B = 1; B <= 60; B++) for (let A = B + 1; A <= 1200; A++) {
    if (gcd(A, B) !== 1 || sOf(A, B) !== 6) continue;
    if (epSign(A, B) !== -1) continue;
    const f = forms6(A, B);
    const pts = model_points(4, A, B);
    let p = true;
    const o = f.f8f4 < f.minV && f.minV < f.X && f.X < f.apex2 && f.apex2 < f.near && f.near < f.sr1
      && f.sr1 < f.far && f.far < f.crossF && f.far < f.boxq0;
    for (const [nm, fam] of Object.entries(FAM)) {
      for (const ix of fam) if (box5(pts, ix) !== f[nm]) p = false;
    }
    if (f.crossF < f.boxq0) res.crossBelow++; else res.crossAbove++;
    res.n++;
    if (p) res.pin++;
    if (o) res.order++;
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
    const sgn = (imod === 0 || imod === 1) ? 1n : -1n;
    tgt.set(term, (tgt.get(term) || 0n) + sgn * binom);
    binom = binom * BigInt(a - k) / BigInt(k + 1);
  }
  return {
    re: [...re.entries()].filter(([, c]) => c !== 0n),
    im: [...im.entries()].filter(([, c]) => c !== 0n),
  };
}
function zpowCIS(Ap, sgn, a) {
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
  return {
    re: [...re.entries()].filter(([, c]) => c !== 0n),
    im: [...im.entries()].filter(([, c]) => c !== 0n),
  };
}
function polyIdMode() {
  const A_poly = [[[1, 0], 1n]];
  const Np = [[[2, 0], 1n], [[0, 2], 1n]];
  const N1 = polyPow(Np, 1), N2 = polyPow(Np, 2), N3 = polyPow(Np, 3), N4 = polyPow(Np, 4);
  const AB = [[[1, 1], 1n]];
  const ApB = [[[1, 0], 1n], [[0, 1], 1n]]; // A+B
  const z2 = zpowRI(2), z4 = zpowRI(4), z6 = zpowRI(6), z8 = zpowRI(8);
  const IMRE = z => polySub(z.im, z.re);
  const RP = z => polyAdd(z.re, z.im);
  const checks = [];
  const eq0 = p => p.length === 0;
  // (1) D: N²[RP](z⁴) − [RP](z⁸) = 4AB[IMRE](z⁶)  (ep+ と同じ式; ep<0 では不達成)
  checks.push({ name: 'D', zero: eq0(polySub(polySub(polyMul(N2, RP(z4)), RP(z8)), polyMul(AB, polyMulC(IMRE(z6), 4n)))) });
  // (2) f8f4: [IMRE](z⁸) − N²[IMRE](z⁴) = 2·Im(z²)·[RP](z⁶)  (独立形: f8−f4 = 2sin2φ·g6φ)
  checks.push({ name: 'f8f4', zero: eq0(polySub(polySub(IMRE(z8), polyMul(N2, IMRE(z4))), polyMul(polyMulC(z2.im, 2n), RP(z6)))) });
  // (3) minV: N²[RP](z⁴) − N²[IMRE](z⁴) = 2N²Re(z⁴)  (g4−f4 = 2cos4φ)
  checks.push({ name: 'minV', zero: eq0(polySub(polySub(polyMul(N2, RP(z4)), polyMul(N2, IMRE(z4))), polyMul(N2, polyMulC(z4.re, 2n)))) });
  // (4) X: N[RP](z⁶) − N³[IMRE](z²) = 2N(A²+2AB−B²)Re(z⁴)  (g6−f2 = 2cos4φ·g2φ)
  {
    const quad = polyAdd(polyAdd(polyPow(A_poly, 2), polyMulC(AB, 2n)), polyMulC(polyPow([[[0, 1], 1n]], 2), -1n)); // A²+2AB−B²
    checks.push({ name: 'X', zero: eq0(polySub(polySub(polyMul(N1, RP(z6)), polyMul(N3, IMRE(z2))), polyMul(polyMul(N1, quad), polyMulC(z4.re, 2n)))) });
  }
  // (5) apex2: N²[IMRE](z⁴) + N²[RP](z⁴) = 2N²Im(z⁴)  (f4+g4 = 2sin4φ)
  checks.push({ name: 'apex2', zero: eq0(polySub(polyAdd(polyMul(N2, IMRE(z4)), polyMul(N2, RP(z4))), polyMul(N2, polyMulC(z4.im, 2n)))) });
  // (6) near: 定義 [IMRE](z⁸) − N³[IMRE](z²) に第二整数形は存在しない (sin3φ が半整数乗)。
  //     代わりに near = f8f4 + (f4−f2) 分解で f8f4 との差を検証:
  //     near − f8f4 = f4−f2 = 2cos3φ·g1φ → N²[IMRE](z⁴) − N³[IMRE](z²) = 2N²(A+B)Re(z³) − ([IMRE](z⁸) − N²[IMRE](z⁴)) + ([IMRE](z⁸) − N³[IMRE](z²))·... 始末: far の式と f8f4 の式の差として機械検証
  {
    const nearI = polySub(IMRE(z8), polyMul(N3, IMRE(z2)));
    const f8f4I = polySub(IMRE(z8), polyMul(N2, IMRE(z4)));
    const farI = polySub(polyMul(N2, RP(z4)), polyMul(N3, IMRE(z2)));
    // near = f8f4 + (f4 − f2), far = g4 − f2 = (f4−f2) + (g4−f4) = (near−f8f4) + minV·... 
    // 恒等: near − f8f4 − (far − minV) = 0 を整数形で (三角側: (f4−f2) − ((g4−f2)−(g4−f4)) = f4−f2−g4+f2+g4−f4 = 0 ✓)
    const minVI = polySub(polyMul(N2, RP(z4)), polyMul(N2, IMRE(z4)));
    checks.push({ name: 'near-decomp', zero: eq0(polySub(polySub(nearI, f8f4I), polySub(farI, minVI))) });
  }
  // (7) sr1: N³[RP](z²) − N³[IMRE](z²) = 2N³Re(z²)  (g2−f2 = 2cos2φ)
  checks.push({ name: 'sr1', zero: eq0(polySub(polySub(polyMul(N3, RP(z2)), polyMul(N3, IMRE(z2))), polyMul(N3, polyMulC(z2.re, 2n)))) });
  // (8) far: N²[RP](z⁴) − N³[IMRE](z²) = 2N²(A+B)Re(z³)  (F4≡far 補題の s=6 実例; g4−f2 = 2cos3φ·g1φ)
  checks.push({ name: 'far', zero: eq0(polySub(polySub(polyMul(N2, RP(z4)), polyMul(N3, IMRE(z2))), polyMul(polyMul(N2, ApB), polyMulC(zpowRI(3).re, 2n)))) });
  // (9) crossF: 定義 N[IMRE](z⁶) + N⁴ (f6+1)。第二整数形なし (定義的に一意)。
  //     モデル↔整数の橋は sweep の BigInt 等値 + 32 本の点恒等式が担う。
  // (10) boxq0: [RP](z⁸) + N³[RP](z²) = [RP](z⁸) + N³(A²−B²+2AB)  (g8+g2)
  {
    const quad2 = polyAdd(polySub(polyPow(A_poly, 2), polyPow([[[0, 1], 1n]], 2)), polyMulC(AB, 2n)); // A²−B²+2AB
    checks.push({ name: 'boxq0', zero: eq0(polySub(polyAdd(RP(z8), polyMul(N3, RP(z2))), polyAdd(RP(z8), polyMul(N3, quad2)))) });
  }
  // (11) 点座標の原子表現 (rung lemma; r4cert と同一の 32 本)
  for (let r = 1; r <= 4; r++) {
    const w1 = zpowCIS(A_poly, -1n, 4 + r);
    const w2 = zpowCIS(A_poly, 1n, 4 - r);
    const rcRe = polySub(polyMul(w1.re, w2.re), polyMul(w1.im, w2.im));
    const rcIm = polyAdd(polyMul(w1.re, w2.im), polyMul(w1.im, w2.re));
    const zr = zpowRI(2 * r);
    const P = polyMul(polyPow(Np, 4 - r), polySub(zr.im, zr.re));
    const Q = polyMul(polyPow(Np, 4 - r), polyAdd(zr.re, zr.im));
    const ImRe = polySub(rcIm, rcRe), ImReS = polyAdd(rcIm, rcRe);
    const neg = p => polyMulC(p, -1n);
    const eq = (x, y) => polySub(x, y).length === 0;
    checks.push({ name: 'u(a' + r + ')', zero: eq(ImRe, neg(Q)) });
    checks.push({ name: 'v(a' + r + ')', zero: eq(ImReS, neg(P)) });
    checks.push({ name: 'u(b' + r + ')', zero: eq(ImReS, neg(P)) });
    checks.push({ name: 'v(b' + r + ')', zero: eq(ImRe, neg(Q)) });
    checks.push({ name: 'u(c' + r + ')', zero: eq(neg(ImReS), P) });
    checks.push({ name: 'v(c' + r + ')', zero: eq(neg(ImRe), Q) });
    checks.push({ name: 'u(d' + r + ')', zero: eq(neg(ImRe), Q) });
    checks.push({ name: 'v(d' + r + ')', zero: eq(neg(ImReS), P) });
  }
  return { mode: 'polyid', checks: checks.map(c => ({ name: c.name, zero: c.zero })), allOK: checks.every(c => c.zero) };
}

// ---------------- debug ----------------
function debugMode() {
  initConstants();
  const ti = parseInt(process.argv[3]);
  // tasks 再構築 (certify と同一順)
  const CONDS = [
    { name: 'A0', R: 'f8f4', L: null }, { name: 'A1', R: 'minV', L: 'f8f4' },
    { name: 'A2', R: 'X', L: 'minV' }, { name: 'A3', R: 'apex2', L: 'X' },
    { name: 'A4', R: 'near', L: 'apex2' }, { name: 'A5', R: 'sr1', L: 'near' },
    { name: 'A6', R: 'far', L: 'sr1' }, { name: 'A7', R: ['crossF', 'boxq0'], L: 'far' },
    { name: 'A8', R: 'boxq0', L: 'crossF' },
  ];
  const tasks = [];
  for (let si = 0; si < SETS.length; si++) {
    for (const c of CONDS) tasks.push({ si, name: c.name, R: c.R, L: c.L });
    const fam = FAM_SET_INDEX.get(setKey(SETS[si].idx));
    if (fam) tasks.push({ si, name: 'ACH-' + fam, R: null, L: fam });
  }
  const T = tasks[ti];
  console.log('task', ti, T.name, 'set', SETS[T.si].idx.join(','),
    SETS[T.si].idx.map(i => PT_LABELS[i]).join('+'));
  // epsbar はカバレッジ再計算 (簡易: 全タスク strip の min — 重いので本runの値を手動で渡す想定)
  const epsbarArg = process.argv[4] ? BigInt(process.argv[4]) : 123868302564523101651231263381138112808376106831023282027661086871965264912n;
  const rootLo = Le.lo, rootHi = PHI0e.hi - epsbarArg;
  const S = SETS[T.si];
  const Rlist = Array.isArray(T.R) ? T.R : (T.R ? [T.R] : []);
  console.log('root width real:', Number(rootHi - rootLo) / Number(ONE));
  for (const R of Rlist) {
    let ok = false;
    for (const cv of S.pairCVs) if (nodeCert(rootLo, rootHi, cv, R, 'GE')) { ok = true; break; }
    console.log('GE vs', R, 'at root:', ok);
  }
  if (T.L !== null) {
    let le = true; let bad = null;
    for (const cv of S.pairCVs) if (!nodeCert(rootLo, rootHi, cv, T.L, 'LE')) { le = false; bad = cv; break; }
    console.log('LE vs', T.L, 'at root:', le, bad ? ('badcv=' + bad.join(',')) : '');
  }
  // 値の sanity: root での各境界の区間
  const { atoms, bounds } = nodeAtoms(rootLo, rootHi);
  const r = x => Number(x) / Number(ONE);
  console.log('atoms:');
  for (let k = 0; k < 9; k++) console.log('  atom' + k, '[' + r(atoms[k].lo).toFixed(6) + ',' + r(atoms[k].hi).toFixed(6) + ']');
  for (const bn of BOUND_LIST) console.log(' ', bn, '[' + r(bounds[bn].lo).toFixed(6), ',', r(bounds[bn].hi).toFixed(6) + ']');
}

// ---------------- main ----------------
const mode = process.argv[2] || 'all';
fs.mkdirSync('outputs', { recursive: true });
function emit(name, obj) {
  const s = JSON.stringify(obj, null, 1);
  fs.writeFileSync(name, s);
  return s.length;
}
if (mode === 'debug') {
  debugMode();
} else if (mode === 'enum' || mode === 'all') {
  const r = enumMode();
  emit('outputs/r89-enum.json', r);
  console.log('enum:', JSON.stringify({ ...r, fail: r.fail.slice(0, 5) }));
}
if (mode === 'sweep' || mode === 'all') {
  const r = sweepMode();
  emit('outputs/r89-sweep.json', r);
  console.log('sweep:', JSON.stringify(r));
}
if (mode === 'polyid' || mode === 'all') {
  const r = polyIdMode();
  emit('outputs/r89-polyid.json', r);
  console.log('polyid:', JSON.stringify(r));
}
if (mode === 'certify' || mode === 'all') {
  const { res, elapsed } = certifyMode();
  emit('outputs/r89-certify.json', res);
  console.log('certify (' + elapsed + 'ms):', JSON.stringify(res));
}
