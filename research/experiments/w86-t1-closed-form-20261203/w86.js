#!/usr/bin/env node
'use strict';
// w86: N_T1 independent closed form via twisted Burnside (K1558).
//
// K1557 (w84) left open: N_T1 was defined only as the residual
//   N_T1 = N^PGL - sum_{X != T1} N_X,
// so the final identity "weighted type sum = Burnside difference
// N^PSL - N^PGL" was only machine-checked (9700 fields), not proved.
//
// w86 closes this with a second, independent route:
//   Lemma TB (twisted Burnside, universal): if H <= G has index 2 and
//   eps = character of G/H, then the number of G-orbits that split
//   into two H-orbits is  G_split = (1/|G|) sum_{g in G} eps(g) Fix(g).
//   (Proof: N^H - N^G = (2/|G|)sum_H Fix - (1/|G|)sum_G Fix
//     = (1/|G|)(sum_H Fix - sum_{G-H} Fix).)
//
//   PGL(2,q) class analysis (q odd, universal): with eps = +1 on PSL
//   (det a square), every PGL(2,q) conjugacy class contributes:
//     identity:        +1, Fix = C(q+1,6)
//     parabolic:       +1 (det = a^2), q^2-1 elements, order p,
//                      Fix = [char3] C(q/3,2) + [char5] (q/5)
//     split d=2:       1 class size q(q+1)/2, eps = (-1)^m, m=(q-1)/2,
//                      Fix = C(m,3)+C(m,2)   (parts 2+2+2, 1+1+2+2)
//     split d=3:       1 class size q(q+1), eps=+1, Fix = C((q-1)/3,2)
//     split d=4:       1 class size q(q+1), eps = (-1)^((q-1)/4),
//                      Fix = (q-1)/4          (part 1+1+4)
//     split d=5:       2 classes size q(q+1), eps=+1, Fix = 2(q-1)/5
//                      (part 1+5, two fixed points)
//     split d=6:       1 class size q(q+1), eps = (-1)^((q-1)/6),
//                      Fix = (q-1)/6          (part 6)
//     nonsplit d=2:    1 class size q(q-1)/2, eps = (-1)^m', m'=(q+1)/2,
//                      Fix = C(m',3)          (part 2+2+2)
//     nonsplit d=3:    1 class size q(q-1), eps=+1, Fix = C((q+1)/3,2)
//     nonsplit d=6:    1 class size q(q-1), eps = (-1)^((q+1)/6),
//                      Fix = (q+1)/6          (part 6)
//   (d in {2,3,4,5,6} are the only orders with Fix_6 > 0; the six
//   partitions of 6 with parts = cycle lengths and <= 2 fixed points
//   are 2+2+2, 1+1+2+2, 3+3, 1+1+4, 1+5, 6. eps_split(d) = +1 iff
//   d | (q-1)/2 because det diag(1,a) = a; eps_ns(d) = +1 iff
//   d | (q+1)/2 because det = N(lambda) = h^j with j even iff
//   (q+1)/d even. Class sizes: centralizer = torus (order q-1 split /
//   q+1 nonsplit) for d >= 3 giving q(q+1) resp. q(q-1) with phi(d)/2
//   classes; for d = 2 the centralizer is the torus normalizer, giving
//   q(q+1)/2 resp. q(q-1)/2, one class.)
//   This yields the single-sum closed form Sigma_eps (gsplitSigma) and
//     G_split(6,q) = Sigma_eps / (q^3 - q)          (q odd; 0 for q even)
//
//   Main result (Theorem C, universal): with the w84 type catalog,
//   split law, and the closed forms N_X for X != T1 (all universal),
//     N_T1 = G_split - sum_{X != T1, split} N_X
//   is an independent closed form for N_T1, and the final identity of
//   K1557 (weighted type sum = N^PSL - N^PGL) becomes a universal
//   theorem: #split orbits = sum_X [split_X] N_X^true = G_split by
//   TB + catalog + split law, and N_T1^true is its T1 component.
//   Non-negativity of N_T1 is now universal (it counts T1 orbits);
//   previously it was only machine-checked on the residual.
//
//   Corollary D: for primes p >= 7 every condition in the closed forms
//   depends only on p mod 120 and each term is polynomial in p, so
//   N_T1(p) is an explicit cubic in p on each of the 32 residue
//   classes mod 120 (quasi-polynomial). Mode `expand` tabulates them
//   by 4-point interpolation + 2-point verification.
//
// Verification systems (kept strictly separate in the code):
//   (i)  gsplitSigma/gsplitClosed: NEW twisted single-sum closed form
//        (universal derivation, this file).
//   (ii) NPGLbig/NPSLbig/typeCounts6: reimplementation of the
//        PUBLISHED w84/K1541/K1542/K1553 formulas (verbatim
//        transcription of w84.js) - the "other system". Their agreement
//        with (i) is the content of the theorem, asserted per field.
//   (iii) direct: brute-force element sweep sum_g eps(g) Fix_6(g) plus
//        full orbit BFS over all C(q+1,6) subsets with per-orbit
//        stabilizer scan - verifies (i) and (ii) without any class
//        analysis.
//
// Modes:
//   node w86.js sweep [QMAX]    all prime powers <= QMAX (default 100000)
//   node w86.js direct q ...    brute-force verification at small q
//   node w86.js census           19-field published table cross-check
//   node w86.js expand           N_T1 quasi-polynomial table (mod 120)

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

// ---------------- GF(q) (w84.js, verbatim) ----------------
function makeGF(q) {
  let p = q, n = 1;
  outer: for (let pp = 2; pp * pp <= q; pp++) {
    if (!isPrime(pp) || q % pp !== 0) continue;
    let t = q, e = 0;
    while (t % pp === 0) { t /= pp; e++; }
    if (t === 1) { p = pp; n = e; break outer; } }
  const INF = q;
  let add, mul, neg, ALOG, LOG, SQ;
  const modPowInt = (b, e, m) => { let r = 1; b %= m; while (e) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; };
  if (n === 1) {
    add = (a, b) => (a + b) % p; mul = (a, b) => (a * b) % p; neg = a => (p - a) % p;
    let g = 1;
    if (p > 2) { const fac = [...new Set(factorize(p - 1))];
      for (let c = 2; c < p; c++) if (fac.every(d => modPowInt(c, (p - 1) / d, p) !== 1)) { g = c; break; } }
    ALOG = new Int32Array(p - 1); ALOG[0] = 1;
    for (let i = 1; i < p - 1; i++) ALOG[i] = ALOG[i - 1] * g % p;
    LOG = new Int32Array(p).fill(-1);
    for (let i = 0; i < p - 1; i++) LOG[ALOG[i]] = i;
    SQ = new Uint8Array(p); SQ[0] = 1;
    for (let i = 0; i < p - 1; i += 2) SQ[ALOG[i]] = 1;
  } else {
    const toDigits = v => { const r = new Array(n).fill(0); let t = v; for (let i = 0; i < n; i++) { r[i] = t % p; t = Math.floor(t / p); } return r; };
    const toInt = d => { let v = 0; for (let i = n - 1; i >= 0; i--) v = v * p + d[i]; return v; };
    let irr = null;
    const evalPoly = (c, x) => { let v = 1; for (let i = 0; i < n; i++) v = v * x % p;
      let px = 1; for (let i = 0; i < n; i++) { v += c[i] * px % p; px = px * x % p; } return v % p; };
    const dividesQuad = (c, q2) => {
      let a0 = 1, a1 = 0; const seq = [[1, 0]];
      for (let k = 1; k <= n; k++) { const u = a0, v = a1;
        a0 = ((-v * q2[0]) % p + p) % p; a1 = ((u - v * q2[1]) % p + p) % p; seq.push([a0, a1]); }
      let r0 = seq[n][0] % p, r1 = seq[n][1] % p;
      for (let i = 0; i < n; i++) { r0 = (r0 + c[i] * seq[i][0]) % p; r1 = (r1 + c[i] * seq[i][1]) % p; }
      return r0 === 0 && r1 === 0; };
    search: for (let v = 0; v < Math.pow(p, n); v++) {
      const c = toDigits(v);
      let bad = false;
      for (let x = 0; x < p; x++) if (evalPoly(c, x) === 0) { bad = true; break; }
      if (bad) continue;
      if (n >= 4) {
        for (let q0 = 0; q0 < p && !bad; q0++) for (let q1 = 0; q1 < p; q1++) {
          let red = false;
          for (let x = 0; x < p; x++) if ((x * x + q1 * x + q0) % p === 0) { red = true; break; }
          if (red) continue;
          if (dividesQuad(c, [q0, q1, 1])) { bad = true; break; } }
        if (bad) continue; }
      if (n >= 6) {
        const dividesCubic = (c, q3) => {
          let a0 = 1, a1 = 0, a2 = 0; const seq = [[1, 0, 0]];
          for (let k = 1; k <= n; k++) { const u = a0, v = a1, w = a2;
            a0 = ((-w * q3[0]) % p + p) % p; a1 = ((u - w * q3[1]) % p + p) % p; a2 = ((v - w * q3[2]) % p + p) % p;
            seq.push([a0, a1, a2]); }
          let r0 = seq[n][0] % p, r1 = seq[n][1] % p, r2 = seq[n][2] % p;
          for (let i = 0; i < n; i++) { r0 = (r0 + c[i] * seq[i][0]) % p; r1 = (r1 + c[i] * seq[i][1]) % p; r2 = (r2 + c[i] * seq[i][2]) % p; }
          return r0 === 0 && r1 === 0 && r2 === 0; };
        for (let q0 = 0; q0 < p && !bad; q0++) for (let q1 = 0; q1 < p && !bad; q1++) for (let q2 = 0; q2 < p; q2++) {
          let red = false;
          for (let x = 0; x < p; x++) if ((x * x * x + q2 * x * x + q1 * x + q0) % p === 0) { red = true; break; }
          if (red) continue;
          if (dividesCubic(c, [q0, q1, q2])) { bad = true; break; } }
        if (bad) continue; }
      irr = c; break search; }
    if (!irr) throw new Error('no irreducible poly q=' + q);
    const pmulmod = (a, b) => {
      const r = new Array(2 * n - 1).fill(0);
      for (let i = 0; i < n; i++) { if (!a[i]) continue; for (let j = 0; j < n; j++) r[i + j] = (r[i + j] + a[i] * b[j]) % p; }
      for (let d = 2 * n - 2; d >= n; d--) { const cc = r[d]; if (!cc) continue; r[d] = 0;
        for (let i = 0; i < n; i++) r[d - n + i] = (r[d - n + i] - cc * irr[i] % p + p) % p; }
      return r; };
    add = (a, b) => { const A = toDigits(a), B = toDigits(b); const R = new Array(n);
      for (let i = 0; i < n; i++) R[i] = (A[i] + B[i]) % p; return toInt(R); };
    mul = (a, b) => toInt(pmulmod(toDigits(a), toDigits(b)));
    neg = a => { const A = toDigits(a); const R = new Array(n);
      for (let i = 0; i < n; i++) R[i] = (p - A[i]) % p; return toInt(R); };
    const order = q - 1, fac = [...new Set(factorize(order))];
    let g = -1;
    for (let c = 2; c < q; c++) { let ok = true;
      for (const d of fac) { let r = 1, b = c, e = order / d;
        while (e) { if (e & 1) r = mul(r, b); b = mul(b, b); e >>= 1; } if (r === 1) { ok = false; break; } }
      if (ok) { g = c; break; } }
    if (g < 0) throw new Error('no primitive q=' + q);
    ALOG = new Int32Array(order); ALOG[0] = 1;
    for (let i = 1; i < order; i++) ALOG[i] = mul(ALOG[i - 1], g);
    LOG = new Int32Array(q).fill(-1);
    for (let i = 0; i < order; i++) LOG[ALOG[i]] = i;
    SQ = new Uint8Array(q); SQ[0] = 1;
    for (let k = 0; k < order; k++) SQ[ALOG[(2 * k) % order]] = 1;
    for (let a = 1; a < q; a++) for (let b = 1; b < q; b++)
      if (mul(a, b) === 0) throw new Error('zero divisors q=' + q); }
  const inv = v => { if (v === 0) throw new Error('inv0'); return ALOG[(q - 1 - LOG[v]) % (q - 1)]; };
  const div = (u, v) => u === 0 ? 0 : ALOG[(LOG[u] + q - 1 - LOG[v]) % (q - 1)];
  return { q, p, n, INF, add, mul, neg, inv, div, ALOG, LOG, SQ }; }

// ---------------- PGL(2,q) action (w84.js, verbatim) ----------------
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function makeAction(GF) {
  const q = GF.q, N = q + 1, INF = GF.INF;
  const Gorder = q * (q * q - 1);
  function applyM(a, b, c, d, x) {
    if (x === INF) return c === 0 ? INF : GF.div(a, c);
    const den = GF.add(GF.mul(c, x), d);
    if (den === 0) return INF;
    return GF.div(GF.add(GF.mul(a, x), b), den); }
  function permOf(a, b, c, d) { const P = new Int32Array(N);
    for (let x = 0; x < N; x++) P[x] = applyM(a, b, c, d, x); return P; }
  function orderOfPerm(P) { const seen = new Uint8Array(N); let lcm = 1;
    for (let x = 0; x < N; x++) { if (seen[x]) continue;
      let len = 0, y = x; while (!seen[y]) { seen[y] = 1; y = P[y]; len++; }
      lcm = lcm * len / gcd(lcm, len); } return lcm; }
  function fpCount(P) { let f = 0; for (let x = 0; x < N; x++) if (P[x] === x) f++; return f; }
  const nm1 = GF.neg(1);
  const gprim = GF.ALOG.length > 1 ? GF.ALOG[1] : 1;
  const gsq = GF.mul(gprim, gprim);
  const gensPgl = [[1, 1, 0, 1], [0, 1, 1, 0], [gprim, 0, 0, 1]];
  const gensPsl = [[1, 1, 0, 1], [gsq, 0, 0, 1], [0, nm1, 1, 0]];
  function* elements() {
    for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) yield [1, b, c, d];
    for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) yield [0, 1, c, d];
    for (let d = 0; d < q; d++) yield [0, 0, 1, d];
    yield [0, 0, 0, 1]; }
  const det = (a, b, c, d) => GF.add(GF.mul(a, d), GF.neg(GF.mul(b, c)));
  return { q, N, INF, Gorder, applyM, permOf, orderOfPerm, fpCount, gensPgl, gensPsl, elements, det }; }

// ---------------- combinadic ranking (w84.js, verbatim) ----------------
function makeRank(N) {
  const K = 6, C = [];
  for (let i = 0; i <= N; i++) { C.push(new Array(K + 1).fill(0)); C[i][0] = 1;
    for (let j = 1; j <= Math.min(i, K); j++) C[i][j] = C[i - 1][j - 1] + C[i - 1][j]; }
  const total = C[N][K];
  function rank(s) { let r = 0; for (let i = 0; i < K; i++) r += C[s[i]][i + 1]; return r; }
  function unrank(r) { const s = new Array(K);
    for (let i = K; i >= 1; i--) { let x = i - 1;
      while (C[x + 1][i] <= r) x++; s[i - 1] = x; r -= C[x][i]; }
    return s; }
  return { rank, unrank, total }; }
function insSort6(a) { for (let i = 1; i < 6; i++) { const v = a[i]; let j = i - 1;
  while (j >= 0 && a[j] > v) { a[j + 1] = a[j]; j--; } a[j + 1] = v; } }

// ================= NEW: direct brute-force verification =================
// Element sweep sum_g eps(g) Fix_6(g) + full orbit BFS + per-orbit stabilizer
// scan. No class analysis is used: this independently verifies both the
// twisted closed form (i) and the published formulas (ii).
function fix6FromCycles(cyc) {
  let s = 0n;
  if ((cyc.get(1) || 0) >= 6) s += binomBig(cyc.get(1), 6);          // 1+1+1+1+1+1 (identity)
  if ((cyc.get(2) || 0) >= 3) s += binomBig(cyc.get(2), 3);          // 2+2+2
  if ((cyc.get(1) || 0) >= 2 && (cyc.get(2) || 0) >= 2)
    s += binomBig(cyc.get(1), 2) * binomBig(cyc.get(2), 2);         // 1+1+2+2
  if ((cyc.get(3) || 0) >= 2) s += binomBig(cyc.get(3), 2);           // 3+3
  if ((cyc.get(1) || 0) >= 2 && (cyc.get(4) || 0) >= 1)
    s += binomBig(cyc.get(1), 2) * BigInt(cyc.get(4));               // 1+1+4
  if ((cyc.get(1) || 0) >= 1 && (cyc.get(5) || 0) >= 1)
    s += BigInt(cyc.get(1)) * BigInt(cyc.get(5));                     // 1+5
  if ((cyc.get(6) || 0) >= 1) s += BigInt(cyc.get(6));               // 6
  return s; }

function directBody(q, log) {
  const GF = makeGF(q), AC = makeAction(GF);
  const N = AC.N, Gorder = AC.Gorder, qodd = q % 2 === 1;
  // (1) full element sweep (skip singular representatives)
  let sumAll = 0n, sumPSL = 0n, sumEps = 0n, cnt = 0;
  for (const [a, b, c, d] of AC.elements()) {
    const D = AC.det(a, b, c, d);
    if (D === 0) continue;
    cnt++;
    const P = AC.permOf(a, b, c, d);
    const cyc = new Map();
    const seen = new Uint8Array(N);
    for (let x = 0; x < N; x++) { if (seen[x]) continue;
      let len = 0, y = x; while (!seen[y]) { seen[y] = 1; y = P[y]; len++; }
      cyc.set(len, (cyc.get(len) || 0) + 1); }
    const f6 = fix6FromCycles(cyc);
    sumAll += f6;
    const inPSL = GF.SQ[D] === 1;
    if (inPSL) sumPSL += f6;
    if (qodd) sumEps += (inPSL ? 1n : -1n) * f6; }
  if (BigInt(cnt) !== BigInt(Gorder)) throw new Error('element count q=' + q + ' ' + cnt);
  const Gb = BigInt(Gorder);
  if (sumAll % Gb !== 0n) throw new Error('Burnside non-integral q=' + q);
  const NPGL_dir = sumAll / Gb;
  const NPSL_dir = qodd ? (2n * sumPSL) / Gb : NPGL_dir;
  if (qodd && (2n * sumPSL) % Gb !== 0n) throw new Error('PSL Burnside non-integral q=' + q);
  let Gsplit_dir = 0n;
  if (qodd) {
    if (sumEps % Gb !== 0n) throw new Error('twisted non-integral q=' + q);
    Gsplit_dir = sumEps / Gb; }
  // (2) full orbit BFS over all C(q+1,6) subsets
  const RK = makeRank(N);
  const total = RK.total;
  const gp = AC.gensPgl.map(m => AC.permOf(m[0], m[1], m[2], m[3]));
  const gs = AC.gensPsl.map(m => AC.permOf(m[0], m[1], m[2], m[3]));
  const seen = new Uint8Array(total);
  const queue = new Int32Array(total);
  const tmp = new Int32Array(6);
  const reps = [], sizes = [];
  for (let start = 0; start < total; start++) {
    if (seen[start]) continue;
    let head = 0, tail = 0;
    queue[tail++] = start; seen[start] = 1; let size = 1;
    while (head < tail) { const r = queue[head++]; const s = RK.unrank(r);
      for (const P of gp) { for (let i = 0; i < 6; i++) tmp[i] = P[s[i]];
        insSort6(tmp); const r2 = RK.rank(tmp);
        if (!seen[r2]) { seen[r2] = 1; queue[tail++] = r2; size++; } } }
    reps.push(start); sizes.push(size); }
  // (3) per-orbit: stabilizer scan (T1 = trivial stab), PSL-BFS split test
  let t1 = 0, nSplit = 0;
  const inS = new Uint8Array(N);
  for (let oi = 0; oi < reps.length; oi++) {
    const rep = RK.unrank(reps[oi]);
    for (const x of rep) inS[x] = 1;
    let stabSize = 0, stabPSL = 0;
    for (const [a, b, c, d] of AC.elements()) {
      if (AC.det(a, b, c, d) === 0) continue;
      let ok = true;
      for (let i = 0; i < 6; i++) { const y = AC.applyM(a, b, c, d, rep[i]); if (!inS[y]) { ok = false; break; } }
      if (ok) { stabSize++; if (GF.SQ[AC.det(a, b, c, d)] === 1) stabPSL++; } }
    for (const x of rep) inS[x] = 0;
    if (stabSize !== Gorder / sizes[oi]) throw new Error('stab size q=' + q);
    if (!(stabPSL === stabSize || 2 * stabPSL === stabSize)) throw new Error('stab&PSL index q=' + q);
    if (stabSize === 1) t1++;
    // direct split test: PSL-BFS from the rep
    let split = false;
    if (qodd) {
      const seenP = new Set([reps[oi]]); const st = [reps[oi]];
      while (st.length) { const r = st.pop(); const s = RK.unrank(r);
        for (const P of gs) { for (let i = 0; i < 6; i++) tmp[i] = P[s[i]];
          insSort6(tmp); const r2 = RK.rank(tmp);
          if (!seenP.has(r2)) { seenP.add(r2); st.push(r2); } } }
      if (seenP.size !== (Gorder / 2) / stabPSL) throw new Error('stabPSL identity q=' + q);
      split = (2 * seenP.size === sizes[oi]);
      if (split !== (stabPSL === stabSize)) throw new Error('split disagreement q=' + q);
      if (split) nSplit++; } }
  // (4) closed-form cross-checks
  const tc = typeCounts6(q);
  const ck = (name, ok, detail) => { if (!ok) throw new Error('DIRECT FAIL ' + name + ' q=' + q + ' ' + (detail || '')); };
  ck('NPGL closed==direct', tc.NPGL === NPGL_dir, tc.NPGL + ' vs ' + NPGL_dir);
  ck('NPSL closed==direct', tc.NPSL === NPSL_dir, tc.NPSL + ' vs ' + NPSL_dir);
  ck('orbit count == NPGL', BigInt(reps.length) === NPGL_dir, reps.length + ' vs ' + NPGL_dir);
  ck('T1 direct==closed', BigInt(t1) === tc.N_T1, t1 + ' vs ' + tc.N_T1);
  ck('T1 direct==split-side', BigInt(t1) === tc.N_T1_split, t1 + ' vs ' + tc.N_T1_split);
  if (qodd) {
    ck('twisted sigma closed==sweep', gsplitSigma(q) === sumEps, gsplitSigma(q) + ' vs ' + sumEps);
    ck('Gsplit twist==direct', tc.GsplitTwist === Gsplit_dir, tc.GsplitTwist + ' vs ' + Gsplit_dir);
    ck('Gsplit direct==NPSL-NPGL', (NPSL_dir - NPGL_dir) === Gsplit_dir, '');
    ck('split orbits direct==Gsplit', BigInt(nSplit) === Gsplit_dir, nSplit + ' vs ' + Gsplit_dir);
  } else {
    ck('even q: no split', nSplit === 0 && Gsplit_dir === 0n, '');
  }
  log('q=' + q + ': |G|=' + cnt + ' orbits=' + reps.length + ' NPGL=' + NPGL_dir +
      ' NPSL=' + NPSL_dir + ' Gsplit=' + Gsplit_dir + ' (twist==burn==type)' +
      ' T1=' + t1 + ' splitOrbits=' + nSplit + '  ALL OK');
  return { q: q, NPGL: NPGL_dir.toString(), NPSL: NPSL_dir.toString(),
    Gsplit: Gsplit_dir.toString(), T1: t1, splitOrbits: nSplit }; }

// ================= census mode: published 19-field table =================
// Authoritative values: w84 README (research/experiments/w84-k6-psl-split-types-20261203),
// census 19 fields q <= 47, full C(q+1,6) enumeration.
function censusTable() {
  const T = {};
  const set = (q, types, npgl, npsl) => { T[q] = { types, NPGL: npgl, NPSL: npsl }; };
  set(5, { S5: 1 }, 1, 1);
  set(7, { D12sp: 1 }, 1, 1);
  set(8, { 'S3(0,1)': 1 }, 1, 1);
  set(9, { S4: 1, V4B: 1 }, 2, 3);
  set(11, { V4M: 1, C5: 1, D12ns: 1, 'S3(0,0)': 1 }, 4, 6);
  set(13, { C2s: 1, V4B: 1, C2n: 1, D12sp: 1, S4: 1 }, 5, 7);
  set(16, { C2u: 5, C5: 1, 'S3(2,1)': 2 }, 8, 8);
  set(17, { C2s: 2, T1: 1, C2n: 2, D12ns: 1, V4A: 1, V4B: 1, S4: 1, 'S3(0,0)': 1 }, 10, 15);
  set(19, { C2n: 3, T1: 2, C2s: 2, V4M: 3, D12sp: 1, 'S3(2,2)': 1, 'S3(2,0)': 1 }, 13, 19);
  set(23, { T1: 5, C2n: 5, C2s: 4, V4M: 4, D12ns: 1, 'S3(0,2)': 1, 'S3(0,0)': 2 }, 22, 34);
  set(25, { T1: 7, V4A: 2, C2n: 6, C2s: 6, V4B: 3, S5: 1, 'S3(2,2)': 1, 'S3(2,0)': 2 }, 28, 45);
  set(27, { T1: 10, C2n: 10, C2s: 4, V4M: 6, 'S3(1,2)': 4 }, 34, 54);
  set(29, { C2s: 8, T1: 13, C2n: 11, V4A: 3, V4B: 2, S4: 1, D12ns: 1, 'S3(0,2)': 2, 'S3(0,0)': 1 }, 42, 68);
  set(31, { C2s: 10, T1: 17, C2n: 12, V4M: 6, C5: 1, D12sp: 1, 'S3(2,2)': 2, 'S3(2,0)': 2 }, 51, 83);
  set(32, { C2u: 30, T1: 18, 'S3(0,1)': 5 }, 53, 53);
  set(37, { C2s: 17, T1: 34, C2n: 19, V4A: 3, V4B: 4, D12sp: 1, S4: 1, 'S3(2,2)': 2, 'S3(2,0)': 2 }, 83, 140);
  set(41, { C2s: 22, T1: 50, S4: 1, C2n: 24, V4A: 4, V4B: 4, D12ns: 1, C5: 1, 'S3(0,2)': 2, 'S3(0,0)': 3 }, 112, 192);
  set(43, { C2s: 24, T1: 60, C2n: 27, V4M: 9, D12sp: 1, 'S3(2,2)': 3, 'S3(2,0)': 3 }, 127, 217);
  set(47, { C2s: 30, T1: 83, C2n: 33, V4M: 10, D12ns: 1, 'S3(0,2)': 3, 'S3(0,0)': 4 }, 164, 284);
  return T; }
function censusMode(log) {
  const T = censusTable();
  let n = 0;
  for (const [qs, ref] of Object.entries(T)) {
    const q = Number(qs);
    const tc = typeCounts6(q);
    for (const [k, v] of Object.entries(ref.types)) {
      const mine = k === 'T1' ? tc.N_T1
        : k === 'C2s' ? tc.N_C2s : k === 'C2n' ? tc.N_C2n : k === 'C2u' ? tc.N_C2u
        : k === 'V4A' ? tc.N_V4A : k === 'V4B' ? tc.N_V4B : k === 'V4M' ? tc.N_V4M
        : k === 'C5' ? tc.N_C5 : k === 'D12sp' ? tc.N_D12sp : k === 'D12ns' ? tc.N_D12ns
        : k === 'S4' ? tc.N_S4 : k === 'S5' ? tc.N_S5
        : k.startsWith('S3(') ? tc['S3_' + k.slice(3, -1)] : undefined;
      if (mine === undefined) throw new Error('census unknown type ' + k);
      if (mine !== BigInt(v)) throw new Error('census type mismatch q=' + q + ' ' + k + ' ref=' + v + ' mine=' + mine); }
    if (tc.NPGL !== BigInt(ref.NPGL)) throw new Error('census NPGL q=' + q);
    if (tc.NPSL !== BigInt(ref.NPSL)) throw new Error('census NPSL q=' + q);
    const gref = ref.NPSL - ref.NPGL;
    if (tc.GsplitTwist !== BigInt(gref)) throw new Error('census G_split twist q=' + q);
    if (tc.GsplitBurn !== BigInt(gref)) throw new Error('census G_split burn q=' + q);
    n++;
    log('q=' + q + ': published table match (T1=' + tc.N_T1 + ', N_T1_split=' + tc.N_T1_split +
        ', G_split=' + tc.GsplitTwist + ' twist==burn==type)'); }
  log('# census: ' + n + '/19 published fields PASS (type vectors + NPGL/NPSL + G_split 3-way + T1 dual-path)');
}

// ================= sweep mode =================
function sweepMode(QMAX, log) {
  const qs = primePowersUpTo(QMAX);
  const t0 = Date.now();
  let n = 0, odd = 0; const t1s = [];
  for (const q of qs) {
    const tc = typeCounts6(q); n++;
    if (q % 2 === 1) { odd++; t1s.push(tc.N_T1); } }
  log('# sweep: ' + n + ' prime powers q <= ' + QMAX + ' (' + odd + ' odd) PASS in ' + (Date.now() - t0) + 'ms');
  log('#   per-field asserts: N_T1 resid == split-side (twisted), G_split twist == burn == type,');
  log('#   integrality + non-negativity of all type counts (w84) + G_split integrality (twisted)');
  log('#   first odd-q N_T1 values: ' + t1s.slice(0, 12).join(','));
  return n; }

// ================= expand mode: N_T1 quasi-polynomial (mod 120) =================
function gcdInt(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function cubicFit(pts) { // 4 points -> rational cubic coefficients (Cramer)
  const A = pts.map(({ p }) => { const P = BigInt(p); return [P * P * P, P * P, P, 1n]; });
  const b = pts.map(({ n }) => n);
  const detM = (M) => { const n = M.length; if (n === 1) return M[0][0];
    let s = 0n; for (let j = 0; j < n; j++) { const minor = M.slice(1).map(row => row.filter((_, c) => c !== j));
      s += (j % 2 === 0 ? 1n : -1n) * M[0][j] * detM(minor); } return s; };
  const D = detM(A);
  if (D === 0n) throw new Error('singular interpolation');
  const cols = [0, 1, 2, 3].map(k => A.map((row, i) => row.map((v, c) => c === k ? b[i] : v)));
  return { a3: fr(detM(cols[0]), D), a2: fr(detM(cols[1]), D),
           a1: fr(detM(cols[2]), D), a0: fr(detM(cols[3]), D) }; }
function evalCubic(sol, p) {
  return fToInt(fAdd(fAdd(fMul(sol.a3, fr(p * p * p)), fMul(sol.a2, fr(p * p))),
    fAdd(fMul(sol.a1, fr(p)), sol.a0)), 'cubic value'); }
function fmtFr(c) { return c.d === 1n ? c.n.toString() : c.n + '/' + c.d; }
function expandMode(log) {
  const classes = [];
  for (let r = 1; r < 120; r++) if (gcdInt(r, 120) === 1) classes.push(r);
  const byClass = new Map(classes.map(r => [r, []]));
  outer: for (let p = 7; p < 400000; p++) {
    if (!isPrime(p)) continue;
    const arr = byClass.get(p % 120);
    if (arr && arr.length < 6) arr.push(p);
    let full = true;
    for (const r of classes) if (byClass.get(r).length < 6) { full = false; break; }
    if (full) break outer; }
  let rows = 0;
  for (const r of classes) {
    const ps = byClass.get(r);
    if (ps.length < 6) throw new Error('insufficient primes class ' + r);
    const pts = ps.slice(0, 4).map(p => ({ p, n: typeCounts6(p).N_T1 }));
    const sol = cubicFit(pts);
    for (const p of ps.slice(4, 6)) {
      const want = typeCounts6(p).N_T1;
      const got = evalCubic(sol, BigInt(p));
      if (got !== want) throw new Error('quasi-poly verify fail class ' + r + ' p=' + p +
        ' poly=' + got + ' closed=' + want); }
    log('p === ' + r + ' (mod 120): N_T1 = (' + fmtFr(sol.a3) + ')p^3 + (' + fmtFr(sol.a2) +
        ')p^2 + (' + fmtFr(sol.a1) + ')p + (' + fmtFr(sol.a0) + ')   [fit ' + ps.slice(0, 4).join(',') +
        ' verified ' + ps.slice(4, 6).join(',') + ']');
    rows++; }
  log('# expand: ' + rows + ' residue classes mod 120 (phi(120) = 32), cubic per class,');
  log('#   4-point rational interpolation + 2-point independent verification each');
  // ---- collapsed form check (empirical collapse extracted from the 32 fits) ----
  // All 32 classes share the cubic part (p^3 - 24p^2 + 201p)/720; only the
  // constant varies, and it collapses to  -2c(p)/720  with
  //   c(p) = c12(p mod 12) + 72*[5 | p-1],
  //   c12 = {1: 377, 5: 337, 7: 287, 11: 247}.
  // Verify this collapsed closed form on ALL primes 7 <= p < 200000.
  const c12 = { 1: 377, 5: 337, 7: 287, 11: 247 };
  let chk = 0;
  for (let p = 7; p < 200000; p++) {
    if (!isPrime(p)) continue;
    const c = BigInt(c12[p % 12] + ((p - 1) % 5 === 0 ? 72 : 0));
    const P = BigInt(p);
    const want = (P * P * P - 24n * P * P + 201n * P - 2n * c) / 720n;
    if ((P * P * P - 24n * P * P + 201n * P - 2n * c) % 720n !== 0n)
      throw new Error('collapsed form non-integral p=' + p);
    if (want !== typeCounts6(p).N_T1)
      throw new Error('collapsed form mismatch p=' + p + ' ' + want + ' vs ' + typeCounts6(p).N_T1);
    chk++; }
  log('# collapsed form: N_T1(p) = (p^3 - 24p^2 + 201p - 2c)/720,');
  log('#   c = c12(p mod 12) + 72*[5|p-1], c12 = {1:377, 5:337, 7:287, 11:247},');
  log('#   verified on all ' + chk + ' primes 7 <= p < 200000'); }

// ---------------- main ----------------
function main() {
  const mode = process.argv[2] || 'sweep';
  const args = process.argv.slice(3);
  const lines = [];
  const log = (s) => { lines.push(s); console.log(s); };
  log('# w86: N_T1 independent closed form via twisted Burnside (K1558)');
  log('# mode=' + mode + ' date=' + new Date().toISOString());
  if (mode === 'sweep') {
    sweepMode(Number(args[0] || 100000), log);
  } else if (mode === 'direct') {
    for (const qs of args.map(Number)) directBody(qs, log);
  } else if (mode === 'census') {
    censusMode(log);
  } else if (mode === 'expand') {
    expandMode(log);
  } else { throw new Error('unknown mode ' + mode); }
  if (!fs.existsSync(OUTDIR)) fs.mkdirSync(OUTDIR, { recursive: true });
  fs.writeFileSync(path.join(OUTDIR, 'w86_' + mode + '.txt'), lines.join('\n') + '\n');
}
main();
