// k63kill.js - q0=6 gap-18 pair-equation kill for p^5/p^6 classes (K63 lane, step 2)
// The 24 gap-18 pair equations (same factorizations as the q0=4 P56-DEATH kit,
// machine-verified there with 4032 checks) with RHS +-18 instead of +-8.
// Modes:
//   kill        complete divisor-bound enumeration of all 24 equations vs +-18
//   brute [B]   direct |F| = 18 search over |m|,|n| <= B (cross-check)
//   scan [PMAX]  q0=6 class scan for p^5/p^6: count k and Dx=3 classes
// Node.js stdlib only. Deterministic.
const fs = require('fs');
const path = require('path');

const OUT = path.join(__dirname, '..', 'outputs63');

const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];
function formReps(kind, m, n) {
  const pib = [m, -n], p = m * m + n * n;
  const pib2 = gmul(pib, pib), pib3 = gmul(pib2, pib);
  if (kind === 'p5') { const pib5 = gmul(pib3, pib2); return [pib5, gmul([p, 0], pib3), gmul([p * p, 0], pib)]; }
  const pib4 = gmul(pib2, pib2), pib6 = gmul(pib4, pib2);
  return [pib6, gmul([p, 0], pib4), gmul([p * p, 0], pib2)];
}
function sq(x) { return x * x; }
const FORMULAS = [
  { form: 'p5', pair: [0, 1], flavor: 're', type: 'diff', id: 'p5-re-d01', F: (m, n) => -8 * m * n * n * (m * m - n * n), note: 'Re(w0)-Re(w1) = -8 m n^2 (m^2-n^2)' },
  { form: 'p5', pair: [0, 2], flavor: 're', type: 'diff', id: 'p5-re-d02', F: (m, n) => -4 * m * n * n * (3 * m * m - n * n), note: 'Re(w0)-Re(w2) = -4 m n^2 (3m^2-n^2)' },
  { form: 'p5', pair: [1, 2], flavor: 're', type: 'diff', id: 'p5-re-d12', F: (m, n) => -4 * (m * m + n * n) * m * n * n, note: 'Re(w1)-Re(w2) = -4 p m n^2' },
  { form: 'p5', pair: [0, 1], flavor: 're', type: 'sum', id: 'p5-re-s01', F: (m, n) => 2 * m * (m * m * m * m - 6 * m * m * n * n + n * n * n * n), note: 'Re(w0)+Re(w1) = 2 m (m^4-6m^2n^2+n^4)' },
  { form: 'p5', pair: [0, 2], flavor: 're', type: 'sum', id: 'p5-re-s02', F: (m, n) => 2 * m * (m * m - n * n) * (m * m - 3 * n * n), note: 'Re(w0)+Re(w2) = 2 m (m^2-n^2)(m^2-3n^2)' },
  { form: 'p5', pair: [1, 2], flavor: 're', type: 'sum', id: 'p5-re-s12', F: (m, n) => 2 * (m * m + n * n) * m * (m * m - n * n), note: 'Re(w1)+Re(w2) = 2 p m (m^2-n^2)' },
  { form: 'p5', pair: [0, 1], flavor: 'im', type: 'diff', id: 'p5-im-d01', F: (m, n) => -2 * n * (m * m * m * m - 6 * m * m * n * n + n * n * n * n), note: 'Im(w0)-Im(w1) = -2 n (m^4-6m^2n^2+n^4)' },
  { form: 'p5', pair: [0, 2], flavor: 'im', type: 'diff', id: 'p5-im-d02', F: (m, n) => -4 * m * m * n * (m * m - 3 * n * n), note: 'Im(w0)-Im(w2) = -4 m^2 n (m^2-3n^2)' },
  { form: 'p5', pair: [1, 2], flavor: 'im', type: 'diff', id: 'p5-im-d12', F: (m, n) => -2 * (m * m + n * n) * n * (m * m - n * n), note: 'Im(w1)-Im(w2) = -2 p n (m^2-n^2)' },
  { form: 'p5', pair: [0, 1], flavor: 'im', type: 'sum', id: 'p5-im-s01', F: (m, n) => -8 * m * m * n * (m * m - n * n), note: 'Im(w0)+Im(w1) = -8 m^2 n (m^2-n^2)' },
  { form: 'p5', pair: [0, 2], flavor: 'im', type: 'sum', id: 'p5-im-s02', F: (m, n) => -2 * n * (m * m - n * n) * (3 * m * m - n * n), note: 'Im(w0)+Im(w2) = -2 n (m^2-n^2)(3m^2-n^2)' },
  { form: 'p5', pair: [1, 2], flavor: 'im', type: 'sum', id: 'p5-im-s12', F: (m, n) => -4 * (m * m + n * n) * m * m * n, note: 'Im(w1)+Im(w2) = -4 p m^2 n' },
  { form: 'p6', pair: [0, 1], flavor: 're', type: 'diff', id: 'p6-re-d01', F: (m, n) => -2 * n * n * (5 * sq(sq(m)) - 10 * m * m * n * n + sq(sq(n))), note: 'Re(w0)-Re(w1) = -2 n^2 (5m^4-10m^2n^2+n^4)' },
  { form: 'p6', pair: [0, 2], flavor: 're', type: 'diff', id: 'p6-re-d02', F: (m, n) => -16 * m * m * n * n * (m * m - n * n), note: 'Re(w0)-Re(w2) = -16 m^2 n^2 (m^2-n^2)' },
  { form: 'p6', pair: [1, 2], flavor: 're', type: 'diff', id: 'p6-re-d12', F: (m, n) => -2 * (m * m + n * n) * n * n * (3 * m * m - n * n), note: 'Re(w1)-Re(w2) = -2 p n^2 (3m^2-n^2)' },
  { form: 'p6', pair: [0, 1], flavor: 're', type: 'sum', id: 'p6-re-s01', F: (m, n) => -2 * m * m * (m * m * m * m - 10 * m * m * n * n + 5 * n * n * n * n), note: 'Re(w0)+Re(w1) = -2 m^2 (m^4-10m^2n^2+5n^4)' },
  { form: 'p6', pair: [0, 2], flavor: 're', type: 'sum', id: 'p6-re-s02', F: (m, n) => -2 * (m * m - n * n) * (m * m * m * m - 6 * m * m * n * n + n * n * n * n), note: 'Re(w0)+Re(w2) = -2 (m^2-n^2)(m^4-6m^2n^2+n^4)' },
  { form: 'p6', pair: [1, 2], flavor: 're', type: 'sum', id: 'p6-re-s12', F: (m, n) => -2 * (m * m + n * n) * m * m * (m * m - 3 * n * n), note: 'Re(w1)+Re(w2) = -2 p m^2 (m^2-3n^2)' },
  { form: 'p6', pair: [0, 1], flavor: 'im', type: 'diff', id: 'p6-im-d01', F: (m, n) => -2 * m * n * (m * m * m * m - 10 * m * m * n * n + 5 * n * n * n * n), note: 'Im(w0)-Im(w1) = -2 m n (m^4-10m^2n^2+5n^4)' },
  { form: 'p6', pair: [0, 2], flavor: 'im', type: 'diff', id: 'p6-im-d02', F: (m, n) => -4 * m * n * (m * m * m * m - 6 * m * m * n * n + n * n * n * n), note: 'Im(w0)-Im(w2) = -4 m n (m^4-6m^2n^2+n^4)' },
  { form: 'p6', pair: [1, 2], flavor: 'im', type: 'diff', id: 'p6-im-d12', F: (m, n) => -2 * (m * m + n * n) * m * n * (n * n - 3 * m * m), note: 'Im(w1)-Im(w2) = -2 p m n (n^2-3m^2)' },
  { form: 'p6', pair: [0, 1], flavor: 'im', type: 'sum', id: 'p6-im-s01', F: (m, n) => -2 * m * n * (5 * m * m * m * m - 10 * m * m * n * n + n * n * n * n), note: 'Im(w0)+Im(w1) = -2 m n (5m^4-10m^2n^2+n^4)' },
  { form: 'p6', pair: [0, 2], flavor: 'im', type: 'sum', id: 'p6-im-s02', F: (m, n) => -8 * m * n * (m * m - n * n) * (m * m - n * n), note: 'Im(w0)+Im(w2) = -8 m n (m^2-n^2)^2' },
  { form: 'p6', pair: [1, 2], flavor: 'im', type: 'sum', id: 'p6-im-s12', F: (m, n) => -2 * (m * m + n * n) * m * n * (n * n - 3 * m * m), note: 'Im(w1)+Im(w2) = -2 p m n (n^2-3m^2)' },
];

function divisors(k) {
  k = Math.abs(k);
  const out = [];
  for (let d = 1; d <= k; d++) if (k % d === 0) out.push(d, -d);
  return out;
}
// solve a*u^4 + b*u^2 + c = 0 over integers: u^2 | c (u^2(a u^2 + b) = -c), complete
function solveBiquadratic(a, b, c) {
  const sols = [];
  if (c === 0) return sols; // callers guarantee c != 0 (else product = 0 != target)
  for (const u2 of divisors(c)) {
    if (u2 < 0) continue;
    const u = Math.round(Math.sqrt(u2));
    if (u < 0 || u * u !== u2) continue;
    if (a * u2 * u2 + b * u2 + c === 0) sols.push(u, -u);
  }
  return [...new Set(sols)];
}
// all (m,n) with m^2-n^2 = d (d != 0), via (m-n)(m+n) = d, complete
function solveDiffSquares(d) {
  const sols = [];
  for (const a of divisors(d)) {
    const b = d / a;
    if (((a + b) % 2 + 2) % 2 !== 0) continue;
    sols.push([(a + b) / 2, (b - a) / 2]);
  }
  return sols;
}

// ---- complete enumeration of F(m,n) = +-18 for each of the 24 equations ----
function solveEquation(id) {
  const sols = new Set();
  const key = (m, n) => m + ',' + n;
  const add = (m, n) => { if (Number.isInteger(m) && Number.isInteger(n)) sols.add(key(m, n)); };
  switch (id) {
    // dead by 2-adic valuation (even LHS = odd RHS after removing the forced factor 2)
    case 'p5-re-d01': case 'p5-re-d02': case 'p5-re-d12':
    case 'p5-im-d02': case 'p5-im-s01': case 'p5-im-s12':
    case 'p6-re-d02': case 'p6-im-d02': case 'p6-im-s02':
      break;
    // dead by p >= 5 > 9/2 (|small factor| = 9/p < 2 forces 0 or +-1, both impossible for primes)
    case 'p5-re-s12': case 'p5-im-d12': case 'p6-re-d12': case 'p6-re-s12': case 'p6-im-d12': case 'p6-im-s12':
      break;
    // enumerable: 2*L*Q = +-18 => L*Q = +-9
    case 'p5-re-s01': // m*(m^4-6m^2n^2+n^4) = +-9 => m | 9
      for (const m of divisors(9)) {
        if (m === 0) continue;
        for (const c of [9 / m, -9 / m]) {
          if (!Number.isInteger(c)) continue;
          for (const n of solveBiquadratic(1, -6 * m * m, m * m * m * m - c)) add(m, n);
        }
      }
      break;
    case 'p5-re-s02': // m*(m^2-n^2)*(m^2-3n^2) = +-9 => m | 9 and (m^2-n^2) | 9
      for (const m of divisors(9)) {
        if (m === 0) continue;
        for (const d1 of divisors(9)) {
          for (const [mm, nn] of solveDiffSquares(d1)) {
            if (mm !== m && mm !== -m) continue;
            const M2 = mm * mm, N2 = nn * nn;
            if (mm * (M2 - N2) * (M2 - 3 * N2) === 9 || mm * (M2 - N2) * (M2 - 3 * N2) === -9) add(mm, nn);
          }
        }
      }
      break;
    case 'p5-im-d01': // n*(m^4-6m^2n^2+n^4) = +-9 => n | 9
      for (const n of divisors(9)) {
        if (n === 0) continue;
        for (const c of [9 / n, -9 / n]) {
          if (!Number.isInteger(c)) continue;
          for (const m of solveBiquadratic(1, -6 * n * n, n * n * n * n - c)) add(m, n);
        }
      }
      break;
    case 'p5-im-s02': // n*(m^2-n^2)*(3m^2-n^2) = +-9 => n | 9, (m^2-n^2) | 9
      for (const n of divisors(9)) {
        if (n === 0) continue;
        for (const d1 of divisors(9)) {
          for (const [m, nn] of solveDiffSquares(d1)) {
            if (nn !== n && nn !== -n) continue;
            const M2 = m * m, N2 = nn * nn;
            if (n * (M2 - N2) * (3 * M2 - N2) === 9 || n * (M2 - N2) * (3 * M2 - N2) === -9) add(m, nn);
          }
        }
      }
      break;
    case 'p6-re-d01': // n^2*(5m^4-10m^2n^2+n^4) = +-9 => n^2 | 9
      for (const n of [1, -1, 3, -3]) {
        const n2 = n * n;
        for (const c of [9 / n2, -9 / n2]) {
          for (const m of solveBiquadratic(5, -10 * n2, n2 * n2 - c)) add(m, n);
        }
      }
      break;
    case 'p6-re-s01': // m^2*(m^4-10m^2n^2+5n^4) = +-9 => m^2 | 9
      for (const m of [1, -1, 3, -3]) {
        const m2 = m * m;
        for (const c of [9 / m2, -9 / m2]) {
          for (const n of solveBiquadratic(5, -10 * m2, m2 * m2 - c)) add(m, n);
        }
      }
      break;
    case 'p6-re-s02': // (m^2-n^2)*(m^4-6m^2n^2+n^4) = +-9 => (m^2-n^2) | 9
      for (const d of divisors(9)) {
        for (const [m, n] of solveDiffSquares(d)) {
          const m2 = m * m, n2 = n * n;
          if ((m2 - n2) * (m2 * m2 - 6 * m2 * n2 + n2 * n2) === 9 || (m2 - n2) * (m2 * m2 - 6 * m2 * n2 + n2 * n2) === -9) add(m, n);
        }
      }
      break;
    case 'p6-im-d01': // m*n*(m^4-10m^2n^2+5n^4) = +-9 => m|9, n|9
    case 'p6-im-s01': { // m*n*(5m^4-10m^2n^2+n^4) = +-9 => m|9, n|9
      const isS = id === 'p6-im-s01';
      for (const m of divisors(9)) {
        if (m === 0) continue;
        for (const n of divisors(9)) {
          if (n === 0 || Math.abs(m * n) > 9) continue;
          const m2 = m * m, n2 = n * n;
          const val = isS ? m * n * (5 * m2 * m2 - 10 * m2 * n2 + n2 * n2) : m * n * (m2 * m2 - 10 * m2 * n2 + 5 * n2 * n2);
          if (val === 9 || val === -9) add(m, n);
        }
      }
      break;
    }
    default: throw new Error('unknown ' + id);
  }
  return [...sols].map(s => s.split(',').map(Number));
}

function modeKill() {
  const res = { mode: 'kill', target: 18, equations: [] };
  let primeSolutions = 0;
  for (const F of FORMULAS) {
    const sols = solveEquation(F.id);
    let bad = [];
    const classified = sols.map(([m, n]) => {
      const val = F.F(m, n);
      if (Math.abs(val) !== 18) { bad.push([m, n, val]); return null; }
      const p = m * m + n * n;
      const cls = (m === 0 || n === 0) ? 'zero-coordinate' : (p === 2 ? 'p2-degenerate' : (p === 9 || p === 18 ? 'p3-degenerate' : 'PRIME-CANDIDATE'));
      if (cls === 'PRIME-CANDIDATE') primeSolutions++;
      return { m, n, p, cls };
    }).filter(Boolean);
    res.equations.push({ id: F.id, note: F.note, solutions: classified, badVerification: bad });
  }
  res.primeCandidateSolutions = primeSolutions;
  res.verdict = primeSolutions === 0 ? 'ALL-DEAD (only small degeneracies / zero-coordinate)' : 'LIVE SOLUTIONS FOUND';
  return res;
}

function modeBrute(B) {
  const res = { mode: 'brute', B, hits: [] };
  for (let m = -B; m <= B; m++) for (let n = -B; n <= B; n++) {
    if (m === 0 && n === 0) continue;
    for (const F of FORMULAS) {
      if (Math.abs(F.F(m, n)) === 18) {
        const p = m * m + n * n;
        res.hits.push({ id: F.id, m, n, p, kind: (p % 4 === 1 && p >= 5 && isPrime(p)) ? 'PRIME' : 'deg' });
      }
    }
  }
  res.hitCount = res.hits.length;
  return res;
}

function isPrime(n) { for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return n >= 2; }

// q0=6 class points from reps (all unit rotations, both conjugates)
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
      z = [-z[1], z[0]];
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
  const bb = xs.map((x, i) => x + ys[i]);
  const aa = xs.map((x, i) => x - ys[i]);
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi] };
}
function modeScan(PMAX) {
  const res = { mode: 'scan', PMAX, classes: 0, k3: 0, k0: 0, k0_by_kind: { p5: 0, p6: 0 }, dx3: 0, dx3list: [], badk: 0 };
  for (let p = 5; p <= PMAX; p += 4) {
    if (!isPrime(p)) continue;
    for (let m = 1; m * m < p; m++) {
      const n2 = p - m * m, n = Math.sqrt(n2);
      if (!Number.isInteger(n) || n === 0) continue;
      for (const nn of (n !== m ? [n, -n] : [n])) {
        for (const kind of ['p5', 'p6']) {
          const reps = formReps(kind, m, nn);
          for (const w0x of [1, 5]) {
            const pts = classPointsFromReps(reps, 6, w0x);
            if (pts.length === 0) { res.k0++; res.k0_by_kind[kind]++; continue; }
            res.classes++;
            if (pts.length !== 3) { res.badk++; continue; }
            res.k3++;
            const an = analyze(pts);
            if (an.Dx === 3) {
              res.dx3++;
              if (res.dx3list.length < 100) res.dx3list.push({ kind, p, m, n: nn, w0x, z: an.z, Dy: an.Dy, X: an.X });
            }
          }
        }
      }
    }
  }
  return res;
}

// ---------- mode: control (positive control: known q0=6 Dx=3 class M=12325) ----------
function repOf(p) { for (let a = 1; a * a < p; a++) { const b2 = p - a * a, b = Math.sqrt(b2); if (Number.isInteger(b) && b > 0) return [a, b]; } throw new Error('no rep ' + p); }
function allSplits(primes) {
  const out = []; const n = primes.length; const f = new Array(n).fill(0);
  for (;;) {
    let w = [1, 0];
    for (let i = 0; i < n; i++) {
      const pi = [primes[i].a, primes[i].b], pib = gconj(pi);
      for (let k = 0; k < f[i]; k++) w = gmul(w, pi);
      for (let k = 0; k < primes[i].e - f[i]; k++) w = gmul(w, pib);
    }
    out.push({ f: f.slice(), w });
    let i = n - 1; while (i >= 0 && f[i] === primes[i].e) i--;
    if (i < 0) break; f[i]++; for (let j = i + 1; j < n; j++) f[j] = 0;
  }
  return out;
}
function modeControl() {
  // K3330 census: M = 12325 = 5^2*17*29 (all I-type) is the unique M <= 2e6 kernel with D <= 5, shape (-4,3,0) at q0=6
  const primes = [[5, 2], [17, 1], [29, 1]].map(([p, e]) => { const [a, b] = repOf(p); return { p, e, a, b }; });
  const splits = allSplits(primes);
  const res = { mode: 'control', M: 12325, expect: 'k=3, (X,T,Dx,Dy,z) = (27,28,3,0,-4) at both w0x', results: [] };
  let pass = true;
  for (const w0x of [1, 5]) {
    const pts = classPointsFromRepsGeneric(splits, 6, w0x);
    const an = pts.length === 3 ? analyze(pts) : null;
    const ok = an && an.X === 27 && an.T === 28 && an.Dx === 3 && an.Dy === 0 && an.z === -4;
    if (!ok) pass = false;
    res.results.push({ w0x, k: pts.length, analyze: an, ok });
  }
  res.pass = pass;
  return res;
}
function classPointsFromRepsGeneric(splits, q0, w0x) {
  const kx = ((q0 - w0x) % q0 + q0) % q0;
  const seen = new Set(), pts = [];
  for (const { w } of splits) for (const base of [w, gconj(w)]) {
    let z = base;
    for (let u = 0; u < 4; u++) {
      const A = z[0], S = z[1];
      if (S > 0 && S % q0 === 0 && ((A % q0) + q0) % q0 === kx) {
        const key = A + ',' + S;
        if (!seen.has(key)) { seen.add(key); pts.push([(A + w0x) / q0, S / q0]); }
      }
      z = [-z[1], z[0]];
    }
  }
  pts.sort((x, y) => x[0] - y[0]);
  return pts;
}

function main() {
  const mode = process.argv[2] || 'kill';
  const t0 = Date.now();
  let res;
  if (mode === 'kill') res = modeKill();
  else if (mode === 'brute') res = modeBrute(parseInt(process.argv[3] || '60', 10));
  else if (mode === 'scan') res = modeScan(parseInt(process.argv[3] || '5000', 10));
  else if (mode === 'control') res = modeControl();
  else { console.error('unknown mode'); process.exit(1); }
  res.elapsedSec = Math.round((Date.now() - t0) / 1000) / 1;
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `k63kill-${mode}${process.argv[3] ? '-' + process.argv[3] : ''}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 1200 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
