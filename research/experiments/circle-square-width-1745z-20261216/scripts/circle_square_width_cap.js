#!/usr/bin/env node
'use strict';
// circle_square_width_cap.js — square-containment Cauchy-width chord budget.
//
// NEW (this kit): the chord polygon Pi of any circle carrying m >= 3 grid
// points of the n x n lattice board is a convex body INSIDE the board square
// [0,n-1]^2, so Cauchy's projection formula + width monotonicity under
// inclusion gives
//     sum |v_i| = perim(Pi) <= perim(square) = 4*(n-1)      (Lemma SQUARE)
// with the EXACT rational constant 4 (no pi, no sqrt2). Since 4 < pi*sqrt(2)
// <= 204835/46104 (K2534's Barbier budget), this strictly dominates K2534.
// Tightness: the circumcircle of the 4 board corners carries exactly the
// 4 corners among grid points and its chord polygon IS the board square,
// perim = 4(n-1) exactly — the constant 4 is optimal for this method.
//
// Consequences verified here:
//   - threshold: maxCircle(n) < n for all n >= 72   (K2534: 89)   [P x SQUARE]
//   - secondary chain S x SQUARE: threshold 109     (K2534: 135) [S machinery]
//   - K_P^{(4)}(n) = max{k: P_hi(k) <= 4(n-1)} table, all values improved
//   - K_P^{(4)}(n) <= n for n >= 69  => K2535-type counting chain
//     unconditional domain extends [89,inf) -> [69,inf)
//   - LB'''(n) ~ 1.134*n^{4/9} (K2535 LB'' ~ 1.109), up-set table
//     N_k all 37 rows improved (k=12..48; N_12: 140 -> 133)
//
// Cross-checks (independent 5th implementation of the P/S machinery):
//   - K2534: P_lo(89)=392.152126237741, P_hi(88)=385.081058425964,
//     Barbier threshold 89/91 + margins 1.177807306673/1.450370517338
//   - K2532: S_lo(182) window contains 930.5090602332745, K(664)=433, K(4913)=1648
//   - K2535: K_P^{(B)}(140)=119, up-set table 37 rows reproduced exactly
//   - K2533/K2534 census: n=3..12, 633,708 circles, tightEq 790
//
// NOTE on circle keys: the circumcenter of lattice points is rational but
// NOT generally half-integral (e.g. (0,0),(1,2),(2,1) -> (5/6,5/6)), so the
// census keys circles by the canonical reduced (D,E,F,det) form of
// x^2+y^2+Dx+Ey+F=0 (unique per circle; det>0; gcd(|D|,|E|,|F|,det)=1).
//
// All arithmetic: BigInt rationals / integer-scaled sqrt bounds (1e-12,
// dual 1e-18 for the threshold decision). Deterministic. No deps.

const fs = require('fs');

// ---------- sqrt bounds at scale 1e-12 (and 1e-18) ----------
function sqrtLo24(m2) {
  const S = BigInt(m2) * 10n ** 24n;
  let x = BigInt(Math.floor(Math.sqrt(Number(S))));
  while (x * x > S) x--;
  while ((x + 1n) * (x + 1n) <= S) x++;
  return x;
}
function sqrtLo36(m2) {
  const S = BigInt(m2) * 10n ** 36n;
  let x = BigInt(Math.floor(Math.sqrt(Number(S))));
  while (x * x > S) x--;
  while ((x + 1n) * (x + 1n) <= S) x++;
  return x;
}

// ---------- primitive / all vector enumeration ----------
function gcdInt(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
const LMAX_P = 40, LMAX_S = 30;
const primVecs = [], allVecs = [];
for (let a = -LMAX_P; a <= LMAX_P; a++) for (let b = -LMAX_P; b <= LMAX_P; b++) {
  if (a === 0 && b === 0) continue;
  if (Math.abs(a) <= LMAX_S && Math.abs(b) <= LMAX_S) allVecs.push([a, b, a * a + b * b]);
  if (gcdInt(a, b) === 1) primVecs.push([a, b, a * a + b * b]);
}
const byLen = (x, y) => x[2] - y[2] || x[0] - y[0] || x[1] - y[1];
primVecs.sort(byLen); allVecs.sort(byLen);

const Plo = [0n], Phi = [0n];
{ let s = 0n; for (const v of primVecs) { s += sqrtLo24(v[2]); Plo.push(s); Phi.push(s + BigInt(Plo.length - 1)); } }
const Plo18 = [0n];
{ let s = 0n; for (const v of primVecs) { s += sqrtLo36(v[2]); Plo18.push(s); } }
const Pflt = [0];
{ let s = 0; for (const v of primVecs) { s += Math.sqrt(v[2]); Pflt.push(s); } }
const Slo = [0n], Shi = [0n];
{ let s = 0n; for (const v of allVecs) { const lo = sqrtLo24(v[2]); s += lo; Slo.push(s); Shi.push(s + BigInt(Slo.length - 1)); } }

const E12 = 10n ** 12n;
const dec = (u, p = 12) => { p = BigInt(p); let s = u.toString(); if (s.length <= Number(p)) s = '0'.repeat(Number(p) - s.length + 1) + s; return s.slice(0, s.length - Number(p)) + '.' + s.slice(s.length - Number(p)); };

// ---------- pi bounds (Machin), only for crosses/dominance ----------
function atanBounds(x, K) {
  // atan(1/x) = sum_{k>=0} (-1)^k / ((2k+1) x^{2k+1}); alternating decreasing:
  // partial sum ending with a + term overestimates, ending with - underestimates.
  // Scale 1e-18 (terms are floored; error < K units, absorbed by wide margins).
  let lo = null, hi = null, pow = BigInt(x), s = 0n;
  for (let k = 0; k <= K; k++) {
    const term = 10n ** 18n / (BigInt(2 * k + 1) * pow);
    if (term === 0n) break;
    s += (k % 2 === 0 ? term : -term);
    if (k % 2 === 0) hi = s; else lo = s;
    pow *= BigInt(x * x);
  }
  return { lo, hi };
}
const E18 = 10n ** 18n;
function piBounds() {
  const a5 = atanBounds(5, 60), a239 = atanBounds(239, 30);
  return { lo: 16n * a5.lo - 4n * a239.hi, hi: 16n * a5.hi - 4n * a239.lo }; // 1e-18 units
}

// ---------- checks plumbing ----------
const checks = [];
function check(name, fn) { checks.push({ name, fn }); }
function fail(msg) { throw new Error(msg); }
function eq(a, b, what) { if (a !== b) fail(`${what}: got ${JSON.stringify(a)} expected ${JSON.stringify(b)}`); }

function KPbudget(n, num, den) {
  const rhs = BigInt(num) * BigInt(n - 1) * E12;
  let lo = 0, hi = primVecs.length;
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (Phi[mid] * BigInt(den) <= rhs) lo = mid; else hi = mid - 1; }
  return lo;
}
const KP4 = (n) => KPbudget(n, 4, 1);
const KPB = (n) => KPbudget(n, 204835, 46104);

const C3 = (k) => k * (k - 1) * (k - 2) / 6;
const Lmax = (k) => Math.floor(k * (k - 1) / 6);
function LBp(n) { for (let k = 4; k <= 400; k++) if (n * n - k <= C3(k) * (n - 3)) return k; return 401; }
function LBcap(n, kp) { for (let k = 4; k <= 400; k++) if (n * n - k <= Lmax(k) * (n - 3) + (C3(k) - Lmax(k)) * (kp - 3)) return k; return 401; }
function upsetTable(kpFn) {
  const t = {};
  for (let k = 12; k <= 48; k++) {
    let found = -1;
    for (let n = 17; n <= 10000; n++) { if (Math.max(LBp(n), LBcap(n, kpFn(n))) >= k) { found = n; break; } }
    t[k] = found;
  }
  return t;
}

// circle through 3 lattice points: canonical reduced (d,e,f,det), det>0
function circleKey(x1, y1, x2, y2, x3, y3) {
  const ux = x2 - x1, uy = y2 - y1, vx = x3 - x1, vy = y3 - y1;
  const det = ux * vy - uy * vx;
  if (det === 0) return null;
  const s1 = x2 * x2 + y2 * y2 - x1 * x1 - y1 * y1;
  const s2 = x3 * x3 + y3 * y3 - x1 * x1 - y1 * y1;
  let d = -(s1 * vy - s2 * uy);       // D*det
  let e = -(ux * s2 - vx * s1);       // E*det
  let f = -((x1 * x1 + y1 * y1) * det + d * x1 + e * y1); // F*det
  let dt = det;
  if (dt < 0) { d = -d; e = -e; f = -f; dt = -dt; }
  const g = gcdInt(gcdInt(gcdInt(Math.abs(d), Math.abs(e)), Math.abs(f)), dt) || 1;
  return { d: d / g, e: e / g, f: f / g, det: dt / g, key: (d / g) + ',' + (e / g) + ',' + (f / g) + ',' + (dt / g) };
}

function census(n) {
  const pts = [];
  for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) pts.push([x, y]);
  const N = pts.length;
  const circles = new Map();
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) {
    const c = circleKey(pts[i][0], pts[i][1], pts[j][0], pts[j][1], pts[k][0], pts[k][1]);
    if (!c) continue;
    let arr = circles.get(c.key);
    if (!arr) { arr = { pts: [], c }; circles.set(c.key, arr); }
    if (!arr.pts.includes(i)) arr.pts.push(i);
    if (!arr.pts.includes(j)) arr.pts.push(j);
    if (!arr.pts.includes(k)) arr.pts.push(k);
  }
  return { pts, circles };
}

function circleChecks(n, pts, idxArr, ck) {
  const m = idxArr.length;
  if (m < 3) fail(`circle with m=${m}`);
  const c = idxArr.map((idx) => pts[idx]);
  // exact angular sort around center (-D/2,-E/2) = (-d/(2det), -e/(2det)):
  // A = 2*det*x + d, B = 2*det*y + e  (integers; common positive scale)
  const A = (p) => 2 * ck.det * p[0] + ck.d;
  const B = (p) => 2 * ck.det * p[1] + ck.e;
  const half = (p) => { const b = B(p); return (b < 0 || (b === 0 && A(p) > 0)) ? -1 : 1; };
  const cross = (p, q) => A(p) * B(q) - B(p) * A(q);
  const sorted = c.slice().sort((p, q) => {
    const hp = half(p), hq = half(q);
    if (hp !== hq) return hp - hq;
    const cr = cross(p, q);
    if (cr === 0) fail('two circle points at the same angle');
    return cr > 0 ? -1 : 1;
  });
  let sumLo = 0n, sumWLo = 0n, sumFlt = 0, sumWFlt = 0;
  const dirKeys = new Set();
  let allPrimitive = true;
  for (let i = 0; i < m; i++) {
    const p = sorted[i], q = sorted[(i + 1) % m];
    const dx = q[0] - p[0], dy = q[1] - p[1];
    const g = gcdInt(dx, dy) || 1;
    const dk = (dx / g) + ',' + (dy / g);
    if (dirKeys.has(dk)) return { m, lemmaV: false };
    dirKeys.add(dk);
    if (g !== 1) allPrimitive = false;
    sumLo += sqrtLo24(dx * dx + dy * dy);
    sumFlt += Math.sqrt(dx * dx + dy * dy);
    sumWLo += sqrtLo24((dx / g) * (dx / g) + (dy / g) * (dy / g));
    sumWFlt += Math.sqrt((dx / g) * (dx / g) + (dy / g) * (dy / g));
  }
  return { m, lemmaV: true, sumLo, sumWLo, sumFlt, sumWFlt, allPrimitive };
}

// ============================ CHECKS ============================

check('CHK-CONSTS', () => {
  const pi = piBounds(); // 1e-18 units
  // pi_hi <= 355/113 (published upper bound) and pi_lo >= 3.14
  if (pi.hi * 113n > 355n * E18) fail('pi upper bound 355/113 not confirmed');
  if (pi.lo * 100n < 314n * E18) fail('pi lower bound sanity (pi_lo >= 3.14)');
  if (577n * 577n !== 2n * 408n * 408n + 1n) fail('577^2 != 2*408^2+1');
  // dominance: 4 < pi*sqrt2. 577/408 is an UPPER bound of sqrt2 (577^2 = 2*408^2+1),
  // so use sqrt2_lo = 8119/5741 (8119^2 = 2*5741^2 - 1 < 2*5741^2, strict lower bound).
  if (8119n * 8119n >= 2n * 5741n * 5741n) fail('8119^2 >= 2*5741^2 (need strict <)');
  if (pi.lo * 8119n * 5741n <= 4n * 5741n * 5741n * E18) fail('dominance 4 < pi*sqrt2 failed');
  if (204835n * 113n * 408n !== 355n * 577n * 46104n) fail('B decomposition identity failed');
  if (4n * 46104n >= 204835n) fail('4 >= B');
  return { pi_lo: dec(pi.lo, 18n), pi_hi: dec(pi.hi, 18n), B: '204835/46104', Bsq: '4', dominance: '4 < pi*sqrt2 <= 204835/46104 (pi_lo x 8119/5741 > 4)' };
});

check('CHK-PRIM-ENUM', () => {
  const nPrim = primVecs.length, nAll = allVecs.length;
  const mu = [];
  { const M = 41; for (let i = 0; i <= M; i++) mu.push(0); mu[1] = 1;
    for (let i = 1; i <= M; i++) for (let j = 2 * i; j <= M; j += i) mu[j] -= mu[i]; }
  let moebiusCount = 0;
  for (let d = 1; d <= 40; d++) {
    const w = Math.floor(40 / d);
    moebiusCount += mu[d] * ((2 * w + 1) * (2 * w + 1) - 1);
  }
  if (nPrim !== moebiusCount) fail(`primitive count ${nPrim} != Moebius cross ${moebiusCount}`);
  for (const v of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
    if (!primVecs.some((p) => p[0] === v[0] && p[1] === v[1])) fail(`axis vector ${v} missing`);
  }
  for (let k = 1; k < primVecs.length; k++) if (primVecs[k][2] < primVecs[k - 1][2]) fail('primitive list not sorted');
  eq(nPrim, 3920, 'prim count |v|<=40');
  eq(nAll, 3720, 'all-vector count |v|<=30');
  return { primVectors: nPrim, allVectors: nAll, moebiusCross: moebiusCount };
});

check('CHK-P-CROSS-K2534', () => {
  eq(dec(Plo[89]), '392.152126237741', 'P_lo(89)');
  eq(dec(Phi[88]), '385.081058425964', 'P_hi(88)');
  const Bn = 204835n, Bd = 46104n;
  let t = -1;
  for (let n = 3; n <= 2000; n++) if (Plo[n] * Bd > Bn * BigInt(n - 1) * E12) { t = n; break; }
  eq(t, 89, 'Barbier threshold');
  const mDec = Number(Plo[89] * Bd - Bn * 88n * E12) / Number(Bd) / 1e12;
  if (Math.abs(mDec - 1.1778073066734) > 1e-9) fail(`margin ${mDec} != published 1.1778073066734`);
  if (Phi[88] * Bd >= Bn * 87n * E12) fail('Barbier minimality 88 failed');
  const m2Dec = Number(Bn * 87n * E12 - Phi[88] * Bd) / Number(Bd) / 1e12;
  if (Math.abs(m2Dec - 1.4503705173385) > 1e-9) fail(`honesty margin ${m2Dec} != published 1.4503705173385`);
  let t1 = -1;
  for (let n = 3; n <= 2000; n++) if (Plo[n] * Bd > Bn * BigInt(n) * E12) { t1 = n; break; }
  eq(t1, 91, 'Barbier n1');
  return { P_lo_89: dec(Plo[89]), P_hi_88: dec(Phi[88]), barbierThreshold: t, barbierN1: t1, margin: mDec.toFixed(10), honesty: m2Dec.toFixed(10) };
});

check('CHK-THRESH-SQ', () => {
  let t = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] > BigInt(4 * (n - 1)) * E12) { t = n; break; }
  eq(t, 72, 'square threshold n0');
  let t18 = -1;
  for (let n = 3; n <= 3000; n++) if (Plo18[n] > BigInt(4 * (n - 1)) * 10n ** 18n) { t18 = n; break; }
  eq(t18, 72, 'square threshold n0 (1e-18)');
  const margin = Number(Plo[72] - BigInt(4 * 71) * E12) / 1e12;
  const margin18 = Number(Plo18[72] - BigInt(4 * 71) * 10n ** 18n) / 1e18;
  if (Math.abs(margin - margin18) > 1e-9) fail(`dual-precision margin mismatch ${margin} vs ${margin18}`);
  if (Phi[71] > BigInt(4 * 70) * E12) fail('minimality at 71 failed');
  const honesty = Number(BigInt(4 * 70) * E12 - Phi[71]) / 1e12;
  let t1 = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] > BigInt(4 * n) * E12) { t1 = n; break; }
  eq(t1, 74, 'square n1');
  if (Phi[73] > BigInt(4 * 73) * E12) fail('n1 minimality failed');
  const honesty1 = Number(BigInt(4 * 73) * E12 - Phi[73]) / 1e12;
  const transition = [];
  for (let n = 66; n <= 78; n++) {
    transition.push({ n, P_lo: dec(Plo[n]), budget: 4 * (n - 1), pass: Plo[n] > BigInt(4 * (n - 1)) * E12 });
  }
  return { n0: t, n0_18: t18, margin: margin.toFixed(12), honesty: honesty.toFixed(12), n1: t1, honesty1: honesty1.toFixed(12), transition };
});

check('CHK-RANGE-SQ', () => {
  for (let n = 72; n <= 2000; n++) {
    if (Plo[n] <= BigInt(4 * (n - 1)) * E12) fail(`range violation at n=${n}`);
  }
  for (let k = 1; k < 3000; k++) {
    if (Pflt[k + 1] * k < Pflt[k] * (k + 1) - 1e-9) fail(`Lemma A monotonicity violated at k=${k}`);
  }
  if (Plo[2000] * 2000n <= 4n * 2000n * E12) fail('tail ratio failed');
  const ratio = Number(Plo[2000]) / 1e12 / 2000;
  return { range: '[72,2000] all pass', lemmaA: 'k<=3000 nondecreasing (float, 1e-9 slack)', tailRatio: ratio.toFixed(9) };
});

check('CHK-KP4-TABLE', () => {
  const spot = {};
  for (const n of [17, 68, 69, 70, 71, 72, 90, 100, 116, 136, 140, 181, 664, 1000, 10000]) spot[n] = KP4(n);
  eq(spot[140], 111, 'KP4(140)'); eq(spot[664], 312, 'KP4(664)'); eq(spot[10000], 1902, 'KP4(10000)');
  for (let n = 17; n <= 10000; n++) { if (KP4(n) > KPB(n)) fail(`KP4 > KPB at n=${n}`); }
  eq(KPB(140), 119, 'KPB(140) published');
  for (let n = 69; n <= 5000; n++) { if (KP4(n) > n) fail(`KP4(n) > n at n=${n}`); }
  eq(KP4(68), 69, 'KP4(68)');
  return { spot, domain: 'KP4(n) <= n for n>=69 (machine [69,5000])', kp4_le_kpb: '[17,10000] all n' };
});

check('CHK-S-SQ', () => {
  const pub = 930.5090602332745;
  const lo = Number(Slo[182]) / 1e12, hi = Number(Shi[182]) / 1e12;
  if (!(lo <= pub && pub <= hi)) fail(`S_lo(182) window [${lo},${hi}] excludes published ${pub}`);
  const bn = 122901n, bd = 23956n;
  const Kb = (n) => { const rhs = bn * BigInt(n - 1) * E12; let lo2 = 0, hi2 = allVecs.length; while (lo2 < hi2) { const mid = (lo2 + hi2 + 1) >> 1; if (Shi[mid] * bd <= rhs) lo2 = mid; else hi2 = mid - 1; } return lo2; };
  eq(Kb(664), 433, 'K(664)'); eq(Kb(4913), 1648, 'K(4913)');
  const Bn = 204835n, Bd = 46104n;
  let tB = -1;
  for (let n = 3; n <= 2000; n++) if (Slo[n] * Bd > Bn * BigInt(n - 1) * E12) { tB = n; break; }
  eq(tB, 135, 'S x Barbier threshold');
  let t4 = -1;
  for (let n = 3; n <= 2000; n++) if (Slo[n] > BigInt(4 * (n - 1)) * E12) { t4 = n; break; }
  eq(t4, 109, 'S x SQUARE threshold');
  const margin = Number(Slo[109] - BigInt(4 * 108) * E12) / 1e12;
  if (Shi[108] > BigInt(4 * 107) * E12) fail('S x SQUARE minimality failed');
  const honesty = Number(BigInt(4 * 107) * E12 - Shi[108]) / 1e12;
  return { S_lo_182_window: [lo.toFixed(12), hi.toFixed(12)], K664: Kb(664), K4913: Kb(4913), sBarbier: tB, sSquare: t4, margin: margin.toFixed(12), honesty: honesty.toFixed(12) };
});

check('CHK-LEMMA-SQUARE-GEO', () => {
  // (a) tightness witness: circumcircle of the 4 board corners carries exactly
  //     4 grid points; chord polygon = board square; perim = 4(n-1) exactly
  let witnessOk = 0;
  for (let n = 3; n <= 200; n++) {
    const a = n - 1, M = 2 * a * a;
    let cnt = 0;
    for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) {
      const u = 2 * x - a, v = 2 * y - a;
      if (u * u + v * v === M) cnt++;
    }
    eq(cnt, 4, `corner circle point count n=${n}`);
    let sumLo = 0n;
    for (const [dx, dy] of [[a, 0], [0, a], [-a, 0], [0, -a]]) sumLo += sqrtLo24(dx * dx + dy * dy);
    if (sumLo !== BigInt(4 * (n - 1)) * E12) fail(`witness perim n=${n}: ${dec(sumLo)} != ${4 * (n - 1)}`);
    witnessOk++;
  }
  // (b) all non-degenerate lattice triangles in the 5x5 cell box [0,5]^2
  //     (36 points; K2534 published count 6768): perim <= 4*5 = 20 (SQUARE)
  //     and perim <= pi*diam (Barbier cross)
  const pts = [];
  for (let x = 0; x <= 5; x++) for (let y = 0; y <= 5; y++) pts.push([x, y]);
  let tri = 0, maxPerim = 0, barbierTight = 0;
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) for (let k = j + 1; k < pts.length; k++) {
    const p = pts[i], q = pts[j], r = pts[k];
    const d1 = (q[0]-p[0])**2 + (q[1]-p[1])**2, d2 = (r[0]-p[0])**2 + (r[1]-p[1])**2, d3 = (r[0]-q[0])**2 + (r[1]-q[1])**2;
    const cr = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]);
    if (cr === 0) continue;
    tri++;
    const perimLo = sqrtLo24(d1) + sqrtLo24(d2) + sqrtLo24(d3);
    if (perimLo > 20n * E12) fail(`triangle perim > 4*5: ${dec(perimLo)}`);
    const dmax = Math.max(d1, d2, d3);
    const diamLo = sqrtLo24(dmax);
    if (perimLo + 3n > (355n * diamLo) / 113n) barbierTight++; // interval window; exact check below
    // exact Barbier check via float window record only; strict violation:
    if (perimLo > (355n * (diamLo + 1n)) / 113n) fail('triangle Barbier violation (strict)');
    const pf = Number(perimLo) / 1e12;
    if (pf > maxPerim) maxPerim = pf;
  }
  eq(tri, 6768, 'triangle count [0,5]^2');
  // (c) all lattice rectangles in [0,9]^2: perim = 2(w+h) <= 4*9
  for (let w = 1; w <= 9; w++) for (let h = 1; h <= 9; h++) if (2 * (w + h) > 36) fail('rect perim');
  return { witnessCircles: witnessOk, triangles: tri, maxTrianglePerim: maxPerim.toFixed(12), barbierWindow: barbierTight, rects: 'all 2(w+h) <= 36' };
});

check('CHK-CENSUS-SMALL', () => {
  const pubCounts = { 3: 34, 4: 223, 5: 997, 6: 3402, 7: 9141, 8: 21665, 9: 46390, 10: 90874, 11: 167539, 12: 293443 };
  const perN = {}, maxM = {};
  let total = 0, lemmaVviol = 0, budgetViol = 0, budgetTight = 0, barbierViol = 0, tightEq = 0, pmViol = 0, prefixEq = 0, confirmedPM = 0;
  for (let n = 3; n <= 12; n++) {
    const { pts, circles } = census(n);
    eq(circles.size, pubCounts[n], `census count n=${n}`);
    total += circles.size;
    let mx = 0;
    for (const ent of circles.values()) {
      const r = circleChecks(n, pts, ent.pts, ent.c);
      if (!r.lemmaV) { lemmaVviol++; continue; }
      if (r.m > mx) mx = r.m;
      const budget = BigInt(4 * (n - 1)) * E12;
      if (r.sumLo > budget) budgetViol++;
      else if (r.sumLo === budget) budgetTight++;
      const Bn = 204835n, Bd = 46104n;
      if (r.sumLo * Bd > Bn * BigInt(n - 1) * E12) barbierViol++;
      if (Phi[r.m] <= r.sumWLo) { confirmedPM++; /* P(m) <= sum|w| confirmed with margin */ }
      else {
        // near-equality window: P(m) = sum|w| as values (direction multiset may
        // differ from the prefix with equal total, or chords may be imprimitive;
        // the inequality itself holds with gamma = 0)
        const pf = Pflt[r.m];
        if (Math.abs(pf - r.sumWFlt) < 1e-9) {
          prefixEq++;
          // published tightEq convention (K2533/K2534): P(m) = sum|v| exactly,
          // i.e. additionally all chords primitive
          if (r.allPrimitive && Math.abs(pf - r.sumFlt) < 1e-9) tightEq++;
        } else pmViol++;
      }
    }
    perN[n] = circles.size; maxM[n] = mx;
  }
  eq(total, 633708, 'census total');
  eq(lemmaVviol, 0, 'Lemma V violations');
  eq(budgetViol, 0, 'square budget violations');
  eq(barbierViol, 0, 'Barbier budget violations');
  eq(pmViol, 0, 'P(m) <= sum|w| violations');
  eq(tightEq, 790, 'tightEq (published K2533/K2534)');
  return { perN, maxM, total, budgetTight, tightEq, prefixEq, confirmedPM };
});

check('CHK-LB3-UPSET', () => {
  const old = { 12:140,13:175,14:215,15:258,16:307,17:359,18:416,19:478,20:545,21:615,22:692,23:774,24:860,25:952,26:1049,27:1151,28:1257,29:1369,30:1486,31:1609,32:1737,33:1870,34:2009,35:2153,36:2304,37:2459,38:2621,39:2788,40:2962,41:3140,42:3325,43:3516,44:3711,45:3915,46:4123,47:4337,48:4557 };
  const oldTable = upsetTable(KPB);
  for (const k in old) eq(oldTable[k], old[k], `K2535 up-set cross k=${k}`);
  const newTable = upsetTable(KP4);
  const expect = { 12:133,13:167,14:204,15:246,16:292,17:342,18:396,19:455,20:518,21:587,22:659,23:736,24:818,25:906,26:998,27:1096,28:1198,29:1305,30:1414,31:1531,32:1654,33:1781,34:1913,35:2051,36:2193,37:2342,38:2495,39:2654,40:2819,41:2990,42:3165,43:3346,44:3533,45:3726,46:3923,47:4127,48:4338 };
  for (const k in expect) eq(newTable[k], expect[k], `new up-set k=${k}`);
  let improved = 0;
  for (let k = 12; k <= 48; k++) { if (newTable[k] > oldTable[k]) fail(`up-set regression k=${k}`); if (newTable[k] < oldTable[k]) improved++; }
  eq(improved, 37, 'all 37 rows improved');
  for (let n = 69; n <= 10000; n++) { if (LBcap(n, KP4(n)) < LBcap(n, KPB(n))) fail(`LB''' < LB'' at n=${n}`); }
  for (let n = 17; n <= 68; n++) { if (Math.max(LBp(n), LBcap(n, KP4(n))) >= 12) fail(`pre-domain reach at n=${n}`); }
  eq(KP4(133), 107, 'KP4(133)');
  const r11 = Lmax(11) * 130 + (C3(11) - Lmax(11)) * (107 - 3);
  eq(r11, 18 * 130 + 147 * 104, 'R3(133,11) product sum');
  eq(r11, 17628, 'R3(133,11)');
  if (!(133 * 133 - 11 > r11)) fail('decision row 11 not excluded');
  const r12 = Lmax(12) * 130 + (C3(12) - Lmax(12)) * (107 - 3);
  eq(r12, 22 * 130 + 198 * 104, 'R3(133,12) product sum');
  eq(r12, 23452, 'R3(133,12)');
  if (!(133 * 133 - 12 <= r12)) fail('decision row 12 excluded unexpectedly');
  eq(KP4(132), 107, 'KP4(132)');
  const r11b = Lmax(11) * 129 + (C3(11) - Lmax(11)) * (107 - 3);
  eq(r11b, 17610, 'R3(132,11)');
  if (!(132 * 132 - 11 <= r11b)) fail('132 decision row: 11 should not be excluded');
  const asymp = {};
  for (const n of [1000, 5000, 10000]) asymp[n] = (LBcap(n, KP4(n)) / Math.pow(n, 4 / 9)).toFixed(4);
  return { k2535Cross: '37/37 rows exact', newUpset: newTable, improvedRows: improved, decision: { KP4_133: 107, R3_133_11: r11, R3_133_12: r12, R3_132_11: r11b }, asymp };
});

check('CHK-MUT', () => {
  // MUT-1: budget 4 -> 9/2 flips the threshold
  let t = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] * 2n > 9n * BigInt(n - 1) * E12) { t = n; break; }
  if (t === 72) fail('MUT-1 not killed (threshold unchanged)');
  // MUT-2: drop axis vectors (+1,0),(-1,0) -> P_lo(89) changes
  {
    const dropped = primVecs.filter((v) => !((v[0] === 1 && v[1] === 0) || (v[0] === -1 && v[1] === 0)));
    let s2 = 0n; const Plo2 = [0n];
    for (const v of dropped) { s2 += sqrtLo24(v[2]); Plo2.push(s2); }
    if (dec(Plo2[89]) === '392.152126237741') fail('MUT-2 not killed (P_lo(89) unchanged)');
  }
  // MUT-3: KP4(133) + 5 corrupt -> decision row flips
  const kpBad = KP4(133) + 5;
  const r11 = Lmax(11) * 130 + (C3(11) - Lmax(11)) * (kpBad - 3);
  if (133 * 133 - 11 > r11) fail('MUT-3 not killed (11 still excluded)');
  return { mut1_threshold_9halves: t, mut2: 'P_lo(89) changed', mut3: 'decision row flipped' };
});

// ---------- run ----------
function main() {
  const out = process.argv[2] || 'output/log.json';
  const results = [];
  let allPass = true;
  const t0 = Date.now();
  for (const c of checks) {
    const s = Date.now();
    let r;
    try { r = { pass: true, data: c.fn() }; }
    catch (e) { r = { pass: false, data: null, error: e.message }; allPass = false; }
    r.ms = Date.now() - s;
    results.push({ name: c.name, ...r });
  }
  const LOG = { meta: { generated: new Date().toISOString(), script: 'circle_square_width_cap.js', totalMs: Date.now() - t0, checks: results.length }, allPass, checks: results };
  fs.writeFileSync(out, JSON.stringify(LOG));
  console.log(`allPass=${allPass} checks=${results.length} totalMs=${LOG.meta.totalMs}`);
  for (const r of results) console.log(` ${r.pass ? 'PASS' : 'FAIL'} ${r.name} (${r.ms}ms)${r.error ? ' :: ' + r.error : ''}`);
  process.exit(allPass ? 0 : 1);
}
main();
