#!/usr/bin/env node
// d6sharp.js - sharpness scan for KERNEL-Q4-D6 (K3405): does D = 6 occur
// for a q0 = 4 kernel-side (Dx > 0) k = 3 class?
// Scans all-split M types: p^5, p^6 (p <= PMAX), p*q^2, p^2*q (|m|,|n|,|r|,|s| <= B).
// Tally of D over kernel-side k=3 classes; witnesses for the minimum.
// Deterministic: pure integer arithmetic, fixed iteration order.
const PMAX = parseInt(process.argv[2] || "400", 10);
const B = parseInt(process.argv[3] || "24", 10);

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
  return { X, T, D, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]) };
}

const res = { PMAX, B, types: {}, kernelMinD: null, kernelWitnesses: [], endpointMinD: null, endpointWitnesses: [], k3: 0, kernel: 0, endpoint: 0, dxHist: {}, dxMinD: {}, dHist: {} };
const consider = (type, pts, meta) => {
  if (pts.length !== 3) return;
  res.k3++;
  const an = analyze(pts);
  const rec = { type, ...meta, D: an.D, Dx: an.Dx, Dy: an.Dy, X: an.X, T: an.T, pts: pts.map(p => [p.x, p.y]) };
  if (an.Dx > 0) {
    res.kernel++;
    if (res.kernelMinD === null || an.D < res.kernelMinD) {
      res.kernelMinD = an.D;
      res.kernelWitnesses = [rec];
    } else if (an.D === res.kernelMinD && res.kernelWitnesses.length < 8) {
      res.kernelWitnesses.push(rec);
    }
  } else {
    res.endpoint++;
    if (res.endpointMinD === null || an.D < res.endpointMinD) {
      res.endpointMinD = an.D;
      res.endpointWitnesses = [rec];
    } else if (an.D === res.endpointMinD && res.endpointWitnesses.length < 8) {
      res.endpointWitnesses.push(rec);
    }
  }
  res.types[type] = (res.types[type] || 0) + 1;
  if (an.Dx > 0) {
    res.dxHist[an.Dx] = (res.dxHist[an.Dx] || 0) + 1;
    if (res.dxMinD[an.Dx] === undefined || an.D < res.dxMinD[an.Dx]) res.dxMinD[an.Dx] = an.D;
    res.dHist[an.D] = (res.dHist[an.D] || 0) + 1;
  }
};

// p^5 / p^6
for (let a = 1; a * a <= PMAX; a++) for (let b = 1; a * a + b * b <= PMAX; b++) {
  const p = a * a + b * b;
  if (!isPrime(p) || p % 4 !== 1) continue;
  const m = (a % 2 === 1) ? a : b, n = (a % 2 === 1) ? b : a;
  if (m % 2 !== 1) continue;
  const pib = [m, -n];
  const b2 = gmul(pib, pib), b3 = gmul(b2, pib), b4 = gmul(b2, b2), b5 = gmul(b3, b2), b6 = gmul(b4, b2);
  for (const w0x of [1, 3]) {
    consider("p5", classPointsFromReps([b5, gmul([p, 0], b3), gmul([p * p, 0], pib)], 4, w0x), { p, m, n, w0x });
    consider("p6", classPointsFromReps([b6, gmul([p, 0], b4), gmul([p * p, 0], b2)], 4, w0x), { p, m, n, w0x });
  }
}
// p*q^2 and p^2*q
for (let m = -B; m <= B; m++) for (let n = -B; n <= B; n++) {
  const p = m * m + n * n;
  if (p < 5 || !isPrime(p) || p % 4 !== 1) continue;
  for (let r = -B; r <= B; r++) for (let s = -B; s <= B; s++) {
    const q = r * r + s * s;
    if (q < 5 || !isPrime(q) || q % 4 !== 1 || q === p) continue;
    const pib = [m, -n], rhob = [r, -s], rho = [r, s];
    const rb2 = gmul(rhob, rhob), r2 = gmul(rho, rho);
    for (const w0x of [1, 3]) {
      // p*q^2: reps pi_bar*rho_bar^2, q*pi_bar, pi_bar*rho^2
      consider("pq2", classPointsFromReps([gmul(pib, rb2), gmul([q, 0], pib), gmul(pib, r2)], 4, w0x), { p, q, m, n, r, s, w0x });
      // p^2*q: reps pi_bar^2*rho_bar, p*rho_bar, pi_bar^2*rho
      consider("p2q", classPointsFromReps([gmul(gmul(pib, pib), rhob), gmul([p, 0], rhob), gmul(gmul(pib, pib), rho)], 4, w0x), { p, q, m, n, r, s, w0x });
    }
  }
}
res.verdict = "kernel-side min D = " + res.kernelMinD + " over " + res.kernel + " kernel classes (k3 total " + res.k3 + ")";
console.log(JSON.stringify(res, null, 1));
