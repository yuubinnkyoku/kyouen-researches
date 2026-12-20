// r4cert.js — 定理 R4-UNIV: s=6, ep>0 (Re(z^6)<0) の全有理 spot で q0 rank = 4 exactly
//
// 主張張: box_q0 未満の達成 box 値はちょうど 3 つ {D, minV, F4} (D < minV < F4 < box_q0)。
//
// 枠組み (全て本スクリプト内で厳密に認証):
//   原子 (M-normalized, M=N^4): f_a = sin(aφ)−cos(aφ), g_a = sin(aφ)+cos(aφ), a ∈ {2,4,6,8}
//   点 (u,v) 値型: a(r)=(−g,−f) b(r)=(−f,−g) c(r)=(+f,+g) d(r)=(+g,+f) apex+=(−1,+1) apex−=(+1,−1)
//   境界: D=g4−g8, minV=f8−g8, F4=f6−f2, boxq0=f8+g8
//   pair 分解: box ≥ B ⟺ ∃ ordered pair (i,j): val_i−val_j ≥ B;  box ≤ B ⟺ ∀ ordered pairs: ≤ B
//   gap 条件: (A) box≥boxq0 ∨ box≤F4; (B) box≤minV ∨ box≥F4; (C) box≤D ∨ box≥minV
//     (A∧B∧C) ∧ SHARP-core(box ≥ D) ⟹ box<boxq0 → box ∈ {D,minV,F4}
//   達成: T 族→D, minV 族→minV, F4 族→F4, apex/q0 族→boxq0 (恒等式 pair + ∀pairs≤ で認証)
//   値の区別: D<minV<F4<boxq0 on (π/12, π/11] を単独認証 (NOCOLLIDE 非依存)
//
// 認証 2 段階:
//   (i) strip (φ0, φ0+ε0]: φ0=π/12 での Q(√3) 正確テイラー (C0, C1, 必要なら C2) と
//       |T''| ≤ B (B = 1.42·Σ|c_k|·a_k², |f|,|g| ≤ √2 より) による下界。
//       恒等式 pair (係数完全一致) は全窓両方向成立。
//   (ii) interior [φ0+εbar, π/11]: 共有適応分割木 + 2^256 scaled BigInt 固定小数点区間演算
//       + Maclaurin 厳密区間 (交代級数の項区間 + 剰余上界) + π = 4(atan(1/2)+atan(1/3)) 厳密区間。
//
// cited 依存: SHARP-core (K2680+K2681): D = D(T) は達成値かつ大域最小 (box(S) ≥ D ∀S)。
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
function sdivLo(a, b) { return (a << SH) / b; }   // 非スケール分子 n → scaled(n/b) の床
function sdivHi(a, b) { const p = (a << SH); const q = p / b; return (p % b === 0n) ? q : q + 1n; }
function sdivSLo(a, b) { return a / b; }          // scaled 分子 a → scaled(a/b) の床
function sdivSHi(a, b) { return (a % b === 0n) ? (a / b) : (a / b + 1n); } // 天井
function sabs(a) { return a < 0n ? -a : a; }
function sgn(a) { return a < 0n ? -1 : a > 0n ? 1 : 0; }

// ---------------- Maclaurin 厳密区間 (x ∈ [0, 2.29]) ----------------
const FACT = [1n];
for (let i = 1n; i <= 40n; i++) FACT.push(FACT[Number(i) - 1] * i);
function powEnc(xlo, xhi, k) {
  let lo = ONE, hi = ONE;
  for (let i = 0; i < k; i++) { lo = smulLo(lo, xlo); hi = smulHi(hi, xhi); }
  return { lo, hi };
}
// 交代級数: 部分和を項区間の区間和で評価し、剰余は次項の上界 (項は単調減少)
function altSeriesEnc(xlo, xhi, nterms, off) { // Σ_{k} (−1)^k x^{2k+off}/(2k+off)!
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
function sinEnc(xlo, xhi) { return altSeriesEnc(xlo, xhi, 13, 1); } // 剰余 ≤ x^27/27!
function cosEnc(xlo, xhi) { return altSeriesEnc(xlo, xhi, 13, 0); } // 剰余 ≤ x^26/26!
function atanEnc(x, nterms) { // x ∈ [0,1) scaled, atan(x) = Σ (−1)^k x^{2k+1}/(2k+1)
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
// element {p:[n,d], q:[n,d]} = p + q√3 (n ∈ Z, d > 0)
function q3f(n, d, n2, d2) { return { p: [BigInt(n), BigInt(d)], q: [BigInt(n2), BigInt(d2)] }; }
const Q3ZERO = () => q3f(0, 1, 0, 1);
function fracAdd(a, b) { return [a[0] * b[1] + b[0] * a[1], a[1] * b[1]]; }
function fracSub(a, b) { return [a[0] * b[1] - b[0] * a[1], a[1] * b[1]]; }
function fracMul(a, b) { return [a[0] * b[0], a[1] * b[1]]; }
function fracNeg(a) { return [-a[0], a[1]]; }
function q3add(a, b) { return { p: fracAdd(a.p, b.p), q: fracAdd(a.q, b.q) }; }
function q3sub(a, b) { return { p: fracSub(a.p, b.p), q: fracSub(a.q, b.q) }; }
function q3neg(a) { return { p: fracNeg(a.p), q: fracNeg(a.q) }; }
function q3isZero(a) { return a.p[0] === 0n && a.q[0] === 0n; }
function q3sign(a) {
  const ps = sgn(a.p[0]), qs = sgn(a.q[0]);
  if (ps === 0 && qs === 0) return 0;
  if (ps >= 0 && qs >= 0) return 1;
  if (ps <= 0 && qs <= 0) return -1;
  // p と q√3 の大小: p² vs 3q² (通分)
  const p2 = a.p[0] * a.p[0] * a.q[1] * a.q[1];
  const q2 = a.q[0] * a.q[0] * a.p[1] * a.p[1] * 3n;
  if (p2 > q2) return ps > 0 ? 1 : -1;
  if (p2 < q2) return ps > 0 ? -1 : 1;
  return 0;
}
// 正の要素の scaled 下界: value = (P+Q√3)/D ≥ |P²−3Q²|/((|P|+2|Q|)·D)
function q3posLowerScaled(a) {
  const P = a.p[0] * a.q[1], Q = a.q[0] * a.p[1], D = a.p[1] * a.q[1];
  const num = sabs(P * P - 3n * Q * Q);
  const den = (sabs(P) + 2n * sabs(Q)) * D;
  if (den === 0n) throw new Error('q3posLower: zero denom');
  return sdivLo(num, den);
}
// 絶対値の scaled 上界: |value| ≤ (|P|+2|Q|)/D
function q3absUpperScaled(a) {
  const P = a.p[0] * a.q[1], Q = a.q[0] * a.p[1], D = a.p[1] * a.q[1];
  return sdivHi(sabs(P) + 2n * sabs(Q), D);
}

// ---------------- 原子・境界 ----------------
// atom idx: 0:f2 1:g2 2:f4 3:g4 4:f6 5:g6 6:f8 7:g8 8:const1
const ATOM_A = [2, 2, 4, 4, 6, 6, 8, 8, 0];
// φ0 = π/12 での値 (Q√3): 2φ0=π/6, 4φ0=π/3, 6φ0=π/2, 8φ0=2π/3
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
const BOUNDS = {
  D:     { c: [0, 0, 0, 1, 0, 0, 0, -1, 0] },
  minV:  { c: [0, 0, 0, 0, 0, 0, 1, -1, 0] },
  F4:    { c: [-1, 0, 0, 0, 1, 0, 0, 0, 0] },
  boxq0: { c: [0, 0, 0, 0, 0, 0, 1, 1, 0] },
};
const BOUND_LIST = ['D', 'minV', 'F4', 'boxq0'];

// 式 (9-vec 係数 c) の φ0 値・導関数 (Q√3)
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
// |T''| ≤ B = 1.42·Σ|c_k|·a_k² (|f|,|g| ≤ √2 < 1.42, 全 φ)
function exprBScaled(c) {
  let s = 0n;
  for (let k = 0; k < 8; k++) s += BigInt(Math.abs(c[k])) * BigInt(ATOM_A[k] * ATOM_A[k]);
  return sdivHi(s * 142n, 100n);
}
// |T'''| ≤ B3 = 1.42·Σ|c_k|·a_k³
function exprB3Scaled(c) {
  let s = 0n;
  for (let k = 0; k < 8; k++) s += BigInt(Math.abs(c[k])) * BigInt(ATOM_A[k] ** 3);
  return sdivHi(s * 142n, 100n);
}

// ---------------- 点・値型・集合 ----------------
function pointVT(i) { // → [u型, v型]; 型 = atom*2 + (負?0:1)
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
        pairCVs.push(diffCoeff(ui, uj)); // u-pair
        pairCVs.push(diffCoeff(vi, vj)); // v-pair
      }
      SETS.push({ idx, pairCVs });
    }

// 達成族 (explore.js で構造確定済み; enum モードで全 spot 再検証)
const FAM = {
  D: [[6, 7, 10, 11, 14], [6, 7, 10, 11, 15], [8, 9, 12, 13, 16], [8, 9, 12, 13, 17]],
  minV: [[6, 7, 10, 14, 15], [6, 7, 11, 14, 15], [6, 10, 11, 14, 15], [7, 10, 11, 14, 15],
  [8, 9, 12, 16, 17], [8, 9, 13, 16, 17], [8, 12, 13, 16, 17], [9, 12, 13, 16, 17]],
  F4: [[2, 6, 10, 11, 15], [3, 7, 10, 11, 14], [4, 8, 12, 13, 17], [5, 9, 12, 13, 16]],
  boxq0: [[0, 2, 4, 15, 17], [1, 3, 5, 14, 16]],
};
function setKey(idx) { return idx.join(','); }
const FAM_SET_INDEX = new Map(); // setKey → boundary name
for (const [nm, fams] of Object.entries(FAM)) for (const ix of fams) FAM_SET_INDEX.set(setKey(ix), nm);

// ---------------- strip 認証 (型レベル, cv × 境界 × 方向) ----------------
let Wsc = 0n; // 窓幅 scaled 上界 (initConstants で設定)
const stripCache = new Map();
function stripCert(cv, boundName, dir) {
  const key = cv.join(',') + '|' + boundName + '|' + dir;
  let out = stripCache.get(key);
  if (out) return out;
  const bc = BOUNDS[boundName].c;
  const c = cv.map((x, k) => x - bc[k]);
  if (c.every(x => x === 0)) {
    out = { identity: true, eps0: Wsc }; // 恒等式: 全窓両方向成立
  } else {
    const C0 = exprQ3(c, VAL0), C1 = exprQ3(c, DER0);
    const B = exprBScaled(c);
    const s0 = q3sign(C0), s1 = q3sign(C1);
    let eps0 = 0n, how = 'none';
    // 2 次係数 (C0=C1=0 のとき用): T''(φ0) = Σ c_k·(−a_k²)·h_k(φ0)
    if (dir === 'GE') {
      if (s0 > 0) {
        const r0 = q3posLowerScaled(C0);
        const c1hi = q3absUpperScaled(C1);
        eps0 = sdivLo(r0, 2n * c1hi + B);
        how = 'C0>0';
      } else if (s0 === 0 && s1 > 0) {
        eps0 = sdivLo(q3posLowerScaled(C1), B);
        how = 'C0=0,C1>0';
      } else if (s0 === 0 && s1 === 0) {
        const c2v = []; for (let k = 0; k < 9; k++) c2v.push(-c[k] * ATOM_A[k] * ATOM_A[k]);
        const C2 = exprQ3(c2v, VAL0); // T''(φ0)/1 — C2eff = T''(φ0), T ≥ (C2/2)ε² − (B3/6)ε³
        if (q3sign(C2) > 0) {
          const B3 = exprB3Scaled(c);
          eps0 = sdivLo(q3posLowerScaled(C2) * 3n, 2n * B3); // (C2/2) − (B3/6)ε > 0 ⟺ ε < 3C2/B3
          how = 'C0=C1=0,C2>0';
        }
      }
    } else { // LE
      if (s0 < 0) {
        const r0 = q3posLowerScaled(q3neg(C0));
        const c1hi = q3absUpperScaled(C1);
        eps0 = sdivLo(r0, 2n * c1hi + B);
        how = 'C0<0';
      } else if (s0 === 0 && s1 < 0) {
        eps0 = sdivLo(q3posLowerScaled(q3neg(C1)), B);
        how = 'C0=0,C1<0';
      } else if (s0 === 0 && s1 === 0) {
        const c2v = []; for (let k = 0; k < 9; k++) c2v.push(-c[k] * ATOM_A[k] * ATOM_A[k]);
        const C2 = exprQ3(c2v, VAL0);
        if (q3sign(C2) < 0) {
          const B3 = exprB3Scaled(c);
          eps0 = sdivLo(q3posLowerScaled(q3neg(C2)) * 3n, 2n * B3);
          how = 'C0=C1=0,C2<0';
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
let PIe, PHI0e, Re;
function initConstants() {
  const a12 = atanEnc(ONE / 2n, 140);
  const a13 = atanEnc(ONE / 3n, 100);
  const q = { lo: (a12.lo + a13.lo) * 4n, hi: (a12.hi + a13.hi) * 4n }; // π
  PIe = q;
  PHI0e = { lo: sdivSLo(q.lo, 12n), hi: sdivSHi(q.hi, 12n) };
  Re = { lo: sdivSLo(q.lo, 11n), hi: sdivSHi(q.hi, 11n) };
  Wsc = Re.hi - PHI0e.lo;
}
const nodeCache = new Map();
function nodeAtoms(lo, hi) {
  const key = lo.toString() + ':' + hi.toString();
  let e = nodeCache.get(key);
  if (e) return e;
  const atoms = [];
  for (let k = 0; k < 8; k += 2) { // f_{2,4,6,8}, g_{2,4,6,8}
    const av = BigInt(ATOM_A[k]); // 整数 (非スケール) → 単純乗算
    const alo = av * lo, ahi = av * hi;
    const s = sinEnc(alo, ahi), c = cosEnc(alo, ahi);
    atoms[k] = { lo: s.lo - c.hi, hi: s.hi - c.lo };      // f
    atoms[k + 1] = { lo: s.lo + c.lo, hi: s.hi + c.hi };   // g
  }
  atoms[8] = { lo: ONE, hi: ONE }; // const1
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
  if (cv.every((x, k) => x === bc[k])) { v = true; } // 恒等式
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
  const CONDS = [
    { name: 'A', R: 'boxq0', L: 'F4' },
    { name: 'B', R: 'F4', L: 'minV' },
    { name: 'C', R: 'minV', L: 'D' },
  ];
  // タスク構築: 全集合に A,B,C + 族集合に ACH (LE のみ, 境界=族値)
  const tasks = []; // {si, name, R, L}
  for (let si = 0; si < SETS.length; si++) {
    for (const c of CONDS) tasks.push({ si, name: c.name, R: c.R, L: c.L });
    const fam = FAM_SET_INDEX.get(setKey(SETS[si].idx));
    if (fam) tasks.push({ si, name: 'ACH-' + fam, R: null, L: fam });
  }
  // 1) strip coverage per task
  const noStrip = [];
  const cov = new Array(tasks.length).fill(0n);
  for (let ti = 0; ti < tasks.length; ti++) {
    const T = tasks[ti], S = SETS[T.si];
    let geCov = 0n;
    if (T.R) {
      for (const cv of S.pairCVs) {
        const cert = stripCert(cv, T.R, 'GE');
        if (cert.identity) { geCov = Wsc; break; }
        if (cert.eps0 > geCov) geCov = cert.eps0;
      }
    }
    let leCov = null, leOK = true;
    for (const cv of S.pairCVs) {
      const cert = stripCert(cv, T.L, 'LE');
      if (cert.identity) continue;
      if (cert.eps0 === 0n) { leOK = false; break; }
      if (leCov === null || cert.eps0 < leCov) leCov = cert.eps0;
    }
    let c = geCov;
    if (leOK) c = (leCov === null) ? Wsc : (leCov > c ? leCov : c);
    cov[ti] = c;
    if (c === 0n) noStrip.push(ti);
  }
  // 2) εbar = min coverage
  let epsbar = Wsc;
  for (const c of cov) if (c < epsbar) epsbar = c;
  // 3) interval phase
  const rootLo = PHI0e.lo + epsbar, rootHi = Re.hi;
  const DEPTH_CAP = 40, NODE_BUDGET = 200000;
  let maxDepth = 0, totalNodes = 0;
  const fails = [];
  function certifyTask(ti, lo, hi, depth, budget) {
    const T = tasks[ti], S = SETS[T.si];
    totalNodes++;
    if (depth > maxDepth) maxDepth = depth;
    if (T.R) {
      for (const cv of S.pairCVs) if (nodeCert(lo, hi, cv, T.R, 'GE')) return { ok: true, used: budget };
    }
    let le = true;
    for (const cv of S.pairCVs) if (!nodeCert(lo, hi, cv, T.L, 'LE')) { le = false; break; }
    if (le) return { ok: true, used: budget };
    if (depth >= DEPTH_CAP || budget.used >= NODE_BUDGET) return { ok: false, used: budget };
    const mid = (lo + hi) / 2n;
    budget.used += 2;
    const r1 = certifyTask(ti, lo, mid, depth + 1, budget);
    if (!r1.ok) return r1;
    return certifyTask(ti, mid, hi, depth + 1, budget);
  }
  const taskFail = [];
  for (let ti = 0; ti < tasks.length; ti++) {
    if (cov[ti] === 0n) { taskFail.push({ ti, labs: SETS[tasks[ti].si].idx.map(i => PT_LABELS[i]).join('+'), task: tasks[ti].name, phase: 'strip' }); continue; }
    const r = certifyTask(ti, rootLo, rootHi, 0, { used: 0 });
    if (!r.ok) taskFail.push({ ti, labs: SETS[tasks[ti].si].idx.map(i => PT_LABELS[i]).join('+'), task: tasks[ti].name, phase: 'interval' });
  }
  // 4) 恒等式 pair の存在検証 (族集合の達成の ≥ 方向)
  const achIdent = [];
  for (let si = 0; si < SETS.length; si++) {
    const fam = FAM_SET_INDEX.get(setKey(SETS[si].idx));
    if (!fam) continue;
    const bc = BOUNDS[fam].c;
    const has = SETS[si].pairCVs.some(cv => cv.every((x, k) => x === bc[k]));
    achIdent.push({ labs: SETS[si].idx.map(i => PT_LABELS[i]).join('+'), fam, hasIdentityPair: has });
  }
  // 5) グローバル順序不等式 D < minV < F4 < boxq0 on (φ0, R]
  const globalIneqs = [];
  for (const [nm, b1, b2] of [['minVgtD', 'minV', 'D'], ['F4gtminV', 'F4', 'minV'], ['boxq0gtF4', 'boxq0', 'F4']]) {
    const c = BOUNDS[b1].c.map((x, k) => x - BOUNDS[b2].c[k]);
    const C0 = exprQ3(c, VAL0), C1 = exprQ3(c, DER0), B = exprBScaled(c);
    const s0 = q3sign(C0), s1 = q3sign(C1);
    let epsStrip = 0n, note = '';
    if (s0 > 0) {
      epsStrip = sdivLo(q3posLowerScaled(C0), 2n * q3absUpperScaled(C1) + B);
      note = 'C0>0';
    } else if (s0 === 0 && s1 > 0) {
      epsStrip = sdivLo(q3posLowerScaled(C1), B);
      note = 'C0=0,C1>0';
    } else { globalIneqs.push({ name: nm, ok: false, note: 'strip fail' }); continue; }
    if (epsStrip > Wsc) epsStrip = Wsc;
    const ok = exprPosOn(PHI0e.lo + epsStrip, Re.hi, c, 0);
    globalIneqs.push({ name: nm, ok: ok && epsStrip > 0n, note, epsStrip: epsStrip.toString() });
  }
  const res = {
    mode: 'certify',
    sets: SETS.length,
    tasks: tasks.length,
    stripCertCount: stripCache.size,
    noStripCount: noStrip.length,
    noStripSample: noStrip.slice(0, 10).map(ti => ({ labs: SETS[tasks[ti].si].idx.map(i => PT_LABELS[i]).join('+'), task: tasks[ti].name })),
    epsbar: epsbar.toString(),
    rootWidth: (rootHi - rootLo).toString(),
    taskOK: tasks.length - taskFail.length,
    taskFailCount: taskFail.length,
    taskFailSample: taskFail.slice(0, 20),
    achIdentityAllPresent: achIdent.every(a => a.hasIdentityPair),
    achIdentCount: achIdent.length,
    globalIneqs,
    maxDepth, totalNodes,
    nodeCacheSize: nodeCache.size, nodeCertCacheSize: nodeCertCache.size,
    allOK: taskFail.length === 0 && noStrip.length === 0 && achIdent.every(a => a.hasIdentityPair) && globalIneqs.every(g => g.ok),
    elapsedMs: Date.now() - t0,
  };
  delete res.elapsedMs; // 決定性のため JSON からは除外 (console のみ)
  res.elapsedMsConsole = undefined;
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

// ---------------- enum モード ----------------
function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
function epSign(A, B) { return cipow([BigInt(A), BigInt(B)], 6)[0] < 0n ? 1 : -1; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function forms6(A, B) {
  const N = BigInt(A * A + B * B), Ab = BigInt(A), Bb = BigInt(B);
  const z = [Ab, Bb];
  const [re8, im8] = cipow(z, 8), [re6, im6] = cipow(z, 6), [re4, im4] = cipow(z, 4);
  return {
    D: 4n * Ab * Bb * (im6 - re6),
    minV: -2n * re8,
    F4: 4n * Ab * Bb * N * (re4 + im4),
    boxq0: 2n * im8,
  };
}
function enumMode() {
  const spots = [];
  for (let B = 1; B <= 40; B++) for (let A = B + 1; A <= 400; A++) {
    if (gcd(A, B) !== 1 || sOf(A, B) !== 6) continue;
    if (epSign(A, B) !== 1) continue;
    spots.push([A, B]);
  }
  const res = { spots: 0, valsOK: 0, achOK: 0, rank4: 0, orderOK: 0, fail: [] };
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
    const vOK = vals[0] === f.D && vals[1] === f.minV && vals[2] === f.F4 && vals[3] === f.boxq0;
    if (vOK) res.valsOK++;
    const sig = ix => ix.join(',');
    let aOK = true;
    for (const [nm, fam] of Object.entries(FAM)) {
      const got = ach.filter(([v]) => v === f[nm]).map(([, ix]) => sig(ix)).sort();
      const exp = fam.map(ix => sig(ix)).sort();
      if (got.length !== exp.length || got.some((x, i) => x !== exp[i])) aOK = false;
    }
    if (aOK) res.achOK++;
    const below = vals.filter(v => v < f.boxq0);
    if (below.length === 3 && below[0] === f.D && below[1] === f.minV && below[2] === f.F4) res.rank4++;
    if (f.D < f.minV && f.minV < f.F4 && f.F4 < f.boxq0) res.orderOK++;
    if (!vOK || !aOK) res.fail.push([A, B]);
  }
  res.allOK = res.spots > 0 && res.valsOK === res.spots && res.achOK === res.spots
    && res.rank4 === res.spots && res.orderOK === res.spots && res.fail.length === 0;
  return res;
}

// ---------------- sweep モード ----------------
function sweepMode() {
  const res = { n: 0, pin: 0, order: 0 };
  for (let B = 1; B <= 60; B++) for (let A = B + 1; A <= 1200; A++) {
    if (gcd(A, B) !== 1 || sOf(A, B) !== 6) continue;
    if (epSign(A, B) !== 1) continue;
    const f = forms6(A, B);
    const pts = model_points(4, A, B);
    let p = true;
    const o = f.D < f.minV && f.minV < f.F4 && f.F4 < f.boxq0;
    for (const [nm, fam] of Object.entries(FAM)) {
      for (const ix of fam) if (box5(pts, ix) !== f[nm]) p = false;
    }
    res.n++;
    if (p) res.pin++;
    if (o) res.order++;
  }
  res.allOK = res.n > 0 && res.pin === res.n && res.order === res.n;
  return res;
}

// ---------------- polyid モード ----------------
// 多項式: [ [i,j], c ] の配列 (A^i B^j)。演算内部では文字列キー "i,j" で同類項を結合。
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
// (A+Bi)^a の Re/Im を A^{a-k}B^k 単項式で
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
// (A+σBi)^a の Re/Im (σ ∈ {±1}) を A^{a-k}B^k 単項式で
function zpowCIS(Ap, sgn, a) {
  const re = new Map(), im = new Map();
  let binom = 1n;
  for (let k = 0; k <= a; k++) {
    const term = [a - k, k];
    const imod = ((k % 4) + 4) % 4;
    const tgt = (imod === 0 || imod === 2) ? re : im;
    let s = (imod === 0 || imod === 1) ? 1n : -1n;
    if (k % 2 === 1) s *= sgn; // B^k に (sgn·B)^k → 奇数乗で符号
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
  // M = N^4, M·sin(aφ) = N^{4−a/2}·Im(z^a), M·cos(aφ) = N^{4−a/2}·Re(z^a)
  const Np = [[[2, 0], 1n], [[0, 2], 1n]];
  const N1 = polyPow(Np, 1), N2 = polyPow(Np, 2), N3 = polyPow(Np, 3);
  const AB = [[[1, 1], 1n]];
  const z2 = zpowRI(2), z4 = zpowRI(4), z6 = zpowRI(6), z8 = zpowRI(8);
  const checks = [];
  // (1) D: N²[Re+Im](z⁴) − [Re+Im](z⁸) = 4AB[Im−Re](z⁶)
  {
    const lhs = polySub(polyMul(N2, polyAdd(z4.re, z4.im)), polyAdd(z8.re, z8.im));
    const rhs = polyMul(AB, polyMulC(polySub(z6.im, z6.re), 4n));
    checks.push({ name: 'D', zero: polySub(lhs, rhs).length === 0 });
  }
  // (2) minV: [Im−Re](z⁸) − [Re+Im](z⁸) = −2Re(z⁸)
  {
    const lhs = polySub(polySub(z8.im, z8.re), polyAdd(z8.re, z8.im));
    const rhs = polyMulC(z8.re, -2n);
    checks.push({ name: 'minV', zero: polySub(lhs, rhs).length === 0 });
  }
  // (3) F4: N[Im−Re](z⁶) − N³[Im−Re](z²) = 4AB·N·[Re+Im](z⁴)
  {
    const lhs = polySub(polyMul(N1, polySub(z6.im, z6.re)), polyMul(N3, polySub(z2.im, z2.re)));
    const rhs = polyMul(polyMul(AB, N1), polyMulC(polyAdd(z4.re, z4.im), 4n));
    checks.push({ name: 'F4', zero: polySub(lhs, rhs).length === 0 });
  }
  // (4) boxq0: [Im−Re](z⁸) + [Re+Im](z⁸) = 2Im(z⁸)
  {
    const lhs = polyAdd(polySub(z8.im, z8.re), polyAdd(z8.re, z8.im));
    const rhs = polyMulC(z8.im, 2n);
    checks.push({ name: 'boxq0', zero: polySub(lhs, rhs).length === 0 });
  }
  // (5) 点座標の原子表現 (rung lemma の多項式ピン):
  //   rc[r] = (A−Bi)^{4+r}(A+Bi)^{4−r}, 点 a(r)=(Im,Re), b=(Im,−Re), c=(−Im,Re), d=(−Im,−Re)
  //   u=x−y, v=x+y。M=f(2rφ)·N^{4−r}=[Im−Re](z^{2r})·N^{4−r}, Q=g(2rφ)·N^{4−r}=[Re+Im](z^{2r})·N^{4−r}
  //   a:(u,v)=(−Q,−P) b:(−P,−Q) c:(+P,+Q) d:(+Q,+P)  [P=M·f, Q=M·g]
  //   apex± = (0,±N⁴) = (0,±M) → (u,v) = (∓1,±1)·M (自明)
  for (let r = 1; r <= 4; r++) {
    const w1 = zpowCIS(A_poly, -1n, 4 + r); // (A−Bi)^{4+r} → {re, im}
    const w2 = zpowCIS(A_poly, 1n, 4 - r); // (A+Bi)^{4−r}
    const rcRe = polySub(polyMul(w1.re, w2.re), polyMul(w1.im, w2.im));
    const rcIm = polyAdd(polyMul(w1.re, w2.im), polyMul(w1.im, w2.re));
    const P = polyMul(polyPow(Np, 4 - r), polySub(zpowRI(2 * r).im, zpowRI(2 * r).re)); // N^{4−r}[Im−Re](z^{2r})
    const Q = polyMul(polyPow(Np, 4 - r), polyAdd(zpowRI(2 * r).re, zpowRI(2 * r).im)); // N^{4−r}[Re+Im](z^{2r})
    const ImRe = polySub(rcIm, rcRe), ImReS = polyAdd(rcIm, rcRe);
    const neg = p => polyMulC(p, -1n);
    const eq = (x, y) => polySub(x, y).length === 0;
    // a(r): u=Im−Re=−Q, v=Im+Re=−P
    checks.push({ name: 'u(a' + r + ')', zero: eq(ImRe, neg(Q)) });
    checks.push({ name: 'v(a' + r + ')', zero: eq(ImReS, neg(P)) });
    // b(r): u=Im+Re=−P, v=Im−Re=−Q
    checks.push({ name: 'u(b' + r + ')', zero: eq(ImReS, neg(P)) });
    checks.push({ name: 'v(b' + r + ')', zero: eq(ImRe, neg(Q)) });
    // c(r): u=−Im−Re=+P, v=−Im+Re=+Q
    checks.push({ name: 'u(c' + r + ')', zero: eq(neg(ImReS), P) });
    checks.push({ name: 'v(c' + r + ')', zero: eq(neg(ImRe), Q) });
    // d(r): u=−Im+Re=+Q, v=−Im−Re=+P
    checks.push({ name: 'u(d' + r + ')', zero: eq(neg(ImRe), Q) });
    checks.push({ name: 'v(d' + r + ')', zero: eq(neg(ImReS), P) });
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
  emit('outputs/r4-enum.json', r);
  console.log('enum:', JSON.stringify({ ...r, fail: r.fail.slice(0, 5) }));
}
if (mode === 'sweep' || mode === 'all') {
  const r = sweepMode();
  emit('outputs/r4-sweep.json', r);
  console.log('sweep:', JSON.stringify(r));
}
if (mode === 'polyid' || mode === 'all') {
  const r = polyIdMode();
  emit('outputs/r4-polyid.json', r);
  console.log('polyid:', JSON.stringify(r));
}
if (mode === 'certify' || mode === 'all') {
  const { res, elapsed } = certifyMode();
  emit('outputs/r4-certify.json', res);
  console.log('certify (' + elapsed + 'ms):', JSON.stringify(res));
}
