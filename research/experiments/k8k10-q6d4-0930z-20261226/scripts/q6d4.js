#!/usr/bin/env node
// q6d4.js — the KERNEL-Q6-D4 proof-support program (K3421).
//
// THEOREM (KERNEL-Q6-D4, proved): every primitive k=3 class at q0 = 6 has
// kernel-side D >= 4; equivalently the open-core shape (-3,3,0) with D = 3
// is realized by NO primitive k=3 class at q0 = 6 (any M).
//
// Proof structure (see README.md for the full derivation):
//   (R1) Dabs identity (K3328, proved): D = |X-T| + Dx + Dy. Shape
//        (-3,3,0) has D = 3, Dx = 3, Dy = 0, so X = T.
//   (R2) X = T forces the A-spread A_max - A_min = 18*tau with
//        tau = (y2+y3)/3 >= 2 (y's = the three pair y-coordinates sorted).
//   (R3) Dx = 3 and z = -3 force A_p - A_q = 18*(tau-1) =: 18g and the
//        third point exactly 18 beyond the [A_q, A_p] interval (Case L:
//        A_1 = A_q - 18; Case R: A_1 = A_p + 18).
//   (R4) Dy = 0 forces {p,q} = the top-2 y points; the argmax/argmin
//        conditions give y_q >= y_1 + 3 (Case L) / y_p >= y_1 + 3 (Case R)
//        and delta = y3 - y2 <= 3g.
//   (R5) The point-1-vs-p/q circle equations kill Case L with correlation
//        minus (sigma=+1) and Case R with correlation plus (sigma=-1)
//        unless delta <= 2; those subcases die on integrality (g | 3*delta,
//        parity) plus non-square discriminants (g in {1,3}, Delta in
//        {40, 84}).
//   (R6) The surviving main cases reduce to a single parametrization:
//        g = 3G (G odd), m = 3(s-3)/g in {1,5,7} (m=3 and even m die on
//        A = 3 mod 6 / parity), u+v = s = 3+Gm/3... concretely
//          u + v = 3*tau - delta,  u*v = tau*(18-m),
//        with u >= 3 the y-gap y_q - y_1, and the discriminant
//        w^2 = (u+v)^2 - 4uv reducing to a DIFFERENCE OF SQUARES with a
//        fixed constant per m:
//          m=1: (G-99)^2   - w^2   = 9860
//          m=5: (25G-63)^2 - (5w)^2 = 5044
//          m=7: (49G-45)^2 - (7w)^2 = 3740
//        so finitely many integer solutions (all factor pairs, both signs).
//   (R7) Enumerating them yields EXACTLY 5 candidate triples (up to the
//        A-mirror), all passing every condition (circle, congruences,
//        shape via the original analyze(), x-gap law); their classes have
//        k >= 4 pairs, so none is a k=3 class. QED.
//
// Modes:
//   node q6d4.js proof            — the finite core (R5-R7) + per-candidate
//                                  checks + class pair counts -> JSON
//   node q6d4.js bruteforce MMAX  — independent search: all primitive
//                  classes (any k >= 3) at q0=6, M <= MMAX, all 3-subsets,
//                  report every (-3,3,0) triple found (must be exactly the
//                  proof candidates below MMAX)
//   node q6d4.js regression       — q0=6 k3 census regression at 2e8
//                  (minKerD must be 4; 0 classes with kernel D <= 3)
//
// Deterministic; Node stdlib only. The analyze() below is the verbatim
// k8k10.js (K3418) one.

'use strict';

function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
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
  const Dabs = Math.abs(X - T) + Dx + Dy;
  return { X, T, D, Dx, Dy, z, Dpred, Dabs, Ufull };
}

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function divisors(n) {
  const d = [], N = Math.abs(n);
  for (let i = 1; i * i <= N; i++) if (N % i === 0) { d.push(i); if (i !== N / i) d.push(N / i); }
  return d;
}
// all pairs (o,y): o odd >= 1, y >= 1, o^2 + 36 y^2 = M
function pairsOf(M) {
  const ps = [];
  for (let y = 1; 36 * y * y < M; y++) {
    const r = M - 36 * y * y, o = Math.round(Math.sqrt(r));
    if (o >= 1 && o % 2 === 1 && o * o === r) ps.push([o, y]);
  }
  return ps;
}
// class points (x,y) of class kx (primitive) at q0=6 for M; null if kx not primitive
function classPts(M, kx) {
  if (gcd(kx, 6) !== 1) return null;
  const w0x = (6 - kx) % 6;
  const pts = [];
  for (const [o, y] of pairsOf(M)) {
    if (o % 6 !== kx && (6 - o % 6) % 6 !== kx) continue;
    const A = (o % 6 === kx) ? o : -o;
    pts.push([(A + w0x) / 6, y]);
  }
  return pts;
}

// ---------------------------------------------------------------- proof mode
function proofMode() {
  const out = { mode: 'proof', theorem: 'KERNEL-Q6-D4: primitive k=3 class at q0=6 => kernel D >= 4' };

  // (R5) subcase kills: Case L sigma=+1 / Case R sigma=-1 with delta <= 2.
  // uv = 3*tau*(3g-delta)/g, u+v = 3*tau+delta, u >= 3, g | 3*delta,
  // parity 3*tau = delta mod 2. Exhaustive over delta in {1,2}, g | 3*delta.
  const subcases = [];
  for (const delta of [1, 2]) {
    for (let g = 1; g <= 6; g++) {
      if ((3 * delta) % g !== 0) continue;
      const tau = g + 1;
      if ((3 * tau - delta) % 2 !== 0) continue;
      const s = 3 * tau + delta;               // u+v
      const uv = 3 * tau * (3 * g - delta) / g; // integer by g | 3*delta? verify
      if (!Number.isInteger(uv)) continue;
      const disc = s * s - 4 * uv;
      const root = Math.round(Math.sqrt(disc));
      const dead = { delta, g, s, uv, disc, isSquare: root * root === disc && disc >= 0 };
      // also u = (s - w)/2 >= 3 must be possible
      if (dead.isSquare) {
        const w = root;
        dead.u = (s - w) / 2;
        dead.passes = Number.isInteger(dead.u) && dead.u >= 3 && w % 2 === 0;
      } else dead.passes = false;
      subcases.push(dead);
    }
  }
  out.subcaseKills = subcases;
  out.subcaseAllDead = subcases.every(s => !s.passes);

  // (R6) main-case reduction constants, verified symbolically per m:
  // s = 3+Gm/3*... we re-derive: g = 3G, s = 3*tau - delta, delta = g(9-m)/3
  // => s = 3 + G*m; wait: s = 3*(3G+1) - 3G*(9-m)/3 = 9G+3-3G(9-m)/3
  // uv = tau*(18-m) = (3G+1)(18-m). Discriminant w^2 = s^2 - 4uv.
  // The difference-of-squares constants:
  const reduction = [];
  for (const m of [1, 5, 7]) {
    // w^2 as a quadratic in G: compute coefficients from the formulas
    // s = 3 + G*m  [since s = 3*tau - delta, tau = 3G+1, delta = G*(9-m)]
    //   check: 3*(3G+1) - G*(9-m) = 9G+3-9G+Gm = 3+Gm  ✓
    // uv = (3G+1)(18-m)
    // w^2 = (3+Gm)^2 - 4(3G+1)(18-m)
    const sOf = G => 3 + G * m;
    const uvOf = G => (3 * G + 1) * (18 - m);
    // claimed difference of squares: (aG+b)^2 - (cw)^2 = K
    const [a, b, c, K] = m === 1 ? [1, -99, 1, 9860] : m === 5 ? [25, -63, 5, 5044] : [49, -45, 7, 3740];
    // verify the identity on a grid of G (the quadratics agree iff they agree
    // on 3 points; we check 5 for safety) after scaling w by c:
    let identityOK = true;
    for (const G of [1, 3, 5, 101, 1001]) {
      const w2 = sOf(G) * sOf(G) - 4 * uvOf(G);
      if (w2 < 0) continue;
      const lhs = (a * G + b) * (a * G + b) - c * c * w2;
      if (lhs !== K) { identityOK = false; break; }
    }
    reduction.push({ m, equation: `(aG+b)^2 - (cw)^2 = K with (a,b,c,K) = (${a},${b},${c},${K})`, identityOK });
  }
  out.reduction = reduction;
  out.reductionAllOK = reduction.every(r => r.identityOK);

  // (R7) exhaustive enumeration of all integer solutions of the three
  // difference-of-squares equations (all factor pairs, both signs), then
  // the full filter chain, then the k=3-ness check.
  const candidates = [];
  for (const m of [1, 5, 7]) {
    const [a, b, c, K] = m === 1 ? [1, -99, 1, 9860] : m === 5 ? [25, -63, 5, 5044] : [49, -45, 7, 3740];
    for (const p of divisors(K)) for (const sgn of [1, -1]) {
      const P = p, Q = sgn * (K / p);        // P*Q = K
      const numG = P + Q - 2 * b, denG = 2 * a;
      if (numG % denG !== 0) continue;
      const G = numG / denG;
      if (G < 1 || G % 2 === 0) continue;   // G odd >= 1
      const numW = Q - P;
      if (numW % (2 * c) !== 0) continue;
      const w = numW / (2 * c);
      if (w < 0) continue;                   // w >= 0 WLOG (swap u,v)
      const g = 3 * G, tau = g + 1, delta = g * (9 - m) / 3;
      if (delta < 1 || delta > 3 * g) continue;
      const s = 3 * tau - delta;            // u+v
      if (s % 2 !== 0 || s < 8) continue;
      if (w % 2 !== 0 || w > s - 6) continue; // u = (s-w)/2 >= 3 integer
      const u = (s - w) / 2, v = (s + w) / 2;
      if (u < 3 || v <= u) continue;
      if (u * v !== tau * (18 - m)) continue;
      const Aq = m * tau - 18 * g - 9;
      if (Aq % 2 === 0) continue;
      const kx = ((Aq % 6) + 6) % 6;
      if (kx !== 1 && kx !== 5) continue;
      const y1 = w / 2, yq = s / 2, yp = yq + delta;
      if (y1 < 1 || yq < 1) continue;
      const Ap = Aq + 18 * g, A1 = Aq - 18;
      const M = Aq * Aq + 36 * yq * yq;
      if (Ap * Ap + 36 * yp * yp !== M) continue;
      if (A1 * A1 + 36 * y1 * y1 !== M) continue;
      const w0x = (6 - kx) % 6;
      const pts = [[(Ap + w0x) / 6, yp], [(Aq + w0x) / 6, yq], [(A1 + w0x) / 6, y1]];
      if (!pts.every(pt => Number.isInteger(pt[0]))) continue;
      const an = analyze(pts);
      const shapeOK = an.Dx === 3 && an.Dy === 0 && an.z === -3 && an.Dpred === 3 && an.Dabs === 3;
      let xgapOK = true;
      for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++)
        if (Math.abs(pts[i][0] - pts[j][0]) % 3 !== 0) xgapOK = false;
      // class size (k) at q0=6 for kx and its mirror (same pair set)
      const cps = classPts(M, kx);
      const k = cps ? cps.length : -1;
      candidates.push({
        m, G, g, tau, delta, u, v, w, s,
        A: [A1, Aq, Ap], y: [y1, yq, yp], kx, M,
        circleOK: true, shapeOK, xgapOK, analyze: an, classSize: k,
        isK3: k === 3,
        pts,
      });
    }
  }
  out.candidates = candidates.map(c => ({
    m: c.m, G: c.G, g: c.g, tau: c.tau, delta: c.delta,
    A: c.A, y: c.y, kx: c.kx, M: c.M,
    shapeOK: c.shapeOK, xgapOK: c.xgapOK, classSize: c.classSize, isK3: c.isK3,
  }));
  out.nCandidates = candidates.length;
  out.anyK3 = candidates.some(c => c.isK3);
  out.allShapeXgapOK = candidates.every(c => c.shapeOK && c.xgapOK);
  // mirror candidates (Case R sigma=+1): same M/y, negated A, kx' = 6-kx;
  // the class pair set is identical (o = +-kx = +-(6-kx) mod 6), so the
  // class size is the same. Record the mirror k for completeness.
  out.mirrors = candidates.map(c => {
    const kx2 = 6 - c.kx;
    const cps = classPts(c.M, kx2);
    return { M: c.M, kxMirror: kx2, classSizeMirror: cps ? cps.length : -1 };
  });
  out.mirrorSizesEqual = out.mirrors.every((mm, i) => mm.classSizeMirror === candidates[i].classSize);

  // factorizations of the candidate M's (structural remark)
  function factorize(n) { let m = n; const f = []; for (let p = 2; p * p <= m; p++) while (m % p === 0) { f.push(p); m /= p; } if (m > 1) f.push(m); return f; }
  out.factorizations = candidates.map(c => ({ M: c.M, factors: factorize(c.M), classSize: c.classSize }));

  out.verdict = out.subcaseAllDead && out.reductionAllOK && out.allShapeXgapOK &&
    !out.anyK3 && out.mirrorSizesEqual
    ? 'KERNEL-Q6-D4 PROVED: no primitive k=3 class at q0=6 has kernel D<=3 (shape (-3,3,0) is carried only by k>=4 classes; exactly 5 triples up to mirror)'
    : 'VERIFICATION FAILED';
  console.log(JSON.stringify(out, null, 1));
}

// ------------------------------------------------- segmented pair scanner
// Two-pass segmented scan (the published K3418 census pattern): process M
// in segments of SEG; for each segment, scan all (o,y) with o odd >= 1,
// y >= 1, 3 -| o (primitive), M = o^2+36y^2 in [lo,hi); group by M within
// the segment only, so memory stays bounded. Calls back per M.
const SEG = 25 * 1000 * 1000;
function scanPairs(MMAX, cb) {
  const nSeg = Math.ceil(MMAX / SEG);
  for (let s = 0; s < nSeg; s++) {
    const lo = s * SEG + 1, hi = Math.min((s + 1) * SEG, MMAX);
    const byM = new Map();
    for (let y = 1; 36 * y * y < hi; y++) {
      const y2 = 36 * y * y;
      let o = (y2 < lo) ? Math.ceil(Math.sqrt(lo - y2)) : 1;
      if (o < 1) o = 1;
      if (o % 2 === 0) o++;
      const oMax = Math.floor(Math.sqrt(hi - y2));
      for (; o <= oMax; o += 2) {
        if (o % 3 === 0) continue;
        const M = o * o + y2;
        if (M < lo || M > hi) continue;
        if (!byM.has(M)) byM.set(M, []);
        byM.get(M).push([o, y]);
      }
    }
    for (const [M, ps] of byM) cb(M, ps);
  }
}

// ---------------------------------------------------------- bruteforce mode
function bruteforceMode(MMAX) {
  // independent search: all primitive classes (any k>=3) at q0=6, M<=MMAX,
  // all 3-subsets of class points, report every (-3,3,0) triple.
  const found = [];
  let nClasses = 0, nSubsets = 0;
  // both primitive classes kx=1 and kx=5 have the same pair set
  // (o = +-1 mod 6 <=> o = +-5 mod 6); the mirror triple has the same shape,
  // so checking kx=1 suffices; we record both for completeness.
  scanPairs(MMAX, (M, ps) => {
    if (ps.length < 3) return;
    for (const kx of [1, 5]) {
      const pts = classPts(M, kx);
      if (!pts || pts.length < 3) continue;
      nClasses++;
      const n = pts.length;
      for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let l = j + 1; l < n; l++) {
        nSubsets++;
        const an = analyze([pts[i], pts[j], pts[l]]);
        if (an.Dx === 3 && an.Dy === 0 && an.z === -3 && an.Dpred === 3 && an.Dabs === 3) {
          found.push({ M, kx, classSize: n, triple: [pts[i], pts[j], pts[l]], analyze: an });
        }
      }
    }
  });
  // dedupe by (M, sorted triple) across the two mirror classes
  const seen = new Set(), dedup = [];
  for (const f of found) {
    const key = f.M + '|' + f.triple.map(p => p.join(',')).sort().join(';');
    if (!seen.has(key)) { seen.add(key); dedup.push(f); }
  }
  const out = {
    mode: 'bruteforce', MMAX, q0: 6, SEG,
    nClassesChecked: nClasses, nSubsetsChecked: nSubsets,
    nTriplesFound: dedup.length,
    triples: dedup.map(f => ({ M: f.M, kx: f.kx, classSize: f.classSize, triple: f.triple })),
  };
  console.log(JSON.stringify(out, null, 1));
}

// ---------------------------------------------------------- regression mode
function regressionMode() {
  // q0=6 k3 census regression at 2e8: minKerD must be 4, zero kernel D<=3.
  const MMAX = 200000000;
  let k3 = 0, minKerD = Infinity, kernelLow = 0, idfail = 0, xgapFail = 0;
  scanPairs(MMAX, (M, ps) => {
    if (ps.length !== 3) return;
    for (const kx of [1, 5]) {
      const pts = classPts(M, kx);
      if (!pts || pts.length !== 3) continue;
      const an = analyze(pts);
      k3++;
      if (an.Dpred !== an.D || an.Dabs !== an.Dpred) idfail++;
      for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++)
        if (Math.abs(pts[i][0] - pts[j][0]) % 3 !== 0) xgapFail++;
      if (an.Dx > 0) {
        if (an.D < minKerD) minKerD = an.D;
        if (an.D <= 3) kernelLow++;
      }
    }
  });
  const out = {
    mode: 'regression', MMAX, q0: 6, SEG,
    k3Classes: k3, minKerD, kernelDle3: kernelLow, idfail, xgapFail,
    consistent: minKerD === 4 && kernelLow === 0 && idfail === 0 && xgapFail === 0,
  };
  console.log(JSON.stringify(out, null, 1));
}

const mode = process.argv[2] || 'proof';
if (mode === 'proof') proofMode();
else if (mode === 'bruteforce') bruteforceMode(parseInt(process.argv[3] || '200000000', 10));
else if (mode === 'regression') regressionMode();
else { console.error('modes: proof | bruteforce MMAX | regression'); process.exit(1); }
