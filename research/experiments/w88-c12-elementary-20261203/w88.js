#!/usr/bin/env node
'use strict';
// w88: elementary derivation of the K1559 Corollary D collapse for primes
// (c12 closed form + universality of the cubic part), by exact per-class
// rational-polynomial arithmetic over the published universal closed forms.
// Part A below is a VERBATIM transcription of the published integer
// implementation from w86.js (lines: number theory, K1541/K1542 Burnside
// closed forms, gsplitSigma/gsplitClosed, k=6 type counts typeCounts6).
// Part B (after the marker) is new in w88.
const fs = require('fs');
const path = require('path');
const OUTDIR = path.join(__dirname, 'outputs');

// ---------------- number theory (w84.js, verbatim) ----------------
function isPrime(n) { if (n < 2) return false; if (n % 2 === 0) return n === 2;
  for (let d = 3; d * d <= n; d += 2) if (n % d === 0) return false; return true; }
function factorize(n) { const f = []; let m = n;
  for (let d = 2; d * d <= m; d++) while (m % d === 0) { f.push(d); m /= d; }
  if (m > 1) f.push(m); return f; }
function eulerPhi(n) { let r = n; for (const p of new Set(factorize(n))) r = r / p * (p - 1); return r; }
function divisorsOf(n) { const out = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { out.push(d); if (d * d !== n) out.push(n / d); }
  return out.sort((a, b) => a - b); }
function primePowersUpTo(Q) { const out = [];
  for (let p = 2; p <= Q; p++) if (isPrime(p)) for (let v = p; v <= Q; v *= p) out.push(v);
  return out.sort((a, b) => a - b); }
function binomBig(n, k) { n = BigInt(n); k = BigInt(k); if (k < 0n || n < 0n || k > n) return 0n;
  if (k > n - k) k = n - k; let r = 1n;
  for (let i = 0n; i < k; i++) r = r * (n - i) / (i + 1n); return r; }

// ---------------- K1541/K1542 Burnside closed forms (w84.js, verbatim) -----------
function fUnip(k, q, p) { let s = 0n;
  for (let i = 0; i <= 1; i++) { const m = k - i; if (m >= 0 && m % p === 0) s += binomBig(q / p, m / p); }
  return s; }
function fSplitD(d, k, q) { let s = 0n;
  for (let i = 0; i <= 2; i++) { const m = k - i; if (m >= 0 && m % d === 0) s += BigInt([1, 2, 1][i]) * binomBig((q - 1) / d, m / d); }
  return s; }
function fNonD(d, k, q) { if (k % d !== 0) return 0n; return binomBig((q + 1) / d, k / d); }
function NPGLbig(q, k) {
  const p = factorize(q)[0];
  let num = binomBig(q + 1, k) + BigInt(q * q - 1) * fUnip(k, q, p);
  for (const d of divisorsOf(q - 1)) if (d >= 3)
    num += BigInt(q * (q + 1)) * BigInt(eulerPhi(d)) * fSplitD(d, k, q) / 2n;
  if (q % 2 === 1) num += BigInt(q * (q + 1) / 2) * fSplitD(2, k, q);
  for (const d of divisorsOf(q + 1)) if (d >= 3)
    num += BigInt(q * (q - 1)) * BigInt(eulerPhi(d)) * fNonD(d, k, q) / 2n;
  if (q % 2 === 1) num += BigInt(q * (q - 1) / 2) * fNonD(2, k, q);
  const den = BigInt(q * (q * q - 1));
  if (num % den !== 0n) throw new Error('NPGL non-integral q=' + q + ' k=' + k);
  return num / den; }
function NPSLbig(q, k) {
  if (q % 2 === 0) return NPGLbig(q, k);
  const p = factorize(q)[0];
  let num = binomBig(q + 1, k) + BigInt(q * q - 1) * fUnip(k, q, p);
  for (const d of divisorsOf((q - 1) / 2)) if (d >= 3)
    num += BigInt(q * (q + 1)) * BigInt(eulerPhi(d)) * fSplitD(d, k, q) / 2n;
  if (q % 4 === 1) num += BigInt(q * (q + 1) / 2) * fSplitD(2, k, q);
  for (const d of divisorsOf((q + 1) / 2)) if (d >= 3)
    num += BigInt(q * (q - 1)) * BigInt(eulerPhi(d)) * fNonD(d, k, q) / 2n;
  if (q % 4 === 3) num += BigInt(q * (q - 1) / 2) * fNonD(2, k, q);
  const den = BigInt(q * (q * q - 1) / 2);
  if (num % den !== 0n) throw new Error('NPSL non-integral q=' + q + ' k=' + k);
  return num / den; }

// ---------------- exact rationals (w84.js, verbatim) ----------------
function gcdB(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fr(n, d = 1n) { if (typeof n === 'number') n = BigInt(n); if (typeof d === 'number') d = BigInt(d);
  if (d < 0n) { n = -n; d = -d; } const g = gcdB(n, d) || 1n; return { n: n / g, d: d / g }; }
const F0 = fr(0n), F1 = fr(1n);
function fAdd(a, b) { return fr(a.n * b.d + b.n * a.d, a.d * b.d); }
function fSub(a, b) { return fr(a.n * b.d - b.n * a.d, a.d * b.d); }
function fMul(a, b) { return fr(a.n * b.n, a.d * b.d); }
function fToInt(a, what) { if (a.d !== 1n) throw new Error('non-integer ' + what + ' = ' + a.n + '/' + a.d); return a.n; }
function fEq(a, b) { return a.n === b.n && a.d === b.d; }

// ================= NEW: twisted Burnside closed form (K1558) =================
function gsplitSigma(q) { // q odd. Sigma_eps = sum_{g in PGL(2,q)} eps(g) Fix_6(g).
  if (q % 2 === 0) throw new Error('even q');
  const p = factorize(q)[0];
  let S = binomBig(q + 1, 6);                                  // identity
  if (p === 3) S += BigInt(q * q - 1) * binomBig(q / 3, 2);    // parabolic 3+3
  if (p === 5) S += BigInt(q * q - 1) * BigInt(q / 5);         // parabolic 1+5
  const m = (q - 1) / 2, mp = (q + 1) / 2;
  const s2 = x => (x % 2 === 0 ? 1n : -1n);
  // split semisimple (det = a, eps = +1 iff d | (q-1)/2)
  S += BigInt(q * (q + 1) / 2) * s2(m) * (binomBig(m, 3) + binomBig(m, 2));        // d=2
  if ((q - 1) % 3 === 0) S += BigInt(q * (q + 1)) * binomBig((q - 1) / 3, 2);      // d=3, eps=+1
  if ((q - 1) % 4 === 0) S += BigInt(q * (q + 1)) * s2((q - 1) / 4) * BigInt((q - 1) / 4); // d=4
  if ((q - 1) % 5 === 0) S += 2n * BigInt(q * (q + 1)) * BigInt(2 * (q - 1) / 5);  // d=5, eps=+1, 2 classes
  if ((q - 1) % 6 === 0) S += BigInt(q * (q + 1)) * s2((q - 1) / 6) * BigInt((q - 1) / 6); // d=6
  // nonsplit semisimple (det = N(lambda), eps = +1 iff d | (q+1)/2)
  S += BigInt(q * (q - 1) / 2) * s2(mp) * binomBig(mp, 3);                         // d=2
  if ((q + 1) % 3 === 0) S += BigInt(q * (q - 1)) * binomBig((q + 1) / 3, 2);       // d=3, eps=+1
  if ((q + 1) % 6 === 0) S += BigInt(q * (q - 1)) * s2((q + 1) / 6) * BigInt((q + 1) / 6); // d=6
  return S; }
function gsplitClosed(q) { // G_split(6,q); 0 for even q (PGL = PSL).
  if (q % 2 === 0) return 0n;
  const den = BigInt(q * (q * q - 1));
  const S = gsplitSigma(q);
  if (S % den !== 0n) throw new Error('G_split non-integral q=' + q + ' sigma=' + S);
  return S / den; }

// ---------------- k=6 type closed forms (w84.js, verbatim) ----------------
function classesAt(q) { const out = [];
  if (q % 2 === 0) { if ((q - 1) % 3 === 0) out.push('2,1'); if ((q + 1) % 3 === 0) out.push('0,1'); return out; }
  if (q % 3 === 0) { out.push('1,2'); return out; }
  if ((q - 1) % 3 === 0) out.push('2,2', '2,0');
  if ((q + 1) % 3 === 0) out.push('0,2', '0,0');
  return out; }
function nExactClass(q, ck) {
  const charP = factorize(q)[0];
  const f = Math.round(Math.log(q) / Math.log(charP));
  if (q % 2 === 0) { if (ck === '2,1') return fr(BigInt((q - 4) / 6));
                     if (ck === '0,1') return fr(BigInt((q - 2) / 6)); return F0; }
  if (q % 3 === 0) { if (ck === '1,2') return fr(BigInt((q - 3) / 6) - BigInt((q - 1) % 4 === 0 ? 1n : 0n));
                     return F0; }
  const [c3, c2] = ck.split(',').map(Number);
  const ff = c3 === 2 ? (c2 === 2 ? q - 7 : q - 1) : (c2 === 2 ? q - 5 : q + 1);
  let v = fr(BigInt(ff), 12n);
  if (charP !== 5) {
    let cD = null;
    if ((q - 1) % 6 === 0) cD = '2,' + ((q - 1) % 12 === 0 ? 2 : 0);
    else if ((q + 1) % 6 === 0) cD = '0,' + ((q + 1) % 12 === 0 ? 2 : 0);
    if (cD === ck) v = fSub(v, fr(1n, 2n));
    if ((q - 1) % 4 === 0) { const cS = ((q - 1) % 3 === 0 ? 2 : 0) + ',' + ((q - 1) % 8 === 0 ? 2 : 0);
      if (cS === ck) v = fSub(v, F1); } }
  if (charP === 5) { const cS5 = (f % 2 === 0) ? '2,2' : '0,0';
    if (cS5 === ck) v = fSub(v, fr(1n, 2n)); }
  return v; }
function typeCounts6(q) {
  const charP = factorize(q)[0];
  const f = Math.round(Math.log(q) / Math.log(charP));
  const qodd = q % 2 === 1;
  const g14 = qodd && (q - 1) % 4 === 0, g34 = qodd && (q + 1) % 4 === 0;
  const e8 = (q - 1) % 8 === 0, e12m = (q - 1) % 12 === 0, e12p = (q + 1) % 12 === 0;
  const N_D12sp = (charP !== 2 && charP !== 3 && charP !== 5 && (q - 1) % 6 === 0) ? 1n : 0n;
  const N_D12ns = (charP !== 2 && charP !== 3 && charP !== 5 && (q + 1) % 6 === 0) ? 1n : 0n;
  const N_S4 = (charP !== 2 && charP !== 5 && (q - 1) % 4 === 0) ? 1n : 0n;
  const N_S5 = charP === 5 ? 1n : 0n;
  const N_C5 = (charP !== 5 && (q - 1) % 5 === 0) ? 1n : 0n;
  const S3c = {}; let S3tot = F0;
  for (const ck of classesAt(q)) { const v = nExactClass(q, ck); S3c[ck] = v; S3tot = fAdd(S3tot, v); }
  const v4A_S4 = BigInt(1 + 3 * (e8 ? 1 : 0)), v4A_D12sp = BigInt(3 * (e12m ? 1 : 0)),
        v4A_S5 = BigInt(f % 2 === 0 ? 20 : 5);
  const v4B_S4 = BigInt(3 * (e8 ? 0 : 1)), v4B_D12ns = BigInt(3 * (e12p ? 0 : 1)),
        v4B_S5 = BigInt(f % 2 === 0 ? 0 : 15);
  const v4M_D12sp = BigInt(3 * (e12m ? 0 : 1)), v4M_D12ns = BigInt(3 * (e12p ? 1 : 0));
  const N_V4A = fSub(fr(g14 ? BigInt(3 * (q - 5) / 4 + 1) : 0n, 6n),
      fAdd(fAdd(fMul(fr(N_S4), fr(v4A_S4, 6n)), fMul(fr(N_D12sp), fr(v4A_D12sp, 3n))),
           fMul(fr(N_S5), fr(v4A_S5, 30n))));
  const N_V4B = fSub(fr(g14 ? BigInt(q - 1) : 0n, 8n),
      fAdd(fAdd(fMul(fr(N_S4), fr(v4B_S4, 6n)), fMul(fr(N_D12ns), fr(v4B_D12ns, 3n))),
           fMul(fr(N_S5), fr(v4B_S5, 30n))));
  const N_V4M = fSub(fr(g34 ? BigInt(q - 3) : 0n, 4n),
      fAdd(fMul(fr(N_D12sp), fr(v4M_D12sp, 3n)), fMul(fr(N_D12ns), fr(v4M_D12ns, 3n))));
  const s12sp = BigInt(4 + 3 * (e12m ? 1 : 0)), s12ns = BigInt(3 + 3 * (e12p ? 1 : 0));
  const n12sp = BigInt(3 * (e12m ? 0 : 1)), n12ns = BigInt(1 + 3 * (e12p ? 0 : 1));
  const sS4 = BigInt(3 + 6 * (e8 ? 1 : 0)), nS4 = BigInt(6 * (e8 ? 0 : 1));
  const sS5 = BigInt(f % 2 === 0 ? 25 : 15), nS5 = BigInt(f % 2 === 0 ? 0 : 10);
  let sumS3sInv = F0, sumS3nsInv = F0;
  for (const ck of classesAt(q)) { const c2 = Number(ck.split(',')[1]);
    if (c2 === 2) sumS3sInv = fAdd(sumS3sInv, S3c[ck]); else sumS3nsInv = fAdd(sumS3nsInv, S3c[ck]); }
  const N_C2s = qodd ? fMul(fr(2n), fSub(fr(BigInt((q - 3) * (q + 1)), 96n),
      fAdd(fAdd(fAdd(fMul(fr(3n, 4n), N_V4A), fMul(fr(1n, 4n), N_V4B)),
                fAdd(fMul(fr(1n, 2n), N_V4M), fMul(fr(1n, 2n), sumS3sInv))),
           fAdd(fAdd(fMul(fr(N_D12sp), fr(s12sp, 12n)), fMul(fr(N_D12ns), fr(s12ns, 12n))),
                fAdd(fMul(fr(N_S4), fr(sS4, 24n)), fMul(fr(N_S5), fr(sS5, 120n))))))) : F0;
  const N_C2n = qodd ? fMul(fr(2n), fSub(fr(BigInt((q - 1) * (q - 3)), 96n),
      fAdd(fAdd(fAdd(fMul(fr(1n, 2n), N_V4B), fMul(fr(1n, 4n), N_V4M)),
                fMul(fr(1n, 2n), sumS3nsInv)),
           fAdd(fAdd(fMul(fr(N_D12sp), fr(n12sp, 12n)), fMul(fr(N_D12ns), fr(n12ns, 12n))),
                fAdd(fMul(fr(N_S4), fr(nS4, 24n)), fMul(fr(N_S5), fr(nS5, 120n))))))) : F0;
  const N_C2u = qodd ? F0 : fSub(fMul(fr(2n * binomBig(q / 2, 3)), fr(1n, BigInt(q))), S3tot);
  const out = { q };
  for (const [nm, v] of Object.entries({ N_V4A, N_V4B, N_V4M, N_C2s, N_C2n, N_C2u })) {
    out[nm] = fToInt(v, nm + '@q=' + q);
    if (out[nm] < 0n) throw new Error('negative ' + nm + '@q=' + q); }
  for (const ck of classesAt(q)) { out['S3_' + ck] = fToInt(S3c[ck], 'S3_' + ck + '@q=' + q);
    if (out['S3_' + ck] < 0n) throw new Error('negative S3_' + ck + '@q=' + q); }
  out.S3tot = fToInt(S3tot, 'S3tot@q=' + q);
  out.N_D12sp = N_D12sp; out.N_D12ns = N_D12ns; out.N_S4 = N_S4; out.N_S5 = N_S5; out.N_C5 = N_C5;
  const NPGL = NPGLbig(q, 6), NPSL = NPSLbig(q, 6);
  out.N_T1 = NPGL - (out.N_C2s + out.N_C2n + out.N_C2u + out.N_V4A + out.N_V4B + out.N_V4M
    + out.N_C5 + out.S3tot + N_D12sp + N_D12ns + N_S4 + N_S5);
  if (out.N_T1 < 0n) throw new Error('negative N_T1@q=' + q + ' = ' + out.N_T1);
  out.NPGL = NPGL; out.NPSL = NPSL;
  // ---- w84 G_split decomposition (published) ----
  let G = 0n;
  if (qodd) {
    G = out.N_T1 + out.N_C5;
    if (g14) G += out.N_C2s + out.N_V4A;
    if (g34) G += out.N_C2n;
    for (const ck of classesAt(q)) { const c2 = Number(ck.split(',')[1]);
      const cond = (q % 3 === 0) ? g14 : (c2 === 2 ? g14 : g34);
      if (cond) G += out['S3_' + ck]; }
    if (e12m) G += N_D12sp;
    if (e8) G += N_S4;
    if (f % 2 === 0) G += N_S5; }
  out.GsplitType = G;
  out.GsplitBurn = NPSL - NPGL;
  if (out.GsplitType !== out.GsplitBurn)
    throw new Error('G_split mismatch q=' + q + ' type=' + G + ' burn=' + out.GsplitBurn);
  // ---- NEW in w86 (K1558): twisted route ----
  out.GsplitTwist = gsplitClosed(q);
  if (out.GsplitTwist !== out.GsplitBurn)
    throw new Error('G_split twist!=burn q=' + q + ' twist=' + out.GsplitTwist + ' burn=' + out.GsplitBurn);
  if (qodd) {
    out.splitSum = G - out.N_T1;                    // sum over X != T1 with [split_X]
    out.N_T1_split = out.GsplitTwist - out.splitSum; // independent closed form for N_T1
    if (out.N_T1_split !== out.N_T1)
      throw new Error('N_T1 resid!=split q=' + q + ' resid=' + out.N_T1 + ' split=' + out.N_T1_split);
  } else { out.splitSum = 0n; out.N_T1_split = out.N_T1; }
  return out; }

// ==================== w88 NEW (Part B) ====================

// =====================================================================
// w88 NEW: elementary per-class derivation of the K1559 Corollary D
// collapse for primes p >= 7 (the open task noted in K1559's limits:
// "c12 の 4 値の初等的導出" and "3 次部分の類間共通性").
//
// Method: exact rational-polynomial arithmetic. For each residue class
// r = p mod 120 (32 classes, gcd(r,120)=1) every divisibility condition
// and every sign in the universal closed forms resolves to a constant,
// and every term becomes an explicit rational polynomial in p. Two
// independent symbolic routes are computed and asserted equal:
//   route 1 (twisted, K1559):  N_T1 = G_split - splitSum
//   route 2 (residual, K1558): N_T1 = NPGL  - residSum
// The published integer implementation typeCounts6() (verbatim from
// w86.js = the published w84/K1541/K1553 formulas) is the numeric
// reference: every symbolic polynomial is additionally evaluated at
// real primes of each class and compared term-by-term.
//
// Results (all asserted, see derive mode):
//   * N_T1 is a cubic polynomial on each of the 32 classes,
//   * the cubic part (p^3 - 24p^2 + 201p)/720 is UNIVERSAL (all 32
//     classes share it exactly),
//   * the constant is -c/360 with
//       c = 312 + 45*(-1|p) + 20*(-3|p) + 72*[5 | p-1],
//     reproducing c12 = {1:377, 5:337, 7:287, 11:247} (K1559) and
//     giving the elementary closed form for the four values,
//   * the polynomial depends only on (p mod 12, p mod 5) -- the
//     p mod 8 sensitive constants cancel between G_split and
//     splitSum (pair table in detail mode).
//
// Modes:
//   node w88.js derive    per-class symbolic derivation + all checks
//   node w88.js detail    worked example (class 1) + mod-8 pair table
// =====================================================================

function fDiv(a, b) { if (b.n === 0n) throw new Error('div0'); return fr(a.n * b.d, a.d * b.n); }
function gcdInt(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function fI(n) { return fr(BigInt(n)); }
function fmtFr(c) { return c.d === 1n ? c.n.toString() : c.n + '/' + c.d; }
const H12 = fr(1n, 2n), H13 = fr(1n, 3n), H14 = fr(1n, 4n), H16 = fr(1n, 6n), H112 = fr(1n, 12n);

// ---------------- rational polynomials { c: Frac[] }, c[i] = coeff of p^i ----------------
function polyTrim(c) { const a = c.slice(); while (a.length && a[a.length - 1].n === 0n) a.pop(); return a; }
function polyC(f) { return { c: polyTrim([f]) }; }
function polyP() { return { c: [F0, F1] }; }
function polyAdd(a, b) { const n = Math.max(a.c.length, b.c.length); const c = [];
  for (let i = 0; i < n; i++) c.push(fAdd(a.c[i] || F0, b.c[i] || F0)); return { c: polyTrim(c) }; }
function polyNeg(a) { return { c: polyTrim(a.c.map(x => fr(-x.n, x.d))) }; }
function polySub(a, b) { return polyAdd(a, polyNeg(b)); }
function polyMul(a, b) { if (!a.c.length || !b.c.length) return { c: [] };
  const c = new Array(a.c.length + b.c.length - 1).fill(F0);
  for (let i = 0; i < a.c.length; i++) { if (a.c[i].n === 0n) continue;
    for (let j = 0; j < b.c.length; j++) c[i + j] = fAdd(c[i + j], fMul(a.c[i], b.c[j])); }
  return { c: polyTrim(c) }; }
function polyScale(a, f) { return polyMul(a, polyC(f)); }
function polyEval(a, p) { let r = F0;
  for (let i = a.c.length - 1; i >= 0; i--) r = fAdd(fMul(r, fr(BigInt(p))), a.c[i]); return r; }
function polyEq(a, b) { const n = Math.max(a.c.length, b.c.length);
  for (let i = 0; i < n; i++) if (!fEq(a.c[i] || F0, b.c[i] || F0)) return false; return true; }
function polyDivExact(a, b, what) {
  const B = polyTrim(b.c);
  if (!B.length) throw new Error('polyDiv by zero ' + what);
  if (!a.c.length) return { c: [] };
  const R = a.c.slice();
  const q = new Array(Math.max(1, a.c.length - B.length + 1)).fill(F0);
  let deg = R.length;
  for (;;) { while (deg > 0 && R[deg - 1].n === 0n) deg--;
    if (deg < B.length) break;
    const t = fDiv(R[deg - 1], B[B.length - 1]);
    const k = deg - B.length;
    q[k] = fAdd(q[k], t);
    for (let i = 0; i < B.length; i++) R[k + i] = fSub(R[k + i] || F0, fMul(t, B[i])); }
  for (let i = 0; i < deg; i++) if (R[i].n !== 0n)
    throw new Error('polyDiv remainder != 0 in ' + what);
  return { c: polyTrim(q) }; }
function linPoly(a, b) { return { c: polyTrim([b, a]) }; }
function fallingFact(a, b, k) { // C(a*p + b, k), exact rational polynomial
  let r = polyC(F1);
  for (let i = 0; i < k; i++) r = polyMul(r, linPoly(a, fr(b.n - BigInt(i) * b.d, b.d)));
  let kf = F1; for (let i = 2; i <= k; i++) kf = fMul(kf, fr(BigInt(i)));
  return polyScale(r, fDiv(F1, kf)); }
function fmtPoly(a) { // human-readable
  if (!a.c.length) return '0';
  const parts = [];
  for (let i = a.c.length - 1; i >= 0; i--) { const f = a.c[i]; if (f.n === 0n) continue;
    const co = (f.d === 1n ? f.n.toString() : f.n + '/' + f.d);
    parts.push(co + (i === 0 ? '' : i === 1 ? '*p' : '*p^' + i)); }
  return parts.join(' + ').replace(/\+ -/g, '- '); }

// ---------------- residue class environment (p >= 7 prime) ----------------
function classEnv(r) {
  const e = { r };
  e.g14 = r % 4 === 1; e.g34 = r % 4 === 3;          // p = +-1 mod 4
  e.e3m1 = r % 3 === 1; e.e3p1 = r % 3 === 2;        // 3 | p-+1
  e.e5m1 = r % 5 === 1;                              // 5 | p-1
  e.e6m1 = r % 6 === 1; e.e6p1 = r % 6 === 5;        // 6 | p-+1
  e.e8m1 = r % 8 === 1;                              // 8 | p-1
  e.e12m1 = r % 12 === 1; e.e12p1 = r % 12 === 11;   // 12 | p-+1
  e.s2m = e.g14 ? 1 : -1;                            // (-1)^((p-1)/2)
  e.s2mp = e.g34 ? 1 : -1;                           // (-1)^((p+1)/2)
  e.s4 = ((r - 1) / 4) % 2 === 0 ? 1 : -1;           // (-1)^((p-1)/4)   [g14]
  e.s6m = ((r - 1) / 6) % 2 === 0 ? 1 : -1;          // (-1)^((p-1)/6)   [e6m1]
  e.s6p = ((r + 1) / 6) % 2 === 0 ? 1 : -1;          // (-1)^((p+1)/6)   [e6p1]
  return e; }

// ---------------- route 1: G_split via twisted Burnside (K1559 Thm B) ----------------
// Sigma_eps numerator terms for k=6, char p >= 7 (no parabolic contribution).
function gsplitPoly(e, trace) {
  const P = polyP(), pP1 = polyAdd(P, polyC(F1)), pM1 = polySub(P, polyC(F1));
  const T = [];
  T.push(['identity C(p+1,6)', fallingFact(F1, F1, 6)]);
  const fixS2 = polyAdd(fallingFact(H12, fr(-1n, 2n), 3), fallingFact(H12, fr(-1n, 2n), 2));
  T.push(['split d=2 (eps ' + e.s2m + ')',
    polyScale(polyMul(polyScale(polyMul(P, pP1), H12), fixS2), fI(e.s2m))]);
  if (e.e3m1) T.push(['split d=3 (eps +1)',
    polyMul(polyMul(P, pP1), fallingFact(H13, fr(-1n, 3n), 2))]);
  if (e.g14) T.push(['split d=4 (eps ' + e.s4 + ')',
    polyScale(polyMul(polyMul(P, pP1), polyScale(pM1, H14)), fI(e.s4))]);
  if (e.e5m1) T.push(['split d=5 (eps +1, 2 classes)',
    polyScale(polyMul(P, polyMul(pP1, pM1)), fr(4n, 5n))]);
  if (e.e6m1) T.push(['split d=6 (eps ' + e.s6m + ')',
    polyScale(polyMul(P, polyMul(pP1, pM1)), fMul(fI(e.s6m), H16))]);
  T.push(['nonsplit d=2 (eps ' + e.s2mp + ')',
    polyScale(polyMul(polyScale(polyMul(P, pM1), H12), fallingFact(H12, H12, 3)), fI(e.s2mp))]);
  if (e.e3p1) T.push(['nonsplit d=3 (eps +1)',
    polyMul(polyMul(P, pM1), fallingFact(H13, H13, 2))]);
  if (e.e6p1) T.push(['nonsplit d=6 (eps ' + e.s6p + ')',
    polyScale(polyMul(P, polyMul(pM1, pP1)), fMul(fI(e.s6p), H16))]);
  let S = polyC(F0);
  for (const [, t] of T) S = polyAdd(S, t);
  const den = polyMul(P, polyMul(pM1, pP1));   // p^3 - p
  const G = polyDivExact(S, den, 'Sigma_eps/(p^3-p) class ' + e.r);
  if (trace) { for (const [nm, t] of T) {
    const red = polyDivExact(t, den, 'term ' + nm + ' class ' + e.r);
    trace('  Sigma term ' + nm + ': reduced ' + fmtPoly(red)); }
    trace('  G_split = ' + fmtPoly(G)); }
  return G; }

// ---------------- type counts as polynomials (w84/K1557/K1553 formulas) ----------------
function typePolys(e) {
  const P = polyP();
  const N_C5 = polyC(e.e5m1 ? F1 : F0);
  const N_D12sp = polyC(e.e6m1 ? F1 : F0);
  const N_D12ns = polyC(e.e6p1 ? F1 : F0);
  const N_S4 = polyC(e.g14 ? F1 : F0);
  const N_S5 = polyC(F0);                       // char p >= 7
  const cls = e.e3m1 ? ['2,2', '2,0'] : e.e3p1 ? ['0,2', '0,0'] : [];
  const S3c = {}; let sumS = polyC(F0), sumNs = polyC(F0), sumAll = polyC(F0);
  for (const ck of cls) {
    const c3 = Number(ck[0]), c2 = Number(ck[2]);
    const ff = c3 === 2 ? (c2 === 2 ? polySub(P, polyC(fI(7))) : polySub(P, polyC(F1)))
                        : (c2 === 2 ? polySub(P, polyC(fI(5))) : polyAdd(P, polyC(F1)));
    let v = polyScale(ff, H112);
    let sub = F0;
    let cD = null;
    if (e.e6m1) cD = '2,' + (e.e12m1 ? 2 : 0);
    else if (e.e6p1) cD = '0,' + (e.e12p1 ? 2 : 0);
    if (cD === ck) sub = fAdd(sub, H12);
    if (e.g14) { const cS = (e.e3m1 ? 2 : 0) + ',' + (e.e8m1 ? 2 : 0);
      if (cS === ck) sub = fAdd(sub, F1); }
    v = polySub(v, polyC(sub));
    S3c[ck] = v; sumAll = polyAdd(sumAll, v);
    if (c2 === 2) sumS = polyAdd(sumS, v); else sumNs = polyAdd(sumNs, v); }
  const N_V4A = polySub(e.g14 ? polyScale(polyAdd(polyScale(polySub(P, polyC(fI(5))), fr(3n, 4n)), polyC(F1)), H16) : polyC(F0),
      polyAdd(polyAdd(polyScale(N_S4, fr(BigInt(1 + 3 * (e.e8m1 ? 1 : 0)), 6n)),
                      polyScale(N_D12sp, fr(BigInt(3 * (e.e12m1 ? 1 : 0)), 3n))),
              polyScale(N_S5, F0)));
  const N_V4B = polySub(e.g14 ? polyScale(polySub(P, polyC(F1)), fr(1n, 8n)) : polyC(F0),
      polyAdd(polyAdd(polyScale(N_S4, fr(BigInt(3 * (e.e8m1 ? 0 : 1)), 6n)),
                      polyScale(N_D12ns, fr(BigInt(3 * (e.e12p1 ? 0 : 1)), 3n))),
              polyScale(N_S5, F0)));
  const N_V4M = polySub(e.g34 ? polyScale(polySub(P, polyC(fI(3))), H14) : polyC(F0),
      polyAdd(polyScale(N_D12sp, fr(BigInt(3 * (e.e12m1 ? 0 : 1)), 3n)),
              polyScale(N_D12ns, fr(BigInt(3 * (e.e12p1 ? 1 : 0)), 3n))));
  const s12sp = BigInt(4 + 3 * (e.e12m1 ? 1 : 0)), s12ns = BigInt(3 + 3 * (e.e12p1 ? 1 : 0));
  const n12sp = BigInt(3 * (e.e12m1 ? 0 : 1)), n12ns = BigInt(1 + 3 * (e.e12p1 ? 0 : 1));
  const sS4 = BigInt(3 + 6 * (e.e8m1 ? 1 : 0)), nS4 = BigInt(6 * (e.e8m1 ? 0 : 1));
  const N_C2s = polyScale(polySub(
    polyScale(polyMul(polySub(P, polyC(fI(3))), polyAdd(P, polyC(F1))), fr(1n, 96n)),
    polyAdd(polyAdd(polyAdd(polyScale(N_V4A, fr(3n, 4n)), polyScale(N_V4B, H14)),
                    polyAdd(polyScale(N_V4M, H12), polyScale(sumS, H12))),
            polyAdd(polyAdd(polyScale(N_D12sp, fr(s12sp, 12n)), polyScale(N_D12ns, fr(s12ns, 12n))),
                    polyAdd(polyScale(N_S4, fr(sS4, 24n)), polyScale(N_S5, F0))))), fI(2));
  const N_C2n = polyScale(polySub(
    polyScale(polyMul(polySub(P, polyC(F1)), polySub(P, polyC(fI(3)))), fr(1n, 96n)),
    polyAdd(polyAdd(polyAdd(polyScale(N_V4B, H12), polyScale(N_V4M, H14)),
                    polyScale(sumNs, H12)),
            polyAdd(polyAdd(polyScale(N_D12sp, fr(n12sp, 12n)), polyScale(N_D12ns, fr(n12ns, 12n))),
                    polyAdd(polyScale(N_S4, fr(nS4, 24n)), polyScale(N_S5, F0))))), fI(2));
  // split-weighted sum over X != T1 (K1559 Thm C splitSum)
  let SS = N_C5;
  if (e.g14) SS = polyAdd(SS, polyAdd(N_C2s, N_V4A));
  if (e.g34) SS = polyAdd(SS, N_C2n);
  for (const ck of cls) { const c2 = Number(ck[2]);
    const cond = c2 === 2 ? e.g14 : e.g34;
    if (cond) SS = polyAdd(SS, S3c[ck]); }
  if (e.e12m1) SS = polyAdd(SS, N_D12sp);
  if (e.e8m1) SS = polyAdd(SS, N_S4);
  // residual sum over all X != T1 (K1558 route)
  let RES = polyAdd(polyAdd(N_C2s, N_C2n), polyAdd(polyAdd(N_V4A, N_V4B), N_V4M));
  RES = polyAdd(RES, N_C5);
  RES = polyAdd(RES, sumAll);
  RES = polyAdd(RES, polyAdd(polyAdd(N_D12sp, N_D12ns), polyAdd(N_S4, N_S5)));
  return { N_C5, N_D12sp, N_D12ns, N_S4, N_S5, S3c, sumS, sumNs,
           N_V4A, N_V4B, N_V4M, N_C2s, N_C2n, splitSum: SS, residSum: RES }; }

// ---------------- route 2: NPGL via K1541 Burnside sum ----------------
function npglPoly(e, trace) {
  const P = polyP(), pP1 = polyAdd(P, polyC(F1)), pM1 = polySub(P, polyC(F1));
  const T = [];
  T.push(['identity C(p+1,6)', fallingFact(F1, F1, 6)]);
  const fixS2 = polyAdd(fallingFact(H12, fr(-1n, 2n), 3), fallingFact(H12, fr(-1n, 2n), 2));
  T.push(['split d=2', polyMul(polyScale(polyMul(P, pP1), H12), fixS2)]);
  if (e.e3m1) T.push(['split d=3', polyMul(polyMul(P, pP1), fallingFact(H13, fr(-1n, 3n), 2))]);
  if (e.g14) T.push(['split d=4', polyMul(polyMul(P, pP1), polyScale(pM1, H14))]);
  if (e.e5m1) T.push(['split d=5', polyScale(polyMul(P, polyMul(pP1, pM1)), fr(4n, 5n))]);
  if (e.e6m1) T.push(['split d=6', polyMul(polyMul(P, pP1), polyScale(pM1, H16))]);
  T.push(['nonsplit d=2', polyMul(polyScale(polyMul(P, pM1), H12), fallingFact(H12, H12, 3))]);
  if (e.e3p1) T.push(['nonsplit d=3', polyMul(polyMul(P, pM1), fallingFact(H13, H13, 2))]);
  if (e.e6p1) T.push(['nonsplit d=6', polyMul(polyMul(P, pM1), polyScale(pP1, H16))]);
  let S = polyC(F0);
  for (const [, t] of T) S = polyAdd(S, t);
  const den = polyMul(P, polyMul(pM1, pP1));
  const N = polyDivExact(S, den, 'NPGL/(p^3-p) class ' + e.r);
  if (trace) { for (const [nm, t] of T) {
    const red = polyDivExact(t, den, 'term ' + nm + ' class ' + e.r);
    trace('  NPGL term ' + nm + ': reduced ' + fmtPoly(red)); }
    trace('  NPGL = ' + fmtPoly(N)); }
  return N; }

// ---------------- per-class derivation + checks ----------------
const C12TAB = { 1: 377, 5: 337, 7: 287, 11: 247 };   // K1559 published (machine-extracted)
function deriveClass(r) {
  const e = classEnv(r);
  const G = gsplitPoly(e);
  const TP = typePolys(e);
  const NP = npglPoly(e);
  const nt1_twist = polySub(G, TP.splitSum);
  const nt1_resid = polySub(NP, TP.residSum);
  return { e, G, TP, NP, nt1_twist, nt1_resid }; }

function deriveMode(log) {
  const classes = []; for (let r = 1; r < 120; r++) if (gcdInt(r, 120) === 1) classes.push(r);
  const res = {};
  log('# w88 derive: per-class symbolic N_T1 for primes p >= 7, classes mod 120');
  for (const r of classes) {
    const d = deriveClass(r);
    if (!polyEq(d.nt1_twist, d.nt1_resid))
      throw new Error('route disagreement (twisted vs residual) class ' + r);
    for (let i = 4; i < d.nt1_twist.c.length; i++)
      if (d.nt1_twist.c[i].n !== 0n) throw new Error('degree > 3 class ' + r);
    const a3 = d.nt1_twist.c[3] || F0, a2 = d.nt1_twist.c[2] || F0,
          a1 = d.nt1_twist.c[1] || F0, a0 = d.nt1_twist.c[0] || F0;
    if (!fEq(a3, fr(1n, 720n))) throw new Error('p^3 coeff class ' + r + ': ' + fmtFr(a3));
    if (!fEq(a2, fr(-24n, 720n))) throw new Error('p^2 coeff class ' + r + ': ' + fmtFr(a2));
    if (!fEq(a1, fr(201n, 720n))) throw new Error('p^1 coeff class ' + r + ': ' + fmtFr(a1));
    const c = fMul(a0, fI(-360));                    // a0 = -c/360
    const e = d.e;
    const cClaim = fI(C12TAB[r % 12] + (e.e5m1 ? 72 : 0));
    if (!fEq(c, cClaim))
      throw new Error('c vs K1559 table class ' + r + ': derived ' + fmtFr(c) + ' claim ' + fmtFr(cClaim));
    const chi4 = e.g14 ? 1 : -1, chi3 = e.e3m1 ? 1 : -1;
    const cClosed = fI(312 + 45 * chi4 + 20 * chi3 + 72 * (e.e5m1 ? 1 : 0));
    if (!fEq(c, cClosed))
      throw new Error('c closed form class ' + r + ': derived ' + fmtFr(c) + ' closed ' + fmtFr(cClosed));
    res[r] = d;
    log('p === ' + String(r).padStart(3) + ' (mod 120): N_T1 = (p^3-24p^2+201p)/720 - ' +
        fmtFr(c) + '/360   [p mod 12 = ' + (r % 12) + ', 5|p-1 = ' + (e.e5m1 ? 1 : 0) +
        ', (-1|p) = ' + chi4 + ', (-3|p) = ' + chi3 + ']'); }
  log('# (1) all 32 classes: degree <= 3, cubic part UNIVERSAL = (p^3-24p^2+201p)/720,');
  log('#     constant = -c/360 with c = 312 + 45*(-1|p) + 20*(-3|p) + 72*[5|p-1]');
  log('#     (reproduces the K1559 machine-extracted c12 = {1:377, 5:337, 7:287, 11:247})');
  // (2) mod-8 independence: poly(r) == poly(r+60) for all 16 pairs
  let pairs = 0;
  for (const r of classes) if (r + 60 < 120 && gcdInt(r + 60, 120) === 1) {
    if (!polyEq(res[r].nt1_twist, res[r + 60].nt1_twist))
      throw new Error('mod-8 dependence between classes ' + r + ' and ' + (r + 60));
    pairs++; }
  log('# (2) mod-8 independence: N_T1 poly(r) == N_T1 poly(r+60) for all ' + pairs +
      ' pairs -> depends only on (p mod 12, p mod 5), period 60');
  // (3) distinctness: 8 distinct polynomials (c has 8 values)
  const groups = new Map();
  for (const r of classes) { const e = res[r].e;
    const key = (r % 12) + ':' + (e.e5m1 ? 1 : 0);
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(r); }
  const seen = [];
  for (const [key, rs] of groups) {
    for (const other of seen) {
      if (polyEq(res[rs[0]].nt1_twist, res[other].nt1_twist))
        throw new Error('unexpected poly collision ' + key + ' vs group of r=' + other); }
    seen.push(rs[0]); }
  log('# (3) exactly ' + groups.size + ' distinct polynomials (16 (mod 12, mod 5) groups,');
  log('#     8 distinct constants c in {247,287,319,337,359,377,409,449})');
  // (4) numeric verification per class against the published integer formulas
  const need = 8, buckets = new Map(classes.map(r => [r, []]));
  for (let p = 7; p <= 200000; p++) { if (!isPrime(p)) continue;
    const arr = buckets.get(p % 120);
    if (arr && arr.length < need) arr.push(p);
    let full = true; for (const arr2 of buckets.values()) if (arr2.length < need) { full = false; break; }
    if (full) break; }
  let nchk = 0;
  for (const r of classes) {
    const ps = buckets.get(r);
    if (ps.length < need) throw new Error('insufficient primes class ' + r);
    for (const p of ps) {
      const tc = typeCounts6(p);
      const d = res[r];
      if (fToInt(polyEval(d.G, p), 'Gsplit poly') !== tc.GsplitTwist)
        throw new Error('G_split poly mismatch r=' + r + ' p=' + p);
      if (fToInt(polyEval(d.NP, p), 'NPGL poly') !== tc.NPGL)
        throw new Error('NPGL poly mismatch r=' + r + ' p=' + p);
      if (fToInt(polyEval(d.TP.splitSum, p), 'splitSum poly') !== tc.splitSum)
        throw new Error('splitSum poly mismatch r=' + r + ' p=' + p);
      if (fToInt(polyEval(d.nt1_twist, p), 'N_T1 poly') !== tc.N_T1)
        throw new Error('N_T1 poly mismatch r=' + r + ' p=' + p);
      nchk++; } }
  log('# (4) symbolic engine vs published integer implementation: ' + classes.length +
      ' classes x ' + need + ' primes each, ' + nchk + ' evaluations x 4 quantities ALL MATCH');
  // (5) full-prime check of the derived collapsed form
  let chk = 0;
  for (let p = 7; p < 200000; p++) { if (!isPrime(p)) continue;
    const r = p % 120, e = res[r].e;
    const c = 312 + 45 * (e.g14 ? 1 : -1) + 20 * (e.e3m1 ? 1 : -1) + 72 * (e.e5m1 ? 1 : 0);
    const P = BigInt(p);
    const num = P * P * P - 24n * P * P + 201n * P - 2n * BigInt(c);
    if (num % 720n !== 0n) throw new Error('collapsed non-integral p=' + p);
    if (num / 720n !== typeCounts6(p).N_T1) throw new Error('collapsed mismatch p=' + p);
    chk++; }
  log('# (5) derived collapsed form N_T1(p) = (p^3-24p^2+201p-2c)/720,');
  log('#     c = 312 + 45*(-1|p) + 20*(-3|p) + 72*[5|p-1], verified on all ' + chk +
      ' primes 7 <= p < 200000');
  return res; }

// ---------------- detail mode: worked example + mod-8 cancellation ----------------
function detailMode(log) {
  log('# w88 detail: worked example class r = 1 (p === 1 mod 120) and mod-8 pair table');
  const d1 = deriveClass(1);
  log('== class r=1: G_split (twisted Burnside numerator terms, each exactly divisible by p^3-p) ==');
  gsplitPoly(d1.e, s => log(s));
  log('== class r=1: NPGL (K1541 Burnside numerator terms) ==');
  npglPoly(d1.e, s => log(s));
  const TP = d1.TP;
  log('== class r=1: type-count polynomials ==');
  for (const [nm, v] of Object.entries(
    { N_C5: TP.N_C5, N_D12sp: TP.N_D12sp, N_D12ns: TP.N_D12ns, N_S4: TP.N_S4,
      N_V4A: TP.N_V4A, N_V4B: TP.N_V4B, N_V4M: TP.N_V4M, N_C2s: TP.N_C2s, N_C2n: TP.N_C2n,
      splitSum: TP.splitSum, residSum: TP.residSum }))
    log('  ' + nm + ' = ' + fmtPoly(v));
  for (const [ck, v] of Object.entries(TP.S3c)) log('  S3(' + ck + ') = ' + fmtPoly(v));
  log('  N_T1 (twisted route) = ' + fmtPoly(d1.nt1_twist));
  log('  N_T1 (residual route) = ' + fmtPoly(d1.nt1_resid));
  log('');
  log('== mod-8 cancellation: component differences between pair classes (r, r+60) ==');
  log('   (both classes share p mod 12 and p mod 5; only p mod 8 differs)');
  const classes = []; for (let r = 1; r < 120; r++) if (gcdInt(r, 120) === 1) classes.push(r);
  for (const r of classes) { if (r + 60 >= 120 || gcdInt(r + 60, 120) !== 1) continue;
    const a = deriveClass(r), b = deriveClass(r + 60);
    const diff = (x, y, nm) => { const dd = polySub(x, y);
      log('  pair (' + r + ',' + (r + 60) + ') ' + nm + ': ' + fmtPoly(dd)); };
    log(' -- pair r=' + r + ' vs r=' + (r + 60) + ' --');
    diff(a.G, b.G, 'G_split diff');
    diff(a.TP.splitSum, b.TP.splitSum, 'splitSum diff');
    diff(a.nt1_twist, b.nt1_twist, 'N_T1 diff (must be 0)');
    if (!polyEq(a.nt1_twist, b.nt1_twist)) throw new Error('mod-8 dependence pair ' + r); }
  log('# mod-8 sensitive constants cancel exactly between G_split and splitSum in all 16 pairs');
  // constant-trace: which components carry the c12 structure
  log('');
  log('== constant-term trace: c decomposition per (p mod 12, 5|p-1) group ==');
  const groups = new Map();
  for (const r of classes) { const e = classEnv(r);
    const key = (r % 12) + ':' + (e.e5m1 ? 1 : 0);
    if (!groups.has(key)) groups.set(key, r); }
  for (const [key, r] of [...groups.entries()].sort((x, y) => Number(x[0].split(':')[0]) - Number(y[0].split(':')[0]))) {
    const d = deriveClass(r);
    const a0 = d.nt1_twist.c[0] || F0;
    const c = fMul(a0, fI(-360));
    const Gc = d.G.c[0] || F0, SSc = d.TP.splitSum.c[0] || F0;
    log('  p mod 12 = ' + key + ' (representative r=' + r + '): c = ' + fmtFr(c) +
        '  [G_split const ' + fmtFr(Gc) + ' - splitSum const ' + fmtFr(SSc) + ']'); }
  return 0; }

// ---------------- main ----------------
function w88main() {
  const mode = process.argv[2] || 'derive';
  const lines = [];
  const log = (s) => { lines.push(s); console.log(s); };
  log('# w88: elementary derivation of the K1559 Corollary D collapse (c12 closed form)');
  log('# mode=' + mode + ' date=' + new Date().toISOString());
  const t0 = Date.now();
  if (mode === 'derive') deriveMode(log);
  else if (mode === 'detail') detailMode(log);
  else throw new Error('unknown mode ' + mode);
  log('# elapsed ' + (Date.now() - t0) + 'ms');
  if (!fs.existsSync(OUTDIR)) fs.mkdirSync(OUTDIR, { recursive: true });
  fs.writeFileSync(path.join(OUTDIR, 'w88_' + mode + '.txt'), lines.join('\n') + '\n'); }
w88main();

