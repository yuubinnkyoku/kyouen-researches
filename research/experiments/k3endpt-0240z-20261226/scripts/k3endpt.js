#!/usr/bin/env node
// k3endpt.js — universal exclusion of the D_x = 0 endpoint bad shapes
// (B1 (z=4,Dy in 1..4), B2 (z=2,Dy in 1..3), B3 (z=-2,Dy=1)) for ODD-band
// k=3 type d classes, via the master equation (ME).
//
// SETUP (K3320 notation). k=3 type d class: 3 lattice points on the upper
// arc of the circle (x-c)^2 + y^2 = rho^2 with center c = w0x/q0 in lowest
// terms, 0 < c < 1, q0 odd >= 3 (odd band). p = argmax(x+y), q = argmin(x-y),
// r = the third point. D_x = 0 means x_p = x_max, x_q = x_min, so
//   q = (x_min, y_q), r = (x_min+g1, y_r), p = (x_min+X, y_p), X = g1+g2.
// L-CONC (strict concavity): y_r > min(y_p,y_q), hence
//   D_y = y_r - min(y_p, y_q) >= 1, and z = X - (y_p + y_q).
//
// MASTER EQUATION (Case A: y_p >= y_q, d := y_p - y_q >= 0, D_y = y_r - y_q):
//   The center lies on the x-axis and on the perpendicular bisector of qp:
//     c - x_min = X/2 + d*(X-z)/(2X)          (chord formula, exact)
//   Requiring r on the same circle gives, after eliminating the radius:
//     ME-A:  d * [X*D_y + g1*(X-z)] = X * [D_y*(D_y + X - z) - g1*g2]
//   Case B (y_q > y_p) is the mirror x -> -x of Case A with (g1,g2) swapped:
//     ME-B:  d_B * [X*D_y + g2*(X-z)] = X * [D_y*(D_y + X - z) - g1*g2]
//   In both cases d >= 0 forces the KEY INEQUALITY
//     D_y*(D_y + X - z) >= g1*g2.
//
// NECESSARY CONDITIONS for a bad endpoint shape (z, D_y), Case A:
//   (N1) ME-A with integer d >= 0
//   (N2) parity: d === X-z (mod 2);  y_q = (X-z-d)/2 >= 1;  d <= X
//   (N3) C1 (u_q <= u_r): D_y <= g1;   C3 (v_p >= v_r): D_y - d <= g2
//   (N4) CONC (arc above chord): d*g1 < D_y*X  (strict)
//   (N5) center: c = frac(X/2 + d*(X-z)/(2X)) in (0,1), denom(c) = q0,
//        q0 odd >= 3, q0 | g1, q0 | g2   (XGAP, K3322)
// Case B: mirror (g1 <-> g2 in N1,N3-first,N4; C3 uses g1).
//
// MODES
//   candidates [GMAX]  exhaustively enumerate (g1,g2) satisfying the key
//                      inequality up to GMAX (default 200000) for each bad
//                      shape, apply N1-N5 in both cases, report survivors
//                      (expected: 0). The key inequality bounds everything
//                      except the families g1 = D_y or g2 < D_y-side mirrors
//                      (g1 in {3..D_y}), which are enumerated to GMAX and
//                      sealed in closed form in the writeup.
//   mecheck  [MMAX]    validate ME + all necessary conditions on every real
//                      odd-band k=3 class with D_x = 0 (M <= MMAX, q0 <= 49)
//   census   [MMAX]    regression: D >= 6 on all odd-band k=3 classes +
//                      realized min D_y per z among D_x = 0 shapes
// Deterministic. No network.
'use strict';
const fs = require('fs');

const OUT = __dirname + '/../outputs';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function gcd3(a, b, c) { return gcd(gcd(a, b), c); }

// ---------- class enumeration (verbatim from k3d_analysis.js, K3320 kit) ----------
function buildBuckets(mmax) {
  const xs = [], ys = [], ss = [];
  const ymax = Math.floor(Math.sqrt(mmax));
  for (let x = 0; x <= ymax; x++) {
    const x2 = x * x;
    for (let y = x; y <= ymax; y++) {
      const s = x2 + y * y;
      if (s > mmax) break;
      xs.push(x); ys.push(y); ss.push(s);
    }
  }
  const N = ss.length;
  const cnt = new Int32Array(mmax + 1);
  for (let i = 0; i < N; i++) cnt[ss[i]]++;
  const start = new Int32Array(mmax + 2);
  for (let s = 0; s <= mmax; s++) start[s + 1] = start[s] + cnt[s];
  const pos = start.slice(0, mmax + 1);
  const bx = new Int32Array(N), by = new Int32Array(N);
  for (let i = 0; i < N; i++) { const s = ss[i]; const p = pos[s]++; bx[p] = xs[i]; by[p] = ys[i]; }
  return { start, bx, by, mmax };
}
function repsOf(B, M) {
  const out = [];
  for (let i = B.start[M]; i < B.start[M + 1]; i++) {
    const x = B.bx[i], y = B.by[i];
    if (x === 0) { out.push([0, y], [0, -y], [y, 0], [-y, 0]); }
    else if (y === 0) { out.push([x, 0], [-x, 0], [0, x], [0, -x]); }
    else if (x === y) { out.push([x, x], [x, -x], [-x, x], [-x, -x]); }
    else { out.push([x, y], [x, -y], [-x, y], [-x, -y], [y, x], [y, -x], [-y, x], [-y, -x]); }
  }
  return out;
}
function k3Classes(B, M, Q0MAX) {
  const reps = repsOf(B, M);
  const upper = reps.filter(r => r[1] > 0);
  if (upper.length < 3) return [];
  const res = [];
  for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
    const map = new Map();
    for (const r of upper) {
      const kx = ((r[0] % q0) + q0) % q0, ky = ((r[1] % q0) + q0) % q0;
      const key = kx * 1000 + ky;
      if (!map.has(key)) map.set(key, []);
      map.get(key).push(r);
    }
    for (const [key, rs] of map) {
      const kx = Math.floor(key / 1000), ky = key % 1000;
      if (ky !== 0) continue;
      if (gcd3(kx, ky, q0) !== 1) continue;
      if (rs.length !== 3) continue;
      const w0x = (q0 - kx) % q0;
      const pts = rs.map(r => [(r[0] + w0x) / q0, r[1] / q0]);
      res.push({ M, q0, w0x, rho: [kx, ky], pts });
    }
  }
  return res;
}
function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const Y1 = ysort[0], Y2 = ysort[1];
  const T = Y1 + Y2;
  const S = Math.max(X, T);
  const b = xs.map((x, i) => x + ys[i]);
  const a = xs.map((x, i) => x - ys[i]);
  const Ufull = Math.max(...b) - Math.min(...a);
  const D = 2 * S - Ufull;
  let pi = 0; for (let i = 1; i < 3; i++) if (b[i] > b[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (a[i] < a[qi]) qi = i;
  const Dx = X - (xs[pi] - xs[qi]);
  const Dy = T - (ys[pi] + ys[qi]);
  const z = a[pi] - b[qi];
  const Dpred = 2 * Math.max(Dy, Dx + z) - z;
  return { X, Y1, Y2, T, S, Ufull, D, pi, qi, Dx, Dy, z, Dpred, a, b };
}

// ---------- endpoint geometry ----------
// For a class with D_x = 0: sort points by x -> q (min), r (mid), p (max).
// Returns { g1, g2, X, y_q, y_r, y_p, d, case, Dy, z } or null.
function endpointGeometry(pts, an) {
  const order = [0, 1, 2].sort((i, j) => pts[i][0] - pts[j][0]);
  const qi = order[0], ri = order[1], pi = order[2];
  // verify p is v-argmax and q is u-argmin (consistent with analyze's choice)
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = xs[pi] - xs[qi];
  if (an.pi !== pi || an.qi !== qi) return null; // tie-breaking mismatch: skip (rare)
  const g1 = xs[ri] - xs[qi], g2 = xs[pi] - xs[ri];
  const yq = ys[qi], yr = ys[ri], yp = ys[pi];
  const d = yp - yq;
  const isA = yp >= yq;
  const Dy = yr - Math.min(yp, yq);
  const z = X - (yp + yq);
  return { g1, g2, X, yq, yr, yp, d: isA ? d : -d, case: isA ? 'A' : 'B', Dy, z, ri };
}
// fraction utilities: represent c as exact fraction num/den with den = 2*X*g
// c = X/2 + d*(X-z)/(2X) = (X*X + d*(X-z)) / (2X)
function centerFraction(X, d, z) {
  // c - x_min = X/2 + d*(X-z)/(2X); fractional part of that = c (since 0<c<1)
  // full value: (X^2 + d*(X-z)) / (2X); c = value mod 1
  const num = X * X + d * (X - z);
  const den = 2 * X;
  // c = num/den mod 1 -> (num mod den) / den, then reduce
  let n = num % den; if (n < 0) n += den;
  const g = gcd(n, den);
  return { cNum: n / g, cDen: den / g, zero: n === 0 };
}

// ---------- mode: candidates ----------
function modeCandidates(GMAX) {
  const shapes = [
    { name: 'B1', z: 4, Dy: 1 }, { name: 'B1', z: 4, Dy: 2 },
    { name: 'B1', z: 4, Dy: 3 }, { name: 'B1', z: 4, Dy: 4 },
    { name: 'B2', z: 2, Dy: 1 }, { name: 'B2', z: 2, Dy: 2 }, { name: 'B2', z: 2, Dy: 3 },
    { name: 'B3', z: -2, Dy: 1 },
  ];
  const report = [];
  for (const sh of shapes) {
    const { z, Dy } = sh;
    let pairsTested = 0, meInteger = 0, passedAll = 0;
    const survivors = [];
    for (let g1 = 3; g1 <= GMAX; g1++) {
      // key inequality prune: g1*g2 <= Dy*(Dy + g1 + g2 - z)
      //   g2*(g1-Dy) <= Dy*(Dy+g1-z)
      let g2max;
      if (g1 === Dy) g2max = GMAX;                    // unbounded family (0 <= K)
      else if (g1 > Dy) g2max = Math.min(GMAX, Math.floor(Dy * (Dy + g1 - z) / (g1 - Dy)));
      else g2max = GMAX;                              // g1 < Dy: no upper prune (mirror family)
      for (let g2 = 3; g2 <= g2max; g2++) {
        pairsTested++;
        const X = g1 + g2;
        const rhs = X * (Dy * (Dy + X - z) - g1 * g2);
        if (rhs < 0) continue;                        // d >= 0 impossible
        // Case A (requires Dy <= g1)
        if (Dy <= g1) {
          const denA = X * Dy + g1 * (X - z);
          if (denA !== 0 && rhs % denA === 0) {
            const d = rhs / denA;
            meInteger++;
            const ok = checkCandidate(z, Dy, X, g1, g2, d, 'A');
            if (ok) { passedAll++; if (survivors.length < 20) survivors.push({ case: 'A', g1, g2, d, ...ok }); }
          }
        }
        // Case B (mirror: requires Dy <= g2, ME with g2)
        if (Dy <= g2) {
          const denB = X * Dy + g2 * (X - z);
          if (denB !== 0 && rhs % denB === 0) {
            const d = rhs / denB;
            meInteger++;
            const ok = checkCandidate(z, Dy, X, g2, g1, d, 'A'); // mirror: swap roles
            if (ok) { passedAll++; if (survivors.length < 20) survivors.push({ case: 'B', g1, g2, d, ...ok }); }
          }
        }
      }
    }
    report.push({ shape: `${sh.name} (z=${z}, Dx=0, Dy=${Dy})`, pairsTested, meInteger, passedAll, survivors });
    console.log(JSON.stringify(report[report.length - 1]));
  }
  return report;
}
// full necessary-condition audit for one candidate (Case A on (gCase, gOther))
function checkCandidate(z, Dy, X, gCase, gOther, d, caseName) {
  // N2: parity, y >= 1, d <= X
  if (d < 0 || d > X) return null;
  if ((X - z - d) % 2 !== 0) return null;
  const ylow = (X - z - d) / 2;
  if (ylow < 1) return null;
  // N3: C1 already assumed (Dy <= gCase); C3: Dy - d <= gOther
  if (Dy - d > gOther) return null;
  // N4: CONC strict: d*gCase < Dy*X
  if (d * gCase >= Dy * X) return null;
  // N5: center
  const cf = centerFraction(X, d, z);
  if (cf.zero) return null;              // c = 0 excluded (type d: 0 < c)
  const q0 = cf.cDen;
  if (q0 < 3 || q0 % 2 === 0) return null;
  if (gCase % q0 !== 0 || gOther % q0 !== 0) return null;
  // full reconstruction sanity: points and circle membership
  const x_min = 0; // c determines x_min; verify chord formula consistency
  const c = cf.cNum / cf.cDen;
  const yq = ylow, yp = ylow + d, yr = ylow + Dy;
  const pts = [[x_min, yq], [x_min + gCase, yr], [x_min + X, yp]];
  // center from chord formula must equal c
  const cFromChord = x_min + X / 2 + d * (X - z) / (2 * X);
  if (Math.abs(cFromChord - Math.floor(cFromChord) - c) > 1e-12) return null;
  // all three on circle centered (floor(cFromChord) + c, 0):
  const cx = Math.floor(cFromChord) + c;
  const r2 = (x_min - cx) ** 2 + yq * yq;
  for (const [px, py] of pts) {
    if (Math.abs((px - cx) ** 2 + py * py - r2) > 1e-9) return null;
  }
  return { q0, c, ylow, pts, cx };
}

// ---------- mode: mecheck ----------
function modeMecheck(MMAX, Q0MAX) {
  const B = buildBuckets(MMAX);
  let nclass = 0, nEndpt = 0, meFail = 0, condFail = 0, tieSkip = 0;
  const fails = [];
  for (let M = 5; M <= MMAX; M += 4) {
    for (const cl of k3Classes(B, M, Q0MAX)) {
      const an = analyze(cl.pts);
      nclass++;
      if (an.Dx !== 0) continue;
      const geo = endpointGeometry(cl.pts, an);
      if (!geo) { tieSkip++; continue; }
      nEndpt++;
      const { g1, g2, X, d, Dy, z, yq, yp, yr } = geo;
      // verify z and Dy against analyze
      if (geo.z !== an.z || geo.Dy !== an.Dy) { meFail++; if (fails.length < 20) fails.push({ type: 'zDy-mismatch', cl, geo, an }); continue; }
      // ME check: case A uses g1, case B uses g2
      const gCase = geo.case === 'A' ? g1 : g2;
      const gOther = geo.case === 'A' ? g2 : g1;
      const lhs = d * (X * Dy + gCase * (X - z));
      const rhs = X * (Dy * (Dy + X - z) - g1 * g2);
      if (lhs !== rhs) { meFail++; if (fails.length < 20) fails.push({ type: 'ME-fail', cl, geo, lhs, rhs }); continue; }
      // necessary conditions audit (C1, C3, CONC, center)
      let bad = null;
      if (Dy > gCase) bad = 'C1';
      else if (Dy - d > gOther) bad = 'C3';
      else if (d * gCase >= Dy * X) bad = 'CONC';
      else {
        const cf = centerFraction(X, d, z);
        if (cf.zero) bad = 'c=0';
        else if (cf.cDen !== cl.q0) bad = 'denom!=q0: ' + cf.cDen + ' vs ' + cl.q0;
        else if (g1 % cl.q0 !== 0 || g2 % cl.q0 !== 0) bad = 'XGAP';
      }
      if (bad) { condFail++; if (fails.length < 20) fails.push({ type: 'cond:' + bad, cl, geo }); }
    }
  }
  const res = { mode: 'mecheck', MMAX, Q0MAX, nclass, nEndpt, tieSkip, meFail, condFail, fails };
  return res;
}

// ---------- mode: census ----------
function modeCensus(MMAX, Q0MAX) {
  const B = buildBuckets(MMAX);
  let nclass = 0, idfail = 0, dviol = 0, mind = Infinity, nEndpt = 0;
  const minDyDx0 = new Map();
  for (let M = 5; M <= MMAX; M += 4) {
    for (const cl of k3Classes(B, M, Q0MAX)) {
      const an = analyze(cl.pts);
      nclass++;
      if (an.Dpred !== an.D) idfail++;
      if (an.D < 6) dviol++;
      if (an.D < mind) mind = an.D;
      if (an.Dx === 0) {
        nEndpt++;
        const c = minDyDx0.get(an.z);
        if (c === undefined || an.Dy < c) minDyDx0.set(an.z, an.Dy);
      }
    }
  }
  return { mode: 'census', MMAX, Q0MAX, nclass, idfail, dviol, minD: mind, nEndpt,
    minDyWithDx0: [...minDyDx0.entries()].sort((a, b) => a[0] - b[0]).map(([z, v]) => z + ':' + v).join(' ') };
}

function main() {
  const mode = process.argv[2] || 'candidates';
  const arg = parseInt(process.argv[3] || '0', 10);
  const t0 = Date.now();
  let res;
  if (mode === 'candidates') {
    res = modeCandidates(arg || 200000);
  } else if (mode === 'mecheck') {
    res = modeMecheck(arg || 1000000, 49);
  } else if (mode === 'census') {
    res = modeCensus(arg || 1000000, 49);
  } else { console.error('unknown mode'); process.exit(1); }
  const elapsed = ((Date.now() - t0) / 1000) | 0;
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(OUT + `/k3endpt-${mode}.json`, JSON.stringify({ ...res, elapsedSec: elapsed }, null, 1));
  console.log('elapsed', elapsed, 's');
}
main();
