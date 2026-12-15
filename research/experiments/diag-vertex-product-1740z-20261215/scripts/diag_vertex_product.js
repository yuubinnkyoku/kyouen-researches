#!/usr/bin/env node
'use strict';
//
// diag_vertex_product.js — K2407 kit (DIAG-VERTEX-PRODUCT)
//
// 4|m diagonal族 L_m = Z^4 + Z(1/m)(1,1,1,1) のVoronoi頂点の積構造検証。
//
// 対象 (K2406 DIAG-ACH-PARITY の構造定理に基づく):
//   4|m ⟹ L_m = A3* ⊕ (2/m)Z·u (直交直和・u=(1/2,1/2,1/2,1/2))
//   ⟹ V(L_m) = V(A3*) × V((2/m)Z·u)
//   ⟹ Voronoi頂点 = { λ ± (1/m)u : λ ∈ Vert(V(A3*)) } (24×2 = 48個・全て等距離)
//   ambient Λ_m = mL_m では y = mλ ± (1/2)d (d=(1,1,1,1)) となり
//   2y_i = (m/4 ± 1) + (m/2)j_i, j = (−2,−1,0,1)の順列
//   = K2405 Theorem B の iso-vertex パターン (c = m/4±1・j=連続4整数)。
//
// 検証項目:
//   [A3*] (m非依存・1回)
//     W1  rel(A3*) = 14 (±b_i 6個 norm²1 + ½(±b1±b2±b3) 8個 norm²3/4)
//     W2  window: |w|² < 5/4 なる A3* ベクトルはちょうど rel14
//         (rho²(A3*)=5/16 (K2406系2) + Cauchy-Schwarz で |w|² ≥ 5/4 の制約は
//          自動充足 ⟹ これで V(A3*) の完全決定が閉じる・手証明はitem本文)
//     W3  予想頂点 24個 (X=8λ, X_i = 1+2j_i, j=perm(−2,−1,0,1)):
//         各点 ≥3 平面上かつ全14平面内側
//     W4  全平面列挙 C(14,3)=364 (+H制約 ΣX=0): 頂点集合 == 予想24個
//     W5  iso: 全頂点 |λ|² = 5/16
//   [m-family] m ∈ {4,8,12,16,20,24,28,32} 各々:
//     V1  rel(Λ_m) = {±d} ∪ m·rel14 (16個・|w|²偶数)
//     V2  rel(Λ_m) == K2405 Theorem A 4|m 閉形式
//         ({±δ} ∪ ±(me_i−(m/4)δ) ∪ ±((m/2)δ−me_a−me_b)) と集合一致
//     V3  予想頂点48個 (y = mλ ± ½d): 各点 ≥4 平面上かつ全16平面内側
//     V4  全平面列挙 C(16,4)=1820: 頂点集合 == 予想48個
//     V5  iso: 全頂点 |y|² = 5m²/16+1 (真座標 rho2 = 5/16+1/m²)
//     V6  パターン: 各頂点 2y_i = (m/4±1)+(m/2)j_i, j=perm(−2,−1,0,1)
//     V7  rho2 が K2406 kit census値 (5/16+1/m²) と分数厳密一致
//
// 決定論的 (列挙のみ・乱数なし・依存なし・純JS)。
// 実行: node --no-warnings diag_vertex_product.js <runId> <tag> <outdir>
//   JSONログ: <outdir>/output/vertexprod-log.json (3回 byte-identical)
//
// 注: 本kitはcensus機械部品 (K2393系譜) を使わない独立の列挙検証器。
// 全演算は有理数厳密 (Frac・整数Cramer・値域解析済み: |det| < 2^27)。

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

// runId (argv[2]) は互換用・出力には影響しない (3回実行のbyte-identicalのため)
const OUTDIR = process.argv[4] || '.';

// ---------------- Frac (厳密有理数) ----------------
function igcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a || 1; }
class F {
  constructor(n, d) {
    if (d === undefined) d = 1;
    if (d === 0) throw new Error('F: zero denominator');
    if (d < 0) { n = -n; d = -d; }
    const g = igcd(n, d);
    this.n = n / g; this.d = d / g;
  }
  add(o) { return new F(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new F(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return new F(this.n * o.n, this.d * o.d); }
  neg() { return new F(-this.n, this.d); }
  cmp(o) { const l = this.n * o.d, r = o.n * this.d; return l < r ? -1 : (l > r ? 1 : 0); }
  eq(o) { return this.n === o.n && this.d === o.d; }
  key() { return this.n + '/' + this.d; }
}
const fi = (n) => new F(n, 1);
const fh = () => new F(1, 2);
const fq = () => new F(1, 4);

// ---------------- 整数行列 (Cramer) ----------------
function det3(M) {
  return M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
       - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
       + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
}
function det4(M) {
  const D = M[0][0] * det3([[M[1][1], M[1][2], M[1][3]], [M[2][1], M[2][2], M[2][3]], [M[3][1], M[3][2], M[3][3]]])
          - M[0][1] * det3([[M[1][0], M[1][2], M[1][3]], [M[2][0], M[2][2], M[2][3]], [M[3][0], M[3][2], M[3][3]]])
          + M[0][2] * det3([[M[1][0], M[1][1], M[1][3]], [M[2][0], M[2][1], M[2][3]], [M[3][0], M[3][1], M[3][3]]])
          - M[0][3] * det3([[M[1][0], M[1][1], M[1][2]], [M[2][0], M[2][1], M[2][2]], [M[3][0], M[3][1], M[3][2]]]);
  if (!Number.isSafeInteger(D) || Math.abs(D) > 0x8000000) throw new Error('det4 guard: ' + D);
  return D;
}
// 4x4 整数係数・整数rhs のCramer解 (F[4] | null)
function solveInt4(M, rhs) {
  const D = det4(M);
  if (D === 0) return null;
  const out = [];
  for (let c = 0; c < 4; c++) {
    const Mc = M.map((row, i) => row.map((x, j) => (j === c ? rhs[i] : x)));
    out.push(new F(det4(Mc), D));
  }
  return out;
}

// ---------------- チェック枠組 ----------------
let checks = 0;
const failures = [];
function chk(label, ok, detail) {
  checks++;
  if (!ok) failures.push(label + (detail ? ': ' + detail : ''));
  return ok;
}
function assertEq(label, a, b) { chk(label, a === b, a + ' != ' + b); }

// ---------------- A3* の設定 ----------------
// b-basis (original coords): b_i = π(e_a+e_b)・正規直交 (K2406 S-BCC)
const H2 = fh();
const b1 = [H2, H2, new F(-1, 2), new F(-1, 2)];
const b2 = [H2, new F(-1, 2), H2, new F(-1, 2)];
const b3 = [H2, new F(-1, 2), new F(-1, 2), H2];
const B = [b1, b2, b3];
// rel(A3*) = rel(BCC) (b-coords): ±e_i (6) + ½(±1,±1,±1) (8) → original coords
const rel14 = [];
for (const s of [1, -1]) for (const bi of B) rel14.push(bi.map(x => x.mul(fi(s))));
for (const s1 of [1, -1]) for (const s2 of [1, -1]) for (const s3 of [1, -1]) {
  rel14.push(b1.map((x, i) => x.mul(fi(s1)).add(b2[i].mul(fi(s2))).add(b3[i].mul(fi(s3))).mul(fh())));
}
const norm2F = (v) => v.reduce((s, x) => s.add(x.mul(x)), fi(0));
// 8倍整数化: W = 8v ∈ Z^4, R = 32|v|² ∈ Z (平面 X·W = R, X = 8λ)
const rel14W = rel14.map(v => {
  const W = v.map(x => { const t = x.mul(fi(8)); if (t.d !== 1) throw new Error('rel14 8x not int'); return t.n; });
  const n2 = norm2F(v).mul(fi(32)); if (n2.d !== 1) throw new Error('rel14 rhs not int');
  return { W, R: n2.n, n2: norm2F(v) };
});

// ---------------- [A3*] 検証 ----------------
const a3s = {};
// W1: rel14 構成 (14個・norm² = 1 が6個・3/4 が8個)
{
  let n1 = 0, n34 = 0;
  for (const r of rel14W) { const k = r.n2.key(); if (k === '1/1') n1++; else if (k === '3/4') n34++; }
  assertEq('W1_rel14_count', rel14W.length, 14);
  assertEq('W1_norm1', n1, 6);
  assertEq('W1_norm3/4', n34, 8);
  a3s.rel14 = { count: rel14W.length, norm1: n1, norm3_4: n34 };
}
// W2: window |w|² < 5/4 の A3* ベクトルはちょうど rel14
{
  // A3* = π(Z^4) ≅ BCC: b-coords c ∈ Z³ ∪ (Z³+½(1,1,1)), w = Σc_j b_j。
  // 8w_i = Σ_j (8c_j)·b_{j,i}, b_{j,i} = ±1/2 → 整数。
  const win2 = new Set();
  for (let z1 = -2; z1 <= 2; z1++) for (let z2 = -2; z2 <= 2; z2++) for (let z3 = -2; z3 <= 2; z3++) {
    for (const coset of [0, 1]) {
      const c8 = [8 * z1 + 4 * coset, 8 * z2 + 4 * coset, 8 * z3 + 4 * coset]; // = 8c
      const n2 = (c8[0] * c8[0] + c8[1] * c8[1] + c8[2] * c8[2]) / 64; // = |w|²
      if (n2 <= 0 || n2 >= 1.25) continue;
      const W = [0, 0, 0, 0];
      for (let i = 0; i < 4; i++) {
        // 8w_i = Σ_j c8_j · (±1/2) → 2·(8w_i) = Σ_j c8_j·(±1)
        let acc2 = 0;
        for (let j = 0; j < 3; j++) acc2 += c8[j] * B[j][i].n;
        if (acc2 % 2 !== 0) throw new Error('W2 non-integer 8w');
        W[i] = acc2 / 2;
      }
      win2.add(W.join(','));
    }
  }
  const relKeys = new Set(rel14W.map(r => r.W.join(',')));
  let extra = 0, missing = 0;
  for (const k of win2) if (!relKeys.has(k)) extra++;
  for (const k of relKeys) if (!win2.has(k)) missing++;
  assertEq('W2_window_size', win2.size, 14);
  assertEq('W2_extra', extra, 0);
  assertEq('W2_missing', missing, 0);
  a3s.window = { size: win2.size, extra, missing };
}
// 予想 A3* 頂点: X = 8λ, X_i = 1 + 2j_i, j = perm(−2,−1,0,1)
function perms4(arr) {
  const out = [];
  const used = [false, false, false, false];
  const cur = [];
  (function rec() {
    if (cur.length === 4) { out.push(cur.slice()); return; }
    for (let i = 0; i < 4; i++) {
      if (used[i]) continue;
      if (i > 0 && !used[i - 1] && arr[i] === arr[i - 1]) continue;
      used[i] = true; cur.push(arr[i]);
      rec();
      cur.pop(); used[i] = false;
    }
  })();
  return out;
}
const a3sPredX = perms4([-2, -1, 0, 1]).map(j => j.map(t => 1 + 2 * t)); // 24個
// 平面判定ヘルパ (X: F[4] or int[4]→F化)
function toF(v) { return v.map(x => (x instanceof F ? x : fi(x))); }
function onPlanesA3(Xf, count) {
  let on = 0;
  for (const r of rel14W) {
    let dot = fi(0);
    for (let i = 0; i < 4; i++) dot = dot.add(Xf[i].mul(fi(r.W[i])));
    const c = dot.cmp(fi(r.R));
    if (c > 0) return { inside: false, on: -1 };
    if (c === 0) on++;
  }
  return { inside: true, on };
}
// W3: 予想24頂点は全平面内側かつ ≥3 平面上
{
  let ok = 0; const onDist = {};
  for (const X of a3sPredX) {
    const Xf = toF(X);
    chk('W3_sum_zero', X.reduce((s, x) => s + x, 0) === 0, X.join(','));
    const r = onPlanesA3(Xf);
    if (r.inside && r.on >= 3) ok++;
    onDist[r.on] = (onDist[r.on] || 0) + 1;
  }
  assertEq('W3_pred24_ok', ok, 24);
  a3s.pred24 = { ok, onDist };
}
// W4: 全平面列挙 C(14,3)+Σ=0 → 頂点集合 == 予想24
{
  const verts = new Map();
  const Hrow = [1, 1, 1, 1];
  for (let a = 0; a < 14; a++) for (let b = a + 1; b < 14; b++) for (let c = b + 1; c < 14; c++) {
    const M = [rel14W[a].W, rel14W[b].W, rel14W[c].W, Hrow];
    const rhs = [rel14W[a].R, rel14W[b].R, rel14W[c].R, 0];
    const sol = solveInt4(M, rhs);
    if (!sol) continue;
    const r = onPlanesA3(sol);
    if (!r.inside || r.on < 3) continue;
    verts.set(sol.map(x => x.key()).join(','), sol);
  }
  const predKeys = new Set(a3sPredX.map(X => toF(X).map(x => x.key()).join(',')));
  let extra = 0, missing = 0;
  for (const k of verts.keys()) if (!predKeys.has(k)) extra++;
  for (const k of predKeys) if (!verts.has(k)) missing++;
  assertEq('W4_vertex_count', verts.size, 24);
  assertEq('W4_extra', extra, 0);
  assertEq('W4_missing', missing, 0);
  a3s.enumeration = { subsets: 364, vertices: verts.size, extra, missing };
}
// W5: iso |λ|² = 5/16
{
  let ok = 0;
  for (const X of a3sPredX) {
    const n2 = X.reduce((s, x) => s + x * x, 0);
    // |λ|² = |X|²/64
    if (new F(n2, 64).eq(new F(5, 16))) ok++;
  }
  assertEq('W5_iso_5_16', ok, 24);
  a3s.iso = ok;
}
// W6: 各14平面は ≥3 頂点で active（facetであることの確認）
{
  const active = rel14W.map(() => 0);
  for (const X of a3sPredX) {
    const Xf = toF(X);
    for (let k = 0; k < rel14W.length; k++) {
      let dot = fi(0);
      for (let i = 0; i < 4; i++) dot = dot.add(Xf[i].mul(fi(rel14W[k].W[i])));
      if (dot.eq(fi(rel14W[k].R))) active[k]++;
    }
  }
  const minA = Math.min(...active);
  assertEq('W6_plane_active_min', minA >= 3 ? 1 : 0, 1);
  a3s.planeActive = { active, min: minA };
}

// ---------------- [m-family] 検証 ----------------
const MS = [4, 8, 12, 16, 20, 24, 28, 32];
// K2406 kit census rho2 (真座標・5/16+1/m²)
const CENSUS_RHO2 = { 4: [3, 8], 8: [21, 64], 12: [23, 72], 16: [81, 256], 20: [63, 200], 24: [181, 576], 28: [123, 392], 32: [321, 1024] };
const D4 = [1, 1, 1, 1];
const family = [];
for (const m of MS) {
  const rec = { m };
  // rel(Λ_m) = {±d} ∪ m·rel14 (整数ベクトル)
  const rel = [];
  rel.push(D4.slice()); rel.push(D4.map(x => -x));
  for (const r of rel14W) {
    // m·v: v = W/8 → m·v = m·W/8. 4|m ⟹ 整数
    const mv = r.W.map(x => (x * m) / 8);
    for (const x of mv) if (!Number.isInteger(x)) throw new Error('rel not int m=' + m);
    rel.push(mv);
  }
  // |w|²/2 (整数判定)
  const rhs = [];
  for (const w of rel) {
    const n2 = w.reduce((s, x) => s + x * x, 0);
    if (n2 % 2 !== 0) throw new Error('odd |w|² m=' + m);
    rhs.push(n2 / 2);
  }
  // V1: 16個
  {
    const keys = new Set(rel.map(w => w.join(',')));
    assertEq('V1_rel16_m' + m, keys.size, 16);
    rec.rel16 = keys.size;
  }
  // V2: Theorem A 4|m 閉形式との一致
  {
    const ta = new Set();
    const q = m / 4, h = m / 2;
    ta.add('1,1,1,1'); ta.add('-1,-1,-1,-1');
    for (let i = 0; i < 4; i++) for (const s of [1, -1]) {
      const v = [0, 0, 0, 0]; v[i] = s * m;
      for (let k = 0; k < 4; k++) v[k] -= s * q;
      ta.add(v.join(','));
    }
    for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) {
      const u = [h, h, h, h];
      u[a] -= m; u[b] -= m;
      ta.add(u.join(','));
      ta.add(u.map(x => -x).join(','));
    }
    const mine = new Set(rel.map(w => w.join(',')));
    let extra = 0, missing = 0;
    for (const k of ta) if (!mine.has(k)) extra++;
    for (const k of mine) if (!ta.has(k)) missing++;
    assertEq('V2_theoremA_m' + m + '_size', ta.size, 16);
    assertEq('V2_theoremA_m' + m + '_extra', extra, 0);
    assertEq('V2_theoremA_m' + m + '_missing', missing, 0);
    rec.theoremA = { size: ta.size, extra, missing };
  }
  // 予想頂点: y = mλ ± ½d, λ = X/8 → y_i = (m·X_i + 4ε)/8
  const pred = [];
  for (const X of a3sPredX) for (const e of [1, -1]) {
    pred.push(X.map(t => new F(m * t + 4 * e, 8)));
  }
  // 平面判定
  function onPlanes(yf) {
    let on = 0;
    for (let k = 0; k < rel.length; k++) {
      let dot = fi(0);
      for (let i = 0; i < 4; i++) dot = dot.add(yf[i].mul(fi(rel[k][i])));
      const c = dot.cmp(fi(rhs[k]));
      if (c > 0) return { inside: false, on: -1 };
      if (c === 0) on++;
    }
    return { inside: true, on };
  }
  // V3: 予想48頂点は内側かつ ≥4 平面上
  {
    let ok = 0; const onDist = {};
    for (const y of pred) {
      const r = onPlanes(y);
      if (r.inside && r.on >= 4) ok++;
      onDist[r.on] = (onDist[r.on] || 0) + 1;
    }
    assertEq('V3_pred48_m' + m, ok, 48);
    rec.pred48 = { ok, onDist };
  }
  // V4: 全平面列挙 C(16,4)=1820
  {
    const verts = new Map();
    for (let a = 0; a < 16; a++) for (let b = a + 1; b < 16; b++) for (let c = b + 1; c < 16; c++) for (let e = c + 1; e < 16; e++) {
      const M = [rel[a], rel[b], rel[c], rel[e]];
      const rr = [rhs[a], rhs[b], rhs[c], rhs[e]];
      const sol = solveInt4(M, rr);
      if (!sol) continue;
      const r = onPlanes(sol);
      if (!r.inside || r.on < 4) continue;
      verts.set(sol.map(x => x.key()).join(','), sol);
    }
    const predKeys = new Set(pred.map(y => y.map(x => x.key()).join(',')));
    let extra = 0, missing = 0;
    for (const k of verts.keys()) if (!predKeys.has(k)) extra++;
    for (const k of predKeys) if (!verts.has(k)) missing++;
    assertEq('V4_vertex_count_m' + m, verts.size, 48);
    assertEq('V4_extra_m' + m, extra, 0);
    assertEq('V4_missing_m' + m, missing, 0);
    rec.enumeration = { subsets: 1820, vertices: verts.size, extra, missing };
  }
  // V5: iso |y|² = 5m²/16 + 1
  {
    const target = new F(5 * m * m + 16, 16);
    let ok = 0;
    for (const y of pred) {
      const n2 = y.reduce((s, x) => s.add(x.mul(x)), fi(0));
      if (n2.eq(target)) ok++;
    }
    assertEq('V5_iso_m' + m, ok, 48);
    rec.iso = ok;
  }
  // V6: パターン 2y_i = (m/4±1) + (m/2)j_i, j = perm(−2,−1,0,1)
  {
    let ok = 0;
    for (const y of pred) {
      let matched = false;
      for (const e of [1, -1]) {
        const c = m / 4 + e, half = m / 2;
        const j = [];
        let good = true;
        for (let i = 0; i < 4; i++) {
          const t = y[i].mul(fi(2)).sub(fi(c)); // 2y_i − c
          if (t.d !== 1 || t.n % half !== 0) { good = false; break; }
          j.push(t.n / half);
        }
        if (!good) continue;
        j.sort((x, z) => x - z);
        if (j[0] === -2 && j[1] === -1 && j[2] === 0 && j[3] === 1) { matched = true; break; }
      }
      if (matched) ok++;
    }
    assertEq('V6_pattern_m' + m, ok, 48);
    rec.pattern = ok;
  }
  // V7: rho2 == census (5/16 + 1/m²)
  {
    const [cn, cd] = CENSUS_RHO2[m];
    const census = new F(cn, cd);
    const fromVert = new F(5 * m * m + 16, 16 * m * m); // (5m²/16+1)/m²
    chk('V7_rho2_m' + m, fromVert.eq(census), fromVert.key() + ' vs ' + census.key());
    rec.rho2 = { vertex: fromVert.key(), census: census.key() };
  }
  // V8: 各16平面は ≥4 頂点で active（facetであることの確認）
  {
    const active = rel.map(() => 0);
    for (const y of pred) {
      for (let k = 0; k < rel.length; k++) {
        let dot = fi(0);
        for (let i = 0; i < 4; i++) dot = dot.add(y[i].mul(fi(rel[k][i])));
        if (dot.eq(fi(rhs[k]))) active[k]++;
      }
    }
    const minA = Math.min(...active);
    assertEq('V8_plane_active_min_m' + m, minA >= 4 ? 1 : 0, 1);
    rec.planeActive = { min: minA, active };
  }
  family.push(rec);
}

// ---------------- 出力 ----------------
const log = {
  kit: 'diag-vertex-product-1740z-20261215',
  study: 'DIAG-VERTEX-PRODUCT',
  claim: '4|m: Voronoi vertices of L_m = {lambda +/- (1/m)u : lambda in Vert(V(A3*))} (48, iso-vertex); ambient 2y_i = (m/4 +/- 1) + (m/2)j_i, j = perm(-2,-1,0,1) = K2405 Theorem B pattern',
  a3s, family, checks, failures,
  ms: MS,
};
const json = JSON.stringify(log, null, 1) + '\n';
const outDir = path.join(OUTDIR, 'output');
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, 'vertexprod-log.json'), json);
const sha = crypto.createHash('sha256').update(json).digest('hex');
console.log('A3S rel14=' + a3s.rel14.count + ' window=' + a3s.window.size + ' pred24=' + a3s.pred24.ok + ' enum=' + a3s.enumeration.vertices + ' iso=' + a3s.iso);
for (const r of family) {
  console.log('m=' + r.m + ' rel16=' + r.rel16 + ' thA=' + r.theoremA.size + ' pred48=' + r.pred48.ok + ' enum=' + r.enumeration.vertices + ' iso=' + r.iso + ' pattern=' + r.pattern + ' rho2=' + r.rho2.vertex + '=' + r.rho2.census);
}
console.log('checks=' + checks + ' failures=' + failures.length);
if (failures.length > 0) { for (const f of failures) console.log('FAIL ' + f); process.exit(1); }
console.log('DIAGVERTPROD_OK checks=' + checks + ' failures=0');
console.log('JSON_SHA256 ' + sha);
console.log('JSON_BYTES ' + Buffer.byteLength(json, 'utf8'));
