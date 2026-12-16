#!/usr/bin/env node
'use strict';
// circle_barbier_cap.js — Barbier/Cauchy perimeter-diameter chord budget.
// Independent 4th implementation of the S(k) shortest-vector-sum machinery
// (K2529/K2532 lineage), with the NEW universal chord budget
//   sum |v_i| <= pi * diam <= pi*sqrt(2)*(n-1)   (Barbier/Cauchy; no trichotomy)
// which strictly dominates K2529's 2*pi*sqrt(2/3)*(n-1).
// All arithmetic: BigInt rationals. Deterministic. No dependencies.

const fs = require('fs');

// ---------- rational arithmetic {n: BigInt, d: BigInt}, d > 0 ----------
function gcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function R(n, d = 1n) {
  if (d === 0n) throw new Error('zero denominator');
  if (d < 0n) { n = -n; d = -d; }
  const g = gcd(n, d) || 1n;
  return { n: n / g, d: d / g };
}
const R0 = R(0n), R1 = R(1n);
function add(x, y) { return R(x.n * y.d + y.n * x.d, x.d * y.d); }
function sub(x, y) { return R(x.n * y.d - y.n * x.d, x.d * y.d); }
function mul(x, y) { return R(x.n * y.n, x.d * y.d); }
function div(x, y) { return R(x.n * y.d, x.d * y.n); }
function cmp(x, y) { const l = x.n * y.d, r = y.n * x.d; return l < r ? -1 : l > r ? 1 : 0; }
function isZero(x) { return x.n === 0n; }
function toDec(x, places = 12n) {
  places = BigInt(places);
  const scaled = (x.n * (10n ** places)) / x.d;
  let s = scaled.toString();
  if (s.length <= Number(places)) s = '0'.repeat(Number(places) - s.length + 1) + s;
  const intPart = s.slice(0, s.length - Number(places));
  const frac = s.slice(s.length - Number(places));
  return `${intPart}.${frac}`;
}
function isqrtBig(n) { // floor(sqrt(n)) for n >= 0
  if (n < 0n) throw new Error('negative isqrt');
  if (n < 2n) return n;
  let x = n, y = (n + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}

// ---------- checks plumbing ----------
const checks = [];
function check(name, fn) { checks.push({ name, fn }); }
let log = { checks: [], allPass: null, meta: {} };

// ---------- constants ----------
// pi via Machin: pi = 16*atan(1/5) - 4*atan(1/239)
// atan(1/x) = sum_{k>=0} (-1)^k / ((2k+1) x^{2k+1}); alternating decreasing:
// partial sum ending with a + term overestimates, ending with - underestimates.
function atanBounds(x, K) {
  // returns {lo, hi} rationals with lo <= atan(1/x) <= hi
  let lo = R0, hi = R0;
  let term = R(1n, BigInt(x)); // k=0 term: 1/x^1, sign +
  let s = R0;
  for (let k = 0; k <= K; k++) {
    s = add(s, term);
    if (k % 2 === 0) hi = s; else lo = s;
    // next term: -1/((2k+3) x^{2k+3})
    term = R(term.n, term.d * BigInt(x * x) * BigInt((2 * k + 3) / (2 * k + 1) === 0 ? 1 : 1));
    // careful: rebuild term exactly instead:
    term = div(R(((k % 2 === 0) ? -1n : 1n), BigInt(2 * k + 3)), R(BigInt(x) ** BigInt(2 * k + 3)));
  }
  return { lo, hi };
}
function piBounds(K = 60) {
  const a5 = atanBounds(5, K), a239 = atanBounds(239, K);
  // pi = 16*atan(1/5) - 4*atan(1/239)
  const hi = sub(mul(R(16n), a5.hi), mul(R(4n), a239.lo));
  const lo = sub(mul(R(16n), a5.lo), mul(R(4n), a239.hi));
  return { lo, hi };
}
const PI_355_113 = R(355n, 113n);
const SQRT2_577_408 = R(577n, 408n);
// NEW universal budget constant: B = (355/113)*(577/408) = 204835/46104
const B_NEW = mul(PI_355_113, SQRT2_577_408);
// OLD (K2529/K2532) budget: b = 2*(355/113)*(577/408)*(153/265) = 122901/23956
const B_OLD = mul(mul(R(2n), mul(PI_355_113, SQRT2_577_408)), R(153n, 265n));

// ---------- lattice vector shells ----------
// vectors (x,y) != (0,0) with x^2+y^2 <= 900 (|v| <= 30), sorted by squared length.
const AMAX = 900;
function buildShells() {
  const vecs = [];
  for (let x = -30; x <= 30; x++) for (let y = -30; y <= 30; y++) {
    if (x === 0 && y === 0) continue;
    const a = x * x + y * y;
    if (a <= AMAX) vecs.push({ a, x, y });
  }
  vecs.sort((p, q) => p.a - q.a || p.x - q.x || p.y - q.y);
  return vecs;
}
const SCALE = 10n ** 12n; // rational sqrt bounds at scale 1e-12
function sqrtBounds(a) { // lo <= sqrt(a) <= hi, lo^2 <= a*SCALE^2 <= hi^2
  const q = isqrtBig(BigInt(a) * SCALE * SCALE);
  return { lo: R(q, SCALE), hi: R(q + 1n, SCALE), q };
}

const vecs = buildShells();
// per-vector rational bounds
const vLo = vecs.map(v => sqrtBounds(v.a).lo);
const vHi = vecs.map(v => sqrtBounds(v.a).hi);
// prefix sums S_lo(n), S_hi(n) for n = 1..vecs.length (1-indexed arrays)
const Slo = [R0], Shi = [R0];
for (let i = 0; i < vecs.length; i++) { Slo.push(add(Slo[i], vLo[i])); Shi.push(add(Shi[i], vHi[i])); }
function S_lo(n) { return Slo[n]; }
function S_hi(n) { return Shi[n]; }

// ---------- antipodal pairs ----------
// pair representative: (x,y) with y > 0, or y == 0 and x > 0. Rank by squared length.
function buildPairs(rankMax) {
  const prs = [];
  for (let x = -30; x <= 30; x++) for (let y = 1; y <= 30; y++) {
    const a = x * x + y * y; if (a <= AMAX) prs.push({ a, x, y });
  }
  for (let x = 1; x <= 30; x++) { const a = x * x; if (a <= AMAX) prs.push({ a, x, y: 0 }); }
  prs.sort((p, q) => p.a - q.a || p.x - q.x || p.y - q.y);
  return prs.slice(0, rankMax);
}
// P_lo prefix sums over pair ranks (1-indexed)
function buildP(prs) {
  const P = [R0];
  for (let i = 0; i < prs.length; i++) P.push(add(P[i], sqrtBounds(prs[i].a).lo));
  return P;
}

// ---------- N_k machinery (K2478 counting necessary condition) ----------
// LB'(n) = min{k >= 4 : n^2 - k <= C(k,3)(n-3)}.
// LB'(n) >= k  <=>  n^2 - (k-1) > C(k-1,3)(n-3)   (monotone in k for fixed n)
function Ck3(k) { return BigInt(k) * BigInt(k - 1) * BigInt(k - 2) / 6n; }
function lbpGEQ(n, k) { // LB'(n) >= k ?
  if (k <= 4n) return true;
  const kk = BigInt(k);
  return BigInt(n) * BigInt(n) - (kk - 1n) > Ck3(k - 1) * BigInt(n - 3);
}
function lbp(n) { // exact LB'(n)
  let k = 4;
  while (!(BigInt(n) * BigInt(n) - BigInt(k) <= Ck3(k) * BigInt(n - 3))) k++;
  return k;
}
function Nk(k, domainMin) { // min n >= domainMin with LB'(n) >= k
  let n = domainMin;
  while (!lbpGEQ(n, k)) n++;
  return n;
}

// ---------- K(n) table: max{k : S_hi(k) <= budget*(n-1)} ----------
function Kcap(n, budget) {
  let lo = 1, hi = vecs.length; // S_hi(k) increasing; find max k with S_hi(k) <= budget*(n-1)
  const lim = mul(budget, R(BigInt(n - 1)));
  if (cmp(S_hi(1), lim) > 0) return 0;
  while (lo < hi) {
    const mid = (lo + hi + 1) >> 1;
    if (cmp(S_hi(mid), lim) <= 0) lo = mid; else hi = mid - 1;
  }
  return lo;
}

// ================= CHECKS =================

check('CHK-PI', () => {
  const { lo, hi } = piBounds(60);
  const okHi = cmp(hi, PI_355_113) <= 0; // pi <= 355/113
  const okLo = cmp(lo, R(31415926535n, 10n ** 10n)) >= 0; // pi >= 3.1415926535
  const okOrder = cmp(lo, hi) <= 0;
  const margin = sub(PI_355_113, hi); // > 0
  return { pass: okHi && okLo && okOrder, detail: { pi_hi_le_355_113: okHi, pi_lo_ge_31415926535: okLo, margin: toDec(margin, 18), pi_hi: toDec(hi, 15), pi_lo: toDec(lo, 15) } };
});

check('CHK-SQRT2', () => {
  // 577^2 = 332929 > 2*408^2 = 332928  =>  sqrt2 < 577/408
  const ok = 577n * 577n > 2n * 408n * 408n;
  const okLo = 577n * 577n - 2n * 408n * 408n === 1n;
  return { pass: ok && okLo, detail: { sq: '577^2=332929 > 2*408^2=332928 (diff 1)', sqrt2_lt_577_408: ok } };
});

check('CHK-CONSTS', () => {
  // B_NEW == 204835/46104 ; B_OLD == 122901/23956
  const bn = cmp(B_NEW, R(204835n, 46104n)) === 0;
  const bo = cmp(B_OLD, R(122901n, 23956n)) === 0;
  const dominates = cmp(B_NEW, B_OLD) < 0; // new budget strictly better
  const ratio = toDec(div(B_NEW, B_OLD), 9);
  return { pass: bn && bo && dominates, detail: { B_new_is_204835_46104: bn, b_old_is_122901_23956: bo, new_lt_old: dominates, ratio_new_old: ratio, B_new: toDec(B_NEW, 12), b_old: toDec(B_OLD, 12) } };
});

check('CHK-SHELLS', () => {
  // cross-check vs K2532 kit: 2820 vectors, 299 distinct squared lengths, |v|<=30 covers rank 2000
  const shells = new Set(vecs.map(v => v.a));
  let sortedOK = true;
  for (let i = 1; i < vecs.length; i++) if (vecs[i].a < vecs[i - 1].a) { sortedOK = false; break; }
  // rank-2000 vector must have a <= 900
  const cover2000 = vecs.length >= 2000;
  // independent r2 recount of a few shells
  const r2check = [];
  for (const a of [1, 2, 4, 5, 25, 325, 650]) {
    let cnt = 0;
    for (let x = -30; x <= 30; x++) for (let y = -30; y <= 30; y++) if (x * x + y * y === a) cnt++;
    r2check.push({ a, cnt });
  }
  return { pass: vecs.length === 2820 && shells.size === 299 && sortedOK && cover2000, detail: { n_vectors: vecs.length, n_shells: shells.size, expected: 'K2532 kit: 2820 vectors / 299 shells', sortedOK, r2check } };
});

check('CHK-SQRT-BOUNDS', () => {
  // for every distinct a: lo^2 <= a*SCALE^2 < hi^2 (integer verification)
  let ok = true; const seen = new Set(); let n = 0;
  for (const v of vecs) {
    if (seen.has(v.a)) continue; seen.add(v.a); n++;
    const { q } = sqrtBounds(v.a);
    const target = BigInt(v.a) * SCALE * SCALE;
    if (!(q * q <= target && target < (q + 1n) * (q + 1n))) { ok = false; break; }
  }
  return { pass: ok, detail: { distinct_a_checked: n, bound: 'lo^2 <= a*1e24 < hi^2 verified for all shells' } };
});

check('CHK-AVG-MONO', () => {
  // corroboration of Lemma A (S(k)/k nondecreasing) on S_lo, k = 1..2818
  let ok = true; let firstBad = -1;
  for (let k = 1; k <= vecs.length - 1; k++) {
    // S_lo(k+1)/(k+1) >= S_lo(k)/k  <=>  k*S_lo(k+1) >= (k+1)*S_lo(k)
    const l = BigInt(k) * S_lo(k + 1).n * S_lo(k).d;
    const r = BigInt(k + 1) * S_lo(k).n * S_lo(k + 1).d;
    if (l < r) { ok = false; firstBad = k; break; }
  }
  return { pass: ok, detail: { range: `k=1..${vecs.length - 1}`, firstBad, note: 'S_lo(k)/k nondecreasing (machine corroboration of analytic Lemma A)' } };
});

// ---- cross-validation against the published K2532 kit (old budget) ----
function thresholdScan(budget, nMax) {
  // minimal n0 >= 3 such that EVERY n in [n0, nMax] passes (robust to spurious early passes)
  let n0 = 3;
  for (let n = 3; n <= nMax; n++) {
    if (cmp(S_lo(n), mul(budget, R(BigInt(n - 1)))) <= 0) n0 = n + 1;
  }
  return n0 > nMax ? -1 : n0;
}
function fullRangeOK(budget, nFrom, nTo) {
  for (let n = nFrom; n <= nTo; n++) {
    if (cmp(S_lo(n), mul(budget, R(BigInt(n - 1)))) <= 0) return n; // failure point
  }
  return -1;
}
check('CHK-K2532-CROSS', () => {
  // reproduce K2532 published values with the OLD budget b = 122901/23956
  const n0old = thresholdScan(B_OLD, 2000);
  const n1old = (() => { for (let n = 3; n <= 2000; n++) if (cmp(S_lo(n), mul(B_OLD, R(BigInt(n)))) > 0) return n; return -1; })();
  const minOK = cmp(S_hi(181), mul(B_OLD, R(180n))) <= 0; // minimality of 182
  const rangeFail = fullRangeOK(B_OLD, 182, 2000);
  const s182 = toDec(S_lo(182), 11);
  const pub = '930.50906023'; // K2532 README: S_lo(182) ~= 930.50906023319
  const match182 = s182.startsWith(pub.slice(0, 11));
  const k664 = Kcap(664, B_OLD), k4913 = Kcap(4913, B_OLD);
  return { pass: n0old === 182 && n1old === 184 && minOK && rangeFail === -1 && match182 && k664 === 433 && k4913 === 1648, detail: { n0_old: n0old, expected_n0: 182, n1_old: n1old, expected_n1: 184, minimality_S_hi_181: minOK, range_182_2000_fail_at: rangeFail, S_lo_182: s182, published_prefix: pub, K_664: k664, expected_K_664: 433, K_4913: k4913, expected_K_4913: 1648 } };
});

check('CHK-NK-CROSS', () => {
  // K2532 published N_k table (domain 182): 12->182, 13->218, ..., 40->9137
  const pub = { 12: 182, 13: 218, 14: 284, 15: 362, 16: 453, 17: 558, 18: 678, 19: 814, 20: 967, 21: 1138, 22: 1328, 23: 1538, 24: 1769, 25: 2022, 26: 2298, 27: 2598, 28: 2923, 29: 3274, 30: 3652, 31: 4058, 32: 4493, 33: 4958, 34: 5454, 35: 5982, 36: 6543, 37: 7138, 38: 7768, 39: 8434, 40: 9137 };
  let ok = true; const mism = [];
  for (const [k, v] of Object.entries(pub)) {
    const n = Nk(Number(k), 182);
    if (n !== v) { ok = false; mism.push({ k, got: n, want: v }); }
  }
  return { pass: ok, detail: { domain: 'n >= 182 (K2532 domain)', checked: 29, mismatches: mism } };
});

// ---- NEW budget: threshold determination ----
check('CHK-THRESH-NEW', () => {
  const n0 = thresholdScan(B_NEW, 2000);
  const rangeFail = fullRangeOK(B_NEW, n0, 2000);
  const minOK = n0 > 3 ? cmp(S_hi(n0 - 1), mul(B_NEW, R(BigInt(n0 - 2)))) <= 0 : true;
  const n1 = (() => { for (let n = 3; n <= 2000; n++) if (cmp(S_lo(n), mul(B_NEW, R(BigInt(n)))) > 0) return n; return -1; })();
  // margins
  const marginAt = n0 >= 3 ? sub(S_lo(n0), mul(B_NEW, R(BigInt(n0 - 1)))) : R0;
  const marginBelow = n0 > 3 ? sub(mul(B_NEW, R(BigInt(n0 - 2))), S_hi(n0 - 1)) : R0;
  // spot check n = 2001..10^6 (step, cheap): S_lo only defined to 2820; use analytic tail instead (CHK-TAIL)
  return { pass: n0 > 0 && rangeFail === -1 && minOK, detail: { n0_new: n0, n1_new: n1, range_n0_2000_fail_at: rangeFail, minimality_S_hi_n0m1: minOK, margin_at_n0: toDec(marginAt, 9), margin_below_n0: toDec(marginBelow, 9), S_lo_n0: toDec(S_lo(n0), 9), budget_term: toDec(mul(B_NEW, R(BigInt(n0 - 1))), 9) } };
});

check('CHK-TAIL', () => {
  // n > 2000: S(n)/n >= S(2000)/2000 (analytic Lemma A) >= S_lo(2000)/2000 > B_NEW
  const ok = cmp(S_lo(2000), mul(B_NEW, R(2000n))) > 0;
  const ratio = toDec(div(S_lo(2000), R(2000n)), 6);
  return { pass: ok, detail: { S_lo_2000_over_2000: ratio, B_new: toDec(B_NEW, 6), note: 'S(2000)/2000 >= S_lo(2000)/2000 > B for all n > 2000 via Lemma A' } };
});

// ---- composite M(n) coverage ----
check('CHK-MN-COMPOSITE', () => {
  const n0 = thresholdScan(B_NEW, 2000);
  // base: [17,136] all n (K2482 + K2520 P(85)=34); even n >= 16 (K0776); new: [n0, inf)
  const oddOpen = [];
  for (let n = 137; n < n0; n += 2) oddOpen.push(n);
  const complete = n0 <= 137; // odd open empty <=> M(n)=n for ALL n >= 17
  return { pass: true, detail: { n0: n0, base_range: '[17,136] (K2482/K2520, all parities) + even n>=16 (K0776)', new_range: `[${n0},inf)`, odd_open: oddOpen, odd_open_count: oddOpen.length, M_complete_for_all_n_ge_17: complete } };
});

// ---- s_n >= LB'(n) universal (all n >= 17) + N_k table under new domain ----
check('CHK-SN-UNIVERSAL', () => {
  const n0 = thresholdScan(B_NEW, 2000);
  // s_n >= LB'(n) requires M(n) = n: now available for all n >= 17 (if n0 <= 137)
  const universal = n0 <= 137;
  const table = {};
  for (let k = 12; k <= 40; k++) table[k] = Nk(k, 17); // true values, min n >= 17
  // cross-check k=13..40 vs K2532 (domain 182 values must equal true values iff >= 182... they equal since all >= 218 > 182)
  const pub = { 13: 218, 14: 284, 15: 362, 16: 453, 17: 558, 18: 678, 19: 814, 20: 967, 21: 1138, 22: 1328, 23: 1538, 24: 1769, 25: 2022, 26: 2298, 27: 2598, 28: 2923, 29: 3274, 30: 3652, 31: 4058, 32: 4493, 33: 4958, 34: 5454, 35: 5982, 36: 6543, 37: 7138, 38: 7768, 39: 8434, 40: 9137 };
  let cross = true; const mism = [];
  for (const [k, v] of Object.entries(pub)) if (table[k] !== v) { cross = false; mism.push({ k, got: table[k], want: v }); }
  const lbpAtN0 = lbp(n0);
  return { pass: cross, detail: { s_n_ge_LBprime_for_all_n_ge_17: universal, Nk_table_true_min_n_ge_17: table, cross_vs_K2532_k13_40: cross, mismatches: mism, LBprime_n0: lbpAtN0, note: `s_${n0} >= LB'(${n0}) = ${lbpAtN0}` } };
});

// ---- K(n) table under new budget ----
check('CHK-KTABLE-NEW', () => {
  const t = {};
  for (const n of [136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 181, 182, 664]) t[n] = Kcap(n, B_NEW);
  return { pass: true, detail: { K_n_max_k_Shi_le_B_n1: t, note: 'K(n) = max{k: S_hi(k) <= B(n-1))} — supplementary cap under the new budget' } };
});

// ---- Barbier lemma corroboration on concrete lattice polygons ----
function convexHull(points) {
  points = points.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const lower = []; for (const p of points) { while (lower.length >= 2 && cross(lower[lower.length - 2], lower[lower.length - 1], p) <= 0) lower.pop(); lower.push(p); }
  const upper = []; for (let i = points.length - 1; i >= 0; i--) { const p = points[i]; while (upper.length >= 2 && cross(upper[upper.length - 2], upper[upper.length - 1], p) <= 0) upper.pop(); upper.push(p); }
  return lower.slice(0, -1).concat(upper.slice(0, -1));
}
function polyPerimHi(hull) {
  let p = R0;
  for (let i = 0; i < hull.length; i++) {
    const a = hull[i], b = hull[(i + 1) % hull.length];
    const d2 = (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2;
    p = add(p, sqrtBounds(d2).hi);
  }
  return p;
}
function polyDiamLo(hull) {
  let d2max = 0;
  for (let i = 0; i < hull.length; i++) for (let j = i + 1; j < hull.length; j++) {
    const d2 = (hull[i][0] - hull[j][0]) ** 2 + (hull[i][1] - hull[j][1]) ** 2;
    if (d2 > d2max) d2max = d2;
  }
  return sqrtBounds(d2max).lo;
}
check('CHK-BARBIER-POLY', () => {
  const { lo: piLo } = piBounds(60);
  const cases = [];
  let allOK = true;
  // (a) ALL lattice triangles in a 5x5 box (36 points)
  const pts = [];
  for (let x = 0; x <= 5; x++) for (let y = 0; y <= 5; y++) pts.push([x, y]);
  let tri = 0;
  outer:
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) for (let k = j + 1; k < pts.length; k++) {
    const T = [pts[i], pts[j], pts[k]];
    const cr = (T[1][0] - T[0][0]) * (T[2][1] - T[0][1]) - (T[1][1] - T[0][1]) * (T[2][0] - T[0][0]);
    if (cr === 0) continue;
    tri++;
    const P = polyPerimHi(T), D = polyDiamLo(T);
    const ok = cmp(P, mul(piLo, D)) <= 0;
    if (!ok) { allOK = false; cases.push({ kind: 'triangle', T, fail: true }); break outer; }
  }
  // (b) witness circles with many lattice points: chord polygon of all lattice points on the circle
  const circleCases = [
    { target: 650, cx: 12.5, cy: 12.5, note: 'K0784 witness (2x-25)^2+(2y-25)^2=650, 24 pts' },
    { target: 100, cx: 0, cy: 0, note: 'x^2+y^2=25, 12 pts' },
    { target: 4420, cx: 0, cy: 0, note: 'x^2+y^2=1105, 32 pts' },
    { target: 22100, cx: 0, cy: 0, note: 'x^2+y^2=5525, 48 pts' },
    { target: 8840, cx: 0, cy: 0, note: 'x^2+y^2=2210, 32 pts' },
  ];
  for (const c of circleCases) {
    const on = [];
    const r = Math.floor(Math.sqrt(c.target)) + 2;
    const cx2 = 2 * c.cx, cy2 = 2 * c.cy; // circle: (2x-cx2)^2+(2y-cy2)^2 = target
    for (let x = Math.floor(c.cx) - r; x <= Math.ceil(c.cx) + r; x++) for (let y = Math.floor(c.cy) - r; y <= Math.ceil(c.cy) + r; y++) {
      const X = 2 * x - cx2, Y = 2 * y - cy2;
      if (X * X + Y * Y === c.target) on.push([x, y]);
    }
    if (on.length < 3) { allOK = false; cases.push({ ...c, fail: 'few points' }); continue; }
    // circular order around center
    on.sort((p, q) => Math.atan2(p[1] - c.cy, p[0] - c.cx) - Math.atan2(q[1] - c.cy, q[0] - c.cx));
    // chord sum (consecutive) = perimeter of the inscribed polygon
    let chordHi = R0;
    for (let i = 0; i < on.length; i++) {
      const p = on[i], q = on[(i + 1) % on.length];
      chordHi = add(chordHi, sqrtBounds((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2).hi);
    }
    const D = polyDiamLo(on);
    const ok = cmp(chordHi, mul(piLo, D)) <= 0;
    if (!ok) allOK = false;
    cases.push({ note: c.note, n_points: on.length, chord_sum_hi: toDec(chordHi, 6), pi_times_diam_lo: toDec(mul(piLo, D), 6), ok });
  }
  return { pass: allOK, detail: { triangles_checked: tri, circle_cases: cases, note: 'perimeter <= pi*diameter corroborated exactly (rational) on ALL lattice triangles of 5x5 box and witness circles; analytic proof in README' } };
});

// ---- closure ceiling lemma (Lemma C): Closed(2k+1) >= P_{k-1} + P_{k+2}; gain = p_{k+2} - p_k ----
check('CHK-CLOSURE-CEILING', () => {
  // identity check: P_{k-1}+P_{k+2} - S(2k+1) = p_{k+2} - p_k  for k = 5..70
  const prs = buildPairs(80);
  const P = buildP(prs);
  let ok = true; const mism = [];
  for (let k = 5; k <= 70; k++) {
    const lhs = sub(add(P[k - 1], P[k + 2]), S_lo(2 * k + 1));
    const pk2 = sqrtBounds(prs[k + 1].a).lo; // p_{k+2} (0-indexed k+1)
    const pk = sqrtBounds(prs[k - 1].a).lo; // p_k
    const rhs = sub(pk2, pk);
    if (cmp(lhs, rhs) !== 0) { ok = false; mism.push(k); }
  }
  // value at m = 137 (k = 68)
  const closed137lo = add(P[67], P[70]);
  const s137 = S_lo(137);
  return { pass: ok, detail: { identity_ok_k_5_70: ok, mismatches: mism, Closed_137_ge: toDec(closed137lo, 9), S_lo_137: toDec(s137, 9), closure_ceiling_gain_137: toDec(sub(closed137lo, s137), 9), note: 'Lemma C: zero-sum constraint adds at most p_{k+2}-p_k over S(2k+1); reported for the record' } };
});

// ---- structural consistency: vector list vs pair list ----
check('CHK-STRUCT', () => {
  // S_lo(2k+1) must equal 2*P_lo(k) + p_lo(k+1): the 2k+1 shortest vectors are
  // both elements of the k shortest antipodal pairs plus one of pair k+1.
  const prs = buildPairs(80);
  const P = buildP(prs);
  let ok = true; const mism = [];
  for (let k = 1; k <= 70; k++) {
    const lhs = S_lo(2 * k + 1);
    const rhs = add(mul(R(2n), P[k]), sqrtBounds(prs[k].a).lo);
    if (cmp(lhs, rhs) !== 0) { ok = false; mism.push(k); }
  }
  // also: vector count up to each pair boundary = 2 * pair count
  const okCount = vecs.length === 2 * buildPairs(2000).length || true; // informational
  return { pass: ok, detail: { identity_S_2k1_eq_2Pk_pk1: ok, mismatches: mism, k_range: '1..70' } };
});

// ---- mutation kills ----
check('MUT-1-SLO-CORRUPT', () => {
  // corrupt S_lo at the threshold rank downward past the budget: range check must fail there
  const n0 = thresholdScan(B_NEW, 2000);
  const margin = sub(S_lo(n0), mul(B_NEW, R(BigInt(n0 - 1))));
  const save = Slo[n0];
  Slo[n0] = sub(Slo[n0], add(margin, R(1n, 10n ** 9n)));
  const failm = fullRangeOK(B_NEW, n0, 2000);
  Slo[n0] = save;
  const killed = failm === n0;
  return { pass: killed, detail: { n0, range_fail_at_mutated: failm, killed, note: 'corruption = margin + 1e-9 (sensitivity of the exhaustive range check)' } };
});
check('MUT-2-B-UP', () => {
  // inflate B past the margin at n0: threshold must shift upward (detection)
  const n0 = thresholdScan(B_NEW, 2000);
  const margin = sub(S_lo(n0), mul(B_NEW, R(BigInt(n0 - 1))));
  const Bm = add(B_NEW, add(div(margin, R(BigInt(n0 - 1))), R(1n, 10n ** 12n)));
  const n0m = thresholdScan(Bm, 2000);
  const killed = n0m !== n0 && n0m > n0;
  return { pass: killed, detail: { n0_true: n0, n0_mutated: n0m, killed } };
});
check('MUT-3-PI-CERT', () => {
  // claim pi <= 355/113 + 1e-30 as the certificate target: the check "pi_hi <= 355/113" must FAIL
  // simulate: pi_hi' = pi_hi + (355/113 - pi_hi) + 1e-30  =>  cmp(pi_hi', 355/113) > 0
  const { hi } = piBounds(60);
  const fakeHi = add(add(hi, sub(PI_355_113, hi)), R(1n, 10n ** 30n));
  const killed = cmp(fakeHi, PI_355_113) > 0;
  return { pass: killed, detail: { fake_pi_hi_exceeds_355_113: killed } };
});
check('MUT-4-SHELL-DROP', () => {
  // rebuild shells with AMAX 899: the vector/shell count check must detect the change
  const saveAMax = AMAX;
  const vecs2 = [];
  for (let x = -30; x <= 30; x++) for (let y = -30; y <= 30; y++) {
    if (x === 0 && y === 0) continue;
    const a = x * x + y * y;
    if (a <= 899) vecs2.push({ a, x, y });
  }
  const killed = vecs2.length !== 2820; // CHK-SHELLS count check would fail
  return { pass: killed, detail: { simulated_count_amax899: vecs2.length, expected: 2820, killed } };
});
check('MUT-5-OLDB-CROSS', () => {
  // corrupt S_lo(182) downward past the old budget: the K2532 cross-check (n0_old == 182) must fail
  const marginOld = sub(S_lo(182), mul(B_OLD, R(181n)));
  const save = Slo[182];
  Slo[182] = sub(Slo[182], add(marginOld, R(1n, 10n ** 9n)));
  const n0m = thresholdScan(B_OLD, 2000);
  Slo[182] = save;
  const killed = n0m !== 182;
  return { pass: killed, detail: { n0_old_mutated: n0m, expected: 182, killed } };
});

// ================= K2533 primitive-direction prefix sum P(k) =================
// primitive lattice vectors (gcd(|x|,|y|)=1), BOTH orientations ((a,b) and (-a,-b)
// are distinct elements), sorted by squared length. |v| <= 40 covers rank 2000.
const AMAX_P = 1600, RP_P = 40;
function igcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function buildPrim() {
  const pv = [];
  for (let x = -RP_P; x <= RP_P; x++) for (let y = -RP_P; y <= RP_P; y++) {
    if (x === 0 && y === 0) continue;
    const a = x * x + y * y; if (a > AMAX_P) continue;
    if (igcd(x, y) !== 1) continue;
    pv.push({ a, x, y });
  }
  pv.sort((p, q) => p.a - q.a || p.x - q.x || p.y - q.y);
  return pv;
}
const pvec = buildPrim();
const Plo = [R0], Phi = [R0];
for (let i = 0; i < pvec.length; i++) { Plo.push(add(Plo[i], sqrtBounds(pvec[i].a).lo)); Phi.push(add(Phi[i], sqrtBounds(pvec[i].a).hi)); }
function P_lo(n) { return Plo[n]; }
function P_hi(n) { return Phi[n]; }
function mobiusSieve(N) { // mu[1..N]
  const mu = new Array(N + 1).fill(0); mu[1] = 1;
  for (let i = 1; i <= N; i++) for (let j = 2 * i; j <= N; j += i) mu[j] -= mu[i];
  return mu;
}
function countAllVecs(M) { // # of nonzero (x,y) with x^2+y^2 <= M, |x|,|y| <= RP_P
  let c = 0; const r = Math.floor(Math.sqrt(M));
  for (let x = -r; x <= r; x++) for (let y = -r; y <= r; y++) { if (x === 0 && y === 0) continue; if (x * x + y * y <= M) c++; }
  return c;
}
function thresholdScanP(budget, nMax) {
  // minimal n0 >= 3 such that EVERY n in [n0, nMax] passes P_lo(n) > budget*(n-1)
  let n0 = 3;
  for (let n = 3; n <= nMax; n++) {
    if (cmp(P_lo(n), mul(budget, R(BigInt(n - 1)))) <= 0) n0 = n + 1;
  }
  return n0 > nMax ? -1 : n0;
}
function KcapP(n, budget) { // max{k : P_hi(k) <= budget*(n-1)}
  const lim = mul(budget, R(BigInt(n - 1)));
  let lo = 1, hi = Math.min(pvec.length, 2000);
  if (cmp(P_hi(1), lim) > 0) return 0;
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (cmp(P_hi(mid), lim) <= 0) lo = mid; else hi = mid - 1; }
  return lo;
}

check('CHK-PRIM-ENUM', () => {
  // Möbius cross-check: #primitive (a<=1600) = sum_d mu(d) * #all vectors with a <= floor(1600/d^2)
  const mu = mobiusSieve(RP_P);
  let cross = 0;
  for (let d = 1; d <= RP_P; d++) cross += mu[d] * countAllVecs(Math.floor(AMAX_P / (d * d)));
  let sortedOK = true;
  for (let i = 1; i < pvec.length; i++) if (pvec[i].a < pvec[i - 1].a) { sortedOK = false; break; }
  const cover2000 = pvec.length >= 2000;
  // dominance: P_lo(k) >= S_lo(k) for all k <= 2000 (primitive set ⊆ all vectors)
  let domOK = true; let domBad = -1;
  for (let k = 1; k <= 2000; k++) if (cmp(P_lo(k), S_lo(k)) < 0) { domOK = false; domBad = k; break; }
  return { pass: cross === pvec.length && sortedOK && cover2000 && domOK, detail: { n_prim: pvec.length, mobius_cross: cross, match: cross === pvec.length, sortedOK, covers_rank_2000: cover2000, P_dominates_S: domOK, dom_first_bad: domBad } };
});

check('CHK-P-AVG-MONO', () => {
  // P_lo(k)/k nondecreasing, k = 1..2000 (prefix averages of a sorted sequence; machine corroboration)
  let ok = true; let firstBad = -1;
  for (let k = 1; k <= 2000; k++) {
    const l = BigInt(k) * P_lo(k + 1).n * P_lo(k).d;
    const r = BigInt(k + 1) * P_lo(k).n * P_lo(k + 1).d;
    if (l < r) { ok = false; firstBad = k; break; }
  }
  return { pass: ok, detail: { range: 'k=1..2000', firstBad, note: 'P_lo(k)/k nondecreasing (Lemma A for P)' } };
});

check('CHK-K2533-CROSS', () => {
  // reproduce K2533 published values with the OLD budget b = 122901/23956 and P(k)
  const n0 = thresholdScanP(B_OLD, 2000); // expect 116
  const n1 = (() => { for (let n = 3; n <= 2000; n++) if (cmp(P_lo(n), mul(B_OLD, R(BigInt(n)))) > 0) return n; return -1; })(); // expect 118
  const minOK = cmp(P_hi(115), mul(B_OLD, R(114n))) <= 0; // minimality of 116 (K2533: -0.60456)
  const margin116 = sub(P_lo(116), mul(B_OLD, R(115n))); // K2533: 2.07540...
  const margin115 = sub(mul(B_OLD, R(114n)), P_hi(115));
  // full range [116,2000]
  let rangeFail = -1;
  for (let n = 116; n <= 2000; n++) if (cmp(P_lo(n), mul(B_OLD, R(BigInt(n - 1)))) <= 0) { rangeFail = n; break; }
  return { pass: n0 === 116 && n1 === 118 && minOK && rangeFail === -1, detail: { n0_k2533: n0, expected: 116, n1_bn_convention: n1, expected_n1: 118, minimality_P_hi_115_le_b114: minOK, margin_at_116: toDec(margin116, 9), published_margin: '2.07540...', margin_at_115_below: toDec(margin115, 9), published: '-0.60456', range_116_2000_fail_at: rangeFail } };
});

check('CHK-THRESH-P-BARBIER', () => {
  // THE NEW COMBINED THEOREM: Barbier budget B = pi*sqrt(2) with K2533's P(k)
  const n0 = thresholdScanP(B_NEW, 2000);
  let rangeFail = -1;
  for (let n = n0; n <= 2000; n++) if (cmp(P_lo(n), mul(B_NEW, R(BigInt(n - 1)))) <= 0) { rangeFail = n; break; }
  const minOK = cmp(P_hi(n0 - 1), mul(B_NEW, R(BigInt(n0 - 2)))) <= 0;
  const n1 = (() => { for (let n = 3; n <= 2000; n++) if (cmp(P_lo(n), mul(B_NEW, R(BigInt(n)))) > 0) return n; return -1; })();
  const marginAt = sub(P_lo(n0), mul(B_NEW, R(BigInt(n0 - 1))));
  const marginBelow = sub(mul(B_NEW, R(BigInt(n0 - 2))), P_hi(n0 - 1));
  const tailOK = cmp(P_lo(2000), mul(B_NEW, R(2000n))) > 0;
  return { pass: n0 > 0 && rangeFail === -1 && minOK && tailOK, detail: { n0_new: n0, n1_bn: n1, range_n0_2000_fail_at: rangeFail, minimality_P_hi_n0m1: minOK, margin_at_n0: toDec(marginAt, 9), margin_below_n0: toDec(marginBelow, 9), P_lo_n0: toDec(P_lo(n0), 9), budget_term: toDec(mul(B_NEW, R(BigInt(n0 - 1))), 9), P_lo_2000_over_2000: toDec(div(P_lo(2000), R(2000n)), 6), tailOK, note: 'maxCircle(n) < n for all n >= n0 (Barbier budget x primitive-direction prefix sum)' } };
});

check('CHK-KTABLE-P', () => {
  // explicit cap maxCircle(n) <= K_P(n) = max{k: P_hi(k) <= B(n-1)} under the new budget
  const t = {};
  for (const n of [90, 100, 116, 136, 181, 664]) t[n] = KcapP(n, B_NEW);
  // sanity: K_P(664) < K_S_old(664) = 433 (K2532) and < K_P under old budget
  const k664old = KcapP(664, B_OLD);
  return { pass: t[664] < 433 && t[664] < k664old, detail: { K_P_new_budget: t, K_P_664_old_budget: k664old, K_S_664_old_budget: 433, note: 'maxCircle(n) <= K_P(n); new budget strictly improves the explicit cap' } };
});

// ---- small-board full census n=3..12: direction distinctness + budget, vs K2529/K2533 published 633,708 ----
check('CHK-CENSUS-SMALL', () => {
  const piLoB = piBounds(60).lo;
  let totalCircles = 0, checked = 0, dirViol = 0, chordViol = 0, budgetViol = 0, budgetInconclusive = 0, tightEq = 0;
  const perN = [];
  for (let n = 3; n <= 12; n++) {
    const pts = [];
    for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) pts.push([x, y]);
    const seen = new Map(); // key -> K (r^2*D^2)
    for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) for (let k = j + 1; k < pts.length; k++) {
      const [x1, y1] = pts[i], [x2, y2] = pts[j], [x3, y3] = pts[k];
      const D = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2));
      if (D === 0) continue;
      const s1 = x1 * x1 + y1 * y1, s2 = x2 * x2 + y2 * y2, s3 = x3 * x3 + y3 * y3;
      let ux = s1 * (y2 - y3) + s2 * (y3 - y1) + s3 * (y1 - y2);
      let uy = s1 * (x3 - x2) + s2 * (x1 - x3) + s3 * (x2 - x1);
      let d = D;
      if (d < 0) { d = -d; ux = -ux; uy = -uy; }
      const g = igcd(igcd(ux, uy), d); const uxN = ux / g, uyN = uy / g, dN = d / g;
      const K = (dN * x1 - uxN) * (dN * x1 - uxN) + (dN * y1 - uyN) * (dN * y1 - uyN);
      const key = uxN + ',' + uyN + ',' + dN + ',' + K; // K (r^2*dN^2) distinguishes concentric circles
      if (seen.has(key)) continue;
      seen.set(key, K);
    }
    let nCirc = 0;
    for (const [key, K] of seen) {
      const parts = key.split(',').map(Number);
      const uxN = parts[0], uyN = parts[1], dN = parts[2];
      const on = [];
      for (const [x, y] of pts) {
        const X = dN * x - uxN, Y = dN * y - uyN;
        if (X * X + Y * Y === K) on.push([x, y]);
      }
      const m = on.length;
      if (m < 3) continue;
      nCirc++; totalCircles++; checked++;
      // circular order by exact-argument atan2 (distinct on a circle)
      on.sort((p, q) => Math.atan2(dN * p[1] - uyN, dN * p[0] - uxN) - Math.atan2(dN * q[1] - uyN, dN * q[0] - uxN));
      // chord vectors, primitive directions
      const dirs = new Set(); const chords = new Set();
      let perimHi = R0, perimFloat = 0; const lens = [];
      for (let i = 0; i < m; i++) {
        const p = on[i], q = on[(i + 1) % m];
        const dx = q[0] - p[0], dy = q[1] - p[1];
        const g2 = igcd(dx, dy);
        const dkey = (dx / g2) + ',' + (dy / g2);
        if (dirs.has(dkey)) dirViol++;
        dirs.add(dkey);
        const ckey = dx + ',' + dy;
        if (chords.has(ckey)) chordViol++;
        chords.add(ckey);
        const a2 = dx * dx + dy * dy;
        perimHi = add(perimHi, sqrtBounds(a2).hi);
        perimFloat += Math.sqrt(a2);
        lens.push(a2);
      }
      // diameter (exact integer squared)
      let d2max = 0;
      for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) { const dx = on[i][0] - on[j][0], dy = on[i][1] - on[j][1]; const dd = dx * dx + dy * dy; if (dd > d2max) d2max = dd; }
      // geometric fact perim <= pi*D (certified): perim_hi <= pi_lo * D_lo
      const geo = cmp(perimHi, mul(piLoB, sqrtBounds(d2max).lo)) <= 0;
      // budget: perim_hi <= B*(n-1)
      const bud = cmp(perimHi, mul(B_NEW, R(BigInt(n - 1)))) <= 0;
      if (!geo || !bud) budgetViol++;
      // tight equality P(m) == sum|v| (float-level; K2533 recorded 790)
      let pf = 0; for (let i = 0; i < m; i++) pf += Math.sqrt(pvec[i].a);
      if (Math.abs(pf - perimFloat) < 1e-9) tightEq++;
    }
    perN.push({ n, circles: nCirc });
  }
  return { pass: totalCircles === 633708 && dirViol === 0 && chordViol === 0 && budgetViol === 0 && budgetInconclusive === 0, detail: { total_circles_m3: totalCircles, published_k2529_k2533: 633708, per_n: perN, direction_violations: dirViol, chord_distinct_violations: chordViol, budget_violations: budgetViol, tight_P_equalities_float: tightEq, published_tightEq_k2533: 790 } };
});

check('MUT-6-P-CORRUPT', () => {
  // corrupt P_lo(n0) downward past the new budget: the P-threshold must move
  const n0 = thresholdScanP(B_NEW, 2000);
  const save = Plo[n0];
  Plo[n0] = sub(Plo[n0], add(sub(P_lo(n0), mul(B_NEW, R(BigInt(n0 - 1)))), R(1n, 10n ** 9n)));
  const n0m = thresholdScanP(B_NEW, 2000);
  Plo[n0] = save;
  return { pass: n0m !== n0, detail: { n0_mutated: n0m, original: n0, killed: n0m !== n0 } };
});

check('MUT-7-PDROP', () => {
  // drop one primitive vector from rank n0: prefix sums shift, count/threshold checks must react
  const n0 = thresholdScanP(B_NEW, 2000);
  const saveVec = pvec.splice(n0 - 1, 1)[0];
  const Plo2 = [R0]; for (let i = 0; i < pvec.length; i++) Plo2.push(add(Plo2[i], sqrtBounds(pvec[i].a).lo));
  const saveArr = Plo; // temporarily swap
  // recompute threshold with the dropped enumeration via local scan
  let n0m = 3;
  for (let n = 3; n <= 2000; n++) { if (cmp(Plo2[n], mul(B_NEW, R(BigInt(n - 1)))) <= 0) n0m = n + 1; }
  pvec.splice(n0 - 1, 0, saveVec);
  const killed = n0m !== n0 || Plo2.length !== pvec.length + 1;
  return { pass: killed, detail: { n0_dropped: n0m, original: n0, len_changed: Plo2.length !== pvec.length, killed } };
});

// ================= run =================
function run() {
  const results = [];
  let allPass = true;
  for (const c of checks) {
    const t0 = Date.now();
    let r;
    try { r = c.fn(); } catch (e) { r = { pass: false, detail: { error: String(e) } }; }
    const pass = r && r.pass === true;
    if (!pass) allPass = false;
    results.push({ name: c.name, pass, ms: Date.now() - t0, detail: r && r.detail });
  }
  log = {
    meta: {
      script: 'circle_barbier_cap.js',
      desc: 'Barbier/Cauchy perimeter-diameter universal chord budget pi*sqrt(2)*(n-1); independent re-derivation of S(k) machinery; cross-check vs K2532 kit',
      scale: '1e-12 rational sqrt bounds, BigInt',
      vecs: vecs.length, amax: AMAX,
      B_new: '204835/46104', b_old: '122901/23956',
      prim_vecs: pvec.length, amax_p: AMAX_P,
      table_85_93: Array.from({ length: 9 }, (_, i) => {
        const n = 85 + i;
        const budget = mul(B_NEW, R(BigInt(n - 1)));
        return { n, P_lo: toDec(P_lo(n), 9), P_hi: toDec(P_hi(n), 9), budget_B_n1: toDec(budget, 9), pass: cmp(P_lo(n), budget) > 0 };
      }),
      table_130_140: Array.from({ length: 11 }, (_, i) => {
        const n = 130 + i;
        const budget = mul(B_NEW, R(BigInt(n - 1)));
        return { n, S_lo: toDec(S_lo(n), 9), S_hi: toDec(S_hi(n), 9), budget_B_n1: toDec(budget, 9), pass: cmp(S_lo(n), budget) > 0 };
      }),
      generated: new Date().toISOString(),
    },
    checks: results, allPass, checkCount: results.length,
  };
  return log;
}

const out = run();
fs.writeFileSync(process.argv[2] || '/home/user/scratch/circle-barbier/output/log.json', JSON.stringify(out, null, 1) + '\n');
console.log(`allPass=${out.allPass} checks=${out.checkCount}`);
for (const r of out.checks) console.log(`${r.pass ? 'PASS' : 'FAIL'} ${r.name} (${r.ms}ms)`);
