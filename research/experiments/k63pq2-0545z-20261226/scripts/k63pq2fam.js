// k63pq2fam.js - family-restricted scans for R-type pq^2 gap-18 classes at q0=6 (K63 step 3)
// Theory (hand-derived, this kit): a gap-18 point pair (x-gap 3) in an R-type p*q^2 k=3 class
// forces (canonical params: m odd, n even, r even, s odd) one of the v2=1 forms
//   F1 = 2s(ms+nr)  [(A,B) diff],  F2 = 2s(nr-ms)  [(B,C) diff],  F3 = 2m(r^2-s^2)  [(A,C) sum]
// to equal +-18. F3 is fully dead (divisor analysis). F1/F2 => s | 9.
//   s = +-1: dead (Re w_B = qm = 3 mod 6 => w_B point cannot exist => k != 3).
//   s = +-3: q = r^2+9, r = +-2 mod 6, 6 | n, m = nr/3 - eps, x-gaps {3, 2nr-3eps} (closed form).
//   s = +-9: q = r^2+81, r = +-2 mod 6, 6 | n, m = (nr - delta)/9, 9 | nr - delta.
// Modes:
//   s3 KMAX RMAX   scan the s=3 family: n = 6k, m = nr/3 - eps, p prime 1 mod 12; shapes
//   s9 KMAX RMAX   scan the s=9 family
//   verify PMAX QMAX  general scan cross-check: every x-gap-3 class must lie in the families
// Node.js stdlib only. Deterministic. Coordinates < 2^53.
const fs = require('fs');
const path = require('path');
const OUT = path.join(__dirname, '..', 'outputs');

const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];
// deterministic Miller-Rabin for n < 3.3e14 (bases 2,3,5,7,11,13,17 suffice < 3.4e14)
function isPrime(n) {
  if (n < 2) return false;
  for (const sp of [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]) if (n % sp === 0) return n === sp;
  let d = n - 1, r = 0;
  while (d % 2 === 0) { d /= 2; r++; }
  for (const a of [2, 3, 5, 7, 11, 13, 17]) {
    let x = 1n, bn = BigInt(a), dn = BigInt(d), nn = BigInt(n);
    let e = dn;
    while (e > 0n) { if (e & 1n) x = x * bn % nn; bn = bn * bn % nn; e >>= 1n; }
    if (x === 1n || x === BigInt(n - 1)) continue;
    let ok = false;
    for (let i = 0; i < r - 1; i++) { x = x * x % BigInt(n); if (x === BigInt(n - 1)) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function isPrimeT(n) { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }
function repOf(p) { for (let a = 1; a * a < p; a++) { const b2 = p - a * a, b = Math.sqrt(b2); if (Number.isInteger(b) && b > 0) return [a, b]; } throw new Error('no rep ' + p); }

function pq2Splits(m, n, r, s) {
  const pib = [m, -n], rhob = [r, -s], rho = [r, s];
  return [gmul(pib, gmul(rhob, rhob)), gmul([r * r + s * s, 0], pib), gmul(pib, gmul(rho, rho))];
}
function classPoints(splits, q0, w0x) {
  const kx = ((q0 - w0x) % q0 + q0) % q0;
  const seen = new Set(), pts = [];
  for (const w of splits) for (const base of [w, gconj(w)]) {
    let z = base;
    for (let u = 0; u < 4; u++) {
      const A = z[0], S = z[1];
      if (S > 0 && S % q0 === 0 && ((A % q0) + q0) % q0 === kx) {
        const key = A + ',' + S;
        if (!seen.has(key)) { seen.add(key); pts.push([(A + w0x) / q0, S / q0, A, S]); }
      }
      z = [-z[1], z[0]];
    }
  }
  pts.sort((a, b) => a[0] - b[0]);
  return pts;
}
function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const bb = xs.map((x, i) => x + ys[i]);
  const aa = xs.map((x, i) => x - ys[i]);
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi], pi, qi };
}

// canonical params from (p, q): make m odd (pi -> i*conj(pi) swaps), s odd (rho -> i*conj(rho) swaps)
function canonParams(p, q) {
  let [m, n] = repOf(p);
  if (m % 2 === 0) { const t = m; m = n; n = t; }   // m odd, n even
  let [r, s] = repOf(q);
  if (s % 2 === 0) { const t = r; r = s; s = t; }   // r even, s odd
  return { m, n: Math.abs(n), r: Math.abs(r), s: Math.abs(s) };
}

function famScan(sVal, KMAX, RMAX) {
  const res = { mode: sVal === 3 ? 's3' : 's9', s: sVal, KMAX, RMAX, classes: 0, k3: 0, gap3: 0,
    dx3: [], kernel: [], shapes: [], k0: 0, kOther: 0, primePairs: 0 };
  for (let r = 2; r <= RMAX; r += 2) {
    if (r % 3 === 0) continue;                       // r = +-2 mod 6
    const q = r * r + sVal * sVal;
    if (q % 12 !== 1 || !isPrime(q)) continue;
    res.primePairs++;
    for (let k = 1; k <= KMAX; k++) {
      const n = 6 * k;
      // both eps/delta branches; do NOT skip k when one branch fails (coverage bug fixed 2026-12-26)
      for (const mm of (sVal === 3 ? [(n * r) / 3 - 1, (n * r) / 3 + 1] : [(n * r - 1) / 9, (n * r + 1) / 9])) {
        if (!Number.isInteger(mm)) continue;
        const pp = mm * mm + n * n;
        if (pp % 12 !== 1 || !isPrime(pp)) continue;
        res.classes++;
        for (const w0x of [1, 5]) {
          const splits = pq2Splits(mm, n, r, sVal);
          const pts = classPoints(splits, 6, w0x);
          if (pts.length === 0) { res.k0++; continue; }
          if (pts.length !== 3) { res.kOther++; continue; }
          res.k3++;
          const an = analyze(pts);
          const xs = pts.map(pt => pt[0]);
          const g = [xs[1] - xs[0], xs[2] - xs[1]];
          const rec = { p: pp, q, m: mm, n, r, s: sVal, w0x, gaps: g, ...an };
          if (res.shapes.length < 4000) res.shapes.push(rec);
          if (g.includes(3)) res.gap3++;
          if (an.Dx === 3) { res.dx3.push(rec); if (an.z === -3 && an.Dy === 0) res.kernel.push(rec); }
        }
      }
    }
  }
  res.dx3Count = res.dx3.length;
  res.kernelCount = res.kernel.length;
  return res;
}

// general-scan cross-check: all x-gap-3 classes must satisfy the family parametrization
function modeVerify(PMAX, QMAX) {
  const res = { mode: 'verify', PMAX, QMAX, gap3Classes: [], inFamily: 0, outFamily: [] };
  const ps = []; for (let p = 13; p <= PMAX; p += 12) if (isPrime(p)) ps.push(p);
  const qs = []; for (let q = 13; q <= QMAX; q += 12) if (isPrime(q)) qs.push(q);
  for (const p of ps) {
    const [m0, n0] = repOf(p);
    for (const q of qs) {
      if (q === p) continue;
      const [r0, s0] = repOf(q);
      const splits = pq2Splits(m0, n0, r0, s0);
      for (const w0x of [1, 5]) {
        const pts = classPoints(splits, 6, w0x);
        if (pts.length !== 3) continue;
        const xs = pts.map(pt => pt[0]);
        if (xs[1] - xs[0] !== 3 && xs[2] - xs[1] !== 3) continue;
        const an = analyze(pts);
        const cp = canonParams(p, q);
        // family check: s in {3,9}, q = r^2+s^2, 6|n, and m matches nr/3 -+1 or (nr -+ 1)/9
        let fam = null;
        if (cp.s === 3 && cp.r % 3 !== 0 && cp.n % 6 === 0) {
          if (cp.m === (cp.n * cp.r) / 3 - 1 || cp.m === (cp.n * cp.r) / 3 + 1) fam = 's3';
        }
        if (cp.s === 9 && cp.r % 3 !== 0 && cp.n % 6 === 0) {
          if ((cp.n * cp.r - cp.m) % 9 === 0 || (cp.n * cp.r + cp.m) % 9 === 0) fam = 's9';
        }
        const rec = { p, q, canon: cp, w0x, gaps: [xs[1] - xs[0], xs[2] - xs[1]], ...an, fam };
        res.gap3Classes.push(rec);
        if (fam) res.inFamily++; else res.outFamily.push(rec);
      }
    }
  }
  return res;
}

function main() {
  const mode = process.argv[2] || 's3';
  const A1 = parseInt(process.argv[3] || '2000', 10);
  const A2 = parseInt(process.argv[4] || '500', 10);
  const t0 = Date.now();
  let res;
  if (mode === 's3') res = famScan(3, A1, A2);
  else if (mode === 's9') res = famScan(9, A1, A2);
  else if (mode === 'verify') res = modeVerify(A1, A2);
  else { console.error('unknown mode'); process.exit(1); }
  res.elapsedSec = Math.round((Date.now() - t0) / 1000) / 1;
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `k63pq2fam-${mode}-${A1}-${A2}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 1500 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
