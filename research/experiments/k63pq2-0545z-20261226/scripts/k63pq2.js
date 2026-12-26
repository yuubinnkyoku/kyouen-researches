// k63pq2.js - R-type (p,q = 1 mod 12) M = p*q^2 classes at q0=6: Dx=3 scan + family analysis
// Lane: K63 step 3 (after K3332 goodness, K3333 p5/p6 death). Target: kernel shape (-3,3,0)@q0=6.
// Modes:
//   scan PMAX QMAX   R-type pq^2 class scan: k distribution, Dx tally by q, all Dx=3 classes dumped
//   dump PMAX QMAX   same, but dump every k=3 class shape (X,T,Dx,Dy,z) for structure study
//   gap PMAX QMAX    for each Dx=3 class, identify the A-gap-18 pair and its (flavor, type)
//   control          positive control: M=12325 (I-type) reproduces (-4,3,0) [machine validity]
// Node.js stdlib only. Deterministic. All coordinates < 2^53 exact.
const fs = require('fs');
const path = require('path');

const OUT = path.join(__dirname, '..', 'outputs');

const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];

function isPrime(n) { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }

// canonical rep p = a^2 + b^2 with a,b >= 1 (p = 1 mod 12 prime => a,b >= 1)
function repOf(p) {
  for (let a = 1; a * a < p; a++) {
    const b2 = p - a * a, b = Math.sqrt(b2);
    if (Number.isInteger(b) && b > 0) return [a, b];
  }
  throw new Error('no rep ' + p);
}

// 3 base reps of M = p*q^2 (conjugate+unit closure by classPoints gives all 24 norm-M elems):
//   w_A = pi_bar * rho_bar^2, w_B = q * pi_bar, w_C = pi_bar * rho^2
function pq2Splits(m, n, r, s) {
  const pib = [m, -n];                    // pi = m + n i  => pi_bar = m - n i
  const rhob = [r, -s], rho = [r, s];
  const rhob2 = gmul(rhob, rhob), rho2 = gmul(rho, rho);
  const q = r * r + s * s;
  return [gmul(pib, rhob2), gmul([q, 0], pib), gmul(pib, rho2)];
}

// class points at q0=6, center (w0x/6, 0): all norm-M elems w=(A,S), S>0, S=0 mod 6, A=-w0x mod 6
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

// R-type split primes = 1 mod 12
function rtypePrimes(PMAX) {
  const out = [];
  for (let p = 13; p <= PMAX; p += 12) if (isPrime(p)) out.push(p);
  return out;
}

function scanCore(PMAX, QMAX, dumpAll) {
  const res = { mode: dumpAll ? 'dump' : 'scan', PMAX, QMAX, pairs: 0, classes: 0,
    kTally: {}, dxTally: {}, dxByQ: {}, dx3: [], k3shapes: dumpAll ? [] : undefined, kernelHit: 0 };
  const ps = rtypePrimes(PMAX), qs = rtypePrimes(QMAX);
  for (const p of ps) {
    const [m, n] = repOf(p);
    for (const q of qs) {
      if (q === p) continue;
      const [r, s] = repOf(q);
      const splits = pq2Splits(m, n, r, s);
      for (const w0x of [1, 5]) {
        res.pairs++;
        const pts = classPoints(splits, 6, w0x);
        const k = pts.length;
        res.classes++;
        res.kTally[k] = (res.kTally[k] || 0) + 1;
        if (k !== 3) continue;
        const an = analyze(pts);
        res.dxTally[an.Dx] = (res.dxTally[an.Dx] || 0) + 1;
        const qk = q + (an.Dx === 3 ? ':Dx3' : '');
        res.dxByQ[q] = res.dxByQ[q] || { k3: 0, dx3: 0 };
        res.dxByQ[q].k3++;
        const rec = { p, q, m, n, r, s, w0x, z: an.z, Dy: an.Dy, Dx: an.Dx, X: an.X, T: an.T,
          pts: pts.map(pt => [pt[0], pt[1]]) };
        if (dumpAll) res.k3shapes.push(rec);
        if (an.Dx === 3) {
          res.dxByQ[q].dx3++;
          // gap-18 pair identification: x-adjacent pair with A-gap 18
          const gaps = [];
          for (let i = 0; i < 2; i++) gaps.push(pts[i + 1][2] - pts[i][2]);
          rec.Agaps = gaps;
          res.dx3.push(rec);
          if (an.z === -3 && an.Dy === 0) res.kernelHit++;
        }
      }
    }
  }
  return res;
}

// gap-pair typing for Dx=3 classes: which rep pair realizes the A-gap 18
function modeGap(PMAX, QMAX) {
  const base = scanCore(PMAX, QMAX, false);
  const res = { mode: 'gap', PMAX, QMAX, dx3Count: base.dx3.length, typed: [] };
  for (const rec of base.dx3) {
    const { p, q, m, n, r, s, w0x } = rec;
    const splits = pq2Splits(m, n, r, s);
    // label each class point by which split (and conj/rotation) produced it
    const kx = ((6 - w0x) % 6 + 6) % 6;
    const labels = [];
    for (let si = 0; si < 3; si++) for (const baseW of [splits[si], gconj(splits[si])]) {
      let z = baseW;
      for (let u = 0; u < 4; u++) {
        const A = z[0], S = z[1];
        if (S > 0 && S % 6 === 0 && ((A % 6) + 6) % 6 === kx) labels.push({ si, conj: baseW === splits[si] ? 0 : 1, u, A, S });
        z = [-z[1], z[0]];
      }
    }
    // for each x-adjacent pair with A-gap 18, record the split indices
    const pts = classPoints(splits, 6, w0x);
    const pairTypes = [];
    for (let i = 0; i < 2; i++) {
      if (pts[i + 1][2] - pts[i][2] === 18) {
        const l1 = labels.filter(L => L.A === pts[i][2] && L.S === pts[i][3]).map(L => L.si);
        const l2 = labels.filter(L => L.A === pts[i + 1][2] && L.S === pts[i + 1][3]).map(L => L.si);
        pairTypes.push({ i, splits: [l1, l2] });
      }
    }
    res.typed.push({ p, q, m, n, r, s, w0x, z: rec.z, Dy: rec.Dy, pairTypes });
  }
  return res;
}

// positive control: M = 12325 = 5^2 * 17 * 29 (all I-type) known kernel (-4,3,0) at q0=6
function modeControl() {
  const primes = [[5, 2], [17, 1], [29, 1]].map(([p, e]) => { const [a, b] = repOf(p); return { p, e, a, b }; });
  const res = { mode: 'control', M: 12325, expect: 'k=3, (X,T,Dx,Dy,z) = (27,28,3,0,-4) at both w0x', results: [] };
  let pass = true;
  for (const w0x of [1, 5]) {
    const kx = ((6 - w0x) % 6 + 6) % 6;
    const seen = new Set(), pts = [];
    const n = primes.length, f = new Array(n).fill(0);
    for (;;) {
      let w = [1, 0];
      for (let i = 0; i < n; i++) {
        const pi = [primes[i].a, primes[i].b], pib = gconj(pi);
        for (let k = 0; k < f[i]; k++) w = gmul(w, pi);
        for (let k = 0; k < primes[i].e - f[i]; k++) w = gmul(w, pib);
      }
      for (const base of [w, gconj(w)]) {
        let z = base;
        for (let u = 0; u < 4; u++) {
          const A = z[0], S = z[1];
          if (S > 0 && S % 6 === 0 && ((A % 6) + 6) % 6 === kx) {
            const key = A + ',' + S;
            if (!seen.has(key)) { seen.add(key); pts.push([(A + w0x) / 6, S / 6]); }
          }
          z = [-z[1], z[0]];
        }
      }
      let i = n - 1; while (i >= 0 && f[i] === primes[i].e) i--;
      if (i < 0) break; f[i]++; for (let j = i + 1; j < n; j++) f[j] = 0;
    }
    pts.sort((a, b) => a[0] - b[0]);
    const an = pts.length === 3 ? analyze(pts.map(pt => [pt[0], pt[1], 0, 0])) : null;
    const ok = an && an.X === 27 && an.T === 28 && an.Dx === 3 && an.Dy === 0 && an.z === -4;
    if (!ok) pass = false;
    res.results.push({ w0x, k: pts.length, analyze: an, ok });
  }
  res.pass = pass;
  return res;
}

function main() {
  const mode = process.argv[2] || 'scan';
  const PMAX = parseInt(process.argv[3] || '20000', 10);
  const QMAX = parseInt(process.argv[4] || '2000', 10);
  const t0 = Date.now();
  let res;
  if (mode === 'scan') res = scanCore(PMAX, QMAX, false);
  else if (mode === 'dump') res = scanCore(PMAX, QMAX, true);
  else if (mode === 'gap') res = modeGap(PMAX, QMAX);
  else if (mode === 'control') res = modeControl();
  else { console.error('unknown mode'); process.exit(1); }
  res.elapsedSec = Math.round((Date.now() - t0) / 1000) / 1;
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `k63pq2-${mode}-${PMAX}-${QMAX}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 1500 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
