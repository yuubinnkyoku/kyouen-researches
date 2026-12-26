// famshape.js — closed-form shape analysis of the PQ2 gap-8 family.
//
// Normalized family frame (see README): WLOG 2m - tn = 2 (the class symmetries
// (m,n)->(-m,-n) and (m,n)->(m,-n) reduce any family member to this frame),
// m = (tn+2)/2, t odd >= 1, n = 4Z \ {0}. With eps = +1 (the eps = -1 class is
// the (m,n)->(-m,-n) mirror; shape stats are eps- and w0x-independent):
//   A_A = [tn(t^2-12) + 2(t^2-4)]/2   S_A = |n(4-3t^2) - 4t|
//   A_B = [t^3 n + 2t^2 + 4tn + 8]/2  S_B = q|n|          (q = t^2+4)
//   A_C = [tn(t^2+4) + 2(t^2-4)]/2    S_C = |qn + 4t|
// and A_B - A_C = 8 identically (the gap-8 pair is always (B,C)).
// This script verifies the closed form against the brute class construction,
// then enumerates the WHOLE family parameter space (no primality of p needed)
// and tallies Dx=2 / z / D / kernel-shape hits.
'use strict';
const fs = require('fs');
const path = require('path');
const OUT = path.resolve(__dirname, '..', 'outputs');

const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];
function formReps(m, n, r, s) {
  const pib = [m, -n], rho = [r, s], rhob = [r, -s];
  const q = r * r + s * s;
  return [gmul(pib, gmul(rhob, rhob)), gmul([q, 0], pib), gmul(pib, gmul(rho, rho))];
}
function classPointsFromReps(reps, q0, w0x) {
  const kx = ((q0 - w0x) % q0 + q0) % q0;
  const seen = new Set(), pts = [];
  for (let f = 0; f < reps.length; f++) for (const base of [reps[f], gconj(reps[f])]) {
    let z = base;
    for (let u = 0; u < 4; u++) {
      const A = z[0], S = z[1];
      if (S > 0 && S % q0 === 0 && ((A % q0) + q0) % q0 === kx) {
        const key = A + ',' + S;
        if (!seen.has(key)) { seen.add(key); pts.push({ x: (A + w0x) / q0, y: S / q0, A, S, src: [f] }); }
        else { const ex = pts.find(p => p.A === A && p.S === S); if (ex && !ex.src.includes(f)) ex.src.push(f); }
      }
      z = [-z[1], z[0]];
    }
  }
  pts.sort((a, b) => a.x - b.x);
  return pts;
}
function analyzePts(pts) { // pts: [{x, y}]
  const xs = pts.map(p => p.x), ys = pts.map(p => p.y);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const bb = pts.map(p => p.x + p.y), aa = pts.map(p => p.x - p.y);
  const D = 2 * Math.max(X, T) - (Math.max(...bb) - Math.min(...aa));
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, D, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi] };
}

// closed-form class points in the normalized family frame
function closedPoints(t, n) {
  const q = t * t + 4;
  const AA = (t * n * (t * t - 12) + 2 * (t * t - 4)) / 2;
  const AB = (t * t * t * n + 2 * t * t + 4 * t * n + 8) / 2;
  const AC = (t * n * (t * t + 4) + 2 * (t * t - 4)) / 2;
  const SA = Math.abs(n * (4 - 3 * t * t) - 4 * t);
  const SB = q * Math.abs(n);
  const SC = Math.abs(q * n + 4 * t);
  return { A: [AA, SA], B: [AB, SB], C: [AC, SC] };
}
// shape from closed points with eps=+1, w0x=1 (shape is w0x/eps-invariant)
function closedShape(t, n) {
  const P = closedPoints(t, n);
  const pts = [P.A, P.B, P.C].map(([A, S]) => ({ x: (A + 1) / 4, y: S / 4 }));
  return analyzePts(pts);
}

function main() {
  const mode = process.argv[2] || 'scan';
  if (mode === 'proof') {
    // Machine verification of the universal FAM-KILL proof steps over the whole
    // family parameter space (t odd, n = 4Z\{0}, m = (tn+2)/2, no primality):
    //  (I1) closed-form point identities: A_B - A_C = 4(2m-tn) [= 8 in frame],
    //       A_A - A_B = -4(2m+tn), A_A - A_C = -8tn  (brute vs closed form)
    //  (I2) each pair contributes exactly one class point; k=3 iff all Im != 0
    //  (P1) Dx=2  <=>  (tn>0 and (pi,qi)=(C,A)) or (tn<0 and (pi,qi)=(A,B));
    //       in particular Dx=2 => t >= 3 (t=1: pi=B when tn>0, qi=C when tn<0)
    //  (P2) Dx=2 => z = -t(t-2)n - 2t   (tn>0)
    //              z = (t-2)(1-t*|n|)   (tn<0)
    //  (P3) Dx=2 => Dy = 0
    //  (P4) Dx=2 => z <= -11 (sharp: equality only at t=3, n=-4)
    //  (P5) family params with n = 2 mod 4: brute class construction gives
    //       k != 3 (pair B contributes no point) — k=3 => 4 | n
    const TMAX = parseInt(process.argv[3] || '301', 10);
    const NMAX = parseInt(process.argv[4] || '2000', 10);
    const r = { mode: 'famproof', TMAX, NMAX, params: 0, i1: 0, i1fail: 0, i2: 0, i2fail: 0,
      p1: 0, p1fail: 0, p2: 0, p2fail: 0, p3: 0, p3fail: 0, p4: 0, p4fail: 0,
      dx2: 0, zSharp: [], p5: 0, p5fail: 0, p5k3: 0 };
    for (let t = 1; t <= TMAX; t += 2) {
      for (let n = -NMAX; n <= NMAX; n += 4) {
        if (n === 0) continue;
        const m = (t * n + 2) / 2;
        if (m === 0) continue;
        r.params++;
        const P = closedPoints(t, n);
        // I1: identities against direct rep computation
        const q = t * t + 4;
        const AB2 = q * m, AC2 = m * (t * t - 4) + 4 * t * n, AA2 = m * (t * t - 4) - 4 * t * n;
        r.i1++;
        if (P.B[0] - P.C[0] !== 4 * (2 * m - t * n) || AA2 - AB2 !== -4 * (2 * m + t * n) ||
            AA2 - AC2 !== -8 * t * n || P.B[0] !== AB2 || P.C[0] !== AC2 || P.A[0] !== AA2) r.i1fail++;
        // I2 + shape via brute construction (validity of the closed form)
        const reps = formReps(m, n, t, 2);
        const pts = classPointsFromReps(reps, 4, 1);
        const kExpected = (P.A[1] > 0 ? 1 : 0) + 1 + (P.C[1] > 0 ? 1 : 0);
        r.i2++;
        if (pts.length !== kExpected) r.i2fail++;
        if (kExpected !== 3) continue;
        // brute shape and closed-form shape must agree (already verified in
        // 'verify' mode on a subrange; here use the closed form directly)
        const sh = closedShape(t, n);
        // recompute pi/qi explicitly for the closed-form points
        const pts2 = [P.A, P.B, P.C].map(([A, S]) => ({ x: (A + 1) / 4, y: S / 4 }));
        const bb = pts2.map(p => p.x + p.y), aa = pts2.map(p => p.x - p.y);
        let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
        let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
        // P1
        const cfg = String('ABC'[pi]) + String('ABC'[qi]);
        const p1pred = (t * n > 0 && cfg === 'CA') || (t * n < 0 && cfg === 'AB');
        r.p1++;
        if ((sh.Dx === 2) !== p1pred) { r.p1fail++; if (r.p1fail < 4) console.log('P1FAIL', t, n, sh.Dx, cfg); }
        if (sh.Dx === 2) {
          r.dx2++;
          // P2
          const zpred = t * n > 0 ? -t * (t - 2) * n - 2 * t : (t - 2) * (1 - t * Math.abs(n));
          r.p2++; if (sh.z !== zpred) { r.p2fail++; if (r.p2fail < 4) console.log('P2FAIL', t, n, sh.z, zpred); }
          // P3
          r.p3++; if (sh.Dy !== 0) { r.p3fail++; if (r.p3fail < 4) console.log('P3FAIL', t, n, sh.Dy); }
          // P4
          r.p4++; if (!(sh.z <= -11)) { r.p4fail++; if (r.p4fail < 4) console.log('P4FAIL', t, n, sh.z); }
          if (sh.z === -11) r.zSharp.push({ t, n, m, p: m * m + n * n, q });
        }
      }
      // P5: n = 2 mod 4 family params -> brute k != 3 (sampled: |n| <= 200)
      for (let n = -200; n <= 200; n += 4) {
        const nn = n + 2; // n = 2 mod 4
        if (nn === 0) continue;
        const m = (t * nn + 2) / 2;
        if (!Number.isInteger(m) || m === 0) continue;
        r.p5++;
        const reps = formReps(m, nn, t, 2);
        const pts = classPointsFromReps(reps, 4, 1);
        const pts3 = classPointsFromReps(reps, 4, 3);
        if (pts.length === 3 || pts3.length === 3) { r.p5k3++; r.p5fail++; if (r.p5fail < 4) console.log('P5FAIL', t, nn, pts.length, pts3.length); }
      }
    }
    r.verdict = (r.i1fail === 0 && r.i2fail === 0 && r.p1fail === 0 && r.p2fail === 0 &&
      r.p3fail === 0 && r.p4fail === 0 && r.p5fail === 0)
      ? 'PASS: all proof steps verified (I1/I2/P1/P2/P3/P4/P5)'
      : 'FAIL';
    console.log(JSON.stringify(r));
    return;
  }
  if (mode === 'verify') {
    // verify closed form vs brute construction on family candidates with prime p
    let checked = 0, mism = 0;
    const t0 = Date.now();
    outer:
    for (const t of [1, 3, 5, 7, 13, 15, 17, 27, 33, 35, 37]) {
      for (let n = -200; n <= 200; n += 4) {
        if (n === 0) continue;
        const m = (t * n + 2) / 2;
        if (m === 0) continue;
        const reps = formReps(m, n, t, 2);
        for (const w0x of [1, 3]) {
          const pts = classPointsFromReps(reps, 4, w0x);
          if (pts.length !== 3) { // closed form predicts k=3 always; check
            const cs = closedShape(t, n);
            console.log('K-FAIL', t, n, w0x, pts.length);
            mism++; if (mism > 5) break outer;
            continue;
          }
          const b = analyzePts(pts);
          const c = closedShape(t, n);
          if (b.Dx !== c.Dx || b.z !== c.z || b.D !== c.D || b.Dy !== c.Dy || b.X !== c.X || b.T !== c.T) {
            console.log('SHAPE-MISMATCH', JSON.stringify({ t, n, m, w0x, brute: b, closed: c }));
            mism++; if (mism > 5) break outer;
          }
          checked++;
        }
      }
    }
    console.log(JSON.stringify({ mode: 'verify', checked, mismatches: mism }));
    return;
  }
  // scan: whole family parameter space, no primality
  const TMAX = parseInt(process.argv[3] || '301', 10);
  const NMAX = parseInt(process.argv[4] || '6000', 10);
  const res = { mode: 'famshape-scan', TMAX, NMAX, params: 0, k3: 0, dx2: 0,
    dx2nMod: {}, zHist: {}, kernelHits: [], minZ: null, maxZ: null,
    dHist: {}, dyHist: {}, dx2zFormula: { match: 0, total: 0 } };
  for (let t = 1; t <= TMAX; t += 2) {
    for (let n = -NMAX; n <= NMAX; n += 4) {
      if (n === 0) continue;
      const m = (t * n + 2) / 2;
      if (m === 0) continue;
      res.params++;
      const P = closedPoints(t, n);
      // k = 3 iff all S > 0 (S_B > 0 always since n != 0)
      const k = (P.A[1] > 0 ? 1 : 0) + 1 + (P.C[1] > 0 ? 1 : 0);
      if (k !== 3) { continue; }
      res.k3++;
      const sh = closedShape(t, n);
      if (sh.Dx !== 2) continue;
      res.dx2++;
      const nmod = Math.abs(n / 4) % 2 === 0 ? 'n/4 even' : 'n/4 odd';
      res.dx2nMod[nmod] = (res.dx2nMod[nmod] || 0) + 1;
      const zk = sh.z <= -11 ? 'z<=-11' : sh.z >= 0 ? 'z>=0' : 'z in (-11,0)';
      res.zHist[zk] = (res.zHist[zk] || 0) + 1;
      res.dyHist[sh.Dy] = (res.dyHist[sh.Dy] || 0) + 1;
      res.dHist[sh.D <= 3 ? 'D<=3' : 'D>=4'] = (res.dHist[sh.D <= 3 ? 'D<=3' : 'D>=4'] || 0) + 1;
      if (res.minZ === null || sh.z < res.minZ) res.minZ = sh.z;
      if (res.maxZ === null || sh.z > res.maxZ) res.maxZ = sh.z;
      // kernel hit: z in {-1,-2,-3}, Dy in {0,1}, D <= 3
      if ([-1, -2, -3].includes(sh.z) && [0, 1].includes(sh.Dy) && sh.D <= 3)
        res.kernelHits.push({ t, n, z: sh.z, Dy: sh.Dy, D: sh.D });
      // proven closed forms for z (see README FAM-KILL): tn>0: z=-t(t-2)n-2t,
      // tn<0: z=(t-2)(1-t|n|); and Dx=2 <=> config (C,A) [tn>0] / (A,B) [tn<0]
      const zpred = t * n > 0 ? -t * (t - 2) * n - 2 * t : (t - 2) * (1 - t * Math.abs(n));
      res.dx2zFormula.total++;
      if (sh.z === zpred) res.dx2zFormula.match++;
    }
  }
  res.verdict = res.kernelHits.length === 0 && res.dx2zFormula.match === res.dx2zFormula.total
    ? 'PASS: 0 kernel-shape hits and z closed form exact over the whole family parameter space (t<=' + TMAX + ' odd, |n|<=' + NMAX + ', n=0 mod 4)'
    : 'FAIL';
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `famshape-${TMAX}-${NMAX}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  console.log(JSON.stringify(res).slice(0, 1500));
}
main();
