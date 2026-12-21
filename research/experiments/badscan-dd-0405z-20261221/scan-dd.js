// famlane 0405z: BAD_c/BAD_s/window-cover/birth-cover event scan in double-double (DD)
// arithmetic (~106-bit, certified absolute error <= 1e-27 on all tracked margins),
// extending badscan.js (double, j<=2e6) to j<=1e7 and beyond.
//
// Monitored events per j (notation = K2753/K2756/K2757/K2758 PROOF.md section 0):
//   u = pi/(4k-3), w = pi/(2k-2)
//   T_lo(j,k) = cos(2u-pi/4) + 2 sin((j+2)u+pi/4) sin((2j+1)u/2)
//   T_hi(j,k) = cos(w-pi/4) + 2 sin((j+2)w/2+pi/4) sin(jw/2)
//   K_hi = min{k>=2j+5: T_hi<1}, K_lo' = max{k: T_lo>1} (both strictly decreasing in k)
//   BAD_c (K_lo' even): T_lo(K_lo'+1) > cos(7u/4) && T_hi(K_lo'+1) < cos(w)   [u,w at k=K_lo'+1]
//   BAD_s (K_lo' odd):  T_lo(K_lo'+1) > cos(3u/4) && T_hi(K_lo'+1) < cos(w/2)
//   window-cover at k=K_lo' (K2756 (1)(a)): even: T_hi(K_lo') < cos(3w/2) / odd: T_hi(K_lo') < cos(w)
//   birth-cover at k=K_hi (K2757, even K_hi only): T_hi(K_hi) < cos(w/2)
// All margins are computed in DD. |margin| > TH_UNDEC (1e-26) => decided (certified:
// total DD error per margin <= 1e-27, see PROOF.md); |margin| <= TH_UNDEC => UNDECIDED,
// recorded for exact 60-digit verification. Double pre-scan locates K_hi/K_lo'
// (guarded: |T-1| < 1e-12 triggers a DD +-2 re-check; |T-1| <= TH_UNDEC in DD =>
// CROSS-UNDECIDED, recorded).
// Deterministic: no time, no randomness. Usage: node scan-dd.js selftest | node scan-dd.js J
'use strict';

// ---------------- DD arithmetic (Knuth TwoSum + Dekker TwoProd) ----------------
const SPLIT = 134217729; // 2^27+1
function two_sum(a, b) {
  const s = a + b;
  const v = s - a;
  const err = (a - (s - v)) + (b - v);
  return [s, err];
}
function two_prod(a, b) {
  const p = a * b;
  const ca = SPLIT * a, cb = SPLIT * b;
  const ah = ca - (ca - a), al = a - ah;
  const bh = cb - (cb - b), bl = b - bh;
  const err = ((ah * bh - p) + ah * bl + al * bh) + al * bl;
  return [p, err];
}
function dd_add(A, B) {
  const s1 = two_sum(A[0], B[0]);
  const s2 = two_sum(s1[1], B[1]);
  const s3 = two_sum(s2[0], A[1]);
  return two_sum(s1[0], s3[0]); // drops s2[1], s3[1] (<= 2^-104 scale of result)
}
function dd_neg(A) { return [-A[0], -A[1]]; }
function dd_sub(A, B) { return dd_add(A, dd_neg(B)); }
function dd_mul_d(A, c) {
  const pp = two_prod(A[0], c);
  const t = pp[1] + A[1] * c;
  return two_sum(pp[0], t);
}
function dd_mul(A, B) {
  const pp = two_prod(A[0], B[0]);
  const t = pp[1] + A[0] * B[1] + A[1] * B[0]; // A[1]*B[1] (2^-104 rel) counted in bound
  return two_sum(pp[0], t);
}
function dd_div_d(A, n) { // exact-ish DD / small integer n (1 <= n < 2^52)
  const q1 = A[0] / n;
  const p1 = two_prod(q1, n);
  const R1 = dd_sub(A, [p1[0], p1[1]]);
  const q2 = R1[0] / n;
  const p2 = two_prod(q2, n);
  const R2 = dd_sub(R1, [p2[0], p2[1]]);
  const q3 = R2[0] / n;
  const T = two_sum(q1, q2);
  return two_sum(T[0], q3 + T[1]);
}
const ONE_DD = [1, 0];

// pi/4 = atan(1/2)+atan(1/3) in DD (atan Taylor, alternating, |R| <= first omitted < 1e-40)
function dd_atan_inv(n) {
  const x = dd_div_d(ONE_DD, n);
  const xx = dd_mul(x, x);
  let term = x, s = x;
  for (let k = 1; k < 90; k++) {
    term = dd_mul(term, xx);
    const t = dd_div_d(term, 2 * k + 1);
    s = (k % 2 === 1) ? dd_sub(s, t) : dd_add(s, t);
    if (t[0] < 1e-40) break;
  }
  return s;
}
const PI4_DD = dd_add(dd_atan_inv(2), dd_atan_inv(3));
const PI_DD = dd_mul_d(PI4_DD, 4);
const HALF = dd_mul_d(PI_DD, 0.5);

// Taylor coefficients (DD): COSC[n] = 1/(2n)!, SINC[n] = 1/(2n+1)!
const NTAYLOR = 18; // |x|<=1.2 => |R_cos| <= 1.2^38/38! ~ 2.6e-43
const COSC = [], SINC = [];
{
  let c = [1, 0]; COSC.push(c);   // COSC[n] = (-1)^n/(2n)!
  for (let n = 1; n <= NTAYLOR; n++) { c = dd_div_d(c, 2 * n - 1); c = dd_div_d(c, 2 * n); c = dd_neg(c); COSC.push(c); }
  let s = [1, 0]; SINC.push(s);   // SINC[n] = (-1)^n/(2n+1)!
  for (let n = 1; n <= NTAYLOR; n++) { s = dd_div_d(s, 2 * n); s = dd_div_d(s, 2 * n + 1); s = dd_neg(s); SINC.push(s); }
}
function cos_dd(x) {
  const xx = dd_mul(x, x);
  let p = COSC[NTAYLOR];
  for (let n = NTAYLOR - 1; n >= 0; n--) p = dd_add(dd_mul(p, xx), COSC[n]);
  return p;
}
function sin_dd(x) {
  const xx = dd_mul(x, x);
  let p = SINC[NTAYLOR];
  for (let n = NTAYLOR - 1; n >= 0; n--) p = dd_add(dd_mul(p, xx), SINC[n]);
  return dd_mul(p, x);
}

// ---------------- T_lo / T_hi in DD ----------------
function tLoDD(j, k) {
  const u = dd_div_d(PI_DD, 4 * k - 3);
  const a1 = dd_sub(dd_mul_d(u, 2), PI4_DD);
  const a2 = dd_add(dd_mul_d(u, j + 2), PI4_DD);
  const a3 = dd_mul_d(dd_mul_d(u, 2 * j + 1), 0.5);
  const s2 = sin_dd(a2), s3 = sin_dd(a3);
  return dd_add(cos_dd(a1), dd_mul_d(dd_mul(s2, s3), 2));
}
function tHiDD(j, k) {
  const w = dd_div_d(PI_DD, 2 * k - 2);
  const a1 = dd_sub(w, PI4_DD);
  const a2 = dd_add(dd_mul_d(w, (j + 2) * 0.5), PI4_DD);
  const a3 = dd_mul_d(w, j * 0.5);
  const s2 = sin_dd(a2), s3 = sin_dd(a3);
  return dd_add(cos_dd(a1), dd_mul_d(dd_mul(s2, s3), 2));
}

// ---------------- double pre-scan (bracket only; guarded) ----------------
const PI = Math.PI;
function tLoD(j, k) {
  const u = PI / (4 * k - 3);
  return Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
}
function tHiD(j, k) {
  const w = PI / (2 * k - 2);
  return Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
}
function khiD(j) {
  let lo = 2 * j + 5, hi = Math.ceil(4.5 * j + 40);
  while (lo < hi) { const mid = (lo + hi) >> 1; if (tHiD(j, mid) < 1) hi = mid; else lo = mid + 1; }
  return lo;
}
function kloD(j) {
  let lo = 2 * j + 5, hi = Math.ceil(4.5 * j + 40);
  if (tLoD(j, lo) <= 1) return lo - 1;
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (tLoD(j, mid) > 1) lo = mid; else hi = mid - 1; }
  return lo;
}

// ---------------- selftest ----------------
function selftest() {
  let ok = true;
  const chk = (name, cond) => { if (!cond) { ok = false; console.log('FAIL ' + name); } };
  // two_prod exactness on odd integers < 2^26
  for (const [a, b] of [[8388609, 12582913], [33554433, 5], [1, 3], [104729, 1299709]]) {
    const p = two_prod(a, b);
    chk('two_prod(' + a + ',' + b + ')', p[1] === 0 && p[0] === a * b); // product < 2^53 exact
  }
  // pi digits (DD hi+lo printed to 34 digits should match)
  const piStr = PI_DD[0].toString() + PI_DD[1].toExponential(17);
  console.log('PI_DD =', PI_DD[0], '+', PI_DD[1].toExponential(17));
  chk('PI hi', PI_DD[0] === 3.141592653589793);
  chk('PI lo', Math.abs(PI_DD[1] - 1.2246467991473532e-16) < 4e-32);
  // sin/cos spot checks vs double (agreement to ~1e-17)
  for (const x of [0.1, 0.5, 0.9, 1.1, 0.7853981633974483]) {
    const c = cos_dd([x, 0]), s = sin_dd([x, 0]);
    chk('cos(' + x + ')', Math.abs(c[0] - Math.cos(x)) < 3e-16);
    chk('sin(' + x + ')', Math.abs(s[0] - Math.sin(x)) < 3e-16);
  }
  // T_lo/T_hi vs double at a few (j,k)
  for (const [j, k] of [[1, 11], [375, 1651], [60, 300], [5000, 22000]]) {
    const a = tLoDD(j, k), b = tHiDD(j, k);
    chk('T_lo(' + j + ',' + k + ')', Math.abs(a[0] - tLoD(j, k)) < 1e-14);
    chk('T_hi(' + j + ',' + k + ')', Math.abs(b[0] - tHiD(j, k)) < 1e-14);
  }
  // known counterexample j=375: BAD_c must fire in DD
  {
    const j = 375, Kl = 1650, k1 = Kl + 1;
    const u1 = dd_div_d(PI_DD, 4 * k1 - 3), w1 = dd_div_d(PI_DD, 2 * k1 - 2);
    const TL = tLoDD(j, k1), TH = tHiDD(j, k1);
    const mLo = dd_sub(cos_dd(dd_mul_d(dd_mul_d(u1, 7), 0.25)), TL);
    const mHi = dd_sub(cos_dd(w1), TH);
    console.log('j=375 mLo =', mLo[0].toExponential(8), mLo[1].toExponential(2), ' mHi =', mHi[0].toExponential(8));
    chk('375 mLo<0', mLo[0] < -1e-26); chk('375 mHi>0', mHi[0] > 1e-26);
    chk('375 T_lo(1650)>1', tLoDD(j, Kl)[0] > 1 + 1e-26);
    chk('375 T_lo(1651)<=1', tLoDD(j, k1)[0] < 1 - 1e-26);
  }
  console.log(ok ? 'SELFTEST ALL OK' : 'SELFTEST FAILED');
  return ok;
}

// ---------------- main scan ----------------
const TH_UNDEC = 1e-26;  // certified: DD error per margin <= 1e-27
const GUARD = 1e-12;     // double pre-scan trust band for |T-1|

function scan(J) {
  let nEven = 0, nOdd = 0;
  const cFires = [], sFires = [];
  const undec = []; // {kind, j, detail}
  let cLoMin = Infinity, cLoMinJ = 0;        // strongest h_lo fire margin (most negative), c side
  let sLoMin = Infinity, sLoMinJ = 0;
  let cLoPosMin = Infinity, cLoPosMinJ = 0;   // closest non-fire (min positive mLo), c side
  let sLoPosMin = Infinity, sLoPosMinJ = 0;
  let cHiMin = Infinity, sHiMin = Infinity;   // h_hi side margins (positive = fire)
  let coverMin = Infinity, coverMinJ = 0, coverFails = 0;
  let bcoverMin = Infinity, bcoverMinJ = 0, bcoverFails = 0;
  let etaMax = 0, etaMaxJ = 0;
  const topEta = []; // [j, ratio] with ratio > 0.99 (double), capped at 200 by pruning
  const gap01 = { 0: 0, 1: 0, 2: 0, 3: 0 };

  for (let j = 1; j <= J; j++) {
    // --- double brackets ---
    let Kh = khiD(j), Kl = kloD(j);
    // guard: if any T near 1 within GUARD, re-check in DD over +-2
    let crossUndec = false;
    if (Math.abs(tLoD(j, Kl) - 1) < GUARD || Math.abs(tLoD(j, Kl + 1) - 1) < GUARD) {
      let best = Kl;
      for (let k = Math.max(2, Kl - 2); k <= Kl + 2; k++) {
        const t = tLoDD(j, k);
        if (Math.abs(t[0] - 1) <= TH_UNDEC && Math.abs(t[1]) <= TH_UNDEC) { crossUndec = true; undec.push({ kind: 'CROSS-LO', j, k, t: t[0] }); }
        if (t[0] > 1) best = Math.max(best, k);
      }
      Kl = best;
    }
    if (Math.abs(tHiD(j, Kh) - 1) < GUARD || (Kh > 2 * j + 5 && Math.abs(tHiD(j, Kh - 1) - 1) < GUARD)) {
      let best = Kh;
      for (let k = Math.max(2, Kh - 2); k <= Kh + 2; k++) {
        const t = tHiDD(j, k);
        if (Math.abs(t[0] - 1) <= TH_UNDEC && Math.abs(t[1]) <= TH_UNDEC) { crossUndec = true; undec.push({ kind: 'CROSS-HI', j, k, t: t[0] }); }
        if (t[0] < 1 && k >= 2 * j + 5) best = Math.min(best, k);
      }
      Kh = best;
    }
    const gap = Kl - Kh;
    gap01[Math.min(3, gap)] = (gap01[Math.min(3, gap)] || 0) + 1;

    // --- BAD_c / BAD_s at k1 = Kl+1 (DD) ---
    const k1 = Kl + 1;
    const u1 = dd_div_d(PI_DD, 4 * k1 - 3), w1 = dd_div_d(PI_DD, 2 * k1 - 2);
    const TL1 = tLoDD(j, k1), TH1 = tHiDD(j, k1);
    // eta/s1 in double for ranking only
    const ratio = (tLoD(j, Kl) - 1) / (tLoD(j, Kl) - tLoD(j, k1));
    if (ratio > etaMax) { etaMax = ratio; etaMaxJ = j; }
    if (ratio > 0.99) topEta.push([j, ratio]);

    if (Kl % 2 === 0) {
      nEven++;
      const mLo = dd_sub(cos_dd(dd_mul_d(dd_mul_d(u1, 7), 0.25)), TL1); // cos(7u/4)-T_lo
      const mHi = dd_sub(cos_dd(w1), TH1);                              // cos(w)-T_hi
      if (mLo[0] < cLoMin) { cLoMin = mLo[0]; cLoMinJ = j; }
      if (mLo[0] > 0 && mLo[0] < cLoPosMin) { cLoPosMin = mLo[0]; cLoPosMinJ = j; }
      if (mHi[0] < cHiMin) cHiMin = mHi[0];
      const loFire = mLo[0] < -TH_UNDEC, loUnd = Math.abs(mLo[0]) <= TH_UNDEC;
      const hiFire = mHi[0] > TH_UNDEC, hiUnd = Math.abs(mHi[0]) <= TH_UNDEC;
      if (loUnd) undec.push({ kind: 'BADC-LO', j, m: mLo[0] });
      if (hiUnd) undec.push({ kind: 'BADC-HI', j, m: mHi[0] });
      if (loFire && hiFire) cFires.push(j);
      // window-cover at k=Kl (even): T_hi(Kl) < cos(3w/2)
      const wL = dd_div_d(PI_DD, 2 * Kl - 2);
      const cv = dd_sub(cos_dd(dd_mul_d(wL, 1.5)), tHiDD(j, Kl));
      if (cv[0] < coverMin) { coverMin = cv[0]; coverMinJ = j; }
      if (Math.abs(cv[0]) <= TH_UNDEC) undec.push({ kind: 'COVER', j, m: cv[0] });
      else if (cv[0] < 0) coverFails++;
    } else {
      nOdd++;
      const mLo = dd_sub(cos_dd(dd_mul_d(u1, 0.75)), TL1);  // cos(3u/4)-T_lo
      const mHi = dd_sub(cos_dd(dd_mul_d(w1, 0.5)), TH1);   // cos(w/2)-T_hi
      if (mLo[0] < sLoMin) { sLoMin = mLo[0]; sLoMinJ = j; }
      if (mLo[0] > 0 && mLo[0] < sLoPosMin) { sLoPosMin = mLo[0]; sLoPosMinJ = j; }
      if (mHi[0] < sHiMin) sHiMin = mHi[0];
      const loFire = mLo[0] < -TH_UNDEC, loUnd = Math.abs(mLo[0]) <= TH_UNDEC;
      const hiFire = mHi[0] > TH_UNDEC, hiUnd = Math.abs(mHi[0]) <= TH_UNDEC;
      if (loUnd) undec.push({ kind: 'BADS-LO', j, m: mLo[0] });
      if (hiUnd) undec.push({ kind: 'BADS-HI', j, m: mHi[0] });
      if (loFire && hiFire) sFires.push(j);
      // window-cover at k=Kl (odd): T_hi(Kl) < cos(w)
      const wL = dd_div_d(PI_DD, 2 * Kl - 2);
      const cv = dd_sub(cos_dd(wL), tHiDD(j, Kl));
      if (cv[0] < coverMin) { coverMin = cv[0]; coverMinJ = j; }
      if (Math.abs(cv[0]) <= TH_UNDEC) undec.push({ kind: 'COVER', j, m: cv[0] });
      else if (cv[0] < 0) coverFails++;
    }
    // birth-cover at k=Kh (even Kh only, K2757): T_hi(Kh) < cos(w/2)
    if (Kh % 2 === 0) {
      const wH = dd_div_d(PI_DD, 2 * Kh - 2);
      const bc = dd_sub(cos_dd(dd_mul_d(wH, 0.5)), tHiDD(j, Kh));
      if (bc[0] < bcoverMin) { bcoverMin = bc[0]; bcoverMinJ = j; }
      if (Math.abs(bc[0]) <= TH_UNDEC) undec.push({ kind: 'BCOVER', j, m: bc[0] });
      else if (bc[0] < 0) bcoverFails++;
    }
  }
  topEta.sort((a, b) => b[1] - a[1]);
  const out = [];
  out.push(`J=${J}  K_lo' even/odd: ${nEven}/${nOdd}  gap K_lo'-K_hi: ${JSON.stringify(gap01)}`);
  out.push(`BAD_c fires (even K_lo', m=1): ${cFires.length} ${JSON.stringify(cFires)}`);
  out.push(`BAD_s fires (odd K_lo', m=1): ${sFires.length} ${JSON.stringify(sFires)}`);
  out.push(`h_lo margins: cLo min ${cLoMin.toExponential(8)} (j=${cLoMinJ})  closest-nonfire ${cLoPosMin.toExponential(8)} (j=${cLoPosMinJ})`);
  out.push(`            sLo min ${sLoMin.toExponential(8)} (j=${sLoMinJ})  closest-nonfire ${sLoPosMin.toExponential(8)} (j=${sLoPosMinJ})`);
  out.push(`h_hi fire margins (positive=fire): cHi min ${cHiMin.toExponential(8)}  sHi min ${sHiMin.toExponential(8)}`);
  out.push(`window-cover at k=K_lo': min margin ${coverMin.toExponential(8)} (j=${coverMinJ})  fails ${coverFails}`);
  out.push(`birth-cover at k=K_hi (even): min margin ${bcoverMin.toExponential(8)} (j=${bcoverMinJ})  fails ${bcoverFails}`);
  out.push(`eta/s1 max ${etaMax.toFixed(8)} (j=${etaMaxJ})`);
  out.push(`top-20 eta/s1: ${JSON.stringify(topEta.slice(0, 20).map(x => [x[0], +x[1].toFixed(8)]))}`);
  out.push(`UNDECIDED events: ${undec.length}`);
  for (const u of undec.slice(0, 200)) out.push(`  UNDEC ${u.kind} j=${u.j} ${u.k !== undefined ? 'k=' + u.k + ' t=' + u.t.toExponential(8) : 'm=' + u.m.toExponential(8)}`);
  const fires = cFires.length + sFires.length;
  out.push(`log-law: total fires ${fires} up to J=${J}; empirical c = fires/ln(J) = ${(fires / Math.log(J)).toFixed(4)}`);
  return out.join('\n');
}

const mode = process.argv[2] || 'selftest';
if (mode === 'selftest') {
  selftest();
} else {
  const J = parseInt(mode, 10);
  const t0 = Date.now();
  const res = scan(J);
  console.log(res);
  console.log(`wallS ${((Date.now() - t0) / 1000).toFixed(1)}`);
}
