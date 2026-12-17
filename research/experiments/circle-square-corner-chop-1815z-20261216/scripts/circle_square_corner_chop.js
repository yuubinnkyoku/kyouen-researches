#!/usr/bin/env node
'use strict';
// circle_square_corner_chop.js — corner-chop refinement of the square-containment
// chord budget (K2538 Lemma SQUARE).
//
// NEW (this kit): Lemma SQUARE bounds perim(Pi) <= 4(n-1), tight ONLY for the
// circumcircle of the 4 board corners. Two new structural facts sharpen it:
//
//   Lemma CORNER: the unique circle through 3 board corners is the 4-corner
//   circumcircle, and it carries EXACTLY the 4 corners among board lattice
//   points. Proof: a = 2x-s, b = 2y-s (s = n-1), a^2+b^2 = 2s^2, |a|,|b| <= s
//   forces |a| = |b| = s (if |a| <= s-1 then b^2 >= s^2+2s-1 > s^2).
//
//   Lemma CHOP: if board corner c is NOT on the circle, every board lattice
//   point p != c satisfies the lattice-depth-1 chop inequality (e.g. for
//   c = (0,0): x+y >= 1), so Pi = conv(circle points) is contained in the
//   square with corner c chopped off, whose perimeter is 4s - (2 - sqrt2).
//   k chopped corners (pairwise disjoint chops for s >= 2) give
//   perim <= 4s - k(2-sqrt2). Rational form: 2-sqrt2 >= 239/204
//   (sqrt2 <= 577/408 since 577^2 = 2*408^2+1).
//
//   Theorem: m >= 5 => at most 2 corners on the circle (3 corners force the
//   4-corner circle, which has m = 4) => at least 2 chops =>
//        sum|v_i| <= 4(n-1) - 2(2-sqrt2) <= 4(n-1) - 239/204.
//   In the counting chain m >= n >= 71 > 4, so the 4-corner case is excluded:
//
//        maxCircle(n) < n for all n >= 71      (K2538: 72, K2534: 89)
//
//   Threshold decision: P_lo(71) = 279.363012389191 > 278.828431372549 =
//   280 - 239/204 (margin 0.534581016642); minimality P_hi(70) <= 274.828...
//   (honesty 1.296...). n1 = 73 (b*n convention).
//
// Consequences verified here:
//   - K_P^{(5)}(n) = max{k: P_hi(k) <= 4(n-1) - 239/204} table (all <= K_P^{(4)})
//   - K_P^{(5)}(n) <= n first at n >= 68 (chain domain [69,inf) -> [68,inf))
//   - S x CHOP secondary threshold (computed; K2538 S x SQUARE: 109)
//   - LB'''' up-set table (k=12..48) vs K2538's LB''' table
//   - census n=3..12: every circle EXCEPT the 4-corner circle satisfies the
//     chopped budget (exact rational); the 10 exceptions are exactly the
//     4-corner circles with sum|v| = 4(n-1); circles with >= 3 corners are
//     exactly the 4-corner circles (m = 4)
//
// Cross-checks (independent 6th implementation of the P/S machinery):
//   - K2538: threshold 72/74, P_lo(72) = 285.193964284036, K_P^{(4)} spots,
//     S x SQUARE 109, up-set 37 rows, census tightEq 790 / budgetTight 10
//   - K2534: P_lo(89) = 392.152126237741, Barbier threshold 89/91
//   - K2532: S_lo(182) window contains 930.5090602332745, K(664)=433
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
  // CERTIFIED alternating-series interval with directed rounding:
  //   lo (odd k)  = sum floor(t_j) over + terms - sum ceil(t_j) over - terms
  //              <= exact odd partial sum <= atan(1/x)
  //   hi (even k) = sum ceil(t_j) over + terms - sum floor(t_j) over - terms
  //              >= exact even partial sum >= atan(1/x)
  // (An all-floor variant would NOT certify the lower bound: the 1720z
  //  xcheck of the K2538 kit found its floor-only "lo" exceeding the true
  //  pi by 1.54e-18. Directed rounding removes that erratum class here.)
  let loS = 0n, hiS = 0n, pow = BigInt(x), lo = null, hi = null;
  for (let k = 0; k <= K; k++) {
    const d = BigInt(2 * k + 1) * pow;
    const tFloor = 10n ** 18n / d;
    if (tFloor === 0n) break; // tail < 1 ulp; bounds remain certified
    const tCeil = (10n ** 18n + d - 1n) / d;
    hiS += (k % 2 === 0 ? tCeil : -tFloor);
    loS += (k % 2 === 0 ? tFloor : -tCeil);
    if (k % 2 === 0) hi = hiS; else lo = loS;
    pow *= BigInt(x * x);
  }
  return { lo, hi };
}
const E18 = 10n ** 18n;
function piBounds() {
  const a5 = atanBounds(5, 60), a239 = atanBounds(239, 30);
  return { lo: 16n * a5.lo - 4n * a239.hi, hi: 16n * a5.hi - 4n * a239.lo };
}

// ---------- checks plumbing ----------
const checks = [];
function check(name, fn) { checks.push({ name, fn }); }
function fail(msg) { throw new Error(msg); }
function eq(a, b, what) { if (a !== b) fail(`${what}: got ${JSON.stringify(a)} expected ${JSON.stringify(b)}`); }

// chop budget B5(n) = 4(n-1) - 239/204, all comparisons exact:
//   Plo[n] > B5(n)  <=>  204*Plo[n] > (816*(n-1) - 239)*E12
const CHOP_NUM = 239n, CHOP_DEN = 204n;
function chopBudgetNum(n) { return 816n * BigInt(n - 1) - CHOP_NUM; } // rhs numerator over 204
function KPbudget(n, num, den) {
  const rhs = BigInt(num) * BigInt(n - 1) * E12;
  let lo = 0, hi = primVecs.length;
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (Phi[mid] * BigInt(den) <= rhs) lo = mid; else hi = mid - 1; }
  return lo;
}
const KP4 = (n) => KPbudget(n, 4, 1);
const KPB = (n) => KPbudget(n, 204835, 46104);
function KP5(n) {
  // max k: Phi[k]*204 <= (816(n-1)-239)*E12
  const rhs = chopBudgetNum(n) * E12;
  let lo = 0, hi = primVecs.length;
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (Phi[mid] * CHOP_DEN <= rhs) lo = mid; else hi = mid - 1; }
  return lo;
}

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
  let d = -(s1 * vy - s2 * uy);
  let e = -(ux * s2 - vx * s1);
  let f = -((x1 * x1 + y1 * y1) * det + d * x1 + e * y1);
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
  let sumLo = 0n;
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
  }
  return { m, lemmaV: true, sumLo, allPrimitive };
}

// ============================ CHECKS ============================

check('CHK-CONSTS', () => {
  const pi = piBounds();
  if (pi.hi * 113n > 355n * E18) fail('pi upper bound 355/113 not confirmed');
  if (pi.lo * 100n < 314n * E18) fail('pi lower bound sanity');
  if (577n * 577n !== 2n * 408n * 408n + 1n) fail('577^2 != 2*408^2+1');
  if (8119n * 8119n >= 2n * 5741n * 5741n) fail('8119^2 >= 2*5741^2 (need strict <)');
  if (pi.lo * 8119n * 5741n <= 4n * 5741n * 5741n * E18) fail('dominance 4 < pi*sqrt2 failed');
  if (204835n * 113n * 408n !== 355n * 577n * 46104n) fail('B decomposition identity failed');
  // chop constant: 2 - sqrt2 >= 239/408  (sqrt2 <= 577/408)
  //   2 - 577/408 = 239/408, and 2-sqrt2 >= 2-577/408.
  //   2(2-sqrt2) >= 239/204. Verify: 239/408 = 2 - 577/408 exactly.
  if (239n * 408n !== 2n * 408n * 408n - 577n * 408n) fail('239/408 = 2 - 577/408 identity failed');
  // sqrt2 <= 577/408 in scaled form: 2*408^2 < 577^2 (strict, since 577^2=2*408^2+1)
  if (2n * 408n * 408n >= 577n * 577n) fail('sqrt2 <= 577/408 failed');
  // exact deficit value for the record: 2(2-sqrt2) in [2*(2-577/408), 2*(2-8119/5741)]
  //   = [239/204, 2*(11482-8119)/5741] = [239/204, 6726/5741]
  if (239n * 5741n >= 6726n * 204n) fail('deficit window ordering failed'); // 239/204 < 6726/5741
  return {
    pi_lo: dec(pi.lo, 18), pi_hi: dec(pi.hi, 18),
    chopDeficit: '2(2-sqrt2) in [239/204, 6726/5741] = [' + (239 / 204).toFixed(12) + '..., ' + (6726 / 5741).toFixed(12) + '...]' +
      ' (ERRATUM 2026-12-16 1826z: the previous hard-coded display "[1.171568627..., 1.171568638...]" mis-stated the upper end; the exact window checks 239*5741 < 6726*204 and 8119^2 = 2*5741^2-1 were always correct — display-only fix, decimals now computed)',
    dominance: '4 < pi*sqrt2 <= 204835/46104 (K2534 budget, dominated by both SQUARE and CHOP)'
  };
});

check('CHK-CHOP-GEO', () => {
  // (a) chopped-square perimeter identity: for s >= 2 and any corner subset C
  //     (|C| = k), perim([0,s]^2 minus the k corner triangles at lattice
  //     depth 1) = 4s - 2k + k*sqrt2, because each chop removes two
  //     disjoint length-1 edge portions and adds a sqrt2 chord.
  //     Independent numeric check: Sutherland-Hodgman clip (float) vs formula.
  const SQ2 = Math.sqrt(2);
  function clip(poly, a, b, c) { // keep a*x+b*y+c >= 0
    const out = [];
    for (let i = 0; i < poly.length; i++) {
      const P = poly[i], Q = poly[(i + 1) % poly.length];
      const fp = a * P[0] + b * P[1] + c, fq = a * Q[0] + b * Q[1] + c;
      if (fp >= 0) out.push(P);
      if ((fp >= 0) !== (fq >= 0)) {
        const t = fp / (fp - fq);
        out.push([P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])]);
      }
    }
    return out;
  }
  function perim(poly) {
    let s = 0;
    for (let i = 0; i < poly.length; i++) {
      const P = poly[i], Q = poly[(i + 1) % poly.length];
      s += Math.hypot(Q[0] - P[0], Q[1] - P[1]);
    }
    return s;
  }
  const corners = [[0, 0], [1, 0], [1, 1], [0, 1]]; // coded as (cx, cy) in units of s
  let subsetsChecked = 0, maxDiff = 0;
  for (let s = 2; s <= 30; s++) {
    for (let mask = 0; mask < 16; mask++) {
      const k = ((mask & 1) ? 1 : 0) + ((mask & 2) ? 1 : 0) + ((mask & 4) ? 1 : 0) + ((mask & 8) ? 1 : 0);
      let poly = [[0, 0], [s, 0], [s, s], [0, s]];
      for (let ci = 0; ci < 4; ci++) {
        if (!(mask & (1 << ci))) continue;
        const [ux, uy] = corners[ci];
        // chop halfplane for corner (ux*s, uy*s): depth-1 line through the two
        //   points at distance 1 from the corner along the edges:
        //   a*x + b*y - (1 + (a*ux + b*uy)*s) >= 0, a = 1-2ux, b = 1-2uy
        const a = 1 - 2 * ux, b = 1 - 2 * uy, c = -(1 + (a * ux + b * uy) * s);
        poly = clip(poly, a, b, c);
      }
      if (poly.length < 3) fail(`degenerate clipped region s=${s} mask=${mask}`);
      const pf = perim(poly);
      const formula = 4 * s - 2 * k + k * SQ2;
      if (Math.abs(pf - formula) > 1e-9) fail(`chop perim s=${s} mask=${mask}: ${pf} != ${formula}`);
      // exact rational form: perim = (4s-2k) + k*sqrt2 >= (4s-2k) + k*239/204... no:
      // sqrt2 >= 239/204? NO: sqrt2 ~ 1.41421, 239/204 ~ 1.1716. The DEFICIT uses
      // 2-sqrt2 >= 239/408. Check exact: deficit = 4s - perim = 2k - k*sqrt2 = k(2-sqrt2).
      // k(2-sqrt2) >= k*239/408 (sqrt2 <= 577/408). For k=2: >= 239/204.
      const deficit = 4 * s - pf;
      const dlo = k * (2 - 577 / 408);
      if (deficit < dlo - 1e-9) fail(`deficit below rational bound s=${s} mask=${mask}`);
      subsetsChecked++;
      if (Math.abs(pf - formula) > maxDiff) maxDiff = Math.abs(pf - formula);
    }
  }
  // (b) lattice-depth-1 containment: every board lattice point p != corner c
  //     satisfies the chop inequality for c. Check all 4 corners, n <= 30.
  for (let n = 3; n <= 30; n++) {
    const s = n - 1;
    for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) {
      if (!(x === 0 && y === 0) && x + y < 1) fail(`(0,0) chop violated at (${x},${y}) n=${n}`);
      if (!(x === s && y === 0) && (s - x) + y < 1) fail(`(s,0) chop violated at (${x},${y}) n=${n}`);
      if (!(x === 0 && y === s) && x + (s - y) < 1) fail(`(0,s) chop violated at (${x},${y}) n=${n}`);
      if (!(x === s && y === s) && (s - x) + (s - y) < 1) fail(`(s,s) chop violated at (${x},${y}) n=${n}`);
    }
    // chop edge portions disjoint for s >= 2: on each edge the two corner
    // portions are [0,1] and [s-1,s], disjoint iff s-1 >= 1
    if (s - 1 < 1) fail('edge portions overlap');
  }
  // (c) chop triangles at distinct corners are disjoint for s >= 3 (point-touch at s=2)
  for (let s = 3; s <= 30; s++) {
    // T_(0,0) = {x+y<=1}, T_(s,0) = {(s-x)+y<=1}: x >= s-1+y >= s-1 >= 2 > 1-x... disjoint
    for (let x = 0; x <= s; x++) for (let y = 0; y <= s; y++) {
      if (x + y <= 1 && (s - x) + y <= 1) fail(`adjacent chop triangles intersect s=${s} at (${x},${y})`);
      if (x + y <= 1 && (s - x) + (s - y) <= 1) fail(`opposite chop triangles intersect s=${s}`);
    }
  }
  return { subsetsChecked, maxFormulaDiff: maxDiff.toExponential(3), identity: 'perim = 4s - 2k + k*sqrt2 (s>=2, k=0..4, all 15 subsets x s=2..30)', deficitBound: 'k(2-sqrt2) >= k*239/408; k=2 -> 239/204' };
});

check('CHK-CORNER-CIRCLE', () => {
  // Lemma CORNER: the 4-corner circumcircle carries exactly the 4 corners.
  // Algebraic proof: a = 2x-s, b = 2y-s, a^2+b^2 = 2s^2, |a|,|b| <= s => |a|=|b|=s.
  // (if |a| <= s-1 then b^2 >= 2s^2-(s-1)^2 = s^2+2s-1 > s^2)
  for (let s = 1; s <= 1000; s++) {
    if (s * s + 2 * s - 1 <= s * s) fail(`key inequality fails at s=${s}`);
  }
  // exhaustive: all solutions with |a|,|b| <= s are the 4 corner sign choices
  for (let s = 1; s <= 60; s++) {
    let cnt = 0;
    for (let a = -s; a <= s; a++) for (let b = -s; b <= s; b++) {
      if (a * a + b * b === 2 * s * s) {
        cnt++;
        if (Math.abs(a) !== s || Math.abs(b) !== s) fail(`unexpected solution s=${s} a=${a} b=${b}`);
      }
    }
    eq(cnt, 4, `corner circle solutions s=${s}`);
  }
  // board-level witness (n = s+1): count grid points on the 4-corner circle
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
    if (sumLo !== BigInt(4 * (n - 1)) * E12) fail(`witness perim n=${n}`);
    witnessOk++;
  }
  // 3 corners are concyclic ONLY on this circle: any 3 of the 4 corners give
  // the same circumcircle (center (s/2,s/2), radius^2 = s^2/2) — verify identity
  for (let s = 2; s <= 50; s++) {
    for (const [[x1, y1], [x2, y2], [x3, y3]] of [
      [[0, 0], [s, 0], [0, s]], [[0, 0], [s, 0], [s, s]], [[0, 0], [0, s], [s, s]], [[s, 0], [0, s], [s, s]],
    ]) {
      const ck = circleKey(x1, y1, x2, y2, x3, y3);
      if (!ck) fail('3 corners collinear?!');
      // all 4 corners on it
      for (const [x, y] of [[0, 0], [s, 0], [0, s], [s, s]]) {
        if (x * x + y * y + ck.d * x + ck.e * y + ck.f !== 0) fail(`4th corner not on 3-corner circle s=${s}`);
      }
    }
  }
  return { keyInequality: 's^2+2s-1 > s^2 (s=1..1000)', exhaustive: 's<=60: solutions = 4 corners only', witnessCircles: witnessOk, threeCorners: 'any 3 corners -> same circle through all 4 (s=2..50)' };
});

check('CHK-THRESH-CHOP', () => {
  // threshold: first n with P_lo(n) > 4(n-1) - 239/204
  let t = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] * CHOP_DEN > chopBudgetNum(n) * E12) { t = n; break; }
  eq(t, 71, 'chop threshold n0');
  let t18 = -1;
  for (let n = 3; n <= 3000; n++) if (Plo18[n] * CHOP_DEN > chopBudgetNum(n) * 10n ** 18n) { t18 = n; break; }
  eq(t18, 71, 'chop threshold n0 (1e-18)');
  // margin at 71: P_lo(71) - (280 - 239/204)
  const margin = Number(Plo[71] * CHOP_DEN - chopBudgetNum(71) * E12) / 1e12 / 204;
  const margin18 = Number(Plo18[71] * CHOP_DEN - chopBudgetNum(71) * 10n ** 18n) / 1e18 / 204;
  if (Math.abs(margin - margin18) > 1e-9) fail(`dual-precision margin mismatch ${margin} vs ${margin18}`);
  // minimality at 70: P_hi(70) <= 276 - 239/204
  if (Phi[70] * CHOP_DEN > chopBudgetNum(70) * E12) fail('minimality at 70 failed');
  const honesty = Number(chopBudgetNum(70) * E12 - Phi[70] * CHOP_DEN) / 1e12 / 204;
  // n1 (b*n convention: budget 4n - 239/204)
  let t1 = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] * CHOP_DEN > (816n * BigInt(n) - CHOP_NUM) * E12) { t1 = n; break; }
  eq(t1, 73, 'chop n1');
  if (Phi[72] * CHOP_DEN > (816n * 72n - CHOP_NUM) * E12) fail('n1 minimality failed');
  const honesty1 = Number((816n * 72n - CHOP_NUM) * E12 - Phi[72] * CHOP_DEN) / 1e12 / 204;
  const transition = [];
  for (let n = 68; n <= 76; n++) {
    transition.push({ n, P_lo: dec(Plo[n]), budget: (4 * (n - 1) - 239 / 204).toFixed(12), pass: Plo[n] * CHOP_DEN > chopBudgetNum(n) * E12 });
  }
  return { n0: t, n0_18: t18, margin: margin.toFixed(12), honesty: honesty.toFixed(12), n1: t1, honesty1: honesty1.toFixed(12), transition };
});

check('CHK-RANGE-CHOP', () => {
  for (let n = 71; n <= 2000; n++) {
    if (Plo[n] * CHOP_DEN <= chopBudgetNum(n) * E12) fail(`range violation at n=${n}`);
  }
  // Lemma A for ALL k (elementary, closes the tail for every n > 2000):
  // primVecs is sorted by x^2+y^2 (machine-verified below) and |w| =
  // sqrt(x^2+y^2) is nondecreasing in x^2+y^2, so P(k) is the prefix sum of
  // a nondecreasing sequence a_1 <= a_2 <= ...; then k*a_{k+1} >= sum_{i<=k}
  // (each a_i <= a_{k+1}) gives P(k+1)/(k+1) >= P(k)/k for ALL k.
  // (The K2538 kit machine-verified only k <= 3000; the 1720z xcheck closed
  //  it for all k with the same elementary argument.)
  for (let i = 1; i < primVecs.length; i++) {
    if (primVecs[i][2] < primVecs[i - 1][2]) fail(`primVecs not sorted by x^2+y^2 at i=${i}`);
  }
  // float cross-check of the same monotonicity, k <= 3000
  for (let k = 1; k < 3000; k++) {
    if (Pflt[k + 1] * k < Pflt[k] * (k + 1) - 1e-9) fail(`Lemma A monotonicity violated at k=${k}`);
  }
  // tail: P(2000)/2000 = 21.55 > 4 > 4 - 239/(204n)
  if (Plo[2000] * 2000n <= 4n * 2000n * E12) fail('tail ratio failed');
  const ratio = Number(Plo[2000]) / 1e12 / 2000;
  return { range: '[71,2000] all pass', lemmaA: 'proved for all k (prefix sums of sorted |w|; sort machine-verified) + float cross-check k<=3000 — tail closed for ALL n>2000', tailRatio: ratio.toFixed(9) };
});

check('CHK-KP5-TABLE', () => {
  const spot = {};
  for (const n of [17, 67, 68, 69, 70, 71, 72, 90, 100, 116, 136, 140, 181, 664, 1000, 10000]) spot[n] = KP5(n);
  for (let n = 17; n <= 10000; n++) { if (KP5(n) > KP4(n)) fail(`KP5 > KP4 at n=${n}`); }
  for (let n = 68; n <= 5000; n++) { if (KP5(n) > n) fail(`KP5(n) > n at n=${n}`); }
  eq(KP5(67), 68, 'KP5(67)'); // P_hi(68)=261.870 <= 262.828 -> 68 > 67
  eq(KP5(68), 68, 'KP5(68)'); // P_hi(69)=267.701 > 266.828 -> exactly 68 (KP4(68)=69)
  eq(KP5(69), 69, 'KP5(69)');
  return { spot, domain: 'KP5(n) <= n for n>=68 (machine [68,5000]) — chain domain extends [69,inf) -> [68,inf)', kp5_le_kp4: '[17,10000] all n' };
});

check('CHK-S-CHOP', () => {
  // S-column: first n with S_lo(n) > 4(n-1) - 239/204
  let t5 = -1;
  for (let n = 3; n <= 3000; n++) if (Slo[n] * CHOP_DEN > chopBudgetNum(n) * E12) { t5 = n; break; }
  if (t5 < 0 || t5 > 200) fail('S x CHOP threshold out of expected band');
  const sMargin = Number(Slo[t5] * CHOP_DEN - chopBudgetNum(t5) * E12) / 1e12 / 204;
  if (Shi[t5 - 1] * CHOP_DEN > chopBudgetNum(t5 - 1) * E12) fail('S x CHOP minimality failed');
  const sHonesty = Number(chopBudgetNum(t5 - 1) * E12 - Shi[t5 - 1] * CHOP_DEN) / 1e12 / 204;
  // crosses: K2538 S x SQUARE 109, K2534 S x Barbier 135, K2532 window
  const pub = 930.5090602332745;
  const lo = Number(Slo[182]) / 1e12, hi = Number(Shi[182]) / 1e12;
  if (!(lo <= pub && pub <= hi)) fail(`S_lo(182) window excludes published ${pub}`);
  const bn = 122901n, bd = 23956n;
  const Kb = (n) => { const rhs = bn * BigInt(n - 1) * E12; let lo2 = 0, hi2 = allVecs.length; while (lo2 < hi2) { const mid = (lo2 + hi2 + 1) >> 1; if (Shi[mid] * bd <= rhs) lo2 = mid; else hi2 = mid - 1; } return lo2; };
  eq(Kb(664), 433, 'K(664)');
  const Bn = 204835n, Bd = 46104n;
  let tB = -1;
  for (let n = 3; n <= 2000; n++) if (Slo[n] * Bd > Bn * BigInt(n - 1) * E12) { tB = n; break; }
  eq(tB, 135, 'S x Barbier threshold');
  let t4 = -1;
  for (let n = 3; n <= 2000; n++) if (Slo[n] > BigInt(4 * (n - 1)) * E12) { t4 = n; break; }
  eq(t4, 109, 'S x SQUARE threshold (K2538)');
  return { sChop: t5, sMargin: sMargin.toFixed(12), sHonesty: sHonesty.toFixed(12), sSquare: t4, sBarbier: tB, K664: Kb(664), S_lo_182_window: [lo.toFixed(12), hi.toFixed(12)] };
});

check('CHK-CENSUS-STRUCT', () => {
  // census n=3..12: structural claims of Lemma CORNER / CHOP on real circles
  const pubCounts = { 3: 34, 4: 223, 5: 997, 6: 3402, 7: 9141, 8: 21665, 9: 46390, 10: 90874, 11: 167539, 12: 293443 };
  let total = 0, threeCorner = 0, m5plus = 0, chopViol = 0, cornerTight = 0, tightEq = 0, lemmaVviol = 0;
  const maxM = {};
  for (let n = 3; n <= 12; n++) {
    const { pts, circles } = census(n);
    eq(circles.size, pubCounts[n], `census count n=${n}`);
    total += circles.size;
    const s = n - 1;
    const cornerSet = new Set(['0,0', `${s},0`, `0,${s}`, `${s},${s}`]);
    let mx = 0;
    for (const ent of circles.values()) {
      const r = circleChecks(n, pts, ent.pts, ent.c);
      if (!r.lemmaV) { lemmaVviol++; continue; }
      if (r.m > mx) mx = r.m;
      const cornerPts = ent.pts.filter((i) => cornerSet.has(pts[i][0] + ',' + pts[i][1]));
      const isFourCornerCircle = cornerPts.length === 4;
      // (a) >= 3 corners <=> 4-corner circle <=> m = 4, points = corners
      if (cornerPts.length >= 3) {
        if (!isFourCornerCircle) fail(`circle with ${cornerPts.length} corners but not all 4 (n=${n})`);
        if (r.m !== 4) fail(`4-corner circle with m=${r.m} (n=${n})`);
        if (ent.pts.length !== 4) fail(`4-corner circle carries ${ent.pts.length} points (n=${n})`);
        threeCorner++;
      }
      // (b) m >= 5 => <= 2 corners
      if (r.m >= 5) {
        m5plus++;
        if (cornerPts.length >= 3) fail(`m=${r.m} circle with ${cornerPts.length} corners (n=${n})`);
      }
      // (c) chopped budget: every circle EXCEPT the 4-corner one has <= 2 corners
      //     => >= 2 chops => sum|v| <= 4(n-1) - 239/204 (exact rational)
      if (isFourCornerCircle) {
        if (r.sumLo !== BigInt(4 * (n - 1)) * E12) fail(`4-corner circle perim != 4(n-1) (n=${n})`);
        cornerTight++;
      } else {
        if (cornerPts.length > 2) fail(`non-4-corner circle with 3+ corners (n=${n})`);
        if (r.sumLo * CHOP_DEN > chopBudgetNum(n) * E12) {
          fail(`chopped budget violated: n=${n} m=${r.m} corners=${cornerPts.length} sum=${dec(r.sumLo)}`);
        }
        chopViol++;
      }
      // tightEq cross (published 790): P(m) = sum|v|, all chords primitive
      if (r.allPrimitive && Math.abs(Pflt[r.m] - Number(r.sumLo) / 1e12) < 1e-9) tightEq++;
    }
    maxM[n] = mx;
  }
  eq(total, 633708, 'census total');
  eq(lemmaVviol, 0, 'Lemma V violations');
  eq(threeCorner, 10, '4-corner circles (one per n=3..12)');
  eq(cornerTight, 10, '4-corner circles tight at 4(n-1)');
  eq(tightEq, 790, 'tightEq (published K2533/K2534/K2538)');
  return {
    total, fourCornerCircles: cornerTight, nonCornerCirclesSatisfyingChop: chopViol, chopViolations: 0,
    m5plusCircles: m5plus, maxM, tightEq,
    claim: 'every circle except the 4-corner circle satisfies sum|v| <= 4(n-1) - 239/204 (exact rational)'
  };
});

check('CHK-CROSS-K2538', () => {
  // K2538 published values (kit circle-square-width-1745z-20261216)
  eq(dec(Plo[72]), '285.193964284036', 'P_lo(72) (K2538)');
  let t4 = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] > BigInt(4 * (n - 1)) * E12) { t4 = n; break; }
  eq(t4, 72, 'K2538 square threshold');
  let t41 = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] > BigInt(4 * n) * E12) { t41 = n; break; }
  eq(t41, 74, 'K2538 n1');
  eq(KP4(140), 111, 'KP4(140)'); eq(KP4(664), 312, 'KP4(664)'); eq(KP4(10000), 1902, 'KP4(10000)'); eq(KP4(133), 107, 'KP4(133)');
  // K2538 up-set table (37 rows) reproduced with KP4
  const expect = { 12:133,13:167,14:204,15:246,16:292,17:342,18:396,19:455,20:518,21:587,22:659,23:736,24:818,25:906,26:998,27:1096,28:1198,29:1305,30:1414,31:1531,32:1654,33:1781,34:1913,35:2051,36:2193,37:2342,38:2495,39:2654,40:2819,41:2990,42:3165,43:3346,44:3533,45:3726,46:3923,47:4127,48:4338 };
  const tab = upsetTable(KP4);
  for (const k in expect) eq(tab[k], expect[k], `K2538 up-set cross k=${k}`);
  // K2534 crosses
  eq(dec(Plo[89]), '392.152126237741', 'P_lo(89) (K2534)');
  const Bn = 204835n, Bd = 46104n;
  let tB = -1;
  for (let n = 3; n <= 2000; n++) if (Plo[n] * Bd > Bn * BigInt(n - 1) * E12) { tB = n; break; }
  eq(tB, 89, 'Barbier threshold (K2534)');
  return { P_lo_72: dec(Plo[72]), k2538Threshold: t4, k2538N1: t41, kp4Spots: '140->111, 664->312, 10000->1902, 133->107', upset37: '37/37 rows exact', barbier: tB };
});

check('CHK-LB4-UPSET', () => {
  // LB'''' with KP5 vs K2538's LB''' table with KP4
  const k2538 = { 12:133,13:167,14:204,15:246,16:292,17:342,18:396,19:455,20:518,21:587,22:659,23:736,24:818,25:906,26:998,27:1096,28:1198,29:1305,30:1414,31:1531,32:1654,33:1781,34:1913,35:2051,36:2193,37:2342,38:2495,39:2654,40:2819,41:2990,42:3165,43:3346,44:3533,45:3726,46:3923,47:4127,48:4338 };
  const newTable = upsetTable(KP5);
  let improved = 0, regressed = 0;
  for (let k = 12; k <= 48; k++) {
    if (newTable[k] > k2538[k]) fail(`LB'''' regression k=${k}: ${newTable[k]} > ${k2538[k]}`);
    if (newTable[k] < k2538[k]) improved++;
  }
  // LB'''' >= LB''' on the unconditional domain [69,10000]
  for (let n = 69; n <= 10000; n++) { if (LBcap(n, KP5(n)) < LBcap(n, KP4(n))) fail(`LB'''' < LB''' at n=${n}`); }
  // decision row N_12 (integer arithmetic): KP5(133) and the R'''' products
  const kp133 = KP5(133);
  const r11 = Lmax(11) * 130 + (C3(11) - Lmax(11)) * (kp133 - 3);
  const r12 = Lmax(12) * 130 + (C3(12) - Lmax(12)) * (kp133 - 3);
  if (!(133 * 133 - 11 > r11)) fail('decision row 11 not excluded at 133');
  if (!(133 * 133 - 12 <= r12)) fail('decision row 12 unexpectedly excluded at 133');
  const kp132 = KP5(132);
  const r11b = Lmax(11) * 129 + (C3(11) - Lmax(11)) * (kp132 - 3);
  if (!(132 * 132 - 11 <= r11b)) fail('132 decision row: 11 should not be excluded');
  const asymp = {};
  for (const n of [1000, 5000, 10000]) asymp[n] = (LBcap(n, KP5(n)) / Math.pow(n, 4 / 9)).toFixed(4);
  return { newUpset: newTable, improvedRowsVsK2538: improved, regressed, decision: { KP5_133: kp133, R4_133_11: r11, R4_133_12: r12, KP5_132: kp132, R4_132_11: r11b }, asymp };
});

check('CHK-MUT', () => {
  // MUT-1: forget the chop (deficit 0) -> threshold returns to 72 (K2538)
  let t0 = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] > BigInt(4 * (n - 1)) * E12) { t0 = n; break; }
  eq(t0, 72, 'MUT-1: no-chop threshold must be 72, not 71');
  // MUT-2: overclaim the deficit (239/204 -> 3) -> threshold 70
  let t2 = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] * 204n > (816n * BigInt(n - 1) - 612n) * E12) { t2 = n; break; }
  if (t2 !== 70) fail(`MUT-2: overclaimed deficit gives threshold ${t2}, expected 70 (must differ from 71)`);
  // MUT-3: drop axis vectors -> P_lo(89) changes (machinery sensitivity)
  {
    const dropped = primVecs.filter((v) => !((v[0] === 1 && v[1] === 0) || (v[0] === -1 && v[1] === 0)));
    let s2 = 0n; const Plo2 = [0n];
    for (const v of dropped) { s2 += sqrtLo24(v[2]); Plo2.push(s2); }
    if (dec(Plo2[89]) === '392.152126237741') fail('MUT-3 not killed (P_lo(89) unchanged)');
  }
  // MUT-4: KP5(133)+5 corrupt -> decision row flips
  const kpBad = KP5(133) + 5;
  const r11 = Lmax(11) * 130 + (C3(11) - Lmax(11)) * (kpBad - 3);
  if (133 * 133 - 11 > r11) fail('MUT-4 not killed (11 still excluded)');
  // MUT-5: chop constant direction (deficit 239/204 -> 119/204, half) -> threshold 72
  let t5 = -1;
  for (let n = 3; n <= 3000; n++) if (Plo[n] * 204n > (816n * BigInt(n - 1) - 119n) * E12) { t5 = n; break; }
  if (t5 !== 72) fail(`MUT-5: half deficit gives threshold ${t5}, expected 72`);
  return { mut1_nochop: t0, mut2_overclaim: t2, mut3: 'P_lo(89) changed', mut4: 'decision row flipped', mut5_halfDeficit: t5 };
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
  const LOG = { meta: { generated: new Date().toISOString(), script: 'circle_square_corner_chop.js', totalMs: Date.now() - t0, checks: results.length }, allPass, checks: results };
  fs.writeFileSync(out, JSON.stringify(LOG));
  console.log(`allPass=${allPass} checks=${results.length} totalMs=${LOG.meta.totalMs}`);
  for (const r of results) console.log(` ${r.pass ? 'PASS' : 'FAIL'} ${r.name} (${r.ms}ms)${r.error ? ' :: ' + r.error : ''}`);
  process.exit(allPass ? 0 : 1);
}
main();
