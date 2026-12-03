#!/usr/bin/env node
'use strict';
// w85.js — 高速レーン w85: k=6 完結
//   (1) N_T1 の独立閉形式（E0: subset-partition identity）
//   (2) G_split(6,q) の明示閉形式（N_T1 を E0 で評価）
//   (3) quasipolynomiality（次数 3・周期 120 / N6PGL は周期 60）
//   (4) k=5 Burnside（独立実装）による K1556 定理W・系1 の全素数冪再検証
//   (5) k=7 類和 Burnside（独立実装）による K1555 全分裂則の全素数冪再検証 + w82 census 誤植発見
//   (6) E0 の k=7 適用: N_T1(7) の独立閉形式 + K1554/K1555 型別式の全素数冪検証
// 全計算 BigInt 有理数（Frac）で厳密。BFS 不使用（生成元問題の影響なし）。
//
// モード:
//   node w85.js levelA [QMAX]   恒等式群を全素数冪 q<=QMAX で検査（デフォルト 100000）
//   node w85.js fits  [QMAX]    quasipolynomial フィット（デフォルト 1000000 + 小標数延長）
//   node w85.js types q ...     指定 q の型別表（閉形式評価）
//   node w85.js census          w84 census 19 体（全数列挙）との全型一致検査
//   node w85.js k5    [QMAX]    k=5 Burnside で K1556 を全素数冪で再検証
//   node w85.js k7              k=7 類和 Burnside で K1555 を全素数冪で再検証（+ w82 誤植照合）
//   node w85.js k7types         E0(k=7): N_T1(7) 独立閉形式 + K1554/K1555 型別検証
//   node w85.js positivity      0 < G_split < N6PGL（奇素数冪 q>=9）の全称証明（臨界点解析）

const fs = require('fs');
const path = require('path');

// ---------- BigInt 有理数 [num, den], den>0, gcd=1 ----------
function gcdB(a, b) { if (a < 0n) a = -a; if (b < 0n) b = -b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fr(n, d) {
  if (d === undefined) d = 1n;
  n = BigInt(n); d = BigInt(d);
  if (d === 0n) throw new Error('fr: den 0');
  if (d < 0n) { n = -n; d = -d; }
  const g = gcdB(n, d);
  if (g === 0n) return [0n, 1n];
  return [n / g, d / g];
}
const ZERO = [0n, 1n], ONE = [1n, 1n], HALF = [1n, 2n];
function fadd(a, b) { return fr(a[0] * b[1] + b[0] * a[1], a[1] * b[1]); }
function fsub(a, b) { return fr(a[0] * b[1] - b[0] * a[1], a[1] * b[1]); }
function fmul(a, b) { return fr(a[0] * b[0], a[1] * b[1]); }
function fdiv(a, b) { if (b[0] === 0n) throw new Error('div0'); return fr(a[0] * b[1], a[1] * b[0]); }
function fisInt(a) { return a[1] === 1n; }
function feq(a, b) { return a[0] === b[0] && a[1] === b[1]; }
function fstr(a) { return a[1] === 1n ? a[0].toString() : a[0].toString() + '/' + a[1].toString(); }
function assertInt(a, what, ctx) { if (!fisInt(a)) throw new Error('NONINT ' + what + ' = ' + fstr(a) + ' @ ' + ctx); }
function assertNonneg(a, what, ctx) { assertInt(a, what, ctx); if (a[0] < 0n) throw new Error('NEG ' + what + ' @ ' + ctx); }
function Cbig(n, r) { n = BigInt(n); r = BigInt(r); if (r < 0n) return 0n; if (n < r) return 0n; let res = 1n; for (let i = 0n; i < r; i++) res = res * (n - i) / (i + 1n); return res; }

// ---------- 素数冪列挙 ----------
function sievePrimes(n) {
  const bs = new Uint8Array(n + 1); const ps = [];
  for (let i = 2; i <= n; i++) { if (!bs[i]) { ps.push(i); if (i * i <= n) for (let j = i * i; j <= n; j += i) bs[j] = 1; } }
  return ps;
}
function primePowers(QMAX) { // QMAX: number (安全に Number で表せる上限), 戻り値 {q:BigInt,p:BigInt,f}
  const out = [];
  const ps = sievePrimes(QMAX);
  for (const p of ps) {
    const P = BigInt(p);
    let q = P, f = 1;
    while (q <= BigInt(QMAX)) { out.push({ q, p: P, f }); q *= P; f++; }
  }
  out.sort((a, b) => (a.q < b.q ? -1 : a.q > b.q ? 1 : 0));
  return out;
}
function smallCharPowers() { // fits 用: 2^f<=2^40, 3^f<=3^20, 5^f<=5^30
  const out = [];
  for (const [P, F] of [[2n, 40], [3n, 20], [5n, 30]]) {
    let q = P;
    for (let f = 1; f <= F; f++) { out.push({ q, p: P, f }); q *= P; }
  }
  return out;
}

// ---------- k=6 型別閉形式 (K1557 §5 + K1553) + E0 + G_split ----------
function typeCounts(q, p, f) {
  const char = Number(p);
  const isOdd = (q % 2n) === 1n;
  const I = (d) => ((q - 1n) % BigInt(d)) === 0n;
  const J = (d) => ((q + 1n) % BigInt(d)) === 0n;
  const qm4 = q % 4n;
  const fEven = (f % 2) === 0;
  const ctx = 'q=' + q.toString();

  const N_D12sp = (char !== 2 && char !== 3 && char !== 5 && I(6)) ? ONE : ZERO;
  const N_D12ns = (char !== 2 && char !== 3 && char !== 5 && J(6)) ? ONE : ZERO;
  const N_S4 = (char !== 2 && char !== 5 && I(4)) ? ONE : ZERO;
  const N_S5 = (char === 5) ? ONE : ZERO;
  const N_C5 = (char !== 5 && I(5)) ? ONE : ZERO;

  // S3-regular 類 (K1553)
  const classes = [];
  if (char === 3) {
    classes.push({ label: '(1,2)', c2: 2, n: fsub(fr(q - 3n, 6n), N_S4) });
  } else if (char === 2) {
    if (I(3)) classes.push({ label: '(2,1)', c2: 1, n: fr(q - 4n, 6n) });
    if (J(3)) classes.push({ label: '(0,1)', c2: 1, n: fr(q - 2n, 6n) });
  } else {
    const cand = [];
    if (I(3)) { cand.push(['(2,2)', 2, 2, q - 7n]); cand.push(['(2,0)', 2, 0, q - 1n]); }
    if (J(3)) { cand.push(['(0,2)', 0, 2, q - 5n]); cand.push(['(0,0)', 0, 0, q + 1n]); }
    for (const [label, c3, c2, ff] of cand) {
      let n = fr(ff, 12n);
      if (N_D12sp === ONE || N_D12ns === ONE) {          // D12 吸収（D12 が存在するときのみ）
        const c3f = (N_D12sp === ONE) ? 2 : 0;
        const tau2 = (N_D12sp === ONE) ? (I(12) ? 2 : 0) : (J(12) ? 2 : 0);
        if (c3 === c3f && c2 === tau2) n = fsub(n, HALF);
      }
      if (N_S4 === ONE) {                                 // S4 吸収（S4 が存在するときのみ）
        const c3f = I(3) ? 2 : 0;
        const tau2 = I(8) ? 2 : 0;
        if (c3 === c3f && c2 === tau2) n = fsub(n, ONE);
      }
      if (char === 5) {                                   // S5 吸収（char 5 のみ）
        const c3f = fEven ? 2 : 0;
        const tau2 = fEven ? 2 : 0;
        if (c3 === c3f && c2 === tau2) n = fsub(n, HALF);
      }
      classes.push({ label, c2, n });
    }
  }
  for (const c of classes) assertNonneg(c.n, 'nExact' + c.label, ctx);
  const nExactAll = classes.reduce((s, c) => fadd(s, c.n), ZERO);
  const nExactS = classes.filter(c => c.c2 === 2).reduce((s, c) => fadd(s, c.n), ZERO);
  const nExactN = classes.filter(c => c.c2 === 0).reduce((s, c) => fadd(s, c.n), ZERO);

  let N_V4A = ZERO, N_V4B = ZERO, N_V4M = ZERO, N_C2s = ZERO, N_C2n = ZERO, N_C2u = ZERO;
  if (isOdd) {
    N_V4A = fsub(fsub(fsub((qm4 === 1n) ? fr(3n * (q - 5n) + 4n, 24n) : ZERO,
      fmul(N_S4, fr(1n + (I(8) ? 3n : 0n), 6n))),
      fmul(N_D12sp, I(12) ? ONE : ZERO)),
      fmul(N_S5, fr(fEven ? 20n : 5n, 30n)));
    N_V4B = fsub(fsub(fsub((qm4 === 1n) ? fr(q - 1n, 8n) : ZERO,
      fmul(N_S4, I(8) ? ZERO : HALF)),
      fmul(N_D12ns, J(12) ? ZERO : ONE)),
      fmul(N_S5, fEven ? ZERO : HALF));
    N_V4M = fsub(fsub((qm4 === 3n) ? fr(q - 3n, 4n) : ZERO,
      fmul(N_D12sp, I(12) ? ZERO : ONE)),
      fmul(N_D12ns, J(12) ? ONE : ZERO));
    N_C2s = fmul(fr(2n),
      fsub(fsub(fsub(fsub(fsub(fsub(fsub(fsub(
        fr((q - 3n) * (q + 1n), 96n),
        fmul(fr(3n, 4n), N_V4A)),
        fmul(fr(1n, 4n), N_V4B)),
        fmul(HALF, N_V4M)),
        fmul(HALF, nExactS)),
        fmul(N_D12sp, fr(4n + (I(12) ? 3n : 0n), 12n))),
        fmul(N_D12ns, fr(3n + (J(12) ? 3n : 0n), 12n))),
        fmul(N_S4, fr(3n + (I(8) ? 6n : 0n), 24n))),
        fmul(N_S5, fr(fEven ? 25n : 15n, 120n))));
    N_C2n = fmul(fr(2n),
      fsub(fsub(fsub(fsub(fsub(fsub(fsub(
        fr((q - 1n) * (q - 3n), 96n),
        fmul(HALF, N_V4B)),
        fmul(fr(1n, 4n), N_V4M)),
        fmul(HALF, nExactN)),
        fmul(N_D12sp, I(12) ? ZERO : fr(3n, 12n))),
        fmul(N_D12ns, fr(1n + (J(12) ? 0n : 3n), 12n))),
        fmul(N_S4, I(8) ? ZERO : fr(6n, 24n))),
        fmul(N_S5, fEven ? ZERO : fr(10n, 120n))));
  } else {
    N_C2u = fsub(fr(2n * Cbig(q / 2n, 3n), q), nExactAll);
  }
  for (const [nm, v] of [['N_V4A', N_V4A], ['N_V4B', N_V4B], ['N_V4M', N_V4M], ['N_C2s', N_C2s], ['N_C2n', N_C2n], ['N_C2u', N_C2u]])
    assertNonneg(v, nm, ctx);

  // E0: C(q+1,6) = |G| * ( N_T1 + sum_c N_c/|K_c| )  ⟹  N_T1 の独立閉形式
  const sumKC =
    fadd(fadd(fadd(fadd(
      fadd(fadd(fmul(N_C2s, HALF), fmul(N_C2n, HALF)), fmul(N_C2u, HALF)),
      fadd(fmul(N_C5, fr(1n, 5n)), fmul(nExactAll, fr(1n, 6n)))),
      fadd(fadd(fmul(N_V4A, fr(1n, 4n)), fmul(N_V4B, fr(1n, 4n))), fmul(N_V4M, fr(1n, 4n)))),
      fadd(fmul(N_D12sp, fr(1n, 12n)), fmul(N_D12ns, fr(1n, 12n)))),
      fadd(fmul(N_S4, fr(1n, 24n)), fmul(N_S5, fr(1n, 120n))));
  const N_T1 = fsub(fr((q - 2n) * (q - 3n) * (q - 4n), 720n), sumKC);
  assertNonneg(N_T1, 'N_T1(E0)', ctx);

  // G_split(6,q) 明示（分裂則 + E0 の N_T1）
  let Gsplit = ZERO;
  if (isOdd) {
    Gsplit = fadd(N_T1, N_C5);
    if (qm4 === 1n) Gsplit = fadd(Gsplit, fadd(N_C2s, N_V4A));
    else Gsplit = fadd(Gsplit, N_C2n);
    for (const c of classes) {
      const splits = (c.c2 === 2 && qm4 === 1n) || (c.c2 === 0 && qm4 === 3n);
      if (splits) Gsplit = fadd(Gsplit, c.n);
    }
    if (I(12) && char !== 2 && char !== 3 && char !== 5) Gsplit = fadd(Gsplit, ONE); // D12sp
    if (I(8) && char !== 2 && char !== 5) Gsplit = fadd(Gsplit, ONE);                 // S4
    if (char === 5 && fEven) Gsplit = fadd(Gsplit, ONE);                             // S5
  }

  return {
    char, isOdd, classes, nExactAll,
    N: { T1: N_T1, C2s: N_C2s, C2n: N_C2n, C2u: N_C2u, C5: N_C5, V4A: N_V4A, V4B: N_V4B, V4M: N_V4M, D12sp: N_D12sp, D12ns: N_D12ns, S4: N_S4, S5: N_S5 },
    Gsplit
  };
}

// ---------- 類和 Burnside（独立実装・BFS 不使用） ----------
function burnside(q, p, k) {
  const char = Number(p);
  const isOdd = (q % 2n) === 1n;
  const G = q * (q * q - 1n);
  let SPGL = fr(Cbig(q + 1n, k));
  let SPSL = SPGL;
  const add = (t) => { SPGL = fadd(SPGL, fr(t)); };
  const addSL = (t) => { SPSL = fadd(SPSL, fr(t)); };

  // unipotent（1 類・サイズ q^2-1・固定点 1 + q/p 個の p-cycle）
  let fixU = 0n;
  if (k === 6) { if (char === 2) fixU = Cbig(q / 2n, 3); else if (char === 3) fixU = Cbig(q / 3n, 2); else if (char === 5) fixU = q / 5n; }
  else { if (char === 2) fixU = Cbig(q / 2n, 2); else if (char === 5) fixU = q / 5n; }
  if (fixU > 0n) { const t = (q * q - 1n) * fixU; add(t); addSL(t); }

  // split semisimple（位数 d: 2 固定点 + (q-1)/d 個の d-cycle）
  const spD = isOdd ? (k === 6 ? [2, 3, 4, 5, 6] : [2, 3, 4, 5]) : (k === 6 ? [3, 5, 6] : [3, 5]);
  for (const d of spD) {
    if (((q - 1n) % BigInt(d)) !== 0n) continue;
    let fix;
    if (k === 6) fix = d === 2 ? Cbig((q - 1n) / 2n, 3) + Cbig((q - 1n) / 2n, 2)
      : d === 3 ? Cbig((q - 1n) / 3n, 2)
        : d === 4 ? (q - 1n) / 4n
          : d === 5 ? 2n * (q - 1n) / 5n
            : (q - 1n) / 6n;
    else fix = d === 2 ? 2n * Cbig((q - 1n) / 2n, 2)
      : d === 3 ? (q - 1n) / 3n
        : d === 4 ? 2n * (q - 1n) / 4n
          : (q - 1n) / 5n;
    const ncl = d === 2 ? 1n : BigInt([0, 0, 0, 1, 1, 2, 1][d]);   // phi(d)/2
    const clsz = d === 2 ? q * (q + 1n) / 2n : q * (q + 1n);
    const t = ncl * clsz * fix;
    add(t);
    if ((((q - 1n) / 2n) % BigInt(d)) === 0n) addSL(t);            // PSL 所属 ⟺ d | (q-1)/2
  }
  // nonsplit semisimple（固定点なし・(q+1)/d 個の d-cycle）
  const nsD = isOdd ? (k === 6 ? [2, 3, 6] : [5]) : (k === 6 ? [3, 6] : [5]);
  for (const d of nsD) {
    if (((q + 1n) % BigInt(d)) !== 0n) continue;
    let fix;
    if (k === 6) fix = d === 2 ? Cbig((q + 1n) / 2n, 3) : d === 3 ? Cbig((q + 1n) / 3n, 2) : (q + 1n) / 6n;
    else fix = (q + 1n) / 5n;
    const ncl = d === 2 ? 1n : BigInt([0, 0, 0, 1, 0, 2, 1][d]);
    const clsz = d === 2 ? q * (q - 1n) / 2n : q * (q - 1n);
    const t = ncl * clsz * fix;
    add(t);
    if ((((q + 1n) / 2n) % BigInt(d)) === 0n) addSL(t);            // PSL 所属 ⟺ d | (q+1)/2
  }
  const NPGL = fdiv(SPGL, fr(G));
  const NPSL = isOdd ? fmul(fr(2n), fdiv(SPSL, fr(G))) : NPGL;     // |PSL| = |PGL|/2 (q 奇)
  return [NPGL, NPSL];
}

// ---------- per-field 恒等式検査（k=6） ----------
function checkField(q, p, f) {
  const ctx = 'q=' + q.toString();
  const tc = typeCounts(q, p, f);
  const [NPGL, NPSL] = burnside(q, p, 6);
  assertInt(NPGL, 'N6PGL', ctx); assertNonneg(NPGL, 'N6PGL', ctx);
  assertInt(NPSL, 'N6PSL', ctx); assertNonneg(NPSL, 'N6PSL', ctx);
  if (!tc.isOdd && !feq(NPGL, NPSL)) throw new Error('char2 PGL!=PSL @ ' + ctx);

  const N = tc.N;
  const sumOthers =
    fadd(fadd(fadd(fadd(
      fadd(fadd(N.C2s, N.C2n), N.C2u),
      fadd(fadd(N.C5, N.V4A), fadd(N.V4B, N.V4M))),
      fadd(N.D12sp, N.D12ns)),
      fadd(N.S4, N.S5)),
      tc.nExactAll);
  const NT1res = fsub(NPGL, sumOthers);
  assertNonneg(NT1res, 'N_T1(residual)', ctx);
  if (!feq(NT1res, N.T1)) throw new Error('E0 vs Burnside residual mismatch @ ' + ctx + ': ' + fstr(N.T1) + ' vs ' + fstr(NT1res));
  const typeSum = fadd(sumOthers, N.T1);
  if (!feq(typeSum, NPGL)) throw new Error('type-sum != N6PGL @ ' + ctx);
  if (!feq(tc.Gsplit, fsub(NPSL, NPGL))) throw new Error('G_split explicit != Burnside diff @ ' + ctx);
  return { q, p, f, tc, NPGL, NPSL };
}

// ---------- 3次多項式フィット（厳密有理数） ----------
function solveLinear(A, b) { // n x n Frac system
  const n = A.length;
  const M = A.map((row, i) => row.slice().concat([b[i]]));
  for (let col = 0; col < n; col++) {
    let piv = -1;
    for (let r = col; r < n; r++) if (M[r][col][0] !== 0n) { piv = r; break; }
    if (piv < 0) throw new Error('singular fit');
    [M[col], M[piv]] = [M[piv], M[col]];
    for (let r = 0; r < n; r++) {
      if (r === col) continue;
      if (M[r][col][0] === 0n) continue;
      const fac = fdiv(M[r][col], M[col][col]);
      for (let c = col; c <= n; c++) M[r][c] = fsub(M[r][c], fmul(fac, M[col][c]));
    }
  }
  return M.map((row, i) => fdiv(row[n], row[i]));
}
function fitCubic(pts) { // pts: [{x:BigInt,y:BigInt}] 最初の 4 点で 3 次フィット
  const A = [], b = [];
  for (let i = 0; i < 4; i++) {
    const x = pts[i].x;
    A.push([fr(1n), fr(x), fr(x * x), fr(x * x * x)]);
    b.push(fr(pts[i].y));
  }
  return solveLinear(A, b);
}
function evalPoly(c, x) { x = BigInt(x); let r = c[3]; for (let i = 2; i >= 0; i--) r = fadd(fmul(r, fr(x)), c[i]); return r; }
function polyKey(c) { return c.map(fstr).join('|'); }

// ---------- 臨界点解析による 3 次式正值の全称証明（positivity） ----------
function isqrtB(n) { if (n < 0n) throw new Error('isqrt neg'); if (n < 2n) return n; let x = n, y = (x + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function evalPolyF(c, x) { let r = c[c.length - 1]; for (let i = c.length - 2; i >= 0; i--) r = fadd(fmul(r, x), c[i]); return r; } // Frac 係数, Frac 評価点
function dpolyF(c, x) { // p'(x) at Frac x
  const n = c.length - 1; let r = ZERO;
  for (let i = n; i >= 1; i--) r = fadd(fmul(r, x), fr(BigInt(i) * c[i][0], c[i][1]));
  return r;
}
// p: Frac 係数（低次から）, Q0: BigInt。実 q >= Q0 で p(q) > 0 を認証付きで証明。
// 戻り値: { method, detail }。証明不能なら throw。
function certifyPositive(p, Q0, name, ctx) {
  while (p.length > 1 && p[p.length - 1][0] === 0n) p = p.slice(0, -1); // 高次の 0 を除去
  if (p.length === 1) { if (p[0][0] <= 0n) throw new Error('CONST<=0 ' + name + ' @ ' + ctx); return { method: 'const>0', detail: fstr(p[0]) }; }
  const a = p[p.length - 1];
  if (a[0] < 0n) throw new Error('LEADING<0 ' + name + ' @ ' + ctx);
  const q0v = evalPolyF(p, fr(Q0));
  if (q0v[0] <= 0n) throw new Error('p(Q0)<=0 ' + name + ' @ ' + ctx + ' (Q0=' + Q0 + ', p(Q0)=' + fstr(q0v) + ')');
  if (p.length === 2) return { method: 'linear-increasing', detail: 'p(Q0)=' + fstr(q0v) }; // a>0 で増加
  if (p.length === 3) { // 2 次: 頂点は有理点 q* = -b/(2a)
    const aa = p[2], bb = p[1];
    const qs = fdiv(fmul(fr(-1n), bb), fmul(fr(2n), aa));
    if (qs[0] >= Q0 * qs[1]) { // q* >= Q0（分母正）
      const v = evalPolyF(p, qs);
      if (v[0] <= 0n) throw new Error('VERTEX<=0 ' + name + ' @ ' + ctx + ' (q*=' + fstr(qs) + ', p=' + fstr(v) + ')');
      return { method: 'vertex', detail: 'q*=' + fstr(qs) + ' p(q*)=' + fstr(v) };
    }
    return { method: 'quadratic-monotone', detail: 'p(Q0)=' + fstr(q0v) };
  }
  // 3 次: p = a q^3 + b q^2 + c q + d, a > 0
  const aa = p[3], bb = p[2], cc = p[1];
  const disc = fsub(fmul(bb, bb), fmul(fr(3n), fmul(aa, cc))); // b^2 - 3ac
  if (disc[0] <= 0n) return { method: 'cubic-monotone', detail: 'p(Q0)=' + fstr(q0v) }; // p' >= 0 全域
  // q2 = (-b + sqrt(disc)) / (3a): 局所最小点
  const threeA = fmul(fr(3n), aa);
  // q2 <= Q0 ⟺ sqrt(disc) <= 3aQ0 + b（両辺正）⟺ disc <= (3aQ0+b)^2
  const rhs = fadd(fmul(threeA, fr(Q0)), bb);
  if (rhs[0] > 0n) {
    const rhs2 = fmul(rhs, rhs);
    if (feq(disc, rhs2)) { /* q2 == Q0: p(Q0) > 0 済み */ return { method: 'critical-at-Q0', detail: 'p(Q0)=' + fstr(q0v) }; }
    if (disc[0] >= 0n && fsub(disc, rhs2)[0] < 0n) return { method: 'cubic-increasing-from-Q0', detail: 'p(Q0)=' + fstr(q0v) };
  }
  // q2 > Q0: p(q2) > 0 を認証。disc = u/v (v>0) → sqrt(disc) = sqrt(u v)/v
  let u = disc[0], v = disc[1];
  if (u <= 0n) throw new Error('disc<=0 inconsistent @ ' + ctx);
  const uv = u * v;
  const n0 = isqrtB(uv);
  if (n0 * n0 === uv) { // √disc 有理 → q2 厳密
    const q2 = fdiv(fadd(fmul(fr(-1n), bb), fr(n0, v)), threeA);
    const pv = evalPolyF(p, q2);
    if (pv[0] <= 0n) throw new Error('CRITICAL<=0 ' + name + ' @ ' + ctx + ' (q2=' + fstr(q2) + ', p(q2)=' + fstr(pv) + ')');
    return { method: 'critical-exact', detail: 'q2=' + fstr(q2) + ' p(q2)=' + fstr(pv) };
  }
  // 括る: k 桁拡大で幅 1/(3 a v 10^k) の有理括弧 [L, R)
  for (const k of [0, 2, 4, 8, 16, 32, 64]) {
    const scale = 10n ** BigInt(k);
    const m = uv * scale * scale;
    const n = isqrtB(m);
    const L = fdiv(fadd(fmul(fr(-1n, 1n), fmul(bb, fr(v * scale, 1n))), fr(n, 1n)), fmul(threeA, fr(v * scale, 1n)));
    const R = fdiv(fadd(fmul(fr(-1n, 1n), fmul(bb, fr(v * scale, 1n))), fr(n + 1n, 1n)), fmul(threeA, fr(v * scale, 1n)));
    // 下界: p(q2) >= p(R) - p'(R) * w,  w = R - L = 1/(3 a v 10^k)
    const pR = evalPolyF(p, R);
    const dpR = dpolyF(p, R);
    const w = fdiv(ONE, fmul(threeA, fr(v * scale, 1n)));
    const lower = fsub(pR, fmul(dpR, w));
    if (lower[0] > 0n) return { method: 'critical-bracket(k=' + k + ')', detail: 'q2 in [' + fstr(L) + ',' + fstr(R) + ') lower=' + fstr(lower) };
  }
  throw new Error('BRACKET-EXHAUSTED ' + name + ' @ ' + ctx);
}

// ---------- w84 census 表（全数列挙回・README 転写） ----------
const CENSUS = {
  5: { NPGL: 1, NPSL: 1, S5: 1 },
  7: { NPGL: 1, NPSL: 1, D12sp: 1 },
  8: { NPGL: 1, NPSL: 1, 'S3(0,1)': 1 },
  9: { NPGL: 2, NPSL: 3, S4: 1, V4B: 1 },
  11: { NPGL: 4, NPSL: 6, V4M: 1, C5: 1, D12ns: 1, 'S3(0,0)': 1 },
  13: { NPGL: 5, NPSL: 7, C2s: 1, V4B: 1, C2n: 1, D12sp: 1, S4: 1 },
  16: { NPGL: 8, NPSL: 8, C2u: 5, C5: 1, 'S3(2,1)': 2 },
  17: { NPGL: 10, NPSL: 15, C2s: 2, T1: 1, C2n: 2, D12ns: 1, V4A: 1, V4B: 1, S4: 1, 'S3(0,0)': 1 },
  19: { NPGL: 13, NPSL: 19, C2n: 3, T1: 2, C2s: 2, V4M: 3, D12sp: 1, 'S3(2,2)': 1, 'S3(2,0)': 1 },
  23: { NPGL: 22, NPSL: 34, T1: 5, C2n: 5, C2s: 4, V4M: 4, D12ns: 1, 'S3(0,2)': 1, 'S3(0,0)': 2 },
  25: { NPGL: 28, NPSL: 45, T1: 7, V4A: 2, C2n: 6, C2s: 6, V4B: 3, S5: 1, 'S3(2,2)': 1, 'S3(2,0)': 2 },
  27: { NPGL: 34, NPSL: 54, T1: 10, C2n: 10, C2s: 4, V4M: 6, 'S3(1,2)': 4 },
  29: { NPGL: 42, NPSL: 68, C2s: 8, T1: 13, C2n: 11, V4A: 3, V4B: 2, S4: 1, D12ns: 1, 'S3(0,2)': 2, 'S3(0,0)': 1 },
  31: { NPGL: 51, NPSL: 83, C2s: 10, T1: 17, C2n: 12, V4M: 6, C5: 1, D12sp: 1, 'S3(2,2)': 2, 'S3(2,0)': 2 },
  32: { NPGL: 53, NPSL: 53, C2u: 30, T1: 18, 'S3(0,1)': 5 },
  37: { NPGL: 83, NPSL: 140, C2s: 17, T1: 34, C2n: 19, V4A: 3, V4B: 4, D12sp: 1, S4: 1, 'S3(2,2)': 2, 'S3(2,0)': 2 },
  41: { NPGL: 112, NPSL: 192, C2s: 22, T1: 50, S4: 1, C2n: 24, V4A: 4, V4B: 4, D12ns: 1, C5: 1, 'S3(0,2)': 2, 'S3(0,0)': 3 },
  43: { NPGL: 127, NPSL: 217, C2s: 24, T1: 60, C2n: 27, V4M: 9, D12sp: 1, 'S3(2,2)': 3, 'S3(2,0)': 3 },
  47: { NPGL: 164, NPSL: 284, C2s: 30, T1: 83, C2n: 33, V4M: 10, D12ns: 1, 'S3(0,2)': 3, 'S3(0,0)': 4 },
  // q=49: w74/w75 全数 census（軌道レベル）から集計・分裂計 139 が各型値を固定:
  //   stab1=96 (T1)・stab2=71 (C2s+C2n)・stab4=10 (V4A+V4B)・stab6=6 (S3類)・stab12=1・stab24=1、
  //   split=139 = 96+C2s+V4A+S3(2,2)+1+1 が C2s=35・V4A=4・S3(2,2)=2 を独立に確定
  49: { NPGL: 185, NPSL: 324, T1: 96, C2s: 35, C2n: 36, V4A: 4, V4B: 6, D12sp: 1, S4: 1, 'S3(2,2)': 2, 'S3(2,0)': 4 },
};

// ---------- モード実装 ----------
// k=7 類和 Burnside（独立実装）: q, char から N7PGL/N7PSL を返す
function k7FieldCounts(q, char) {
  const isOdd = (q % 2n) === 1n;
  const G = q * (q * q - 1n);
  let SPGL = fr(Cbig(q + 1n, 7n));
  let SPSL = SPGL;
  const add = (t) => { SPGL = fadd(SPGL, fr(t)); };
  const addSL = (t) => { SPSL = fadd(SPSL, fr(t)); };
  let fixU = 0n;
  if (char === 2) fixU = Cbig(q / 2n, 3n); else if (char === 3) fixU = Cbig(q / 3n, 2n); else if (char === 7) fixU = q / 7n;
  if (fixU > 0n) { const t = (q * q - 1n) * fixU; add(t); addSL(t); }
  const spFix = { 2: () => 2n * Cbig((q - 1n) / 2n, 3n), 3: () => 2n * Cbig((q - 1n) / 3n, 2n), 5: () => (q - 1n) / 5n, 6: () => (q - 1n) / 3n, 7: () => (q - 1n) / 7n };
  for (const d of [2, 3, 5, 6, 7]) {
    if (((q - 1n) % BigInt(d)) !== 0n) continue;
    const fix = spFix[d]();
    const ncl = d === 2 ? 1n : BigInt([0, 0, 0, 1, 1, 2, 1, 3][d]);   // phi(d)/2
    const clsz = d === 2 ? q * (q + 1n) / 2n : q * (q + 1n);
    const t = ncl * clsz * fix;
    add(t);
    if ((((q - 1n) / 2n) % BigInt(d)) === 0n) addSL(t);
  }
  if (((q + 1n) % 7n) === 0n) {
    const t = 3n * q * (q - 1n) * ((q + 1n) / 7n);   // phi(7)/2 = 3
    add(t);
    if ((((q + 1n) / 2n) % 7n) === 0n) addSL(t);
  }
  const NPGL = fdiv(SPGL, fr(G));
  const NPSL = isOdd ? fmul(fr(2n), fdiv(SPSL, fr(G))) : NPGL;
  return { NPGL, NPSL };
}

function modeK7(outFile) {
  // k=7 類和 Burnside（独立実装）による K1555 の再検証:
  //   q≡1(4) ⟹ N7PSL = 2·N7PGL（全軌道分裂）・q≡3(4) では全分裂でない
  //   （N7PSL < 2·N7PGL）・char 2 では PGL=PSL・w82 出版 census 値との一致。
  // k=7 の類固定点数: unipotent は char 2: C(q/2,3)〔1+2·3〕・char 3: C(q/3,2)〔1+3·2〕・
  //   char 7: q/7〔7=7·1〕・char 5 は解なし。split d は a+d·b=7 (a<=2):
  //   d=2: (1,3) → 2C((q-1)/2,3)・d=3: (1,2) → 2C((q-1)/3,2)・d=4: なし・
  //   d=5: (2,1) → (q-1)/5・d=6: (1,1) → (q-1)/3・d=7: (0,1) → (q-1)/7。
  // nonsplit は固定点なしで d·b=7 → d=7 のみ: (q+1)/7。
  const lines = ['w85 k7: independent class-sum Burnside (k=7) re-verification of K1555 (q=1 mod 4 full split)', ''];
  const fields = primePowers(1000000);
  let n = 0, nFull = 0, nPartial = 0;
  for (const F of fields) {
    const q = F.q, char = Number(F.p);
    const isOdd = (q % 2n) === 1n;
    const { NPGL, NPSL } = k7FieldCounts(q, char);
    assertInt(NPGL, 'N7PGL', 'q=' + q); assertNonneg(NPGL, 'N7PGL', 'q=' + q);
    assertInt(NPSL, 'N7PSL', 'q=' + q); assertNonneg(NPSL, 'N7PSL', 'q=' + q);
    if (!isOdd) { if (!feq(NPSL, NPGL)) throw new Error('char2 PGL!=PSL @ q=' + q); }
    else if (q % 4n === 1n) {
      if (!feq(NPSL, fmul(fr(2n), NPGL))) throw new Error('K1555 full-split fail at q=' + q);
      nFull++;
    } else {
      if (NPGL[0] > 0n) {
        if (feq(NPSL, fmul(fr(2n), NPGL))) throw new Error('unexpected full split at q=' + q + ' (q=3 mod 4, N>0)');
        if (NPSL[0] >= 2n * NPGL[0]) throw new Error('N7PSL >= 2N7PGL at q=' + q);
      }
      nPartial++;
    }
    n++;
  }
  lines.push('fields: ' + n + ' (all prime powers q <= 1000000), full split at q=1 mod 4: ' + nFull + ', partial at q=3 mod 4: ' + nPartial + ', char 2: PGL=PSL');
  // w82 出版 census 値（A extended・README 転写）との照合。
  // ERRATUM: w82 README/log 本文の 127 は「46165」だが転写誤り。repo の levelA_101_128.json
  // （w82.js 自身の出力）は 46479 で、本 w85 類和実装および bf_k7.js による全 2,048,256 元の
  // 直接列挙（PSL 判定は det 平方）も 46479→92327 を与える。N7PSL 側は 92327 で不変。
  const PUB = { 7: [1, 1], 8: [1, 1], 9: [1, 2], 11: [2, 2], 13: [5, 10], 16: [10, 10], 17: [10, 20], 19: [18, 26], 23: [36, 57], 25: [54, 108], 27: [73, 124], 29: [97, 194], 31: [132, 233], 32: [148, 148], 37: [276, 552], 41: [421, 842], 43: [519, 974], 47: [748, 1419], 49: [897, 1794], 53: [1240, 2480], 59: [1944, 3762], 97: [15351, 30702], 113: [28767, 57534], 121: [38112, 76224], 125: [43537, 87074], 127: [46479, 92327], 128: [47988, 47988] };
  for (const [qs, [a, b]] of Object.entries(PUB)) {
    const q = BigInt(qs);
    let p = q, f = 1;
    for (let d = 2n; d * d <= q; d++) { if (q % d === 0n) { p = d; break; } }
    if (p !== q) { let qq = q; while (qq % p === 0n) { qq /= p; f++; } f--; }
    const char = Number(p);
    const { NPGL, NPSL } = k7FieldCounts(q, char);
    if (NPGL[0] !== BigInt(a) || NPSL[0] !== BigInt(b)) throw new Error('w82 published value mismatch q=' + qs + ': got ' + fstr(NPGL) + '->' + fstr(NPSL) + ' expect ' + a + '->' + b);
  }
  lines.push('published census values (27 bodies from w82, with q=127 PGL corrected 46165->46479 per levelA JSON + bf_k7.js full enumeration): all match');
  lines.push('PASS: K1555 q=1 mod 4 full split (N7PSL = 2 N7PGL) + q=3 mod 4 partial + char-2 PGL=PSL hold on every field');
  const txt = lines.join('\n') + '\n';
  fs.writeFileSync(outFile, txt);
  console.log(txt);
}

function modeK7types(outFile) {
  // E0-k7: N_T1(7) の独立閉形式（E0: subset-partition 恒等式の k=7 適用）+
  // K1554 型別閉形式・K1555 型別分裂条件の全素数冪検証（独立類和との照合）。
  // E0: C(q+1,7) = |PGL|·(N_T1 + Σ_{c≠T1} N_c/|K_c|)
  //   → N_T1 = C(q+1,7)/|PGL| − Σ_{c≠T1} N_c/|K_c|（残差 N₇−Σ を経由しない独立形）。
  // K1554 型別式: N_D14=[7|q²−1∧char≠7], N_D5=[5|q−1], N_C6=[6|q−1]−[char7],
  //   N_C3=[3|q−1](q−4−3[6|q−1])/6, N_S3=[char3](q−3)/6, N_F42=[char7],
  //   N_C2(奇q)=2C((q−1)/2,3)/(q−1)−([6|q−1]−[char7])/3−[5|q−1]−[7|q²−1,≠7]−[char3](q−3)/6−[char7]/3,
  //   N_C2(char2)=2C(q/2,3)/q−[5|q−1]−[7|q²−1]。
  // K1555 分裂条件: T1/C3 常に分裂、C2/D5/D14/S3 は q≡1(4)、C6/F42 は 12|q−1、char2 は無分裂。
  const lines = ['w85 k7types: E0(k=7) independent closed form for N_T1(7) + per-type verification of K1554/K1555', ''];
  const fields = primePowers(1000000);
  const KK = { C2: 2n, C3: 3n, C6: 6n, S3: 6n, D5: 10n, D14: 14n, F42: 42n };
  let n = 0, nT1pos = 0, nT1zero = 0, maxT1 = 0n, maxT1q = 0n;
  const firstT1 = []; const zeroBodies = [];
  for (const F of fields) {
    const q = F.q, char = Number(F.p);
    const isOdd = (q % 2n) === 1n;
    const I = (b) => (b ? 1n : 0n);
    const d7sq = ((q * q - 1n) % 7n === 0n) && char !== 7;
    const nD14 = fr(I(d7sq));
    const nD5 = fr(I((q - 1n) % 5n === 0n));
    const nC6 = fr(I((q - 1n) % 6n === 0n) - I(char === 7));
    const nC3 = fmul(fr(I((q - 1n) % 3n === 0n)), fdiv(fr(q - 4n - 3n * I((q - 1n) % 6n === 0n)), fr(6n)));
    const nS3 = fmul(fr(I(char === 3)), fdiv(fr(q - 3n), fr(6n)));
    const nF42 = fr(I(char === 7));
    let nC2;
    if (isOdd) {
      nC2 = fdiv(fmul(fr(2n), fr(Cbig((q - 1n) / 2n, 3n))), fr(q - 1n));
      nC2 = fsub(nC2, fdiv(fr(I((q - 1n) % 6n === 0n) - I(char === 7)), fr(3n)));
      nC2 = fsub(nC2, fr(I((q - 1n) % 5n === 0n)));
      nC2 = fsub(nC2, fr(I(d7sq)));
      nC2 = fsub(nC2, fmul(fr(I(char === 3)), fdiv(fr(q - 3n), fr(6n))));
      nC2 = fsub(nC2, fdiv(fr(I(char === 7)), fr(3n)));
    } else {
      nC2 = fdiv(fmul(fr(2n), fr(Cbig(q / 2n, 3n))), fr(q));
      nC2 = fsub(nC2, fr(I((q - 1n) % 5n === 0n)));
      nC2 = fsub(nC2, fr(I((q * q - 1n) % 7n === 0n)));
    }
    const types = { C2: nC2, C3: nC3, C6: nC6, S3: nS3, D5: nD5, D14: nD14, F42: nF42 };
    for (const [c, v] of Object.entries(types)) {
      assertInt(v, 'N_' + c + '(7)', 'q=' + q); assertNonneg(v, 'N_' + c + '(7)', 'q=' + q);
    }
    // E0 による N_T1(7) の独立閉形式
    let sumK = fr(0n);
    for (const [c, v] of Object.entries(types)) sumK = fadd(sumK, fdiv(v, fr(KK[c])));
    const G = q * (q * q - 1n);
    const t1 = fsub(fdiv(fr(Cbig(q + 1n, 7n)), fr(G)), sumK);
    assertInt(t1, 'N_T1(7) via E0', 'q=' + q); assertNonneg(t1, 'N_T1(7) via E0', 'q=' + q);
    // 型和 = N7PGL（独立類和 Burnside との照合）
    const { NPGL, NPSL } = k7FieldCounts(q, char);
    let tsum = t1;
    for (const v of Object.values(types)) tsum = fadd(tsum, v);
    if (!feq(tsum, NPGL)) throw new Error('type-sum != N7PGL at q=' + q + ': ' + fstr(tsum) + ' vs ' + fstr(NPGL));
    // PSL 型別分裂（K1555 条件）の予測が独立類和 N7PSL と一致
    let npslPred;
    if (!isOdd) {
      npslPred = tsum;
    } else {
      const qm4 = q % 4n === 1n;
      const c12 = (q - 1n) % 12n === 0n;
      const split = { C2: qm4, C3: true, C6: c12, S3: qm4, D5: qm4, D14: qm4, F42: c12 };
      let s = fmul(fr(2n), t1);
      for (const [c, v] of Object.entries(types)) s = fadd(s, fmul(split[c] ? fr(2n) : fr(1n), v));
      npslPred = s;
    }
    if (!feq(npslPred, NPSL)) throw new Error('PSL per-type prediction != N7PSL at q=' + q + ': ' + fstr(npslPred) + ' vs ' + fstr(NPSL));
    if (t1[0] > 0n) { nT1pos++; if (firstT1.length < 8) firstT1.push('q=' + q + ': ' + fstr(t1)); if (t1[0] > maxT1) { maxT1 = t1[0]; maxT1q = q; } }
    else { nT1zero++; zeroBodies.push(q); }
    n++;
  }
  lines.push('fields: ' + n + ' (all prime powers q <= 1000000)');
  lines.push('N_T1(7) via E0: positive at ' + nT1pos + ' bodies, zero at ' + nT1zero + ' (q=' + zeroBodies.join(',') + '); max in range: ' + maxT1 + ' at q=' + maxT1q);
  lines.push('first values: ' + firstT1.join(', '));
  // w82 全数 census 14 体（q=7..32）との型別照合（w82_census.json closedForm より転写）
  const CEN = {
    7: { D14: 0, D5: 0, C6: 0, C3: 0, S3: 0, F42: 1, C2: 0, T1: 0 },
    8: { D14: 1, D5: 0, C6: 0, C3: 0, S3: 0, F42: 0, C2: 0, T1: 0 },
    9: { D14: 0, D5: 0, C6: 0, C3: 0, S3: 1, F42: 0, C2: 0, T1: 0 },
    11: { D14: 0, D5: 1, C6: 0, C3: 0, S3: 0, F42: 0, C2: 1, T1: 0 },
    13: { D14: 1, D5: 0, C6: 1, C3: 1, S3: 0, F42: 0, C2: 2, T1: 0 },
    16: { D14: 0, D5: 1, C6: 0, C3: 2, S3: 0, F42: 0, C2: 6, T1: 1 },
    17: { D14: 0, D5: 0, C6: 0, C3: 0, S3: 0, F42: 0, C2: 7, T1: 3 },
    19: { D14: 0, D5: 0, C6: 1, C3: 2, S3: 0, F42: 0, C2: 9, T1: 6 },
    23: { D14: 0, D5: 0, C6: 0, C3: 0, S3: 0, F42: 0, C2: 15, T1: 21 },
    25: { D14: 0, D5: 0, C6: 1, C3: 3, S3: 0, F42: 0, C2: 18, T1: 32 },
    27: { D14: 1, D5: 0, C6: 0, C3: 0, S3: 4, F42: 0, C2: 17, T1: 51 },
    29: { D14: 1, D5: 0, C6: 0, C3: 0, S3: 0, F42: 0, C2: 25, T1: 71 },
    31: { D14: 0, D5: 1, C6: 1, C3: 4, S3: 0, F42: 0, C2: 29, T1: 97 },
    32: { D14: 0, D5: 0, C6: 0, C3: 0, S3: 0, F42: 0, C2: 35, T1: 113 },
  };
  for (const [qs, exp] of Object.entries(CEN)) {
    const q = BigInt(qs);
    let p = q; for (let d = 2n; d * d <= q; d++) { if (q % d === 0n) { p = d; break; } }
    const char = Number(p);
    const isOdd = (q % 2n) === 1n;
    const I = (b) => (b ? 1n : 0n);
    const d7sq = ((q * q - 1n) % 7n === 0n) && char !== 7;
    const types = {
      D14: fr(I(d7sq)), D5: fr(I((q - 1n) % 5n === 0n)),
      C6: fr(I((q - 1n) % 6n === 0n) - I(char === 7)),
      C3: fmul(fr(I((q - 1n) % 3n === 0n)), fdiv(fr(q - 4n - 3n * I((q - 1n) % 6n === 0n)), fr(6n))),
      S3: fmul(fr(I(char === 3)), fdiv(fr(q - 3n), fr(6n))),
      F42: fr(I(char === 7)),
    };
    let nC2;
    if (isOdd) {
      nC2 = fdiv(fmul(fr(2n), fr(Cbig((q - 1n) / 2n, 3n))), fr(q - 1n));
      nC2 = fsub(nC2, fdiv(fr(I((q - 1n) % 6n === 0n) - I(char === 7)), fr(3n)));
      nC2 = fsub(nC2, fr(I((q - 1n) % 5n === 0n)));
      nC2 = fsub(nC2, fr(I(d7sq)));
      nC2 = fsub(nC2, fmul(fr(I(char === 3)), fdiv(fr(q - 3n), fr(6n))));
      nC2 = fsub(nC2, fdiv(fr(I(char === 7)), fr(3n)));
    } else {
      nC2 = fdiv(fmul(fr(2n), fr(Cbig(q / 2n, 3n))), fr(q));
      nC2 = fsub(nC2, fr(I((q - 1n) % 5n === 0n)));
      nC2 = fsub(nC2, fr(I((q * q - 1n) % 7n === 0n)));
    }
    types.C2 = nC2;
    let sumK = fr(0n);
    for (const [c, v] of Object.entries(types)) sumK = fadd(sumK, fdiv(v, fr(KK[c])));
    const G = q * (q * q - 1n);
    const t1 = fsub(fdiv(fr(Cbig(q + 1n, 7n)), fr(G)), sumK);
    types.T1 = t1;
    for (const [c, v] of Object.entries(types)) {
      if (v[0] !== BigInt(exp[c])) throw new Error('census per-type mismatch q=' + qs + ' type ' + c + ': got ' + fstr(v) + ' expect ' + exp[c]);
    }
  }
  lines.push('w82 full census 14 bodies (q=7..32): all 8 types (T1 via E0 included) match');
  lines.push('PASS: E0(k=7) N_T1 independent closed form integral+nonneg everywhere; type-sum = N7PGL and per-type PSL split prediction = N7PSL on every field');
  const txt = lines.join('\n') + '\n';
  fs.writeFileSync(outFile, txt);
  console.log(txt);
}

function modePositivity(outFile) {
  // 系（全称化）: 全ての奇素数冪 q >= 9 で 0 < G_split(6,q) < N6PGL(6,q)。
  // 根拠: (i) 型目録・分裂則・全型閉形式（K1557/K1553, 全称）+ E0（本項, 全称）より
  //   G_split と h := N6PGL - G_split（非分裂軌道数）は剰余類別に q の 3 次式。
  //   char∉{2,3,5} は q mod 120（32 類）で全条件が決まり、char 3 は f mod 4、
  //   char 5 は f mod 2 で決まる（proof.md 定理Q・系P1）。
  // (ii) 各類の明示 3 次式を 4 点で決定し、走査した全類点で再照合、
  // (iii) 臨界点解析（有理数認証付き）で q >= Q0 の正值を全称証明する。
  const lines = ['w85 positivity: universal proof of 0 < G_split(6,q) < N6PGL(6,q) for all odd prime powers q >= 9', ''];
  const fields = primePowers(1000000).concat(smallCharPowers());
  const seen = new Set(); const recs = [];
  for (const F of fields) {
    if (seen.has(F.q.toString())) continue; seen.add(F.q.toString());
    const r = checkField(F.q, F.p, F.f); // 恒等式も再検査
    recs.push({ q: F.q, p: Number(F.p), f: F.f, Gs: r.tc.Gsplit[0], NP: r.NPGL[0], odd: r.tc.isOdd });
  }
  const groups = []; // { label, pts: [{x,yGs,yH}], Q0 }
  // (A) char ∉ {2,3,5}: q mod 120
  const byR = new Map();
  for (const r of recs) { if ([2,3,5].includes(r.p)) continue; const k = (r.q % 120n).toString(); if (!byR.has(k)) byR.set(k, []); byR.get(k).push(r); }
  for (const [k, arr] of byR) {
    arr.sort((a, b) => (a.q < b.q ? -1 : 1));
    const r = Number(k);
    const Q0 = BigInt(r >= 11 ? r : r + 120); // 類内で 11 以上の最小類点（奇素数冪 q>=9, char>5 は q>=11）
    groups.push({ label: 'A r=' + k + ' mod 120', pts: arr.map(x => ({ x: x.q, g: x.Gs, h: x.NP - x.Gs })), Q0 });
  }
  // (B) char 3: f mod 4 / (C) char 5: f mod 2
  const Q0C3 = { 0: 81n, 1: 243n, 2: 9n, 3: 27n }; // 3^f, f>=2 (q>=9)
  const Q0C5 = { 0: 25n, 1: 125n };               // 5^f, f>=2 (q>=25)
  for (const [pc, mod, Q0m] of [[3, 4, Q0C3], [5, 2, Q0C5]]) {
    const byF = new Map();
    for (const r of recs) { if (r.p !== pc) continue; const k = (r.f % mod).toString(); if (!byF.has(k)) byF.set(k, []); byF.get(k).push(r); }
    for (const [k, arr] of byF) {
      arr.sort((a, b) => (a.q < b.q ? -1 : 1));
      groups.push({ label: (pc === 3 ? 'B' : 'C') + ' char' + pc + ' f=' + k + ' mod ' + mod, pts: arr.map(x => ({ x: x.q, g: x.Gs, h: x.NP - x.Gs })), Q0: Q0m[Number(k)] });
    }
  }
  let nA = 0, nB = 0, nC = 0, verifyChecks = 0;
  for (const G of groups) {
    if (G.pts.length < 4) throw new Error('fewer than 4 points in class ' + G.label);
    const fit = (key) => fitCubic(G.pts.slice(0, 4).map(p => ({ x: p.x, y: p[key] })));
    const cg = fit('g'), ch = fit('h');
    for (const p of G.pts.slice(4)) { // 全走査点で再照合
      verifyChecks += 2;
      if (!feq(evalPoly(cg, p.x), fr(p.g))) throw new Error('g fit mismatch ' + G.label + ' q=' + p.x);
      if (!feq(evalPoly(ch, p.x), fr(p.h))) throw new Error('h fit mismatch ' + G.label + ' q=' + p.x);
    }
    const rg = certifyPositive(cg, G.Q0, 'G_split', G.label);
    const rh = certifyPositive(ch, G.Q0, 'N6PGL-G_split', G.label);
    lines.push(G.label + '  Q0=' + G.Q0 + '  pts=' + G.pts.length);
    lines.push('    G_split:        ' + rg.method + '  [' + rg.detail + ']');
    lines.push('    N6PGL-G_split:  ' + rh.method + '  [' + rh.detail + ']');
    if (G.label[0] === 'A') nA++; else if (G.label[0] === 'B') nB++; else nC++;
  }
  lines.push('', 'classes: (A) ' + nA + ' residue classes mod 120 (char not 2,3,5), (B) ' + nB + ' classes char 3 (f mod 4), (C) ' + nC + ' classes char 5 (f mod 2)');
  lines.push('fit re-verification on all scanned class points: ' + verifyChecks + ' evaluations, 0 mismatch');
  lines.push('char 2: G_split = 0 identically (PGL = PSL), excluded from the strict inequality');
  lines.push('q = 5, 7 (char 5 / 7, q < 9): G_split = 0, outside the claimed domain');
  lines.push('', 'THEOREM (universal): for every odd prime power q >= 9, 0 < G_split(6,q) < N6PGL(6,q).');
  lines.push('In particular k=6 has no fully-splitting and no fully-nonsplitting residue class (contrast: k=5 fully splits at q=1 mod 8, k=7 at q=1 mod 4).');
  const txt = lines.join('\n') + '\n';
  fs.writeFileSync(outFile, txt);
  console.log(txt);
}

function modeLevelA(QMAX, outFile) {
  const fields = primePowers(QMAX);
  const t0 = Date.now();
  let nOdd = 0, nEven = 0, maxNT1 = 0n;
  const lines = [];
  lines.push('w85 levelA: identity checks over all prime powers q <= ' + QMAX);
  lines.push('checks per field: N_T1(E0) integer&>=0; N_T1(E0) == N_T1(Burnside residual);');
  lines.push('  type-sum(all 13) == N6PGL(Burnside); G_split(explicit with E0-N_T1) == N6PSL - N6PGL;');
  lines.push('  all type counts integer & >= 0; char2: N6PSL == N6PGL');
  for (const F of fields) {
    const r = checkField(F.q, F.p, F.f);
    if (r.tc.isOdd) nOdd++; else nEven++;
    const t1 = r.tc.N.T1[0];
    if (t1 > maxNT1) maxNT1 = t1;
  }
  const ms = Date.now() - t0;
  lines.push('fields: ' + fields.length + ' (odd ' + nOdd + ' / even ' + nEven + '), ' + ms + ' ms');
  lines.push('max N_T1 in range: ' + maxNT1.toString());
  lines.push('PASS: all identities hold on every field');
  const txt = lines.join('\n') + '\n';
  fs.writeFileSync(outFile, txt);
  console.log(txt);
}

function modeCensus(outFile) {
  const lines = ['w85 census check: closed forms (incl. N_T1 via E0) vs full-enumeration censuses (w84 19 bodies + w74/w75 q=49)', ''];
  let total = 0;
  for (const qs of Object.keys(CENSUS).map(Number).sort((a, b) => a - b)) {
    const exp = CENSUS[qs];
    const q = BigInt(qs);
    let p = q, f = 1;
    for (let d = 2n; d * d <= q; d++) { if (q % d === 0n) { p = d; break; } }
    if (p !== q) { let qq = q; while (qq % p === 0n) { qq /= p; f++; } f--; }
    const tc = typeCounts(q, p, f);
    const [NPGL, NPSL] = burnside(q, p, 6);
    const N = tc.N;
    const got = {
      T1: N.T1[0], C2s: N.C2s[0], C2n: N.C2n[0], C2u: N.C2u[0], C5: N.C5[0],
      V4A: N.V4A[0], V4B: N.V4B[0], V4M: N.V4M[0], D12sp: N.D12sp[0], D12ns: N.D12ns[0], S4: N.S4[0], S5: N.S5[0],
    };
    for (const c of tc.classes) got['S3' + c.label] = c.n[0];
    let ok = true;
    const parts = [];
    for (const [k, v] of Object.entries(exp)) {
      if (k === 'NPGL' || k === 'NPSL') continue;
      const g = got[k] || 0n;
      total++;
      if (g !== BigInt(v)) { ok = false; parts.push(k + ': exp ' + v + ' got ' + g); } else parts.push(k + '=' + v);
    }
    if (NPGL[0] !== BigInt(exp.NPGL) || NPSL[0] !== BigInt(exp.NPSL) || !feq(tc.Gsplit, [BigInt(exp.NPSL - exp.NPGL), 1n])) {
      ok = false; parts.push('ORBITS: exp ' + exp.NPGL + '->' + exp.NPSL + ' got ' + fstr(NPGL) + '->' + fstr(NPSL) + ' Gsplit ' + fstr(tc.Gsplit));
    } else { total += 3; parts.push('NPGL=' + exp.NPGL, 'NPSL=' + exp.NPSL, 'Gsplit=' + (exp.NPSL - exp.NPGL)); }
    lines.push('q=' + qs + (ok ? '  OK   ' : '  FAIL ') + parts.join(' '));
    if (!ok) throw new Error('census mismatch at q=' + qs);
  }
  lines.push('', 'total checks: ' + total + '  PASS (all 20 bodies, every type count incl. T1 via E0)');
  const txt = lines.join('\n') + '\n';
  fs.writeFileSync(outFile, txt);
  console.log(txt);
}

function modeTypes(qs) {
  for (const qstr of qs) {
    const q = BigInt(qstr);
    let p = q, f = 1;
    for (let d = 2n; d * d <= q; d++) { if (q % d === 0n) { p = d; break; } }
    if (p !== q) { let qq = q; while (qq % p === 0n) { qq /= p; f++; } f--; }
    const tc = typeCounts(q, p, f);
    const [NPGL, NPSL] = burnside(q, p, 6);
    const N = tc.N;
    const row = Object.entries(N).map(([k, v]) => k + '=' + fstr(v)).join(' ');
    const cl = tc.classes.map(c => 'S3' + c.label + '=' + fstr(c.n)).join(' ');
    console.log('q=' + qstr + ' (char ' + p + ', f=' + f + '): ' + row + ' ' + cl +
      ' | NPGL=' + fstr(NPGL) + ' NPSL=' + fstr(NPSL) + ' Gsplit=' + fstr(tc.Gsplit));
  }
}

function modeFits(QMAX, outFile) {
  const lines = ['w85 fits: quasipolynomial structure of N_T1 / G_split / N6PGL / N6PSL (exact cubic fits)', ''];
  const fields = primePowers(QMAX).concat(smallCharPowers());
  const seen = new Set();
  const recs = [];
  for (const F of fields) {
    if (seen.has(F.q.toString())) continue;   // 小標数延長と主走査の重複を除去
    seen.add(F.q.toString());
    const r = checkField(F.q, F.p, F.f); // 恒等式も同時に検査
    recs.push({
      q: F.q, p: Number(F.p), f: F.f,
      NT1: r.tc.N.T1[0], Gs: r.tc.Gsplit[0], NP: r.NPGL[0], NS: r.NPSL[0],
      odd: r.tc.isOdd
    });
  }
  lines.push('fields: ' + recs.length + ' (all identities re-checked on each)');

  // (A) char ∉ {2,3,5}: 剰余類 mod 120（coprime）で 3 次フィット
  const byR120 = new Map();
  for (const r of recs) {
    if ([2, 3, 5].includes(r.p)) continue;
    if (!r.odd) continue;
    const key = (r.q % 120n).toString();
    if (!byR120.has(key)) byR120.set(key, []);
    byR120.get(key).push(r);
  }
  const Q = ['NT1', 'Gs', 'NP', 'NS'];
  const polys = { NT1: new Map(), Gs: new Map(), NP: new Map(), NS: new Map() };
  let fitChecks = 0, classCount = 0;
  for (const [key, arr] of [...byR120.entries()].sort((a, b) => Number(a[0]) - Number(b[0]))) {
    classCount++;
    for (const qn of Q) {
      const pts = arr.map(r => ({ x: r.q, y: r[qn] }));
      const c = fitCubic(pts);
      polys[qn].set(key, c);
      for (const pt of pts.slice(4)) {
        fitChecks++;
        if (!feq(evalPoly(c, pt.x), fr(pt.y)))
          throw new Error('fit mismatch qn=' + qn + ' class ' + key + ' q=' + pt.x);
      }
    }
  }
  lines.push('(A) char not in {2,3,5}, q odd: ' + classCount + ' residue classes mod 120, cubic fit from 4 smallest q,');
  lines.push('    verified on all remaining fields: ' + fitChecks + ' evaluations, 0 mismatch');
  // N6PGL の周期 60 検査（r と r+60 で同じ多項式）
  let same60NP = 0, diff60NP = 0, diff60Gs = 0, diff60NT1 = 0, diff60NS = 0;
  for (const key of polys.NP.keys()) {
    const k2 = ((Number(key) + 60) % 120).toString();
    if (!polys.NP.has(k2)) continue;
    if (polyKey(polys.NP.get(key)) === polyKey(polys.NP.get(k2))) same60NP++; else diff60NP++;
    if (polyKey(polys.Gs.get(key)) !== polyKey(polys.Gs.get(k2))) diff60Gs++;
    if (polyKey(polys.NT1.get(key)) !== polyKey(polys.NT1.get(k2))) diff60NT1++;
    if (polyKey(polys.NS.get(key)) !== polyKey(polys.NS.get(k2))) diff60NS++;
  }
  lines.push('    N6PGL: r vs r+60 polynomial pairs same=' + same60NP + ' diff=' + diff60NP + '  (period divides 60: ' + (diff60NP === 0 ? 'CONFIRMED' : 'REFUTED') + ')');
  lines.push('    G_split pairs differing at r vs r+60: ' + diff60Gs + ' / ' + polys.Gs.size + '  (period exactly 120 for G_split: ' + (diff60Gs > 0 ? 'yes' : 'no') + ')');
  lines.push('    N_T1 pairs differing: ' + diff60NT1 + ', N6PSL pairs differing: ' + diff60NS);
  // 代表クラスの係数表示（q≡1 と q≡119 mod 120）
  for (const key of ['1', '119']) {
    if (!polys.NT1.has(key)) continue;
    const c = polys.NT1.get(key);
    lines.push('    example N_T1 class q=' + key + ' mod 120: ' + fstr(c[3]) + ' q^3 + ' + fstr(c[2]) + ' q^2 + ' + fstr(c[1]) + ' q + ' + fstr(c[0]));
  }
  // 構造的対比: すべての奇 q で 0 < G_split < N6PGL（q>=9）
  let mono = 0;
  for (const r of recs) {
    if (!r.odd) continue;
    if (r.q >= 9n) {
      if (!(r.Gs > 0n && r.Gs < r.NP)) throw new Error('corollary violation at q=' + r.q);
      mono++;
    } else { if (r.Gs !== 0n) throw new Error('small-q Gsplit nonzero at q=' + r.q); }
  }
  lines.push('    corollary (scanned range): 0 < G_split(6,q) < N6PGL(6,q) holds on all ' + mono + ' odd fields q>=9; G_split=0 at q=5,7 (verified)');

  // (B) 小標数: (char, f mod 4)（char 5 は f mod 2）で 3 次フィット
  for (const [pc, mod] of [[2, 4], [3, 4], [5, 2]]) {
    const groups = new Map();
    for (const r of recs) {
      if (r.p !== pc) continue;
      const key = (r.f % mod).toString();
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(r);
    }
    let chk = 0;
    for (const [key, arr] of groups) {
      for (const qn of Q) {
        const pts = arr.map(r => ({ x: r.q, y: r[qn] }));
        const c = fitCubic(pts);
        for (const pt of pts.slice(4)) {
          chk++;
          if (!feq(evalPoly(c, pt.x), fr(pt.y))) throw new Error('small-char fit mismatch p=' + pc + ' class ' + key);
        }
      }
    }
    lines.push('(B) char ' + pc + ': ' + groups.size + ' classes (f mod ' + mod + '), fit checks ' + chk + ', 0 mismatch');
  }
  lines.push('', 'PASS: quasipolynomiality (degree 3) machine-confirmed on every scanned class');
  const txt = lines.join('\n') + '\n';
  fs.writeFileSync(outFile, txt);
  console.log(txt);
}

function modeK5(QMAX, outFile) {
  const fields = primePowers(QMAX);
  const lines = ['w85 k5: independent class-sum Burnside (k=5) re-verification of K1556 (Theorem W / Corollary 1)', ''];
  let n = 0;
  for (const F of fields) {
    const q = F.q, p = Number(F.p);
    const [NPGL, NPSL] = burnside(q, F.p, 5);
    assertInt(NPGL, 'N5PGL', 'q=' + q); assertInt(NPSL, 'N5PSL', 'q=' + q);
    const isOdd = q % 2n === 1n;
    let expect;
    if (!isOdd) expect = NPGL;                                   // char 2: PGL=PSL
    else {
      const qm8 = q % 8n, qm4 = q % 4n;
      expect = fmul(fr(2n), NPGL);
      if (qm8 === 5n) expect = fsub(expect, ONE);
      if (qm4 === 3n) expect = fsub(expect, fr((q - 3n) / 4n, 1n));
    }
    if (!feq(NPSL, expect)) throw new Error('K1556 mismatch at q=' + q + ': N5PSL=' + fstr(NPSL) + ' expect=' + fstr(expect));
    const gs = fsub(NPSL, NPGL);
    assertNonneg(gs, 'G_split5', 'q=' + q);
    if (isOdd && q % 8n === 1n && !feq(gs, NPGL)) throw new Error('TheoremW(a) fail at q=' + q);
    if (isOdd && q % 8n === 5n && !feq(gs, fsub(NPGL, ONE))) throw new Error('TheoremW(b) fail at q=' + q);
    if (isOdd && q % 4n === 3n && !feq(gs, fsub(NPGL, fr((q - 3n) / 4n, 1n)))) throw new Error('TheoremW(c) fail at q=' + q);
    n++;
  }
  lines.push('fields: ' + n + ' (all prime powers q <= ' + QMAX + '), 0 mismatch');
  // 既刊 census 値（w83 K1556）との照合
  const PUB = { 5: [1, 1], 7: [1, 1], 9: [2, 4], 11: [2, 2], 13: [3, 5], 17: [4, 8], 25: [8, 16], 29: [10, 19], 37: [15, 29], 49: [25, 50], 73: [51, 102], 121: [133, 266], 125: [141, 281], 127: [145, 259], 625: [3308, 6616] };
  for (const [qs, [a, b]] of Object.entries(PUB)) {
    const q = BigInt(qs);
    let p = q, f = 1;
    for (let d = 2n; d * d <= q; d++) { if (q % d === 0n) { p = d; break; } }
    const [NPGL, NPSL] = burnside(q, p, 5);
    if (NPGL[0] !== BigInt(a) || NPSL[0] !== BigInt(b)) throw new Error('published value mismatch q=' + qs);
  }
  lines.push('published census values (15 bodies incl. q=625): all match');
  lines.push('PASS: K1556 Corollary 1 + Theorem W branches (a)(b)(c) + char-2 PGL=PSL hold on every field');
  const txt = lines.join('\n') + '\n';
  fs.writeFileSync(outFile, txt);
  console.log(txt);
}

// ---------- main ----------
const OUT = path.join(__dirname, 'outputs');
const mode = process.argv[2];
if (!fs.existsSync(OUT)) fs.mkdirSync(OUT, { recursive: true });
if (mode === 'levelA') modeLevelA(Number(process.argv[3] || 100000), path.join(OUT, 'w85_levelA.txt'));
else if (mode === 'fits') modeFits(Number(process.argv[3] || 1000000), path.join(OUT, 'w85_fits.txt'));
else if (mode === 'types') modeTypes(process.argv.slice(3));
else if (mode === 'census') modeCensus(path.join(OUT, 'w85_census.txt'));
else if (mode === 'k5') modeK5(Number(process.argv[3] || 1000000), path.join(OUT, 'w85_k5.txt'));
else if (mode === 'k7') modeK7(path.join(OUT, 'w85_k7.txt'));
else if (mode === 'k7types') modeK7types(path.join(OUT, 'w85_k7types.txt'));
else if (mode === 'positivity') modePositivity(path.join(OUT, 'w85_positivity.txt'));
else { console.error('usage: node w85.js levelA|fits|types|census|k5 [QMAX|q...]'); process.exit(1); }
