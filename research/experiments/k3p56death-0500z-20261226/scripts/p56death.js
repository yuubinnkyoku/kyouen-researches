// p56death-0430z-20261226 — P56-DEATH: complete universal kill of the p^5 / p^6
// forms for k=3 q0=4 Dx=2 classes (K3331).
//
// Setting (inherited from K3328/K3330): a k=3 class at q0=4 has 3 upper-arc
// points, one per conjugate pair of Gaussian reps of M (all pairs good).
// Dx = 2  <=>  some pair of the 3 points has x-gap 2  <=>  |A_f - A_g| = 8
// for some point pair, where A = 4x - w0x and A_f = +-X_f with X_f the ODD
// coordinate (Re or Im) of rep w_f (the even coordinate is the S coordinate).
// For M = p^5 the reps are w0=pib^5, w1=p*pib^3, w2=p^2*pib; for M = p^6
// they are w0=pib^6, w1=p*pib^4, w2=p^2*pib^2 (pi = m+ni, p = m^2+n^2,
// p prime = 1 mod 4, so exactly one of m,n is odd).
//
// For each form, each point pair (f,g), each flavor (X = Re or Im) and each
// sign type (diff |X_f - X_g|, sum |X_f + X_g|) the difference factors
// explicitly as L(m,n) * Q(m,n) (24 equations total: 12 same-type diffs +
// 12 cross-type sums, matching K3330's split).  Every equation has the shape
//   |L * Q| = 8      (L, Q integer-valued, L linear or quadratic)
// so L | 8 and the remaining biquadratic in the other variable is solved by
// the exact divisor bound n^2 | const (no |m|,|n| <= 4 heuristic).
//
// Modes:
//   formulas        verify all 24 factored expressions against direct
//                   Gaussian rep arithmetic on a grid
//   kill            solve all 24 equations over ALL integers via the divisor
//                   reduction; report every solution (expected: only p=2
//                   degeneracies and m=0 / n=0 non-prime cases)
//   brute [B]       brute-force cross-check |X_f +- X_g| = 8 over |m|,|n| <= B
//   scan [PMAX]     reproduce the form scan: enumerate p^5 / p^6 classes,
//                   count Dx=2 classes (expected 0)
'use strict';
const fs = require('fs');
const path = require('path');
const OUT = path.resolve(__dirname, '..', 'outputs');

// ---------- Gaussian helpers ----------
const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];

function formReps(kind, m, n) {
  const pib = [m, -n], p = m * m + n * n;
  const pib2 = gmul(pib, pib), pib3 = gmul(pib2, pib);
  if (kind === 'p5') {
    const pib5 = gmul(pib3, pib2);
    return [pib5, gmul([p, 0], pib3), gmul([p * p, 0], pib)];
  } else if (kind === 'p6') {
    const pib4 = gmul(pib2, pib2), pib6 = gmul(pib4, pib2);
    return [pib6, gmul([p, 0], pib4), gmul([p * p, 0], pib2)];
  }
  throw new Error('kind');
}

// ---------- the 24 factored equations ----------
// Each entry: form, pair, flavor ('re' -> X = Re(w), 'im' -> X = Im(w)),
// type ('diff' -> X_f - X_g, 'sum' -> X_f + X_g), and the factored value
// F(m,n) (signed).  |X_f -+ X_g| = |F(m,n)|.
function sq(x) { return x * x; }
function pow2(x) { return x * x; }
const FORMULAS = [
  // ---- p5, Re flavor (m odd, n even) ----
  { form: 'p5', pair: [0, 1], flavor: 're', type: 'diff', id: 'p5-re-d01',
    F: (m, n) => -8 * m * n * n * (m * m - n * n),
    note: 'Re(w0)-Re(w1) = -8 m n^2 (m^2-n^2)' },
  { form: 'p5', pair: [0, 2], flavor: 're', type: 'diff', id: 'p5-re-d02',
    F: (m, n) => -4 * m * n * n * (3 * m * m - n * n),
    note: 'Re(w0)-Re(w2) = -4 m n^2 (3m^2-n^2)' },
  { form: 'p5', pair: [1, 2], flavor: 're', type: 'diff', id: 'p5-re-d12',
    F: (m, n) => -4 * (m * m + n * n) * m * n * n,
    note: 'Re(w1)-Re(w2) = -4 p m n^2' },
  { form: 'p5', pair: [0, 1], flavor: 're', type: 'sum', id: 'p5-re-s01',
    F: (m, n) => 2 * m * (m * m * m * m - 6 * m * m * n * n + n * n * n * n),
    note: 'Re(w0)+Re(w1) = 2 m (m^4-6m^2n^2+n^4)' },
  { form: 'p5', pair: [0, 2], flavor: 're', type: 'sum', id: 'p5-re-s02',
    F: (m, n) => 2 * m * (m * m - n * n) * (m * m - 3 * n * n),
    note: 'Re(w0)+Re(w2) = 2 m (m^2-n^2)(m^2-3n^2)' },
  { form: 'p5', pair: [1, 2], flavor: 're', type: 'sum', id: 'p5-re-s12',
    F: (m, n) => 2 * (m * m + n * n) * m * (m * m - n * n),
    note: 'Re(w1)+Re(w2) = 2 p m (m^2-n^2)' },
  // ---- p5, Im flavor (m even, n odd) ----
  { form: 'p5', pair: [0, 1], flavor: 'im', type: 'diff', id: 'p5-im-d01',
    F: (m, n) => -2 * n * (m * m * m * m - 6 * m * m * n * n + n * n * n * n),
    note: 'Im(w0)-Im(w1) = -2 n (m^4-6m^2n^2+n^4)' },
  { form: 'p5', pair: [0, 2], flavor: 'im', type: 'diff', id: 'p5-im-d02',
    F: (m, n) => -4 * m * m * n * (m * m - 3 * n * n),
    note: 'Im(w0)-Im(w2) = -4 m^2 n (m^2-3n^2)' },
  { form: 'p5', pair: [1, 2], flavor: 'im', type: 'diff', id: 'p5-im-d12',
    F: (m, n) => -2 * (m * m + n * n) * n * (m * m - n * n),
    note: 'Im(w1)-Im(w2) = -2 p n (m^2-n^2)' },
  { form: 'p5', pair: [0, 1], flavor: 'im', type: 'sum', id: 'p5-im-s01',
    F: (m, n) => -8 * m * m * n * (m * m - n * n),
    note: 'Im(w0)+Im(w1) = -8 m^2 n (m^2-n^2)' },
  { form: 'p5', pair: [0, 2], flavor: 'im', type: 'sum', id: 'p5-im-s02',
    F: (m, n) => -2 * n * (m * m - n * n) * (3 * m * m - n * n),
    note: 'Im(w0)+Im(w2) = -2 n (m^2-n^2)(3m^2-n^2)' },
  { form: 'p5', pair: [1, 2], flavor: 'im', type: 'sum', id: 'p5-im-s12',
    F: (m, n) => -4 * (m * m + n * n) * m * m * n,
    note: 'Im(w1)+Im(w2) = -4 p m^2 n' },
  // ---- p6, Re flavor ----
  { form: 'p6', pair: [0, 1], flavor: 're', type: 'diff', id: 'p6-re-d01',
    F: (m, n) => -2 * n * n * (5 * sq(sq(m)) - 10 * m * m * n * n + sq(sq(n))),
    note: 'Re(w0)-Re(w1) = -2 n^2 (5m^4-10m^2n^2+n^4)' },
  { form: 'p6', pair: [0, 2], flavor: 're', type: 'diff', id: 'p6-re-d02',
    F: (m, n) => -16 * m * m * n * n * (m * m - n * n),
    note: 'Re(w0)-Re(w2) = -16 m^2 n^2 (m^2-n^2)' },
  { form: 'p6', pair: [1, 2], flavor: 're', type: 'diff', id: 'p6-re-d12',
    F: (m, n) => -2 * (m * m + n * n) * n * n * (3 * m * m - n * n),
    note: 'Re(w1)-Re(w2) = -2 p n^2 (3m^2-n^2)' },
  { form: 'p6', pair: [0, 1], flavor: 're', type: 'sum', id: 'p6-re-s01',
    F: (m, n) => 2 * m * m * (sq(sq(m)) - 10 * m * m * n * n + 5 * sq(sq(n))),
    note: 'Re(w0)+Re(w1) = 2 m^2 (m^4-10m^2n^2+5n^4)' },
  { form: 'p6', pair: [0, 2], flavor: 're', type: 'sum', id: 'p6-re-s02',
    F: (m, n) => 2 * (m * m - n * n) * (sq(sq(m)) - 6 * m * m * n * n + sq(sq(n))),
    note: 'Re(w0)+Re(w2) = 2 (m^2-n^2)(m^4-6m^2n^2+n^4)' },
  { form: 'p6', pair: [1, 2], flavor: 're', type: 'sum', id: 'p6-re-s12',
    F: (m, n) => 2 * (m * m + n * n) * m * m * (m * m - 3 * n * n),
    note: 'Re(w1)+Re(w2) = 2 p m^2 (m^2-3n^2)' },
  // ---- p6, Im flavor ----
  { form: 'p6', pair: [0, 1], flavor: 'im', type: 'diff', id: 'p6-im-d01',
    F: (m, n) => -2 * m * n * (sq(sq(m)) - 10 * m * m * n * n + 5 * sq(sq(n))),
    note: 'Im(w0)-Im(w1) = -2 m n (m^4-10m^2n^2+5n^4)' },
  { form: 'p6', pair: [0, 2], flavor: 'im', type: 'diff', id: 'p6-im-d02',
    F: (m, n) => -4 * m * n * (sq(sq(m)) - 6 * m * m * n * n + sq(sq(n))),
    note: 'Im(w0)-Im(w2) = -4 m n (m^4-6m^2n^2+n^4)' },
  { form: 'p6', pair: [1, 2], flavor: 'im', type: 'diff', id: 'p6-im-d12',
    F: (m, n) => -2 * (m * m + n * n) * m * n * (m * m - 3 * n * n),
    note: 'Im(w1)-Im(w2) = -2 p m n (m^2-3n^2)' },
  { form: 'p6', pair: [0, 1], flavor: 'im', type: 'sum', id: 'p6-im-s01',
    F: (m, n) => -2 * m * n * (5 * sq(sq(m)) - 10 * m * m * n * n + sq(sq(n))),
    note: 'Im(w0)+Im(w1) = -2 m n (5m^4-10m^2n^2+n^4)' },
  { form: 'p6', pair: [0, 2], flavor: 'im', type: 'sum', id: 'p6-im-s02',
    F: (m, n) => -8 * m * n * (m * m - n * n) * (m * m - n * n),
    note: 'Im(w0)+Im(w2) = -8 m n (m^2-n^2)^2' },
  { form: 'p6', pair: [1, 2], flavor: 'im', type: 'sum', id: 'p6-im-s12',
    F: (m, n) => 2 * (m * m + n * n) * m * n * (n * n - 3 * m * m),
    note: 'Im(w1)+Im(w2) = 2 p m n (n^2-3m^2)' },
];

// ---------- mode: formulas ----------
function modeFormulas() {
  const res = { mode: 'formulas', checked: 0, mismatches: [], equations: [] };
  for (const F of FORMULAS) res.equations.push({ id: F.id, form: F.form, pair: F.pair, flavor: F.flavor, type: F.type, note: F.note });
  for (let m = -6; m <= 6; m++) for (let n = -6; n <= 6; n++) {
    if (m === 0 && n === 0) continue;
    for (const kind of ['p5', 'p6']) {
      const reps = formReps(kind, m, n);
      for (const F of FORMULAS) {
        if (F.form !== kind) continue;
        const [f, g] = F.pair;
        const Xf = F.flavor === 're' ? reps[f][0] : reps[f][1];
        const Xg = F.flavor === 're' ? reps[g][0] : reps[g][1];
        const direct = F.type === 'diff' ? Xf - Xg : Xf + Xg;
        const fact = F.F(m, n);
        res.checked++;
        if (direct !== fact) {
          res.mismatches.push({ id: F.id, m, n, direct, fact });
          if (res.mismatches.length > 20) return res;
        }
      }
    }
  }
  return res;
}

// ---------- divisor-reduction solver ----------
// divisors of a nonzero integer k (positive and negative)
function divisors(k) {
  k = Math.abs(k);
  const out = [];
  for (let d = 1; d <= k; d++) if (k % d === 0) out.push(d, -d);
  return out;
}
// solve biquadratic a*u^4 + b*u^2 + c = 0 over integers u, EXACTLY:
// u^2 * (a*u^2 + b) = -c  =>  u^2 | c  (when a*u^2+b is an integer, which it
// is), so enumerate u^2 | c.  Returns all integer solutions.
function solveBiquadratic(a, b, c) {
  const sols = [];
  if (c === 0) return sols; // degenerate; handled by caller bounds
  for (const u2 of divisors(c)) {
    if (u2 < 0) continue;
    const u = Math.round(Math.sqrt(u2));
    if (u < 0 || u * u !== u2) continue;
    if (a * u2 * u2 + b * u2 + c === 0) sols.push(u, -u);
  }
  return [...new Set(sols)];
}
// solve (m-n)(m+n) = d over integers: factor pairs of d with same parity.
function solveDiffSquares(d) {
  const sols = [];
  for (let a of divisors(d)) {
    const b = d / a;
    if (((a + b) % 2 + 2) % 2 !== 0) continue; // m,n integers need a+b even
    const m = (a + b) / 2, n = (b - a) / 2;
    sols.push([m, n]);
  }
  return sols;
}

// Each of the 24 equations |F(m,n)| = 8 solved by its divisor structure.
// The solver returns ALL integer solutions (m,n); we then check p=m^2+n^2.
function solveEquation(id) {
  const sols = new Set();
  const key = (m, n) => m + ',' + n;
  const add = (m, n) => { if (Number.isInteger(m) && Number.isInteger(n)) sols.add(key(m, n)); };
  const p = (m, n) => m * m + n * n;

  // helper: for F = L(m or n) * Q with L a single variable's small divisor set.
  // We implement each equation explicitly, mirroring the hand proof.
  switch (id) {
    // ======== p5 Re flavor ========
    case 'p5-re-d01': // 8 m n^2 (m^2-n^2) = +-8  =>  m n^2 (m^2-n^2) = +-1
      // each factor +-1: m=+-1, n^2=1, m^2-n^2=0 -> contradiction; but enumerate:
      for (const m of [1, -1]) for (const n of [1, -1]) add(m, n);
      break;
    case 'p5-re-d02': // 4 m n^2 (3m^2-n^2) = +-8 => m n^2 (3m^2-n^2) = +-2
      for (const m of divisors(2)) {
        if (m === 0) continue;
        for (const n2 of [1, 2]) {
          const n = Math.sqrt(n2);
          if (!Number.isInteger(n)) continue;
          for (const s of [n, -n]) if (m * n2 * (3 * m * m - n2) === 2 || m * n2 * (3 * m * m - n2) === -2) add(m, s);
        }
      }
      break;
    case 'p5-re-d12': // 4 p m n^2 = +-8 => p m n^2 = +-2, p>=5 impossible (|m n^2|>=1)
      break;
    case 'p5-re-s01': { // 2 m (m^4-6m^2n^2+n^4) = +-8 => m*(quartic) = +-4 => m | 4
      for (const m of divisors(4)) {
        if (m === 0) continue;
        // n^4 - 6 m^2 n^2 + (m^4 -+ 4/m) = 0 : biquadratic in n
        for (const c of [4 / m, -4 / m]) {
          if (!Number.isInteger(c)) continue;
          for (const n of solveBiquadratic(1, -6 * m * m, m * m * m * m - c)) add(m, n);
        }
      }
      break;
    }
    case 'p5-re-s02': { // 2 m (m^2-n^2)(m^2-3n^2) = +-8 => each factor | 4
      for (const m of divisors(4)) {
        if (m === 0) continue;
        for (const d1 of divisors(4 / Math.abs(gcd4(m)))) { // m^2-n^2 = d1 with (m^2-n^2)*(m^2-3n^2) = +-4/m
          // enumerate d1 over divisors of 4/m (up to sign), solve (m-n)(m+n)=d1
          for (const [mm, nn] of solveDiffSquares(d1)) {
            if (mm !== m && mm !== -m) continue;
            const M2 = mm * mm, N2 = nn * nn;
            if (mm * (M2 - N2) * (M2 - 3 * N2) === 4 || mm * (M2 - N2) * (M2 - 3 * N2) === -4) add(mm, nn);
          }
        }
      }
      break;
    }
    case 'p5-re-s12': // 2 p m (m^2-n^2) = +-8 => p m (m^2-n^2) = +-4, p>=5 => |m(m^2-n^2)| <= 4/5 < 1
      break;
    // ======== p5 Im flavor ========
    case 'p5-im-d01': { // 2 n (m^4-6m^2n^2+n^4) = +-8 => n | 4
      for (const n of divisors(4)) {
        if (n === 0) continue;
        for (const c of [4 / n, -4 / n]) {
          if (!Number.isInteger(c)) continue;
          for (const m of solveBiquadratic(1, -6 * n * n, n * n * n * n - c)) add(m, n);
        }
      }
      break;
    }
    case 'p5-im-d02': { // 4 m^2 n (m^2-3n^2) = +-8 => m^2 n (m^2-3n^2) = +-2 => n | 2, m^2 | 2 => m^2=1
      for (const n of divisors(2)) {
        if (n === 0) continue;
        for (const m of [1, -1]) if (m * m * n * (m * m - 3 * n * n) === 2 || m * m * n * (m * m - 3 * n * n) === -2) add(m, n);
      }
      break;
    }
    case 'p5-im-d12': // 2 p n (m^2-n^2) = +-8 => p>=5 dead
      break;
    case 'p5-im-s01': // 8 m^2 n (m^2-n^2) = +-8 => m^2 n (m^2-n^2) = +-1 => all +-1 => m^2-n^2=0 contradiction
      for (const m of [1, -1]) for (const n of [1, -1]) add(m, n);
      break;
    case 'p5-im-s02': { // 2 n (m^2-n^2)(3m^2-n^2) = +-8 => n | 4, (m^2-n^2) | 4/n*...
      for (const n of divisors(4)) {
        if (n === 0) continue;
        const tgt = 4 / Math.abs(n); // |(m^2-n^2)(3m^2-n^2)| bound; each factor | 4/n
        for (const d1 of divisors(4)) {
          for (const [m, nn] of solveDiffSquares(d1)) {
            if (nn !== n && nn !== -n) continue;
            if (n * (m * m - nn * nn) * (3 * m * m - nn * nn) === 4 || n * (m * m - nn * nn) * (3 * m * m - nn * nn) === -4) add(m, nn);
          }
        }
      }
      break;
    }
    case 'p5-im-s12': // 4 p m^2 n = +-8 => p>=5 dead
      break;
    // ======== p6 Re flavor ========
    case 'p6-re-d01': { // 2 n^2 (5m^4-10m^2n^2+n^4) = +-8 => n^2 | 4
      for (const n of [1, -1, 2, -2]) {
        const n2 = n * n;
        for (const c of [4 / n2, -4 / n2]) {
          for (const m of solveBiquadratic(5, -10 * n2, n2 * n2 - c)) add(m, n);
        }
      }
      break;
    }
    case 'p6-re-d02': // 16 m^2 n^2 (m^2-n^2) = +-8 => 2 m^2 n^2 (m^2-n^2) = +-1: even = odd, dead
      break;
    case 'p6-re-d12': // 2 p n^2 (3m^2-n^2) = +-8 => p>=5 dead
      break;
    case 'p6-re-s01': { // 2 m^2 (m^4-10m^2n^2+5n^4) = +-8 => m^2 | 4
      for (const m of [1, -1, 2, -2]) {
        const m2 = m * m;
        for (const c of [4 / m2, -4 / m2]) {
          for (const n of solveBiquadratic(5, -10 * m2, m2 * m2 - c)) add(m, n);
        }
      }
      break;
    }
    case 'p6-re-s02': { // 2 (m^2-n^2)(m^4-6m^2n^2+n^4) = +-8 => (m^2-n^2) | 4
      for (const d of divisors(4)) {
        for (const [m, n] of solveDiffSquares(d)) {
          const m2 = m * m, n2 = n * n;
          if ((m2 - n2) * (m2 * m2 - 6 * m2 * n2 + n2 * n2) === 4 || (m2 - n2) * (m2 * m2 - 6 * m2 * n2 + n2 * n2) === -4) add(m, n);
        }
      }
      break;
    }
    case 'p6-re-s12': // 2 p m^2 (m^2-3n^2) = +-8 => p>=5 dead
      break;
    // ======== p6 Im flavor ========
    case 'p6-im-d01': { // 2 m n (m^4-10m^2n^2+5n^4) = +-8 => m n | 4
      for (const m of divisors(4)) {
        if (m === 0) continue;
        for (const n of divisors(4)) {
          if (n === 0 || Math.abs(m * n) > 4) continue;
          const m2 = m * m, n2 = n * n;
          const val = m * n * (m2 * m2 - 10 * m2 * n2 + 5 * n2 * n2);
          if (val === 4 || val === -4) add(m, n);
        }
      }
      break;
    }
    case 'p6-im-d02': { // 4 m n (m^4-6m^2n^2+n^4) = +-8 => m n | 2
      for (const m of divisors(2)) {
        if (m === 0) continue;
        for (const n of divisors(2)) {
          if (n === 0) continue;
          const m2 = m * m, n2 = n * n;
          const val = m * n * (m2 * m2 - 6 * m2 * n2 + n2 * n2);
          if (val === 2 || val === -2) add(m, n);
        }
      }
      break;
    }
    case 'p6-im-d12': // 2 p m n (n^2-3m^2) = +-8 => p>=5 dead
      break;
    case 'p6-im-s01': { // 2 m n (5m^4-10m^2n^2+n^4) = +-8 => m n | 4
      for (const m of divisors(4)) {
        if (m === 0) continue;
        for (const n of divisors(4)) {
          if (n === 0 || Math.abs(m * n) > 4) continue;
          const m2 = m * m, n2 = n * n;
          const val = m * n * (5 * m2 * m2 - 10 * m2 * n2 + n2 * n2);
          if (val === 4 || val === -4) add(m, n);
        }
      }
      break;
    }
    case 'p6-im-s02': { // 8 m n (m^2-n^2)^2 = +-8 => m n (m^2-n^2)^2 = +-1
      for (const m of [1, -1]) for (const n of [1, -1]) add(m, n);
      break;
    }
    case 'p6-im-s12': // 2 p m n (n^2-3m^2) = +-8 => p>=5 dead
      break;
    default: throw new Error('unknown ' + id);
  }
  return [...sols].map(s => s.split(',').map(Number));
}
function gcd4(x) { x = Math.abs(x); return x; }

function modeKill() {
  const res = { mode: 'kill', equations: [] };
  let primeSolutions = 0;
  for (const F of FORMULAS) {
    const sols = solveEquation(F.id);
    // verify each reported solution really satisfies |F| = 8, and classify
    let bad = [];
    const classified = sols.map(([m, n]) => {
      const val = F.F(m, n);
      if (Math.abs(val) !== 8) { bad.push([m, n, val]); return null; }
      const p = m * m + n * n;
      const cls = (m === 0 || n === 0) ? 'zero-coordinate' : (p === 2 ? 'p2-degenerate' : 'PRIME-CANDIDATE');
      if (cls === 'PRIME-CANDIDATE') primeSolutions++;
      return { m, n, p, cls };
    }).filter(Boolean);
    res.equations.push({ id: F.id, note: F.note, solutions: classified, badVerification: bad });
  }
  res.primeCandidateSolutions = primeSolutions;
  res.verdict = primeSolutions === 0 ? 'ALL-DEAD (only p=2 degeneracies / zero-coordinate)' : 'LIVE SOLUTIONS FOUND';
  return res;
}

// ---------- mode: brute cross-check ----------
function modeBrute(B) {
  const res = { mode: 'brute', B, hits: [] };
  for (let m = -B; m <= B; m++) for (let n = -B; n <= B; n++) {
    if (m === 0 && n === 0) continue;
    const p = m * m + n * n;
    if (p === 1 || p % 2 === 0) continue; // p must be an odd prime candidate
    let isPrime = true;
    for (let d = 2; d * d <= p; d++) if (p % d === 0) { isPrime = false; break; }
    if (!isPrime || p % 4 !== 1) continue;
    for (const kind of ['p5', 'p6']) {
      const reps = formReps(kind, m, n);
      for (const F of FORMULAS) {
        if (F.form !== kind) continue;
        if (Math.abs(F.F(m, n)) === 8) {
          res.hits.push({ id: F.id, m, n, p, kind });
        }
      }
    }
  }
  res.hitCount = res.hits.length;
  return res;
}

// ---------- mode: scan (reproduce form scan for p5/p6) ----------
function isPrime(n) { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }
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
  pts.sort((x, y) => x[0] - x[0]);
  return pts;
}
function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((x, y) => y - x);
  const T = ysort[0] + ysort[1];
  const bb = xs.map((x, i) => x + ys[i]);
  const aa = xs.map((x, i) => x - ys[i]);
  const D = 2 * Math.max(X, T) - (Math.max(...bb) - Math.min(...aa));
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, D, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi] };
}
function modeScan(PMAX) {
  const res = { mode: 'scan', PMAX, classes: 0, k3: 0, k0: 0, k0_by_kind: { p5: 0, p6: 0 }, k0examples: [], dx2: 0, badk: 0, dx2list: [] };
  for (let p = 5; p <= PMAX; p += 4) {
    if (!isPrime(p)) continue;
    for (let m = 1; m * m < p; m++) {
      const n2 = p - m * m, n = Math.sqrt(n2);
      if (!Number.isInteger(n) || n === 0) continue;
      for (const nn of (n !== m ? [n, -n] : [n])) {
        for (const kind of ['p5', 'p6']) {
          const M = Math.pow(p, kind === 'p5' ? 5 : 6);
          const reps = formReps(kind, m, nn);
          for (const w0x of [1, 3]) {
            const pts = classPointsFromReps(reps, 4, w0x);
            if (pts.length === 0) {
              res.k0++;
              res.k0_by_kind[kind]++;
              if (res.k0examples.length < 20) res.k0examples.push({ M, kind, p, m, n: nn, w0x });
              continue;
            }
            res.classes++;
            if (pts.length !== 3) { res.badk++; continue; }
            res.k3++;
            const an = analyze(pts);
            if (an.Dx !== 2) continue;
            res.dx2++;
            if (res.dx2list.length < 100) res.dx2list.push({ M, kind, p, m, n: nn, w0x, z: an.z, Dy: an.Dy, D: an.D });
          }
        }
      }
    }
  }
  return res;
}

function main() {
  const mode = process.argv[2] || 'formulas';
  const t0 = Date.now();
  let res;
  if (mode === 'formulas') res = modeFormulas();
  else if (mode === 'kill') res = modeKill();
  else if (mode === 'brute') res = modeBrute(parseInt(process.argv[3] || '60', 10));
  else if (mode === 'scan') res = modeScan(parseInt(process.argv[3] || '5000', 10));
  else { console.error('unknown mode'); process.exit(1); }
  res.elapsedSec = Math.round((Date.now() - t0) / 1000) / 1;
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `p56death-${mode}${process.argv[3] ? '-' + process.argv[3] : ''}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 1200 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
