#!/usr/bin/env node
// famq13.js - machine verification of FAM-Q13-I (branch (i) family theorem).
// Family: q = 13 ((r,s) = (-3,-2)), w0x = 1, pib = (-a, b) with
//   a ≡ 1 (mod 4), b ≡ 0 (mod 4), a,b > 0, p = a^2 + b^2 prime, p ≠ 13.
// Claims (proved by hand in the kit README):
//   case A1 (b/2 <= a <= 3b/2): kernel, D = a + 3b/2, Dx = 3b - 2a, Dy = 0, z = -D
//   case B  (a > 3b/2):         kernel, D = 6(a - b),  Dx = 2a - 3b, Dy = 0, z = -D
//   case A2 (a < b/2):
//     5a > b: kernel,   D = (9b - 10a)/2, Dx = 3b - 2a, Dy = 0, z = -a - 3b/2
//     5a < b: endpoint, D = 7b/2,         Dx = 0,             z = 7b/2
//   Boundary equalities (2a = b, 2a = 3b, 5a = b, 12a = 5b) never occur for prime p.
// Deterministic: pure integer arithmetic, fixed iteration order, stdlib only.
const AMAX = parseInt(process.argv[2] || "400", 10);
const BMAX = parseInt(process.argv[3] || "400", 10);

function gmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function gconj(z) { return [z[0], -z[1]]; }
function isPrime(n) { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }

function classPointsFromReps(reps, q0, w0x) {
  const kx = ((q0 - w0x) % q0 + q0) % q0;
  const seen = new Set(), pts = [];
  for (let f = 0; f < reps.length; f++) for (const base of [reps[f], gconj(reps[f])]) {
    let z = base;
    for (let u = 0; u < 4; u++) {
      const A = z[0], S = z[1];
      if (S > 0 && S % q0 === 0 && ((A % q0) + q0) % q0 === kx) {
        const key = A + "," + S;
        if (!seen.has(key)) { seen.add(key); pts.push({ x: (A + w0x) / q0, y: S / q0, A, S }); }
      }
      z = [-z[1], z[0]];
    }
  }
  pts.sort((a, b) => a.x - b.x);
  return pts;
}
function analyze(pts) {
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

const res = { AMAX, BMAX, checked: 0, byCase: { A1: 0, B: 0, A2k: 0, A2e: 0 }, failures: [], boundaryHits: 0, examples: {} };
for (let a = 1; a <= AMAX; a += 2) {
  if (a % 4 !== 1) continue;
  for (let b = 4; b <= BMAX; b += 4) {
    const p = a * a + b * b;
    if (!isPrime(p) || p === 13) continue;
    // boundary equalities must never occur for prime p
    if (2 * a === b || 2 * a === 3 * b || 5 * a === b || 12 * a === 5 * b) { res.boundaryHits++; continue; }
    const pib = [-a, b], rhob = [-3, 2], rho = [-3, -2];
    const reps = [gmul(pib, gmul(rhob, rhob)), gmul([13, 0], pib), gmul(pib, gmul(rho, rho))];
    const pts = classPointsFromReps(reps, 4, 1);
    const rec = { a, b, p, M: 13 * 13 * p, k: pts.length };
    if (pts.length !== 3) { res.failures.push({ ...rec, reason: "k != 3", pts: pts.map(q => [q.A, q.S]) }); continue; }
    const an = analyze(pts);
    let exp, cs;
    if (2 * a >= b && 2 * a <= 3 * b) { cs = "A1"; exp = { side: "kernel", D: a + 3 * b / 2, Dx: 3 * b - 2 * a, Dy: 0, z: -(a + 3 * b / 2) }; }
    else if (2 * a > 3 * b) { cs = "B"; exp = { side: "kernel", D: 6 * (a - b), Dx: 2 * a - 3 * b, Dy: 0, z: -6 * (a - b) }; }
    else { // 2a < b
      if (5 * a > b) { cs = "A2k"; exp = { side: "kernel", D: (9 * b - 10 * a) / 2, Dx: 3 * b - 2 * a, Dy: 0, z: -a - 3 * b / 2 }; }
      else { cs = "A2e"; exp = { side: "endpoint", D: 7 * b / 2, Dx: 0, z: 7 * b / 2 }; }
    }
    const side = an.Dx > 0 ? "kernel" : "endpoint";
    const bad = [];
    if (side !== exp.side) bad.push("side " + side + " != " + exp.side);
    if (an.D !== exp.D) bad.push("D " + an.D + " != " + exp.D);
    if (an.Dx !== exp.Dx) bad.push("Dx " + an.Dx + " != " + exp.Dx);
    if (exp.Dy !== undefined && an.Dy !== exp.Dy) bad.push("Dy " + an.Dy + " != " + exp.Dy);
    if (exp.z !== undefined && an.z !== exp.z) bad.push("z " + an.z + " != " + exp.z);
    // norm-form check: every point satisfies (4x - 1)^2 + (4y)^2 = M
    for (const q of pts) if ((q.A * q.A + q.S * q.S) !== 13 * 13 * p) bad.push("norm-form fail at (" + q.A + "," + q.S + ")");
    res.checked++;
    res.byCase[cs]++;
    if (bad.length) res.failures.push({ ...rec, case: cs, got: an, exp, bad });
    if (!res.examples[cs]) res.examples[cs] = { a, b, p, M: 13 * 13 * p, D: an.D, Dx: an.Dx, Dy: an.Dy, z: an.z, pts: pts.map(q => [q.x, q.y]) };
  }
}
res.verdict = res.failures.length === 0 && res.boundaryHits === 0
  ? "FAM-Q13-I: ALL " + res.checked + " checks PASS (A1 " + res.byCase.A1 + ", B " + res.byCase.B + ", A2k " + res.byCase.A2k + ", A2e " + res.byCase.A2e + "), 0 boundary hits"
  : "FAIL: " + res.failures.length + " failures, " + res.boundaryHits + " boundary hits";
console.log(JSON.stringify(res, null, 1));
