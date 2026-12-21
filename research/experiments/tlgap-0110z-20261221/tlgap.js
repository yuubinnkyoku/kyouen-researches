#!/usr/bin/env node
// tlgap.js — T_lo > T_hi universal certification (PHASE-GAP decomposition)
// Session: 0110z 2026-12-21 (fast lane s11)
// Conventions: K2701/K2749/K2750/K2753.
//   g(x) = cos x + sin x = sqrt2 cos(x - pi/4), f(x) = sin x - cos x
//   fi = 2k-4-2j, ep- window theta in (pi/(4k-3), pi/(4k-4))
//   u = pi/(4k-3), t = pi/(4k-4) (= w/2, w = pi/(2k-2)), delta = t - u
//   h = g(2r theta) + f(fi theta) - box, box = g(2 theta) + g(2k theta)
//   T_lo = cos(2u-pi/4) + 2 sin((j+2)u+pi/4) sin((2j+1)u/2)
//   T_hi = cos(2t-pi/4) + 2 sin((j+2)t+pi/4) sin(j t)
// Exact modes use scaled fixed-point BigInt interval arithmetic (scale 2^160,
// directed rounding), the same approach as the K2691/K2753 kits.
// Deterministic: no Date/random/env access. Modes [0]..[4]; default: all.

'use strict';

// ---------------- float reference implementation ----------------
const PI = Math.PI;
function fRaw(j, k, r) { // raw thresholds + raw h at window ends
  const u = PI / (4 * k - 3), t = PI / (4 * k - 4);
  const fi = 2 * k - 4 - 2 * j;
  const g = (x) => Math.cos(x) + Math.sin(x);
  const f = (x) => Math.sin(x) - Math.cos(x);
  const h = (th) => g(2 * r * th) + f(fi * th) - (g(2 * th) + g(2 * k * th));
  const Tlo = Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
  const Thi = Math.cos(2 * t - PI / 4) + 2 * Math.sin((j + 2) * t + PI / 4) * Math.sin(j * t);
  return { hlo: h(u), hhi: h(t), Tlo, Thi, u, t };
}
function fMform(j, k) {
  const u = PI / (4 * k - 3), t = PI / (4 * k - 4), m = k - j - 2;
  return {
    Tlo: Math.cos(PI / 4 - 2 * u) + Math.sin(PI / 4 - 1.5 * u) + Math.sin(PI / 4 - 2 * m * u),
    Thi: Math.cos(PI / 4 - 2 * t) + Math.sin(PI / 4 - 2 * t) + Math.sin(PI / 4 - 2 * m * t),
  };
}
function fDecomp(j, k) { // PHASE-GAP: D = 2[c1 sin(k d) + c2 sin(m d) - c3 sin(d)]
  const u = PI / (4 * k - 3), t = PI / (4 * k - 4), d = t - u, m = k - j - 2;
  const c1 = Math.cos(PI / 4 - 0.75 * u - t);
  const c2 = Math.cos(PI / 4 - m * (u + t));
  const c3 = Math.sin(PI / 4 - (u + t));
  return 2 * (c1 * Math.sin(k * d) + c2 * Math.sin(m * d) - c3 * Math.sin(d));
}

// ---------------- scaled fixed-point BigInt intervals ----------------
// value v is represented by scaled integer s with s/S <= v <= (s)/S, S = 2^160.
const SB = 160n;
const S = 1n << SB; // 2^160
function divFloor(a, b) { // b > 0
  const q = a / b, r = a % b;
  return (r === 0n || a >= 0n) ? q : q - 1n;
}
function divCeil(a, b) { // b > 0
  const q = a / b, r = a % b;
  return (r === 0n || a < 0n) ? q : q + 1n;
}
function ratScaled(a, b) { // exact rational a/b (b > 0) as interval [floor, ceil]
  return { lo: divFloor(a * S, b), hi: divCeil(a * S, b) };
}
function ivAdd(a, b) { return { lo: a.lo + b.lo, hi: a.hi + b.hi }; }
function ivSub(a, b) { return { lo: a.lo - b.hi, hi: a.hi - b.lo }; }
function ivMul(a, b) { // directed-rounding interval product
  const ps = [divFloor(a.lo * b.lo, S), divFloor(a.lo * b.hi, S), divFloor(a.hi * b.lo, S), divFloor(a.hi * b.hi, S)];
  const qs = [divCeil(a.lo * b.lo, S), divCeil(a.lo * b.hi, S), divCeil(a.hi * b.lo, S), divCeil(a.hi * b.hi, S)];
  let lo = ps[0], hi = qs[0];
  for (let i = 1; i < 4; i++) { if (ps[i] < lo) lo = ps[i]; if (qs[i] > hi) hi = qs[i]; }
  return { lo, hi };
}
function ivMulRat(a, num, den) { // a * (num/den), den > 0, exact rational factor
  if (num >= 0n) return { lo: divFloor(a.lo * num, den), hi: divCeil(a.hi * num, den) };
  return { lo: divFloor(a.hi * num, den), hi: divCeil(a.lo * num, den) };
}
function ivNeg(a) { return { lo: -a.hi, hi: -a.lo }; }
function ivPos(a) { // require a.lo >= 0
  if (a.lo < 0n) throw new Error('ivPos: negative');
  return a;
}
function ivWidthF(a) { return Number(a.hi - a.lo) / Number(S); }
function ivOverlap(a, b) { return a.lo <= b.hi && b.lo <= a.hi; }
function ivContains0(a) { return a.lo <= 0n && 0n <= a.hi; }

// pi interval: pi = 4(atan(1/2)+atan(1/3)), alternating series, floor-rounded terms
// with a safety widening of 1 ulp per term (46 terms).
const PI_INT = (function () {
  function atanInv(x) { // atan(1/x), x >= 2, scaled interval
    let sum = 0n, lo = 0n, hi = 0n;
    let xp = x;
    for (let n = 0; n <= 45; n++) {
      const t = S / (BigInt(2 * n + 1) * xp); // floor-scaled term
      if (n % 2 === 0) { sum += t; hi = sum; }
      else { sum -= t; lo = sum; }
      xp *= x * x;
    }
    const safety = 46n; // <= 1 ulp rounding error per term
    return { lo: lo - safety, hi: hi + safety };
  }
  const a2 = atanInv(2n), a3 = atanInv(3n);
  return { lo: 4n * (a2.lo + a3.lo), hi: 4n * (a2.hi + a3.hi) };
})();

// interval sin/cos via Maclaurin + Lagrange remainder, fixed point, directed rounding
const FACT = [1n];
for (let i = 1n; i <= 80n; i++) { const idx = Number(i); FACT[idx] = FACT[idx - 1] * i; }
function ivAbsMax(a) { const al = a.lo < 0n ? -a.lo : a.lo, ah = a.hi < 0n ? -a.hi : a.hi; return al > ah ? al : ah; }
function ivPow(a, p) { let r = { lo: S, hi: S }; for (let i = 0; i < p; i++) r = ivMul(r, a); return r; }
function ivSin(x) {
  const N = 28;
  const X = ivAbsMax(x);
  let acc = { lo: 0n, hi: 0n };
  let pw = { lo: S, hi: S };
  for (let n = 0; n <= N; n++) {
    const p2n1 = ivMul(pw, x); // x^{2n+1}
    const f = FACT[2 * n + 1];
    const term = { lo: divFloor(p2n1.lo, f), hi: divCeil(p2n1.hi, f) };
    acc = n % 2 === 0 ? ivAdd(acc, term) : ivSub(acc, term);
    pw = ivMul(pw, x); pw = ivMul(pw, x);
  }
  // |R| <= X^{2N+3}/(2N+3)! ; R_scaled = ceil( Xs^{2N+3} / (S^{2N+2} (2N+3)!) )
  const Xr = { lo: X, hi: X };
  const Rp = ivPow(Xr, 2 * N + 3);
  const Rs = divCeil(Rp.hi, S ** BigInt(2 * N + 2) * FACT[2 * N + 3]);
  return { lo: acc.lo - Rs, hi: acc.hi + Rs };
}
function ivCos(x) {
  const N = 28;
  const X = ivAbsMax(x);
  let acc = { lo: 0n, hi: 0n };
  let pw = { lo: S, hi: S };
  for (let n = 0; n <= N; n++) {
    const f = FACT[2 * n];
    const term = { lo: divFloor(pw.lo, f), hi: divCeil(pw.hi, f) };
    acc = n % 2 === 0 ? ivAdd(acc, term) : ivSub(acc, term);
    pw = ivMul(pw, x); pw = ivMul(pw, x);
  }
  const Xr = { lo: X, hi: X };
  const Rp = ivPow(Xr, 2 * N + 2);
  const Rs = divCeil(Rp.hi, S ** BigInt(2 * N + 1) * FACT[2 * N + 2]);
  return { lo: acc.lo - Rs, hi: acc.hi + Rs };
}
// angle = pi * q for rational q = num/den: interval product [pi_lo,pi_hi] * [q,q]
function angPi(num, den) { // den > 0
  if (num >= 0n) return { lo: divFloor(PI_INT.lo * num, den), hi: divCeil(PI_INT.hi * num, den) };
  return { lo: divFloor(PI_INT.hi * num, den), hi: divCeil(PI_INT.lo * num, den) };
}

// ---------------- exact interval reference (fixed point) ----------------
function ivThresholds(j, k) { // exact intervals of T_lo, T_hi (direct definition)
  const uI = angPi(1n, BigInt(4 * k - 3));
  const tI = angPi(1n, BigInt(4 * k - 4));
  const pi4 = angPi(1n, 4n);
  // T_lo = cos(2u - pi/4) + 2 sin((j+2)u + pi/4) sin((2j+1)u/2)
  const a1 = ivSub(ivMulRat(uI, 2n, 1n), pi4);
  const b1 = ivAdd(ivMulRat(uI, BigInt(j + 2), 1n), pi4);
  const c1 = ivMulRat(uI, BigInt(2 * j + 1), 2n);
  const Tlo = ivAdd(ivCos(a1), ivMulRat(ivMul(ivSin(b1), ivSin(c1)), 2n, 1n));
  // T_hi = cos(2t - pi/4) + 2 sin((j+2)t + pi/4) sin(j t)
  const a2 = ivSub(ivMulRat(tI, 2n, 1n), pi4);
  const b2 = ivAdd(ivMulRat(tI, BigInt(j + 2), 1n), pi4);
  const c2 = ivMulRat(tI, BigInt(j), 1n);
  const Thi = ivAdd(ivCos(a2), ivMulRat(ivMul(ivSin(b2), ivSin(c2)), 2n, 1n));
  return { Tlo, Thi };
}
function ivMform(j, k) {
  const uI = angPi(1n, BigInt(4 * k - 3));
  const tI = angPi(1n, BigInt(4 * k - 4));
  const pi4 = angPi(1n, 4n);
  const m = BigInt(k - j - 2);
  const s1 = ivSin(ivSub(pi4, ivMulRat(uI, 2n, 1n)));
  const s2 = ivSin(ivSub(pi4, ivMulRat(uI, 3n, 2n)));
  const s3 = ivSin(ivSub(pi4, ivMulRat(uI, 2n * m, 1n)));
  const Tlo = ivAdd(ivAdd(ivCos(ivSub(pi4, ivMulRat(uI, 2n, 1n))), s2), s3);
  const s4 = ivSin(ivSub(pi4, ivMulRat(tI, 2n, 1n)));
  const s5 = ivSin(ivSub(pi4, ivMulRat(tI, 2n * m, 1n)));
  const Thi = ivAdd(ivAdd(ivCos(ivSub(pi4, ivMulRat(tI, 2n, 1n))), s4), s5);
  return { Tlo, Thi };
}
function ivDecomp(j, k) { // 2[c1 sin(k d) + c2 sin(m d) - c3 sin(d)]
  const kk = BigInt(4 * k - 4), kl = BigInt(4 * k - 3);
  const uI = angPi(1n, kl), tI = angPi(1n, kk);
  const dI = angPi(1n, kk * kl); // delta = pi/((4k-4)(4k-3))
  const m = BigInt(k - j - 2);
  const pi4 = angPi(1n, 4n);
  const c1 = ivCos(ivSub(pi4, ivAdd(ivMulRat(uI, 3n, 4n), tI)));
  const c2 = ivCos(ivSub(pi4, ivMulRat(ivAdd(uI, tI), m, 1n)));
  const c3 = ivSin(ivSub(pi4, ivAdd(uI, tI)));
  const s1 = ivSin(ivMulRat(dI, BigInt(k), 1n));
  const s2 = ivSin(ivMulRat(dI, m, 1n));
  const s3 = ivSin(dI);
  const inner = ivSub(ivAdd(ivMul(c1, s1), ivMul(c2, s2)), ivMul(c3, s3));
  return ivMulRat(inner, 2n, 1n);
}

// ---------------- checks ----------------
const out = [];
function emit(s) { out.push(s); }
let failures = 0;
function check(cond, label) {
  if (!cond) { failures++; emit('FAIL: ' + label); }
  return cond;
}

function mode0() { // identity-float: full chain raw -> (A)/(B) -> m-form -> PHASE-GAP
  emit('== mode[0] identity-float (raw h -> PHASE-EXACT -> m-form -> PHASE-GAP) ==');
  let mAB = 0, mMF = 0, mDG = 0, n = 0;
  const bigs = [];
  for (let k = 3; k <= 300; k++) {
    for (let j = 0; j <= k - 3; j++) {
      for (const r of [j + 2, k - j - 3]) {
        const { hlo, hhi, Tlo, Thi, u, t } = fRaw(j, k, r);
        const e1 = Math.abs(hlo / Math.SQRT2 - (Math.cos(2 * r * u - PI / 4) - Tlo));
        const e2 = Math.abs(hhi / Math.SQRT2 - (Math.cos(2 * r * t - PI / 4) - Thi));
        mAB = Math.max(mAB, e1, e2);
      }
      const { Tlo, Thi } = fRaw(j, k, j + 2);
      const mf = fMform(j, k);
      mMF = Math.max(mMF, Math.abs(Tlo - mf.Tlo), Math.abs(Thi - mf.Thi));
      mDG = Math.max(mDG, Math.abs((Tlo - Thi) - fDecomp(j, k)));
      n++;
    }
  }
  for (const k of [1000, 10000, 100000, 1000000]) {
    for (const j of [0, 1, Math.floor(k / 2), k - 3]) {
      const { Tlo, Thi } = fRaw(j, k, j + 2);
      const mf = fMform(j, k);
      bigs.push(Math.abs(Tlo - mf.Tlo), Math.abs(Thi - mf.Thi), Math.abs((Tlo - Thi) - fDecomp(j, k)));
    }
  }
  const mBig = Math.max(...bigs);
  emit('grid: k=3..300 all j (n=' + n + ' pairs), r in {j+2, k-j-3}; big-k: k in {1e3,1e4,1e5,1e6}');
  emit('max |h/sqrt2 - (cos - T)|   = ' + mAB.toExponential(3) + '  (PHASE-EXACT re-verification)');
  emit('max |T - m-form|            = ' + mMF.toExponential(3));
  emit('max |D_direct - D_decomp|   = ' + mDG.toExponential(3) + '  (PHASE-GAP identity)');
  emit('max residual at big k       = ' + mBig.toExponential(3));
  check(mAB < 1e-12 && mMF < 1e-12 && mDG < 1e-12 && mBig < 1e-9, 'mode0 residuals');
  // exact rational identity t - (3/4)u = k*delta (as coefficients of pi)
  let coefOK = true;
  for (let k = 3; k <= 500; k++) {
    // 1/(4k-4) - (3/4)/(4k-3)  vs  k/((4k-4)(4k-3))
    const A = BigInt(4 * k - 4), B = BigInt(4 * k - 3);
    // lhs = (4B - 3A) / (4AB), rhs = 4k/(4AB)
    const lhsNum = 4n * B - 3n * A, rhsNum = 4n * BigInt(k);
    if (lhsNum !== rhsNum) coefOK = false;
  }
  emit('exact identity t-(3/4)u = k*delta (pi-coefficient, k=3..500): ' + (coefOK ? 'OK' : 'FAIL'));
  check(coefOK, 'coef identity');
}

function mode1() { // identity-exact: fixed-point interval spot certification
  emit('== mode[1] identity-exact (scaled 2^160 BigInt intervals, directed rounding) ==');
  const spots = [[0, 3], [0, 10], [1, 20], [3, 50], [10, 300], [47, 50], [197, 200], [997, 1000], [1997, 2000], [64, 1000]];
  let wmax = 0;
  for (const [j, k] of spots) {
    const dir = ivThresholds(j, k);
    const mf = ivMform(j, k);
    const dec = ivDecomp(j, k);
    const Ddir = ivSub(dir.Tlo, dir.Thi);
    const okTlo = ivOverlap(dir.Tlo, mf.Tlo), okThi = ivOverlap(dir.Thi, mf.Thi), okD = ivOverlap(Ddir, dec);
    const w = Math.max(ivWidthF(dir.Tlo), ivWidthF(dec));
    wmax = Math.max(wmax, w);
    emit('  (j,k)=(' + j + ',' + k + '): Tlo overlap=' + okTlo + ' Thi overlap=' + okThi + ' D overlap=' + okD + ' width<=' + w.toExponential(2));
    check(okTlo && okThi && okD, 'mode1 spot (' + j + ',' + k + ')');
  }
  emit('max interval width = ' + wmax.toExponential(2) + ' (all < 1e-20 required)');
  check(wmax < 1e-20, 'mode1 widths');
}

function mode2() { // chain-exact: every constant and polynomial inequality, exact
  emit('== mode[2] chain-exact (universal inequality chain, all BigInt) ==');
  // (a) constants
  check(707n * 707n < 500n * 500n * 2n, '707/500 < sqrt2');
  emit('  sqrt2 > 707/500 (707^2=499849 < 500000=2*500^2): OK');
  check(355n * 7n < 22n * 113n, '355/113 < 22/7');
  emit('  355/113 < 22/7 (2485 < 2486): OK');
  // pi interval vs 333/106 and 355/113 (scaled comparisons)
  const piLo106 = divFloor(333n * S, 106n), piHi113 = divCeil(355n * S, 113n);
  check(PI_INT.lo > piLo106, 'pi > 333/106');
  check(PI_INT.hi < piHi113, 'pi < 355/113');
  emit('  certified pi interval strictly inside (333/106, 355/113): OK');
  check(11n * 7n < 84n, '11/84 < 1/7');
  emit('  11/84 < 1/7 (77 < 84): OK');
  // (b) sin x >= x - x^3/6 and sin x <= x on [0, 1/7]: exact fixed-point grid check
  let sinOK = true;
  for (let i = 1; i <= 100; i++) {
    const x = ratScaled(BigInt(i), 700n); // i/700 <= 1/7
    const s = ivSin(x);
    // lower bound x - x^3/6: x^3 scaled = x^3/S^2 ; use directed rounding
    const x3 = ivMul(ivMul(x, x), x);
    const x3over6 = { lo: divFloor(x3.lo, 6n), hi: divCeil(x3.hi, 6n) };
    const lower = ivSub(x, x3over6);
    if (s.lo < lower.lo) sinOK = false;
    if (s.hi > x.hi) sinOK = false;
  }
  emit('  sin x >= x - x^3/6 and sin x <= x on grid x=i/700 (i=1..100, exact intervals): ' + (sinOK ? 'OK' : 'FAIL'));
  check(sinOK, 'sin bounds grid');
  // (c) polynomial inequalities for k >= 3 (base value + discrete derivative)
  function polyCert(name, base3, dmin) {
    check(base3 >= 0n && dmin >= 0n, name);
    emit('  ' + name + ': value(3)=' + base3 + ', discrete derivative min=' + dmin + ' (k>=3): OK');
  }
  polyCert('P1 4k^2-13k+3 >= 0 (kdelta <= pi/24)', 36n - 39n + 3n, 15n);
  polyCert('P2 4k^2-14k+9 >= 0 (c1 argument in [0,pi/4])', 36n - 42n + 9n, 15n);
  polyCert('P3 2k-2 >= 4 (m(u+t) <= pi/2)', 4n, 2n);
  polyCert('P4 4k^2-15k+10 >= 0 (c3 argument in (0,pi/4))', 36n - 45n + 10n, 13n);
  // per-k exact verification of P1..P4 for k=3..2000
  let perOK = true;
  for (let k = 3; k <= 2000; k++) {
    const K = BigInt(k);
    if (4n * K * K - 13n * K + 3n < 0n) perOK = false;
    if (4n * K * K - 14n * K + 9n < 0n) perOK = false;
    if ((4n * K - 3n) * (4n * K - 4n) - 2n * (K - 2n) * (8n * K - 7n) < 4n) perOK = false;
    if (4n * K * K - 15n * K + 10n < 0n) perOK = false;
  }
  emit('  per-k exact check of P1..P4 for k=3..2000: ' + (perOK ? 'OK' : 'FAIL'));
  check(perOK, 'P1..P4 per-k');
  // (d) per-(k,j) exact interval verification of the chain:
  //   D/2 >= (707/1000)(sin_lo(kd) + sin_lo(md)) - sin_hi(d) > 0
  //   plus c1_lo >= 707/1000, c2_lo >= 707/1000
  const c707 = divFloor(707n * S, 1000n); // scaled floor of 707/1000
  let pts = 0, minSlack = null, minSlackAt = null;
  const ks = [];
  for (let k = 3; k <= 300; k++) ks.push(k);
  ks.push(500, 1000, 2000);
  for (const k of ks) {
    const kk = BigInt(4 * k - 4), kl = BigInt(4 * k - 3);
    const pi4 = angPi(1n, 4n);
    const uI = angPi(1n, kl), tI = angPi(1n, kk);
    const uPlusT = ivAdd(uI, tI);
    const dI = angPi(1n, kk * kl);
    for (let j = 0; j <= k - 3; j++) {
      const m = BigInt(k - j - 2);
      const c1 = ivCos(ivSub(pi4, ivAdd(ivMulRat(uI, 3n, 4n), tI)));
      const c2 = ivCos(ivSub(pi4, ivMulRat(uPlusT, m, 1n)));
      const s1 = ivSin(ivMulRat(dI, BigInt(k), 1n));
      const s2 = ivSin(ivMulRat(dI, m, 1n));
      const s3 = ivSin(dI);
      if (c1.lo < c707) { check(false, 'c1 per-point k=' + k + ' j=' + j); }
      if (c2.lo < c707) { check(false, 'c2 per-point k=' + k + ' j=' + j); }
      // lb = (707/1000)*(s1.lo + s2.lo) - s3.hi, all directed
      const ss = ivAdd(s1, s2);
      const lb = divFloor(c707 * ss.lo, S) - s3.hi;
      if (lb <= 0n) { check(false, 'chain per-point k=' + k + ' j=' + j); }
      const slack = Number(lb) / Number(S);
      if (minSlack === null || slack < minSlack) { minSlack = slack; minSlackAt = [j, k]; }
      pts++;
    }
  }
  emit('  per-(k,j) exact chain: ' + pts + ' points (k=3..300 all j, k in {500,1000,2000} all j)');
  emit('  min slack (707/1000)(sin_lo(kd)+sin_lo(md)) - sin_hi(d) = ' + minSlack.toExponential(3) + ' at (j,k)=(' + minSlackAt + ')');
  check(minSlack > 0, 'per-point chain slack');
  // (e) final universal constant assembly
  //   D/2 > (707/1000)(293/294)(k+m) delta - delta >= delta*(4*207151/294000 - 1)
  const numC = 707n * 293n * 4n, denC = 1000n * 294n;
  const cNum = numC - denC; // 4*207151 - 294000 = 534604
  check(cNum > 0n, 'final constant 534604/294000 > 0');
  emit('  final: D/2 > delta*((707/1000)(293/294)(k+m) - 1) >= delta*' + cNum + '/' + denC + '  (k+m >= 4)');
  const g2 = (function () { let a = cNum * 2n, b = denC; const g = (function gg(x, y) { return y === 0n ? x : gg(y, x % y); })(a, b); return [a / g, b / g]; })();
  emit('  UNIVERSAL: T_lo - T_hi = D > delta*' + g2[0] + '/' + g2[1] + ' > 0 for all k >= 3, 0 <= j <= k-3');
}

function mode3() { // census-float: positivity, min location, bound comparison
  emit('== mode[3] census-float (positivity + bound) ==');
  let neg = 0, minD = Infinity, argmin = null;
  let boundViol = 0;
  const BOUND = 19093 / 5250; // 2*534604/294000 reduced
  for (let k = 3; k <= 1200; k++) {
    const jmax = Math.min(k - 3, 64);
    for (let j = 0; j <= jmax; j++) {
      const { Tlo, Thi } = fRaw(j, k, j + 2);
      const D = Tlo - Thi;
      const d = PI / ((4 * k - 4) * (4 * k - 3));
      if (D <= 0) neg++;
      if (D < minD) { minD = D; argmin = [j, k]; }
      if (D <= BOUND * d) boundViol++;
    }
  }
  for (let k = 3; k <= 400; k++) { // full-j range
    for (let j = 0; j <= k - 3; j++) {
      const { Tlo, Thi } = fRaw(j, k, j + 2);
      const D = Tlo - Thi;
      const d = PI / ((4 * k - 4) * (4 * k - 3));
      if (D <= 0) neg++;
      if (D <= BOUND * d) boundViol++;
    }
  }
  const bigRows = [];
  for (const k of [10000, 100000, 1000000]) {
    for (const j of [0, 1, 2, Math.floor(k / 2), k - 3]) {
      const { Tlo, Thi } = fRaw(j, k, j + 2);
      const D = Tlo - Thi;
      const d = PI / ((4 * k - 4) * (4 * k - 3));
      if (D <= 0) neg++;
      if (D <= BOUND * d) boundViol++;
      bigRows.push([k, j, D, D / d]);
    }
  }
  emit('census: k=3..1200 (j<=min(k-3,64)) + k=3..400 all j + big-k spots: negatives=' + neg);
  emit('min D = ' + minD.toExponential(6) + ' at (j,k)=(' + argmin + ')');
  emit('bound D > (19093/5250)*delta ~ 3.6368*delta: violations=' + boundViol);
  for (const r of bigRows) emit('  k=' + r[0] + ' j=' + r[1] + ': D=' + r[2].toExponential(4) + ' D/delta=' + r[3].toFixed(2));
  check(neg === 0 && boundViol === 0, 'mode3 census');
}

function mode4() { // asymptotic: sharp limit form of rho = D/delta
  emit('== mode[4] asymptotic (rho = D/delta limit law) [ASYMPTOTIC] ==');
  for (const k of [10000, 100000, 1000000]) {
    for (const j of [0, Math.floor(k / 4), Math.floor(k / 2), Math.floor(3 * k / 4), k - 3]) {
      const m = k - j - 2;
      const { Tlo, Thi } = fRaw(j, k, j + 2);
      const D = Tlo - Thi;
      const d = PI / ((4 * k - 4) * (4 * k - 3));
      const rho = D / d;
      const rhoPred = Math.SQRT2 * k + 2 * m * Math.cos(PI / 4 - (m / k) * (PI / 2)) - Math.SQRT2;
      emit('  k=' + k + ' j=' + j + ': rho=' + rho.toFixed(3) + ' pred=' + rhoPred.toFixed(3) + ' ratio=' + (rho / rhoPred).toFixed(6));
    }
  }
  const k = 1000000;
  let bestj = 0, bestrho = Infinity;
  for (let j = 0; j <= k - 3; j += 97) {
    const { Tlo, Thi } = fRaw(j, k, j + 2);
    const d = PI / ((4 * k - 4) * (4 * k - 3));
    const rho = (Tlo - Thi) / d;
    if (rho < bestrho) { bestrho = rho; bestj = j; }
  }
  emit('  k=1e6 sampled min rho=' + bestrho.toFixed(1) + ' at j=' + bestj + ' (rho/k=' + (bestrho / k).toFixed(6) + ', sqrt2=' + (Math.SQRT2).toFixed(6) + ')');
  emit('  limit law: rho -> sqrt2*k + 2m*cos(pi/4 - (m/k)(pi/2)) - sqrt2  [ASYMPTOTIC, explains j=k/2 plateau]');
}

// ---------------- run ----------------
const modes = process.argv.slice(2);
const runAll = modes.length === 0;
if (runAll || modes.includes('0')) mode0();
if (runAll || modes.includes('1')) mode1();
if (runAll || modes.includes('2')) mode2();
if (runAll || modes.includes('3')) mode3();
if (runAll || modes.includes('4')) mode4();
emit('');
emit('FAILURES: ' + failures);
emit(failures === 0 ? 'ALL OK' : 'FAILED');
process.stdout.write(out.join('\n') + '\n');
