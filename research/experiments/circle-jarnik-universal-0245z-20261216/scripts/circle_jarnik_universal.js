// circle_jarnik_universal.js
// Universal circle cap on the n x n integer grid board:
//   maxCircle(n) < n for all n >= 4913 (= 17^3)
// via an elementary Jarnik-type chord argument, with exact rational
// (BigInt) arithmetic. No float is used in any pass/fail decision.
// Floats are used only in the report-only CHK-ASYM section and as a seed
// for the integer cube root (result corrected by exact integer arithmetic).
//
// Proof chain verified by this script (see the K item for full proofs):
//   (C1) chord vectors between consecutive lattice points on a circle are
//        pairwise distinct (strictly rotating directions, inscribed angle).
//   (C2) # lattice vectors of norm <= D is <= pi*(D+sqrt2/2)^2 <= (22/7)*(D+17/24)^2
//        (disjoint unit squares around lattice points inside a disk).
//   (C3) a circle meets the board boundary in <= 8 points (flips) => <= 4
//        nondegenerate in-components (each has 2 flip endpoints, disjoint).
//        If every sub-arc between consecutive lattice points exits the board,
//        each of the m sub-arcs has >= 2 flips in its closed span and each
//        flip lies in <= 2 closed spans, so 2m <= 16 => m <= 8.
//   (C4) component lengths: if R <= n*sqrt2/2 then sum <= 2*pi*R <= (187/42)*n;
//        else every component is a minor arc (antipodal-point lemma) with
//        length <= (11/7)*chord <= (187/84)*n, and there are <= 4,
//        so sum <= (187/21)*n. In both cases sum <= (187/21)*n.
//   (C5) OUT sub-arcs between consecutive lattice points merge into <= 4 runs
//        (each run has >= 2 flips in its closed span; runs' closed spans are
//        disjoint), each run chord <= n*sqrt2 <= (17/12)*n. If all sub-arcs
//        are OUT, C3 gives m <= 8 < n instead.
//   (C6) sum of all chord lengths <= (187/21)*n + 4*(17/12)*n = (102/7)*n.
//   (C7) m <= (22/7)*(D+17/24)^2 + (102/7)*n/D for every D > 0.
//   (C8) with D = (1323/1000)*t, t = n^(1/3) >= 17:
//        t^3 - A*t^2 - B*t - C > 0 and increasing for t >= 17, where
//        A = (22/7)*d^2 + (102/7)/d, B = 2*(22/7)*d*(17/24),
//        C = (22/7)*(17/24)^2, d = 1323/1000.
// Analytic inputs (proof-level, cited in the K item, not machine-checked):
//   pi <= 22/7 (classical), sqrt2 <= 17/12 (289 >= 288, machine-checked),
//   Jordan's inequality sin x >= (2/pi)*x on [0, pi/2] (concavity of sin).
//
// s_n machinery (exact integer arithmetic, well below 2^53):
//   counting necessary condition (K2478): a maximal safe set of size k on the
//   n x n board requires n^2 - k <= C(k,3)*(M(n)-3). Regime-aware curve cap:
//     M(n) = n   for n <= 132 (K2482), even n (K2482), n >= 4913 (this theorem)
//     M(n) <= n+1 for odd n in [133, 4911] (K2482 theorem 3)
//   LB_univ(n) = min{k >= 4: n^2 - k <= C(k,3)*(Mcap(n)-3)}  =>  s_n >= LB_univ(n)
//   threshold(k) = min n such that LB_univ(n') >= k for ALL n' >= n (up-set).
//
// Deterministic: no Date, no randomness, no environment-dependent output.

'use strict';

// ---------- exact rational arithmetic (BigInt) ----------
function bgcd(a, b) {
  if (a < 0n) a = -a;
  if (b < 0n) b = -b;
  while (b) { const t = a % b; a = b; b = t; }
  return a;
}
function fr(n, d) {
  if (d === 0n) throw new Error('zero denominator');
  if (d < 0n) { n = -n; d = -d; }
  const g = bgcd(n, d) || 1n;
  return { n: n / g, d: d / g };
}
const F0 = fr(0n, 1n);
function fAdd(x, y) { return fr(x.n * y.d + y.n * x.d, x.d * y.d); }
function fSub(x, y) { return fr(x.n * y.d - y.n * x.d, x.d * y.d); }
function fMul(x, y) { return fr(x.n * y.n, x.d * y.d); }
function fDiv(x, y) { return fr(x.n * y.d, x.d * y.n); }
function fCmp(x, y) { const l = x.n * y.d, r = y.n * x.d; return l < r ? -1 : (l > r ? 1 : 0); }
function fStr(x) { return x.n + '/' + x.d; }

// ---------- constants ----------
const PI_U  = fr(22n, 7n);    // pi <= 22/7 (classical)
const S2_U  = fr(17n, 12n);   // sqrt2 <= 17/12 (289 >= 288)
const S_U   = fr(17n, 24n);   // sqrt2/2 <= 17/24
const JOR_U = fr(11n, 7n);    // pi/2 <= 11/7 (same as pi <= 22/7)
const N0 = 4913;              // = 17^3
const T0 = 17;

// ---------- checks ----------
const checks = [];
function record(name, pass, detail) {
  checks.push({ name: name, pass: !!pass, detail: detail });
  console.log((pass ? 'PASS' : 'FAIL') + ' ' + name + (detail ? ' :: ' + detail : ''));
  return pass;
}
function countBad() {
  let bad = 0;
  for (const c of checks) if (!c.pass) bad++;
  return bad;
}

// integer cube root (floor) for Number m >= 0; float only seeds the search,
// the result is corrected exactly with integer arithmetic.
function icbrt(m) {
  if (m < 0) throw new Error('negative');
  if (m === 0) return 0;
  let r = Math.floor(Math.cbrt(m));
  while (r > 0 && r * r * r > m) r -= 1;
  while ((r + 1) * (r + 1) * (r + 1) <= m) r += 1;
  return r;
}

// ---------- CHK-SELFTEST-RAT ----------
(function () {
  let ok = true;
  ok = ok && fCmp(fAdd(fr(1n, 2n), fr(1n, 3n)), fr(5n, 6n)) === 0;
  ok = ok && fCmp(fMul(fr(2n, 3n), fr(3n, 4n)), fr(1n, 2n)) === 0;
  ok = ok && fCmp(fSub(fr(1n, 2n), fr(1n, 3n)), fr(1n, 6n)) === 0;
  ok = ok && fCmp(fDiv(fr(22n, 7n), fr(11n, 7n)), fr(2n, 1n)) === 0;
  ok = ok && fCmp(fr(-4n, 8n), fr(-1n, 2n)) === 0;
  record('CHK-SELFTEST-RAT', ok, 'rational add/mul/sub/div/cmp/reduce');
})();

// ---------- CHK-SELFTEST-CONST ----------
(function () {
  // sqrt2 <= 17/12 iff (17/12)^2 >= 2
  const c1 = fCmp(fMul(S2_U, S2_U), fr(2n, 1n)) >= 0; // 289/144 >= 2
  // sqrt2/2 <= 17/24 iff (17/24)^2 >= 1/2
  const c2 = fCmp(fMul(S_U, S_U), fr(1n, 2n)) >= 0; // 289/576 >= 1/2
  // pi/2 <= 11/7 iff pi <= 22/7 (same classical bound)
  const c3 = fCmp(JOR_U, fDiv(PI_U, fr(2n, 1n))) === 0;
  // sanity that the uppers are close: 17/12 < 1.42, 22/7 < 3.143
  const c4 = fCmp(S2_U, fr(142n, 100n)) < 0;
  const c5 = fCmp(PI_U, fr(3143n, 1000n)) < 0;
  record('CHK-SELFTEST-CONST', c1 && c2 && c3 && c4 && c5,
    'sqrt2<=17/12 (289>=288), sqrt2/2<=17/24 (578>=576), pi/2<=11/7, uppers tight');
})();

// ---------- CHK-LAMBDA (C4+C5+C6 constant chain) ----------
const LAM = fr(102n, 7n); // (sum component lengths + run chords)/n
(function () {
  // minor-arc length budget per component: (11/7)*(17/12) = 187/84
  const lB = fMul(JOR_U, S2_U);
  const okB = fCmp(lB, fr(187n, 84n)) === 0;
  // case A: 2*pi*R <= pi*sqrt2*n <= (22/7)*(17/12)*n = 187/42*n <= 187/21*n
  const caseA = fMul(PI_U, S2_U);
  const okA1 = fCmp(caseA, fr(187n, 42n)) === 0;
  const okA2 = fCmp(fr(187n, 42n), fr(187n, 21n)) < 0;
  // 4 components: 4*(187/84) = 187/21
  const fourL = fMul(fr(4n, 1n), lB);
  const okC = fCmp(fourL, fr(187n, 21n)) === 0;
  // run chords: 4*(17/12) = 17/3
  const runs = fMul(fr(4n, 1n), S2_U);
  const okR = fCmp(runs, fr(17n, 3n)) === 0;
  // total: 187/21 + 17/3 = 102/7
  const tot = fAdd(fourL, runs);
  const okT = fCmp(tot, LAM) === 0;
  record('CHK-LAMBDA', okB && okA1 && okA2 && okC && okR && okT,
    'l_B=187/84 n, caseA 187/42<=187/21, 4*l_B=187/21, 4*sqrt2=17/3, total=102/7 n');
})();

// ---------- CHK-MAIN-POLY (C7+C8 for all n >= 4913) ----------
const dU = fr(1323n, 1000n);
const Acoef = fAdd(fMul(PI_U, fMul(dU, dU)), fDiv(LAM, dU));
const Bcoef = fMul(fMul(fr(2n, 1n), PI_U), fMul(dU, S_U));
const Ccoef = fMul(PI_U, fMul(S_U, S_U));
(function () {
  // P(t) = t^3 - A t^2 - B t - C > 0 for all t >= 17
  const P17 = fSub(fSub(fSub(fr(BigInt(T0 * T0 * T0), 1n), fMul(Acoef, fr(BigInt(T0 * T0), 1n))), fMul(Bcoef, fr(BigInt(T0), 1n))), Ccoef);
  // P'(t) = 3t^2 - 2At - B ; P'(17) > 0
  const Pd17 = fSub(fSub(fr(3n * BigInt(T0 * T0), 1n), fMul(fMul(fr(2n, 1n), Acoef), fr(BigInt(T0), 1n))), Bcoef);
  // P''(t) = 6t - 2A > 0 for t >= 17 iff 3*17 > A
  const Pdd = fSub(fr(3n * BigInt(T0), 1n), Acoef);
  const ok = fCmp(P17, F0) > 0 && fCmp(Pd17, F0) > 0 && fCmp(Pdd, F0) > 0;
  record('CHK-MAIN-POLY', ok,
    'P(17)=' + fStr(P17) + ' > 0, Pp(17)=' + fStr(Pd17) + ' > 0, 3*17-A=' + fStr(Pdd) + ' > 0 => maxCircle(n) < n for all n >= ' + N0);
})();

// ---------- CHK-MAIN-SPOT (independent per-n check with integer D) ----------
(function () {
  const ns = [];
  for (let n = N0; n <= 5100; n++) ns.push(n);
  for (const n of [6000, 8000, 10000, 20000, 49130, 100000, 1000000]) ns.push(n);
  let ok = true;
  let worst = null;
  for (const n of ns) {
    // D = floor((51n/22)^(1/3)) + 1  (integer, any D > 0 is valid)
    const D = icbrt(Math.floor((51 * n) / 22)) + 1;
    // bound = (22/7)*(D+17/24)^2 + (102/7)*n/D
    const Df = fr(BigInt(D), 1n);
    const bound = fAdd(fMul(PI_U, fMul(fAdd(Df, S_U), fAdd(Df, S_U))), fDiv(fMul(LAM, fr(BigInt(n), 1n)), Df));
    const slack = fSub(fr(BigInt(n), 1n), bound);
    if (fCmp(slack, F0) <= 0) { ok = false; worst = 'n=' + n + ' D=' + D + ' bound=' + fStr(bound); break; }
    const sv = Number(slack.n) / Number(slack.d);
    if (worst === null || typeof worst !== 'object' || sv < worst.v) worst = { n: n, D: D, v: sv };
  }
  record('CHK-MAIN-SPOT', ok, ns.length + ' values of n in [4913,5100]+samples, integer-D bound < n; tightest n=' + worst.n + ' slack~' + worst.v.toFixed(1));
})();

// ---------- s_n machinery (Number arithmetic, exact below 2^53) ----------
function comb3(k) { return k * (k - 1) * (k - 2) / 6; }
// regime-aware curve cap Mcap(n): an established UPPER bound for M(n)
function mcap(n) {
  if (n <= 132 || n % 2 === 0 || n >= N0) return n; // M(n) = n (K2482 + this theorem)
  return n + 1;                                    // odd 133..4911: M(n) <= n+1 (K2482)
}
// LB with curve cap M: min{k>=4: n^2-k <= C(k,3)*(M-3)}; then s_n >= LB
function lbWithCap(n, M) {
  for (let k = 4; k <= 400; k++) {
    if (n * n - k <= comb3(k) * (M - 3)) return k;
  }
  throw new Error('lb overflow n=' + n);
}
function lbUniv(n) { return lbWithCap(n, mcap(n)); }
function lbExact(n) { return lbWithCap(n, n); }
function lbSafe(n) { return lbWithCap(n, n + 1); }
// threshold(k) = min n in [lo,hi] such that lb(n') >= k for ALL n' in [n, hi]
// (up-set threshold; undefined if lb(hi) < k)
function upSetThresholds(lbFn, lo, hi, step, ks) {
  const arr = [];
  for (let n = lo; n <= hi; n += step) arr.push([n, lbFn(n)]);
  const out = {};
  for (const k of ks) {
    let last = -1;
    for (let i = 0; i < arr.length; i++) if (arr[i][1] < k) last = i;
    if (last < arr.length - 1) out[k] = arr[last + 1][0];
  }
  return out;
}

// ---------- CHK-SN-K2482 (regime-aware cross-check vs published thresholds) ----------
(function () {
  // K2482 published universal thresholds: s_n >= k for n >= nk
  const published = { 7: 17, 8: 32, 9: 53, 10: 82, 11: 118, 12: 164, 13: 218, 14: 284 };
  const hi = 60000;
  const got = upSetThresholds(lbUniv, 17, hi, 1, Object.keys(published).map(Number));
  let ok = true;
  const diffs = [];
  for (const kk of Object.keys(published)) {
    const k = Number(kk);
    if (got[k] !== published[k]) { ok = false; diffs.push('k=' + k + ': got ' + got[k] + ' want ' + published[k]); }
  }
  record('CHK-SN-K2482', ok, 'regime-aware thresholds reproduce K2482 k=7..14 (17/32/53/82/118/164/218/284)' + (diffs.length ? '; DIFFS ' + diffs.join('; ') : ''));
})();

// ---------- CHK-SN-UNIV (universal s_n lower-bound table, k=8..75) ----------
const univTable = {};
(function () {
  const hi = 60000;
  const ks = [];
  for (let k = 8; k <= 75; k++) ks.push(k);
  const t = upSetThresholds(lbUniv, 17, hi, 1, ks);
  for (const k of Object.keys(t).map(Number).sort((a, b) => a - b)) univTable[k] = t[k];
  // sanity: thresholds non-decreasing in k, all >= 17, and lbUniv(17)=7
  const ks2 = Object.keys(univTable).map(Number).sort((a, b) => a - b);
  let mono = true;
  for (let i = 1; i < ks2.length; i++) if (univTable[ks2[i]] < univTable[ks2[i - 1]]) mono = false;
  // verify the up-set claim directly for a few k: all n >= threshold have lbUniv >= k
  let upset = true;
  for (const k of [10, 20, 32, 50, 70]) {
    if (!(k in univTable)) continue;
    for (let n = univTable[k]; n <= hi; n++) if (lbUniv(n) < k) { upset = false; break; }
    if (!upset) break;
  }
  record('CHK-SN-UNIV', mono && upset && lbUniv(17) === 7,
    'universal regime-aware table k=' + ks2[0] + '..' + ks2[ks2.length - 1] + ' (n up to ' + hi + '), thresholds non-decreasing, up-set verified');
})();

// ---------- CHK-SN-EXACT-LARGE (n >= 4913, M(n) = n universal) ----------
const exactTable = {};
(function () {
  const lo = N0, hi = 60000;
  const ks = [];
  for (let k = 30; k <= 75; k++) ks.push(k);
  const t = upSetThresholds(lbExact, lo, hi, 1, ks);
  for (const k of Object.keys(t).map(Number).sort((a, b) => a - b)) exactTable[k] = t[k];
  // LB' must be non-decreasing on the exact regime (mathematical up-set per k)
  let prev = -1, mono = true;
  for (let n = lo; n <= hi; n++) {
    const L = lbExact(n);
    if (L < prev) mono = false;
    prev = L;
  }
  record('CHK-SN-EXACT-LARGE', mono && lbExact(N0) === 32,
    'LB\'(n) non-decreasing on [' + lo + ',' + hi + '], LB\'(' + N0 + ')=32, thresholds k=' + Object.keys(exactTable)[0] + '..' + Object.keys(exactTable).pop());
})();

// ---------- CHK-SN-SAFE-ODD (odd n in [133, 4911], M(n) <= n+1) ----------
const safeOddTable = {};
(function () {
  const lo = 133, hi = 4911;
  const ks = [];
  for (let k = 10; k <= 33; k++) ks.push(k);
  const t = upSetThresholds(lbSafe, lo, hi, 2, ks);
  for (const k of Object.keys(t).map(Number).sort((a, b) => a - b)) safeOddTable[k] = t[k];
  const cont = lbSafe(4911) === lbExact(4913); // tables meet at the regime boundary
  const s133 = lbSafe(133);
  record('CHK-SN-SAFE-ODD', cont && s133 === 11,
    'LB\'\'(133)=' + s133 + ', LB\'\'(4911)=LB\'(4913)=' + lbSafe(4911) + ' (continuity at the regime boundary)');
})();

// ---------- CHK-MN-COMPOSITE (coverage claim) ----------
(function () {
  // M(n) = n is established for: n in [17,132] (K2482), even n >= 16 (K2482),
  // n >= 4913 (this theorem). Open: odd n in [133, 4911] with M(n) <= n+1.
  let openCount = 0;
  let bad = 0;
  for (let n = 17; n <= 4913; n++) {
    const covered = (n <= 132) || (n % 2 === 0) || (n >= 4913);
    if (!covered) {
      openCount++;
      if (n % 2 === 0) bad++;
      if (n < 133) bad++;
      if (n > 4911) bad++;
    }
  }
  const expect = (4911 - 133) / 2 + 1;
  record('CHK-MN-COMPOSITE', openCount === expect && bad === 0,
    'open set = odd n in [133,4911], count=' + openCount + ' (expected ' + expect + '), M(n) in {n,n+1} there');
})();

// ---------- CHK-ASYM (report only) ----------
(function () {
  const rep = {};
  for (const n of [4913, 10000, 20000, 60000]) {
    const L = lbExact(n);
    rep[n] = Number(L) / Math.pow(6 * n, 1 / 3);
  }
  record('CHK-ASYM', true, 'report only: LB\'(n)/(6n)^(1/3) = ' + JSON.stringify(rep));
})();

// ---------- summary + log.json ----------
const bad = countBad();
const log = {
  theorem: 'maxCircle(n) < n for all n >= 4913; hence M(n) = n for all n >= 4913 (both parities)',
  constants: { pi_upper: '22/7', sqrt2_upper: '17/12', sqrt2half_upper: '17/24', jordan: 'pi/2 <= 11/7', d: '1323/1000', lambda_over_n: '102/7' },
  coefficients: { A: fStr(Acoef), B: fStr(Bcoef), C: fStr(Ccoef) },
  n0: N0,
  checks: checks,
  sn_universal_thresholds_nge_k: univTable,
  sn_exact_thresholds_nge_k_nge4913: exactTable,
  sn_safe_odd_thresholds_nge_k_odd_133_4911: safeOddTable,
  open_set: 'odd n in [133, 4911], M(n) in {n, n+1}',
  allPass: bad === 0,
};
console.log('CIRCLE-JARNIK-UNIVERSAL ' + (bad === 0 ? 'OK' : 'BAD') + ' checks=' + checks.length + ' bad=' + bad);
require('fs').writeFileSync(__dirname + '/../output/log.json', JSON.stringify(log, null, 1) + '\n');
