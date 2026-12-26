// k3form5-0730z-20261226 — enumerate k=3 classes of the three Lemma-C1 forms
// directly from the Gaussian rep structure (no M-scan), and test the 5 kernel
// shapes. Forms (q0=4, k=3, Dx=2 => M in {p^5, p^6, p*q^2} by Lemma C1):
//   p^5 : reps  pi_bar^5, p*pi_bar^3, p^2*pi_bar        (f = 0,1,2 up to conj)
//   p^6 : reps  pi_bar^6, p*pi_bar^4, p^2*pi_bar^2      (f = 0,1,2; f=3 axis)
//   p*q^2: reps pi_bar*rho_bar^2, q*pi_bar, pi_bar*rho^2
// A class point: z = A + Si with A = +-Re / +-Im of a rep (unit rotation),
// A = kx (mod 4), S = 0 (mod 4), S > 0. k must equal 3 (checked).
//
// Modes:
//   scan PMAX [QMAX] — enumerate p (<= PMAX) for p^5/p^6 and (p,q) for p*q^2
//                      (q <= QMAX), build classes, report Dx=2 classes with
//                      (z, Dy, D) and any kernel-shape hits.
//   repscan M        — for one M: dump the class points and shape (debug).
'use strict';
const fs = require('fs');
const path = require('path');
const OUT = path.resolve(__dirname, '..', 'outputs');

function isPrime(n) { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }

// Gaussian integer helpers [re, im]
const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];
const gnorm = a => a[0] * a[0] + a[1] * a[1];

// All reps (up to conjugation) of M for the given form, as Gaussian integers.
function formReps(kind, m, n, r, s) {
  const pi = [m, n], pib = gconj(pi);
  const p = m * m + n * n;
  if (kind === 'p5') {
    // f=0,1,2: pi^f * pib^(5-f) = pib^5, p*pib^3, p^2*pib
    const pib2 = gmul(pib, pib), pib3 = gmul(pib2, pib), pib5 = gmul(pib3, pib2);
    return [pib5, gmul([p, 0], pib3), gmul([p * p, 0], pib)];
  } else if (kind === 'p6') {
    const pib2 = gmul(pib, pib), pib4 = gmul(pib2, pib2), pib6 = gmul(pib4, pib2);
    return [pib6, gmul([p, 0], pib4), gmul([p * p, 0], pib2)];
  } else if (kind === 'pq2') {
    const rho = [r, s], rhob = gconj(rho);
    const q = r * r + s * s;
    const rhob2 = gmul(rhob, rhob), rho2 = gmul(rho, rho);
    return [gmul(pib, rhob2), gmul([q, 0], pib), gmul(pib, rho2)];
  }
  throw new Error('kind');
}

// Class points of (M, w0x) from reps: all unit rotations of reps and conjugates,
// keep A = kx (mod 4), S = 0 (mod 4), S > 0. Dedup by (A, S).
function classPointsFromReps(reps, q0, w0x) {
  const kx = ((q0 - w0x) % q0 + q0) % q0;
  const seen = new Set(), pts = [];
  for (const w of reps) for (const base of [w, gconj(w)]) {
    let z = base;
    for (let u = 0; u < 4; u++) {
      const A = z[0], S = z[1];
      if (S > 0 && S % q0 === 0 && ((A % q0) + q0) % q0 === kx) {
        const key = A + ',' + S;
        if (!seen.has(key)) { seen.add(key); pts.push([(A + w0x) / q0, S / q0]); }
      }
      z = [-z[1], z[0]]; // multiply by i
    }
  }
  pts.sort((x, y) => x[0] - y[0]);
  return pts;
}

function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((x, y) => y - x);
  const T = ysort[0] + ysort[1];
  const S2 = Math.max(X, T);
  const bb = xs.map((x, i) => x + ys[i]);
  const aa = xs.map((x, i) => x - ys[i]);
  const D = 2 * S2 - (Math.max(...bb) - Math.min(...aa));
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, D, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi] };
}

// enumerate pi over m^2+n^2 = p prime = 1 mod 4, m > 0, n != 0 (both signs)
function pisOf(p) {
  const out = [];
  for (let m = 1; m * m < p; m++) {
    const n2 = p - m * m;
    const n = Math.sqrt(n2);
    if (Number.isInteger(n) && n > 0) { out.push([m, n]); if (n !== m) out.push([m, -n]); }
  }
  return out;
}

const KERNEL = [
  { id: 'K42a', q0: 4, z: -2, Dy: 0 }, { id: 'K42b', q0: 4, z: -1, Dy: 0 },
  { id: 'K42c', q0: 4, z: -1, Dy: 1 }, { id: 'K42d', q0: 4, z: -3, Dy: 0 },
  { id: 'K63', q0: 6, z: -3, Dy: 0 },
];

function scanMode(PMAX, QMAX) {
  const res = { mode: 'scan', PMAX, QMAX, classes: 0, k3ok: 0, dx2: 0, dx2list: [], kernelHits: [], badk: 0 };
  const checkM = (M, reps, tag) => {
    for (const q0 of [4]) { // q0=4 forms; q0=6 handled separately below
      for (const w0x of [1, 3]) {
        const pts = classPointsFromReps(reps, q0, w0x);
        if (pts.length === 0) continue;
        res.classes++;
        if (pts.length !== 3) { res.badk++; continue; }
        res.k3ok++;
        const an = analyze(pts);
        if (an.Dx !== 2) continue;
        res.dx2++;
        const rec = { M, tag, w0x, z: an.z, Dy: an.Dy, D: an.D, pts };
        if (res.dx2list.length < 5000) res.dx2list.push(rec);
        for (const K of KERNEL) if (K.q0 === 4 && an.z === K.z && an.Dy === K.Dy && an.D <= 3) {
          res.kernelHits.push({ M, tag, w0x, shape: [an.z, an.Dx, an.Dy], D: an.D });
        }
      }
    }
  };
  // p^5 and p^6
  for (let p = 5; p <= PMAX; p += 4) {
    if (!isPrime(p)) continue;
    for (const [m, n] of pisOf(p)) {
      checkM(Math.pow(p, 5), formReps('p5', m, n), `p5:${p}=${m}^2+${n}^2`);
      checkM(Math.pow(p, 6), formReps('p6', m, n), `p6:${p}=${m}^2+${n}^2`);
    }
  }
  // p*q^2
  for (let q = 5; q <= QMAX; q += 4) {
    if (!isPrime(q)) continue;
    for (const [r, s] of pisOf(q)) {
      for (let p = 5; p <= PMAX; p += 4) {
        if (!isPrime(p) || p === q) continue;
        for (const [m, n] of pisOf(p)) {
          checkM(p * q * q, formReps('pq2', m, n, r, s), `pq2:${p}=${m}^2+${n}^2,${q}=${r}^2+${s}^2`);
        }
      }
    }
  }
  return res;
}

function main() {
  const mode = process.argv[2] || 'scan';
  const t0 = Date.now();
  let res;
  if (mode === 'scan') res = scanMode(parseInt(process.argv[3] || '300', 10), parseInt(process.argv[4] || process.argv[3] || '300', 10));
  else { console.error('unknown mode'); process.exit(1); }
  res.elapsedSec = Math.round((Date.now() - t0) / 1000);
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `form-${mode}-${process.argv[3] || ''}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 1500 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
