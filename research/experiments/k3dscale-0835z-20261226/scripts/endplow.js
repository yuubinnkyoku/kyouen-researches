#!/usr/bin/env node
// endplow.js - endpoint-side (Dx <= 0) low-D census at q0 = 4, k = 3.
// Scans all-split M types: p^5, p^6 (p <= PMAX), p*q^2, p^2*q (|m|,|n|,|r|,|s| <= B).
// Tally of endpoint classes with D <= DMAX, with full (z, Dx, Dy) forms and witnesses.
// Deterministic: pure integer arithmetic, fixed iteration order.
const PMAX = parseInt(process.argv[2] || "400", 10);
const B = parseInt(process.argv[3] || "24", 10);
const DMAX = parseInt(process.argv[4] || "6", 10);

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

const res = { PMAX, B, DMAX, k3: 0, endpoint: 0, low: [], lowByForm: {}, lowByD: {}, lowByPQ: {}, lowCapPerD: 8, minEndpointD: null };
const consider = (type, pts, meta) => {
  if (pts.length !== 3) return;
  res.k3++;
  const an = analyze(pts);
  if (an.Dx > 0) return; // kernel side excluded
  res.endpoint++;
  if (res.minEndpointD === null || an.D < res.minEndpointD) res.minEndpointD = an.D;
  if (an.D > DMAX) return;
  const rec = { type, ...meta, D: an.D, Dx: an.Dx, Dy: an.Dy, z: an.z, X: an.X, T: an.T, pts: pts.map(p => [p.x, p.y]) };
  const pq = type + ":" + meta.p + "x" + (meta.q || "");
  res.lowByPQ[pq] = (res.lowByPQ[pq] || 0) + 1;
  const nD = res.lowByD[an.D] || 0;
  if (nD < res.lowCapPerD) res.low.push(rec);
  const form = "(" + an.z + "," + an.Dx + "," + an.Dy + ")";
  res.lowByForm[form] = (res.lowByForm[form] || 0) + 1;
  res.lowByD[an.D] = nD + 1;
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
      consider("pq2", classPointsFromReps([gmul(pib, rb2), gmul([q, 0], pib), gmul(pib, r2)], 4, w0x), { p, q, m, n, r, s, w0x });
      consider("p2q", classPointsFromReps([gmul(gmul(pib, pib), rhob), gmul([p, 0], rhob), gmul(gmul(pib, pib), rho)], 4, w0x), { p, q, m, n, r, s, w0x });
    }
  }
}
const nLow = Object.values(res.lowByD).reduce((a, b) => a + b, 0);
res.verdict = "endpoint min D = " + res.minEndpointD + " over " + res.endpoint + " endpoint classes (k3 total " + res.k3 + "); D <= " + res.DMAX + ": " + nLow + " classes (low array capped at " + res.lowCapPerD + " per D)";
console.log(JSON.stringify(res, null, 1));
