#!/usr/bin/env node
'use strict';
// w84: k=6 PSL orbit-splitting, type-resolved universal decomposition.
//
// NEW in w84 (beyond K1546/K1549-K1556):
//  - Closed forms for N_V4A, N_V4B, N_V4M, N_C2s, N_C2n (odd q), N_C2u (char 2),
//    solved from the involution/V4 pair-counting identities E1/E2/E3A/E3B/E3M/E1c2.
//  - Main identity: G_split(6,q) = N^PSL - N^PGL decomposed per type:
//      G_split = N_T1 + N_C5 + [q=1(4)](N_C2s+N_V4A) + [q=3(4)]N_C2n
//                + sum_c [cond_c] nExact_c + [12|q-1]N_D12sp + [8|q-1]N_S4
//                + [f even]N_S5
//    asserted for ALL prime powers (levelA), per-orbit at census q, and
//    constructively at witness q.
//  - Type inventory exclusions re-proved: A4 (V4 has no common fixed point +
//    6-orbit forces the octahedron), C2-exact => part 2+2+2 (fp-pair in S
//    forces V4 = {1,-x, xy/t, -xy/t} into stab).
//
// Modes:
//   node w84.js levelA [QMAX]     all prime powers <= QMAX
//   node w84.js census q ...      full C(q+1,6) orbit census
//   node w84.js witness q ...     constructive typed hexads
//   node w84.js types q ...       print closed-form type table

const fs = require('fs');
const path = require('path');
const OUTDIR = path.join(__dirname, 'outputs');

// ---------------- number theory (w83, verbatim) ----------------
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

// ---------------- K1541/K1542 Burnside closed forms (w83, verbatim) -----------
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

// ---------------- exact rationals ----------------
function gcdB(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fr(n, d = 1n) { if (typeof n === 'number') n = BigInt(n); if (typeof d === 'number') d = BigInt(d);
  if (d < 0n) { n = -n; d = -d; } const g = gcdB(n, d) || 1n; return { n: n / g, d: d / g }; }
const F0 = fr(0n), F1 = fr(1n);
function fAdd(a, b) { return fr(a.n * b.d + b.n * a.d, a.d * b.d); }
function fSub(a, b) { return fr(a.n * b.d - b.n * a.d, a.d * b.d); }
function fMul(a, b) { return fr(a.n * b.n, a.d * b.d); }
function fToInt(a, what) { if (a.d !== 1n) throw new Error('non-integer ' + what + ' = ' + a.n + '/' + a.d); return a.n; }
function fEq(a, b) { return a.n === b.n && a.d === b.d; }

// ---------------- k=6 type closed forms ----------------
// S3-regular classes: '2,2' '2,0' '0,2' '0,0' (char not 2,3), '1,2' (char 3),
// '2,1' '0,1' (char 2).  Key = (fp(sigma),fp(tau)).
function classesAt(q) { const out = [];
  if (q % 2 === 0) { if ((q - 1) % 3 === 0) out.push('2,1'); if ((q + 1) % 3 === 0) out.push('0,1'); return out; }
  if (q % 3 === 0) { out.push('1,2'); return out; }
  if ((q - 1) % 3 === 0) out.push('2,2', '2,0');
  if ((q + 1) % 3 === 0) out.push('0,2', '0,0');
  return out; }

// K1553 per-class nExact (rational; corrections gated as derived and
// cross-checked at q=5..41, 25, 27, 125 in the w84 derivation).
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
  // ---- V4 counts (E3A/B/M solved) ----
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
  // ---- C2 counts (E1/E2 solved) ----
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
  // ---- integrality + non-negativity ----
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
  // ---- G_split decomposition ----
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
  return out; }

// E5/E6 identities (independent universal checks)
function e56(q, tc) { const charP = factorize(q)[0];
  const lhs5 = 4n * BigInt(charP !== 5 && (q - 1) % 5 === 0 ? 1 : 0) + BigInt(charP === 5 ? 1 : 0);
  if (lhs5 !== 4n * tc.N_C5 + tc.N_S5) return false;
  const g6 = charP !== 2 && charP !== 3;
  if (BigInt(g6 && (q - 1) % 6 === 0 ? 1 : 0) !== tc.N_D12sp + BigInt(charP === 5 && (q - 1) % 6 === 0 ? 1 : 0)) return false;
  if (BigInt(g6 && (q + 1) % 6 === 0 ? 1 : 0) !== tc.N_D12ns + BigInt(charP === 5 && (q + 1) % 6 === 0 ? 1 : 0)) return false;
  return true; }

// ---------------- GF(q) (w83, verbatim) ----------------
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
          // x^k mod (x^3+q3[2]x^2+q3[1]x+q3[0]) via 3-dim linear recurrence
          let a0 = 1, a1 = 0, a2 = 0; const seq = [[1, 0, 0]];
          for (let k = 1; k <= n; k++) { const u = a0, v = a1, w = a2;
            a0 = ((-w * q3[0]) % p + p) % p; a1 = ((u - w * q3[1]) % p + p) % p; a2 = ((v - w * q3[2]) % p + p) % p;
            seq.push([a0, a1, a2]); }
          let r0 = seq[n][0] % p, r1 = seq[n][1] % p, r2 = seq[n][2] % p;
          for (let i = 0; i < n; i++) { r0 = (r0 + c[i] * seq[i][0]) % p; r1 = (r1 + c[i] * seq[i][1]) % p; r2 = (r2 + c[i] * seq[i][2]) % p; }
          return r0 === 0 && r1 === 0 && r2 === 0; };
        for (let q0 = 0; q0 < p && !bad; q0++) for (let q1 = 0; q1 < p && !bad; q1++) for (let q2 = 0; q2 < p; q2++) {
          // monic cubic reducible iff it has a linear factor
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

// ---------------- PGL(2,q) action (w83, verbatim) ----------------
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

// ---------------- combinadic ranking for 6-subsets ----------------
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

// ---------------- Level B: full census (k=6) ----------------
function censusBody6(q) {
  const GF = makeGF(q), AC = makeAction(GF);
  const N = AC.N, Gorder = AC.Gorder;
  const charP = GF.p, f = GF.n;
  const RK = makeRank(N);
  const total = RK.total;
  const gp = AC.gensPgl.map(m => AC.permOf(m[0], m[1], m[2], m[3]));
  const gs = AC.gensPsl.map(m => AC.permOf(m[0], m[1], m[2], m[3]));
  // generator sanity (w83)
  { const seen = new Uint8Array(N); const qq = [0]; seen[0] = 1;
    for (let h = 0; h < qq.length; h++) for (const P of gs) { const y = P[qq[h]]; if (!seen[y]) { seen[y] = 1; qq.push(y); } }
    if (qq.length !== N) throw new Error('PSL gens not transitive q=' + q);
    const seenG = new Uint8Array(N); const qg = [0]; seenG[0] = 1;
    for (let h = 0; h < qg.length; h++) for (const P of gp) { const y = P[qg[h]]; if (!seenG[y]) { seenG[y] = 1; qg.push(y); } }
    if (qg.length !== N) throw new Error('PGL gens not transitive q=' + q); }
  const seen = new Uint8Array(total);
  const queue = new Int32Array(total);
  const inS = new Uint8Array(N);
  const tmp = new Int32Array(6);
  const counts = {}; const S3c = {};
  let nOrbits = 0, nSplit = 0;
  const splitByType = {};
  for (let start = 0; start < total; start++) {
    if (seen[start]) continue;
    let head = 0, tail = 0;
    queue[tail++] = start; seen[start] = 1;
    let size = 1;
    while (head < tail) { const r = queue[head++]; const s = RK.unrank(r);
      for (const P of gp) { for (let i = 0; i < 6; i++) tmp[i] = P[s[i]];
        insSort6(tmp); const r2 = RK.rank(tmp);
        if (!seen[r2]) { seen[r2] = 1; queue[tail++] = r2; size++; } } }
    if (Gorder % size !== 0) throw new Error('orbit size indivisible q=' + q + ' size=' + size);
    const rep = RK.unrank(start);
    for (const x of rep) inS[x] = 1;
    const stabEls = [];
    for (const el of AC.elements()) { const [a, b, c, d] = el;
      if (AC.det(a, b, c, d) === 0) continue;
      let ok = true;
      for (let i = 0; i < 6; i++) { const y = AC.applyM(a, b, c, d, rep[i]); if (!inS[y]) { ok = false; break; } }
      if (ok) stabEls.push(el); }
    for (const x of rep) inS[x] = 0;
    const stabSize = stabEls.length;
    if (stabSize !== Gorder / size) throw new Error('stab mismatch q=' + q + ' orbit=' + start);
    // orders + fp profiles
    const orders = new Map(); let stabPSL = 0;
    let fp3 = null; const invFps = []; let fp6 = null;
    for (const [a, b, c, d] of stabEls) {
      if (GF.SQ[AC.det(a, b, c, d)] === 1) stabPSL++;
      const P = AC.permOf(a, b, c, d);
      const ord = AC.orderOfPerm(P);
      orders.set(ord, (orders.get(ord) || 0) + 1);
      const fp = AC.fpCount(P);
      if (ord === 3) { if (fp3 === null) fp3 = fp; else if (fp3 !== fp) throw new Error('L3 sigma q=' + q); }
      if (ord === 2) invFps.push(fp);
      if (ord === 6) { if (fp6 === null) fp6 = fp; else if (fp6 !== fp) throw new Error('D12 flavor mix q=' + q); } }
    const has = o => orders.has(o);
    // part structure
    const part = (function () {
      const idxOf = new Map(); rep.forEach((x, i) => idxOf.set(x, i));
      const perms = stabEls.map(([a, b, c, d]) => { const P = AC.permOf(a, b, c, d);
        const p6 = new Array(6); for (let i = 0; i < 6; i++) p6[i] = idxOf.get(P[rep[i]]); return p6; });
      const vis = new Array(6).fill(false); const sizes = [];
      for (let s = 0; s < 6; s++) { if (vis[s]) continue; let cnt = 0; const st = [s]; vis[s] = true;
        while (st.length) { const x = st.pop(); cnt++;
          for (const P of perms) { const y = P[x]; if (!vis[y]) { vis[y] = true; st.push(y); } } }
        sizes.push(cnt); }
      return sizes.sort((a, b) => b - a).join('+'); })();
    let type, cls = null;
    if (stabSize === 1) { type = 'T1'; if (part !== '1+1+1+1+1+1') throw new Error('T1 part q=' + q); }
    else if (stabSize === 5) { type = 'C5';
      if (!(orders.get(5) === 4)) throw new Error('C5 profile q=' + q);
      if (part !== '5+1') throw new Error('C5 part=' + part + ' q=' + q); }
    else if (stabSize === 2 && has(2)) {
      const fp = invFps[0];
      type = fp === 2 ? 'C2s' : fp === 0 ? 'C2n' : fp === 1 ? 'C2u' : (() => { throw new Error('C2 fp=' + fp); })();
      if (part !== '2+2+2') throw new Error('C2 part=' + part + ' q=' + q + ' (C2-exact must be 2+2+2)'); }
    else if (stabSize === 4) {
      if (has(4)) throw new Error('order-4 in stab4 q=' + q + ' (C4/D4 impossible, K1546 Thm3)');
      const ns = invFps.filter(x => x === 2).length;
      if (ns === 3) type = 'V4A'; else if (ns === 1) type = 'V4B'; else if (ns === 2) type = 'V4M';
      else throw new Error('V4N orbit q=' + q + ' (expected impossible: all orbits size 4)');
      if (part !== '4+2') throw new Error('V4 part=' + part + ' q=' + q); }
    else if (stabSize === 6) {
      if (has(6)) throw new Error('C6 stab q=' + q + ' (K1550 lemma2)');
      if (!(orders.get(3) === 2 && orders.get(2) === 3)) throw new Error('stab6 profile q=' + q);
      if (new Set(invFps).size !== 1) throw new Error('L3 tau q=' + q);
      cls = fp3 + ',' + invFps[0]; type = 'S3';
      if (part !== '6') throw new Error('S3 part q=' + q); }
    else if (stabSize === 12) {
      if (!has(6) || !(orders.get(6) === 2 && orders.get(3) === 2)) throw new Error('D12 profile q=' + q);
      type = fp6 === 2 ? 'D12sp' : 'D12ns';
      if (part !== '6') throw new Error('D12 part q=' + q); }
    else if (stabSize === 24) {
      if (!(has(4) && orders.get(4) === 6 && orders.get(3) === 8 && orders.get(2) === 9))
        throw new Error('S4 profile q=' + q);
      type = 'S4'; if (part !== '6') throw new Error('S4 part q=' + q); }
    else if (stabSize === 120) {
      if (charP !== 5) throw new Error('stab120 outside char5 q=' + q);
      if (!(orders.get(5) === 24 && orders.get(6) === 20 && orders.get(4) === 30 && orders.get(3) === 20 && orders.get(2) === 25))
        throw new Error('S5 profile q=' + q);
      type = 'S5'; if (part !== '6') throw new Error('S5 part q=' + q); }
    else throw new Error('UNKNOWN STAB ' + stabSize + ' q=' + q + ' orders=' + [...orders] + ' part=' + part + ' rep=' + rep);
    // split
    if (!(stabPSL === stabSize || 2 * stabPSL === stabSize)) throw new Error('stab&PSL index q=' + q);
    let split;
    if (q % 2 === 0) split = false;
    else {
      split = (stabPSL === stabSize);
      const seenP = new Set([start]); const q2 = [start];
      while (q2.length) { const r = q2.pop(); const s = RK.unrank(r);
        for (const P of gs) { for (let i = 0; i < 6; i++) tmp[i] = P[s[i]];
          insSort6(tmp); const r2 = RK.rank(tmp);
          if (!seenP.has(r2)) { seenP.add(r2); q2.push(r2); } } }
      const sizePSL = seenP.size;
      if (sizePSL !== (Gorder / 2) / stabPSL) throw new Error('stabPSL identity q=' + q);
      if (split !== (2 * sizePSL === size)) throw new Error('split disagreement q=' + q); }
    // split law
    let law;
    if (q % 2 === 0) law = false;
    else switch (type) {
      case 'T1': law = true; break;
      case 'C5': law = true; break;
      case 'C2s': law = q % 4 === 1; break;
      case 'C2n': law = q % 4 === 3; break;
      case 'V4A': law = q % 4 === 1; break;
      case 'V4B': case 'V4M': law = false; break;
      case 'S3': law = (q % 3 === 0) ? q % 4 === 1 :
        (Number(cls.split(',')[1]) === 2 ? q % 4 === 1 : q % 4 === 3); break;
      case 'D12sp': law = (q - 1) % 12 === 0; break;
      case 'D12ns': law = false; break;
      case 'S4': law = (q - 1) % 8 === 0; break;
      case 'S5': law = f % 2 === 0; break; }
    if (split !== law) throw new Error('SPLIT LAW q=' + q + ' type=' + type + ' cls=' + cls + ' split=' + split + ' law=' + law);
    if (split) nSplit++;
    if (type === 'S3') S3c[cls] = (S3c[cls] || 0) + 1; else counts[type] = (counts[type] || 0) + 1;
    splitByType[type] = splitByType[type] || [0, 0]; splitByType[type][split ? 1 : 0]++;
    nOrbits++; }
  // ---- closed-form comparison ----
  const tc = typeCounts6(q);
  const errs = [];
  for (const [t, key] of Object.entries({ T1: 'N_T1', C2s: 'N_C2s', C2n: 'N_C2n', C2u: 'N_C2u',
      V4A: 'N_V4A', V4B: 'N_V4B', V4M: 'N_V4M', C5: 'N_C5', D12sp: 'N_D12sp',
      D12ns: 'N_D12ns', S4: 'N_S4', S5: 'N_S5' })) {
    const got = BigInt(counts[t] || 0);
    if (got !== tc[key]) errs.push(t + ': census=' + got + ' closed=' + tc[key]); }
  for (const ck of classesAt(q)) { const got = BigInt(S3c[ck] || 0);
    if (got !== tc['S3_' + ck]) errs.push('S3(' + ck + '): census=' + got + ' closed=' + tc['S3_' + ck]); }
  if (BigInt(nOrbits) !== tc.NPGL) errs.push('NPGL: census=' + nOrbits + ' burn=' + tc.NPGL);
  if (q % 2 === 1 && BigInt(nSplit) !== tc.GsplitBurn) errs.push('nSplit: census=' + nSplit + ' burn=' + tc.GsplitBurn);
  // ---- E1/E2/E3/E1c2 verification with census counts ----
  const eCheck = verifyE(q, counts, S3c, tc);
  return { q, nOrbits, nSplit, counts, S3c, splitByType, errs, eCheck,
    NPGL: tc.NPGL.toString(), NPSL: tc.NPSL.toString(), Gsplit: tc.GsplitBurn.toString() }; }

function verifyE(q, counts, S3c, tc) {
  const res = {};
  const G = BigInt(q * (q * q - 1));
  const charP = factorize(q)[0], f = Math.round(Math.log(q) / Math.log(charP));
  if (q % 2 === 0) {
    const lhs = BigInt(q * q - 1) * binomBig(q / 2, 3);
    const rhs = (G / 2n) * (tc.N_C2u + tc.S3tot);
    res.E1c2 = lhs === rhs; return res; }
  const e8 = (q - 1) % 8 === 0, e12m = (q - 1) % 12 === 0, e12p = (q + 1) % 12 === 0;
  const m = (q - 1) / 2, mp = (q + 1) / 2;
  let sInvS3 = 0n, nsInvS3 = 0n;
  for (const ck of Object.keys(S3c)) { const c2 = Number(ck.split(',')[1]);
    if (c2 === 2) sInvS3 += BigInt(S3c[ck] || 0); else nsInvS3 += BigInt(S3c[ck] || 0); }
  const C = (n, k) => binomBig(n, k);
  // E1: (q(q+1)/2)(C(m,2)+C(m,3)) = |G| * [ N_C2s/2 + 3N_V4A/4 + N_V4B/4
  //   + N_V4M/2 + sum_{s-inv}nExact/2 + D12sp*s12sp/12 + D12ns*s12ns/12
  //   + S4*sS4/24 + S5*sS5/120 ]
  const lhs1 = BigInt(q * (q + 1) / 2) * (C(BigInt(m), 2n) + C(BigInt(m), 3n));
  let r1 = fAdd(fr(tc.N_C2s, 2n), fMul(fr(3n, 4n), fr(tc.N_V4A)));
  r1 = fAdd(r1, fr(tc.N_V4B, 4n));
  r1 = fAdd(r1, fMul(fr(1n, 2n), fr(tc.N_V4M)));
  r1 = fAdd(r1, fr(sInvS3, 2n));
  r1 = fAdd(r1, fMul(fr(tc.N_D12sp), fr(BigInt(4 + 3 * (e12m ? 1 : 0)), 12n)));
  r1 = fAdd(r1, fMul(fr(tc.N_D12ns), fr(BigInt(3 + 3 * (e12p ? 1 : 0)), 12n)));
  r1 = fAdd(r1, fMul(fr(tc.N_S4), fr(BigInt(3 + 6 * (e8 ? 1 : 0)), 24n)));
  r1 = fAdd(r1, fMul(fr(tc.N_S5), fr(BigInt(f % 2 === 0 ? 25 : 15), 120n)));
  res.E1 = fEq(fr(lhs1), fMul(fr(G), r1));
  // E2: (q(q-1)/2) C(mp,3) = |G| * [ N_C2n/2 + N_V4B/2 + N_V4M/4
  //   + sum_{ns-inv}nExact/2 + D12sp*n12sp/12 + D12ns*n12ns/12 + S4*nS4/24 + S5*nS5/120 ]
  const lhs2 = BigInt(q * (q - 1) / 2) * C(BigInt(mp), 3n);
  let r2 = fAdd(fr(tc.N_C2n, 2n), fMul(fr(1n, 2n), fr(tc.N_V4B)));
  r2 = fAdd(r2, fMul(fr(1n, 4n), fr(tc.N_V4M)));
  r2 = fAdd(r2, fr(nsInvS3, 2n));
  r2 = fAdd(r2, fMul(fr(tc.N_D12sp), fr(BigInt(3 * (e12m ? 0 : 1)), 12n)));
  r2 = fAdd(r2, fMul(fr(tc.N_D12ns), fr(BigInt(1 + 3 * (e12p ? 0 : 1)), 12n)));
  r2 = fAdd(r2, fMul(fr(tc.N_S4), fr(BigInt(6 * (e8 ? 0 : 1)), 24n)));
  r2 = fAdd(r2, fMul(fr(tc.N_S5), fr(BigInt(f % 2 === 0 ? 0 : 10), 120n)));
  res.E2 = fEq(fr(lhs2), fMul(fr(G), r2));
  if (q % 4 === 1) {
    const lhsA = (G / 24n) * BigInt(3 * (q - 5) / 4 + 1);
    const rhsA = fMul(fr(G), fAdd(fAdd(fr(tc.N_V4A, 4n), fMul(fr(tc.N_S4), fr(BigInt(1 + 3 * (e8 ? 1 : 0)), 24n))),
      fAdd(fMul(fr(tc.N_D12sp), fr(BigInt(3 * (e12m ? 1 : 0)), 12n)), fMul(fr(tc.N_S5), fr(BigInt(f % 2 === 0 ? 20 : 5), 120n)))));
    res.E3A = fEq(fr(lhsA), rhsA);
    const lhsB = (G / 8n) * BigInt((q - 1) / 4);
    const rhsB = fMul(fr(G), fAdd(fAdd(fr(tc.N_V4B, 4n), fMul(fr(tc.N_S4), fr(BigInt(3 * (e8 ? 0 : 1)), 24n))),
      fAdd(fMul(fr(tc.N_D12ns), fr(BigInt(3 * (e12p ? 0 : 1)), 12n)), fMul(fr(tc.N_S5), fr(BigInt(f % 2 === 0 ? 0 : 15), 120n)))));
    res.E3B = fEq(fr(lhsB), rhsB); }
  if (q % 4 === 3) {
    const lhsM = (G / 8n) * BigInt((q - 3) / 2);
    const rhsM = fMul(fr(G), fAdd(fr(tc.N_V4M, 4n),
      fAdd(fMul(fr(tc.N_D12sp), fr(BigInt(3 * (e12m ? 0 : 1)), 12n)),
           fMul(fr(tc.N_D12ns), fr(BigInt(3 * (e12p ? 1 : 0)), 12n)))));
    res.E3M = fEq(fr(lhsM), rhsM); }
  return res; }

// ---------------- Level C: witness (k=6) ----------------
function witnessBody6(q) {
  const GF = makeGF(q), AC = makeAction(GF);
  const N = AC.N, INF = AC.INF, Gorder = AC.Gorder;
  const charP = GF.p, f = GF.n;
  const MUL = GF.mul, ADD = GF.add, NEG = GF.neg, DIV = GF.div;
  const res = { q, checks: [], fail: [] };
  const chk = (name, ok, info) => { res.checks.push({ name, ok: !!ok, info: info === undefined ? null : info });
    if (!ok) res.fail.push(name + (info !== undefined ? ' ' + JSON.stringify(info) : '')); };
  const mmul = (A, B) => [ADD(MUL(A[0], B[0]), MUL(A[1], B[2])),
    ADD(MUL(A[0], B[1]), MUL(A[1], B[3])),
    ADD(MUL(A[2], B[0]), MUL(A[3], B[2])),
    ADD(MUL(A[2], B[1]), MUL(A[3], B[3]))];
  const isScalar = m => m[0] === m[3] && m[1] === 0 && m[2] === 0;
  const matpow = (m, e) => { let r = [1, 0, 0, 1], b = m.slice();
    while (e > 0) { if (e & 1) r = mmul(r, b); b = mmul(b, b); e >>= 1; } return r; };
  const propEq = (a, b) => { // a ~ scalar * b ?
    for (let s = 0; s < GF.q; s++) { if (GF.SQ[0] === undefined) break;
      if (a[0] === MUL(s, b[0]) && a[1] === MUL(s, b[1]) && a[2] === MUL(s, b[2]) && a[3] === MUL(s, b[3])) return true; }
    return false; };
  const fpsOf = m => AC.fpCount(AC.permOf(m[0], m[1], m[2], m[3]));
  const orderOf = m => { const P = AC.permOf(m[0], m[1], m[2], m[3]); return AC.orderOfPerm(P); };
  function stabScan(S) { const inS = new Uint8Array(N); for (const x of S) inS[x] = 1;
    const els = [];
    for (const el of AC.elements()) { const [a, b, c, d] = el;
      if (AC.det(a, b, c, d) === 0) continue;
      let ok = true;
      for (let i = 0; i < S.length; i++) { const y = AC.applyM(a, b, c, d, S[i]); if (!inS[y]) { ok = false; break; } }
      if (ok) els.push(el); }
    for (const x of S) inS[x] = 0; return els; }
  const pslCount = els => els.filter(([a, b, c, d]) => GF.SQ[AC.det(a, b, c, d)] === 1).length;
  const ordersMap = els => { const om = new Map();
    for (const m of els) { const o = orderOf(m); om.set(o, (om.get(o) || 0) + 1); } return om; };
  const beta = () => { for (let x = 2; x < GF.q; x++) if (!GF.SQ[x]) return x; throw new Error('no nonsquare'); };
  const gammaSq = () => { for (let x = 2; x < GF.q; x++) if (GF.SQ[x] && x !== 1) return x; throw new Error('no square!=1'); };
  function orbitSizes(gens) { const vis = new Uint8Array(N); const sizes = [];
    const perms = gens.map(m => AC.permOf(m[0], m[1], m[2], m[3]));
    for (let s = 0; s < N; s++) { if (vis[s]) continue; let cnt = 0; const st = [s]; vis[s] = 1;
      while (st.length) { const x = st.pop(); cnt++;
        for (const P of perms) { const y = P[x]; if (!vis[y]) { vis[y] = 1; st.push(y); } } }
      sizes.push(cnt); } return sizes; }
  function findNonsplitOrder(ord) { // [[0,A],[1,t]] scan, fp must be 0
    for (let A = 1; A < GF.q; A++) for (let t = 0; t < GF.q; t++) {
      const m = [0, A, 1, t];
      if (!isScalar(matpow(m, ord))) continue;
      if (isScalar(m)) continue;
      let proper = false;
      for (let d = 1; d < ord; d++) if (ord % d === 0 && isScalar(matpow(m, d))) { proper = true; break; }
      if (proper) continue;
      if (fpsOf(m) !== 0) continue;
      return m; }
    return null; }
  const normKey = m => { let s = 0; for (let i = 0; i < 4; i++) if (m[i] !== 0) { s = m[i]; break; }
    if (s === 0) return '0,0,0,0'; const iv = DIV(1, s);
    return [0, 1, 2, 3].map(i => MUL(m[i], iv)).join(','); };
  function freeS3s(stab, S) { const inS = new Uint8Array(N); for (const x of S) inS[x] = 1;
    const byO = {}; for (const m of stab) { const o = orderOf(m); (byO[o] = byO[o] || []).push(m); }
    const seen = new Set(); let count = 0; const classes = [];
    if (!byO[3]) return { count: 0, classes };
    for (const sig of byO[3]) for (const tau of (byO[2] || [])) {
      const sinv = [sig[3], NEG(sig[1]), NEG(sig[2]), sig[0]];
      const cc = mmul(mmul(tau, sig), [tau[3], NEG(tau[1]), NEG(tau[2]), tau[0]]);
      if (!propEq(cc, sinv)) continue;
      const els = [sig, mmul(sig, sig), tau, mmul(tau, sig), mmul(tau, mmul(sig, sig))];
      const key = els.map(normKey).sort().join(';');
      if (seen.has(key)) continue; seen.add(key);
      let free = true;
      for (const m of els) for (const x of S) if (AC.applyM(m[0], m[1], m[2], m[3], x) === x) { free = false; break; }
      if (free) { count++; classes.push(fpsOf(sig) + ',' + fpsOf(tau)); } }
    return { count, classes }; }
  function v4Content(stab) { const invs = stab.filter(m => { const o = orderOf(m); return o === 2; });
    const resv = { A: 0, B: 0, M: 0, N: 0 }; const seen = new Set();
    for (let i = 0; i < invs.length; i++) for (let j = i + 1; j < invs.length; j++) {
      const t1 = invs[i], t2 = invs[j];
      if (propEq(t1, t2)) continue;
      if (!propEq(mmul(t1, t2), mmul(t2, t1))) continue;
      const t3 = mmul(t1, t2); if (orderOf(t3) !== 2) continue;
      const key = [t1, t2, t3].map(normKey).sort().join(';');
      if (seen.has(key)) continue; seen.add(key);
      const fps = [t1, t2, t3].map(fpsOf).sort((a, b) => b - a).join(',');
      if (fps === '2,2,2') resv.A++; else if (fps === '2,0,0') resv.B++;
      else if (fps === '2,2,0') resv.M++; else if (fps === '0,0,0') resv.N++; }
    return resv; }
  const qodd = q % 2 === 1;
  const splitLaw = (type, cls) => { if (!qodd) return false;
    switch (type) { case 'T1': return true; case 'C2s': return q % 4 === 1; case 'C2n': return q % 4 === 3;
      case 'V4A': return q % 4 === 1; case 'V4B': case 'V4M': return false;
      case 'S3': return (q % 3 === 0) ? q % 4 === 1 :
        (Number(cls.split(',')[1]) === 2 ? q % 4 === 1 : q % 4 === 3);
      case 'D12sp': return (q - 1) % 12 === 0; case 'D12ns': return false;
      case 'S4': return (q - 1) % 8 === 0; case 'S5': return f % 2 === 0; } };
  // ---- T1 ----
  { let found = false;
    for (let t = 4; t < Math.min(q, 60) && !found; t++) for (let u = t + 1; u < Math.min(q, 60) && !found; u++) {
      const S = [0, 1, 2, 3, t, u]; if (new Set(S).size !== 6) continue;
      const stab = stabScan(S);
      if (stab.length === 1) { chk('T1', true); found = true; } }
    if (!found) chk('T1', false); }
  // ---- C2s / C2n (odd q) ----
  if (qodd) {
    { let done = false;
      for (let x = 2; x < Math.min(q, 40) && !done; x++) for (let y = x + 1; y < Math.min(q, 40) && !done; y++)
        for (let z = y + 1; z < Math.min(q, 40) && !done; z++) {
        const S = [x, NEG(x), y, NEG(y), z, NEG(z)]; if (new Set(S).size !== 6) continue;
        const stab = stabScan(S);
        if (stab.length === 2) { const fp = fpsOf(stab.find(m => orderOf(m) === 2));
          const split = pslCount(stab) === 2;
          chk('C2s', fp === 2, { fp });
          chk('C2s-split', split === splitLaw('C2s'), { split });
          done = true; } }
      if (!done) chk('C2s', false); }
    const bta = beta();
    { let done = false;
      for (let x = 1; x < Math.min(q, 50) && !done; x++) for (let y = x + 1; y < Math.min(q, 50) && !done; y++) {
        const z = ADD(y, 1);
        const S = [x, DIV(bta, x), y, DIV(bta, y), z, DIV(bta, z)]; if (new Set(S).size !== 6) continue;
        const stab = stabScan(S);
        if (stab.length === 2) { const fp = fpsOf(stab.find(m => orderOf(m) === 2));
          chk('C2n', fp === 0, { fp });
          chk('C2n-split', pslCount(stab) === 2 === splitLaw('C2n'), {});
          done = true; } }
      if (!done) chk('C2n', false); }
    // ---- V4A / V4B (q=1 mod 4), V4M + V4N (q=3 mod 4) ----
    if (q % 4 === 1) {
      { let done = false;
        for (let x = 2; x < Math.min(q, 60) && !done; x++) {
          const i = DIV(1, x);
          const S = [0, INF, x, NEG(x), i, NEG(i)]; if (new Set(S).size !== 6) continue;
          const stab = stabScan(S);
          if (stab.length === 4) { const fps = stab.filter(m => orderOf(m) === 2).map(fpsOf).sort().join(',');
            chk('V4A', fps === '2,2,2', { fps });
            chk('V4A-split', pslCount(stab) === 4, {});
            const sizes = orbitSizes(stab.filter(m => orderOf(m) === 2));
            const c1 = sizes.filter(s => s === 1).length, c2 = sizes.filter(s => s === 2).length,
                  c4 = sizes.filter(s => s === 4).length;
            const sets = BigInt(c2 * c4) + binomBig(c2, 3n) + binomBig(BigInt(c1), 2n) * BigInt(c4 + c2 * (c2 - 1) / 2);
            chk('V4A-inv6', c1 === 0 && sets === BigInt(3 * (q - 5) / 4 + 1), { c1, c2, c4, sets: sets.toString() });
            done = true; } }
        if (!done) chk('V4A', false); }
      { let done = false;
        for (let x = 2; x < Math.min(q, 60) && !done; x++) {
          const i = DIV(bta, x);
          const S = [0, INF, x, NEG(x), i, NEG(i)]; if (new Set(S).size !== 6) continue;
          const stab = stabScan(S);
          if (stab.length === 4) { const fps = stab.filter(m => orderOf(m) === 2).map(fpsOf).sort((a, b) => b - a).join(',');
            chk('V4B', fps === '2,0,0', { fps });
            chk('V4B-split', pslCount(stab) === 2, { psl: pslCount(stab) });
            const sizes = orbitSizes(stab.filter(m => orderOf(m) === 2));
            const c1 = sizes.filter(s => s === 1).length, c2 = sizes.filter(s => s === 2).length,
                  c4 = sizes.filter(s => s === 4).length;
            const sets = BigInt(c2 * c4) + binomBig(c2, 3n);
            chk('V4B-inv6', c1 === 0 && sets === BigInt((q - 1) / 4), { c2, c4, sets: sets.toString() });
            done = true; } }
        if (!done) chk('V4B', false); }
    } else {
      const gam = gammaSq();
      { let done = false;
        for (let x = 2; x < Math.min(q, 60) && !done; x++) {
          const i = DIV(gam, x);
          const S = [0, INF, x, NEG(x), i, NEG(i)]; if (new Set(S).size !== 6) continue;
          const stab = stabScan(S);
          if (stab.length === 4) { const fps = stab.filter(m => orderOf(m) === 2).map(fpsOf).sort((a, b) => b - a).join(',');
            chk('V4M', fps === '2,2,0', { fps });
            chk('V4M-split', pslCount(stab) === 2, { psl: pslCount(stab) });
            const sizes = orbitSizes(stab.filter(m => orderOf(m) === 2));
            const c1 = sizes.filter(s => s === 1).length, c2 = sizes.filter(s => s === 2).length,
                  c4 = sizes.filter(s => s === 4).length;
            const sets = BigInt(c2 * c4) + binomBig(c2, 3n);
            chk('V4M-inv6', c1 === 0 && sets === BigInt((q - 3) / 2), { c2, c4, sets: sets.toString() });
            done = true; } }
        if (!done) chk('V4M', false); }
      // V4N: all-nonsplit V4 (anticommuting pair, exists only q=3 mod 4) => all orbits on P^1 have size 4
      { const t0 = [0, bta, 1, 0];
        let found = false;
        for (let a = 0; a < GF.q && !found; a++) for (let c = 1; c < GF.q && !found; c++) {
          const t2 = [a, NEG(MUL(bta, c)), c, NEG(a)];
          if (isScalar(t2)) continue;
          const sq = mmul(t2, t2);
          if (!isScalar(sq)) continue;
          if (GF.SQ[sq[0]] === 1) continue; // need lambda2 = a^2 - beta*c^2 nonsquare => t2 nonsplit
          if (propEq(t2, t0)) continue;
          const V4 = [t0, t2, mmul(t0, t2)];
          if (V4.some(m => fpsOf(m) !== 0)) continue;
          found = true;
          const sizes = orbitSizes(V4);
          chk('V4N-no6', sizes.every(s => s === 4), { sizes: [...new Set(sizes)] });
          break; }
        if (!found) chk('V4N-construct', false, { note: 'no all-ns V4' }); }
    }
    // ---- V4 partner counts per split involution ----
    { const tau = [NEG(1), 0, 0, 1];
      let sPart = 0, nPart = 0;
      for (const el of AC.elements()) { const [a, b, c, d] = el;
        if (AC.det(a, b, c, d) === 0) continue;
        const m = [a, b, c, d];
        if (isScalar(m) || !isScalar(mmul(m, m))) continue;
        if (!propEq(mmul(tau, m), mmul(m, tau))) continue;
        if (propEq(m, tau)) continue;
        const fp = fpsOf(m); if (fp === 2) sPart++; else if (fp === 0) nPart++; }
      chk('V4-partners', sPart === (q - 1) / 2 && nPart === (q - 1) / 2, { sPart, nPart, want: (q - 1) / 2 }); }
  }
  // ---- C5 ----
  if (charP !== 5 && (q - 1) % 5 === 0) {
    const lam = GF.ALOG[(q - 1) / 5];
    let done = false;
    for (let x = 2; x < Math.min(q, 300) && !done; x++) {
      let a = x; const S = [0, x];
      for (let j = 1; j < 5; j++) { a = MUL(a, lam); S.push(a); }
      if (new Set(S).size !== 6) continue;
      const stab = stabScan(S);
      if (stab.length === 5) { chk('C5', true);
        chk('C5-split', pslCount(stab) === 5, {}); done = true; } }
    if (!done) chk('C5', false); }
  // ---- S3 classes ----
  for (const ck of classesAt(q)) {
    const [c3, c2] = ck.split(',').map(Number);
    let sigma = null, tau = null;
    if (q % 2 === 0) {
      if (c3 === 2) { const lam = GF.ALOG[(q - 1) / 3]; sigma = [lam, 0, 0, 1];
        tau = [0, 1, 1, 0]; } // 1/x inverts lam*x; fp=1 (x^2=1 double root)
      else { sigma = findNonsplitOrder(3);
        if (!sigma) { chk('S3(' + ck + ')', false, { note: 'no nonsplit order-3' }); continue; }
        // find an inverting involution by full scan (all involutions have fp=1 in char 2)
        const sinv = [sigma[3], sigma[1], sigma[2], sigma[0]]; // adj ~ sigma^-1 (det=1-ish; adj works up to scalar)
        tau = null;
        for (const el of AC.elements()) { const [a, b, c, d] = el;
          if (AC.det(a, b, c, d) === 0) continue;
          const m = [a, b, c, d];
          if (isScalar(m) || !isScalar(mmul(m, m))) continue;
          const cc = mmul(mmul(m, sigma), [m[3], m[1], m[2], m[0]]);
          if (propEq(cc, sinv)) { tau = m; break; } }
        if (!tau) { chk('S3(' + ck + ')', false, { note: 'no inverter' }); continue; } }
    } else if (q % 3 === 0) {
      sigma = [1, 1, 0, 1]; // x -> x+1, order 3 in char 3
      tau = c2 === 2 ? [NEG(1), 0, 0, 1] : [0, beta(), 1, 0];
    } else {
      if (c3 === 2) { const lam = GF.ALOG[(q - 1) / 3]; sigma = [lam, 0, 0, 1];
        tau = c2 === 2 ? [0, 1, 1, 0] : [0, beta(), 1, 0]; }
      else {
        // sigma in standard nonsplit torus, iota0 = diag(1,-1) inverts the torus
        const bta = beta();
        let sig = null;
        for (let a = 0; a < GF.q && !sig; a++) for (let b = 1; b < GF.q && !sig; b++) {
          const m = [a, MUL(b, bta), b, a];
          if (isScalar(m)) continue;
          if (isScalar(matpow(m, 3))) sig = m; }
        if (!sig) { chk('S3(' + ck + ')', false, { note: 'no torus order-3' }); continue; }
        sigma = sig;
        const iota0 = [1, 0, 0, NEG(1)];
        let found = null;
        for (let a = 0; a < GF.q && !found; a++) {
          const t = [a, bta, 1, a];
          const cand = mmul(iota0, t);
          if (isScalar(cand)) continue;
          if (orderOf(cand) !== 2) continue;
          if (fpsOf(cand) !== c2) continue;
          const sinv = [sig[3], NEG(sig[1]), NEG(sig[2]), sig[0]];
          const cc = mmul(mmul(cand, sig), [cand[3], NEG(cand[1]), NEG(cand[2]), cand[0]]);
          if (propEq(cc, sinv)) found = cand; }
        if (!found) { chk('S3(' + ck + ')', false, { note: 'no inverter fp=' + c2 }); continue; }
        tau = found; } }
    // free orbit
    let done = false;
    for (let x = 1; x < Math.min(q, 300) && !done; x++) {
      const s1 = AC.applyM(sigma[0], sigma[1], sigma[2], sigma[3], x);
      const s2 = AC.applyM(sigma[0], sigma[1], sigma[2], sigma[3], s1);
      const t0 = AC.applyM(tau[0], tau[1], tau[2], tau[3], x);
      const t1 = AC.applyM(tau[0], tau[1], tau[2], tau[3], s1);
      const t2 = AC.applyM(tau[0], tau[1], tau[2], tau[3], s2);
      const S = [x, s1, s2, t0, t1, t2];
      if (new Set(S).size !== 6) continue;
      const stab = stabScan(S);
      if (stab.length === 6) { const om = ordersMap(stab);
        const ok = om.get(3) === 2 && om.get(2) === 3 && !om.has(6);
        let fp3 = null; const fp2s = new Set();
        for (const m of stab) { const o = orderOf(m);
          if (o === 3) { const fp = fpsOf(m); if (fp3 === null) fp3 = fp; else if (fp3 !== fp) { chk('S3(' + ck + ')-L3', false); } }
          if (o === 2) fp2s.add(fpsOf(m)); }
        chk('S3(' + ck + ')', ok && fp3 === c3 && fp2s.size === 1 && [...fp2s][0] === c2,
          { orders: [...om], fp3, fp2: [...fp2s] });
        const split = pslCount(stab) === 6;
        chk('S3(' + ck + ')-split', split === splitLaw('S3', ck), { split });
        const ff = q % 2 === 0 ? (c3 === 2 ? q - 4 : q - 2) : (q % 3 === 0 ? q - 3 :
          (c3 === 2 ? (c2 === 2 ? q - 7 : q - 1) : (c2 === 2 ? q - 5 : q + 1)));
        const free = orbitSizes([sigma, tau]).filter(s => s === 6).length;
        chk('S3(' + ck + ')-free', free === ff / 6, { free, want: ff / 6 });
        done = true; } }
    if (!done) chk('S3(' + ck + ')-freeorbit', false, { note: 'no generic x' }); }
  // ---- D12sp ----
  if (charP !== 2 && charP !== 3 && charP !== 5 && (q - 1) % 6 === 0) {
    const mu = GF.ALOG[(q - 1) / 6];
    const S = [1, mu, MUL(mu, mu), MUL(MUL(mu, mu), mu), MUL(MUL(MUL(mu, mu), mu), mu), MUL(MUL(MUL(MUL(mu, mu), mu), mu), mu)];
    const stab = stabScan(S);
    const om = ordersMap(stab);
    chk('D12sp', stab.length === 12 && om.get(6) === 2 && om.get(3) === 2, { size: stab.length, orders: [...om] });
    const invs = stab.filter(m => orderOf(m) === 2).map(fpsOf);
    const s = invs.filter(x => x === 2).length, n = invs.filter(x => x === 0).length;
    const e12m = (q - 1) % 12 === 0;
    chk('D12sp-sn', s === 4 + 3 * (e12m ? 1 : 0) && n === 3 * (e12m ? 0 : 1), { s, n });
    chk('D12sp-split', (pslCount(stab) === 12) === splitLaw('D12sp'), { psl: pslCount(stab) });
    const v4 = v4Content(stab);
    chk('D12sp-v4', v4.A === 3 * (e12m ? 1 : 0) && v4.M === 3 * (e12m ? 0 : 1) && v4.B === 0 && v4.N === 0, v4);
    const fs3 = freeS3s(stab, S);
    chk('D12sp-freeS3', fs3.count === 1 && fs3.classes.length === 1 && fs3.classes[0] === ('2,' + (e12m ? 2 : 0)),
      { count: fs3.count, classes: fs3.classes }); }
  // ---- D12ns ----
  if (charP !== 2 && charP !== 3 && charP !== 5 && (q + 1) % 6 === 0) {
    const mu = findNonsplitOrder(6);
    if (!mu) chk('D12ns', false, { note: 'no nonsplit order-6' });
    else { let done = false;
      for (let x = 1; x < Math.min(q, 300) && !done; x++) {
        const S = []; let cur = x;
        for (let k = 0; k < 6; k++) { S.push(cur); cur = AC.applyM(mu[0], mu[1], mu[2], mu[3], cur); }
        if (new Set(S).size !== 6) continue;
        const stab = stabScan(S);
        if (stab.length === 12) { const om = ordersMap(stab);
          chk('D12ns', om.get(6) === 2 && om.get(3) === 2, { orders: [...om] });
          const invs = stab.filter(m => orderOf(m) === 2).map(fpsOf);
          const s = invs.filter(x => x === 2).length, n = invs.filter(x => x === 0).length;
          const e12p = (q + 1) % 12 === 0;
          chk('D12ns-sn', s === 3 + 3 * (e12p ? 1 : 0) && n === 1 + 3 * (e12p ? 0 : 1), { s, n });
          chk('D12ns-split', (pslCount(stab) === 12) === false, { psl: pslCount(stab) });
          const v4 = v4Content(stab);
          chk('D12ns-v4', v4.M === 3 * (e12p ? 1 : 0) && v4.B === 3 * (e12p ? 0 : 1) && v4.A === 0 && v4.N === 0, v4);
          const fs3 = freeS3s(stab, S);
          chk('D12ns-freeS3', fs3.count === 1 && fs3.classes[0] === ('0,' + (e12p ? 2 : 0)),
            { count: fs3.count, classes: fs3.classes });
          done = true; } }
      if (!done) chk('D12ns-freeorbit', false); } }
  // ---- S4 ----
  if (charP !== 2 && charP !== 5 && (q - 1) % 4 === 0) {
    const alpha = GF.ALOG[(q - 1) / 4]; // alpha^2 = -1
    const S = [0, INF, 1, NEG(1), alpha, NEG(alpha)];
    const stab = stabScan(S);
    const om = ordersMap(stab);
    chk('S4', stab.length === 24 && om.get(4) === 6 && om.get(3) === 8 && om.get(2) === 9, { size: stab.length, orders: [...om] });
    const invs = stab.filter(m => orderOf(m) === 2).map(fpsOf);
    const s = invs.filter(x => x === 2).length, n = invs.filter(x => x === 0).length;
    const e8 = (q - 1) % 8 === 0;
    chk('S4-sn', s === 3 + 6 * (e8 ? 1 : 0) && n === 6 * (e8 ? 0 : 1), { s, n });
    const v4 = v4Content(stab);
    chk('S4-v4', v4.A === 1 + 3 * (e8 ? 1 : 0) && v4.B === 3 * (e8 ? 0 : 1) && v4.M === 0 && v4.N === 0, v4);
    chk('S4-split', (pslCount(stab) === 24) === splitLaw('S4'), { psl: pslCount(stab) });
    const fs3 = freeS3s(stab, S);
    const cS = (charP === 3 ? 1 : ((q - 1) % 3 === 0 ? 2 : 0)) + ',' + (e8 ? 2 : 0);
    chk('S4-freeS3', fs3.count === 4 && fs3.classes.every(c => c === cS), { count: fs3.count, classes: fs3.classes, want: cS }); }
  // ---- S5 (char 5) ----
  if (charP === 5) {
    const S = [0, 1, 2, 3, 4, INF];
    const stab = stabScan(S);
    const om = ordersMap(stab);
    chk('S5', stab.length === 120 && om.get(5) === 24 && om.get(6) === 20, { size: stab.length });
    const invs = stab.filter(m => orderOf(m) === 2).map(fpsOf);
    const s = invs.filter(x => x === 2).length, n = invs.filter(x => x === 0).length;
    const fe = f % 2 === 0;
    chk('S5-sn', s === (fe ? 25 : 15) && n === (fe ? 0 : 10), { s, n });
    const v4 = v4Content(stab);
    chk('S5-v4', v4.A === (fe ? 20 : 5) && v4.B === (fe ? 0 : 15) && v4.M === 0 && v4.N === 0, v4);
    chk('S5-split', (pslCount(stab) === 120) === splitLaw('S5'), { psl: pslCount(stab) });
    const fs3 = freeS3s(stab, S);
    chk('S5-freeS3', fs3.count === 10 && fs3.classes.every(c => c === (fe ? '2,2' : '0,0')),
      { count: fs3.count, classes: fs3.classes }); }
  return res; }

// ---------------- modes ----------------
function appendJson(name, obj) { const p = path.join(OUTDIR, name);
  let arr = []; try { arr = JSON.parse(fs.readFileSync(p, 'utf8')); } catch (e) {}
  arr.push(obj); fs.writeFileSync(p, JSON.stringify(arr, null, 1)); }

function main() {
  const mode = process.argv[2];
  const args = process.argv.slice(3).map(Number);
  if (mode === 'levelA') {
    const QMAX = args[0] || 100000;
    const bodies = primePowersUpTo(QMAX);
    let n = 0; const t0 = Date.now();
    for (const q of bodies) {
      const tc = typeCounts6(q); // asserts integrality, nonneg, G_split identity
      if (!e56(q, tc)) throw new Error('E5/E6 fail q=' + q);
      if (NPGLbig(q, 6) !== NPGLbig(q, q + 1 - 6)) throw new Error('complement symmetry q=' + q);
      n++;
      if (n % 1000 === 0) console.log('  ... ' + n + '/' + bodies.length + ' (q=' + q + ')'); }
    const ms = Date.now() - t0;
    const line = 'w84 levelA OK: ' + n + ' prime powers <= ' + QMAX + ' in ' + ms + 'ms. Asserts: type-count integrality + non-negativity, G_split(6,q) = N^PSL - N^PGL (type decomposition), E5, E6sp, E6ns, complement symmetry N_6 = N_{q-5}.';
    fs.writeFileSync(path.join(OUTDIR, 'w84_levelA.txt'), line + '\n');
    console.log(line); return; }
  if (mode === 'census') {
    for (const q of args) {
      const t0 = Date.now();
      const r = censusBody6(q);
      r.ms = Date.now() - t0;
      appendJson('w84_census.json', r);
      const ok = r.errs.length === 0 && Object.values(r.eCheck).every(Boolean);
      console.log('census q=' + q + ': orbits=' + r.nOrbits + ' split=' + r.nSplit +
        ' NPGL=' + r.NPGL + ' NPSL=' + r.NPSL + ' G=' + r.Gsplit +
        ' types=' + JSON.stringify(r.counts) + ' S3=' + JSON.stringify(r.S3c) +
        ' E=' + JSON.stringify(r.eCheck) + ' ms=' + r.ms +
        (ok ? '  ALL OK' : '  *** ERRORS ' + JSON.stringify(r.errs))); }
    return; }
  if (mode === 'witness') {
    for (const q of args) {
      const t0 = Date.now();
      const r = witnessBody6(q);
      r.ms = Date.now() - t0;
      appendJson('w84_witness.json', r);
      const nOk = res_ok(r);
      console.log('witness q=' + q + ': ' + nOk + '/' + r.checks.length + ' checks OK ms=' + r.ms +
        (r.fail.length ? '  *** FAIL: ' + r.fail.join(' | ') : '')); }
    return; }
  if (mode === 'types') {
    for (const q of args) { const tc = typeCounts6(q);
      console.log('q=' + q + ': ' + JSON.stringify(tc, (k, v) => typeof v === 'bigint' ? v.toString() : v)); }
    return; }
  console.error('unknown mode'); process.exit(1); }
function res_ok(r) { return r.checks.filter(c => c.ok).length; }
main();
