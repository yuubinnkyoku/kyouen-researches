// k3gap8 — gap-8 pair completion analysis for the q0=4 kernel shapes (K42a/b/c/d).
//
// Context (K3328/K3330): EQ-LOW (D >= 4 on even q0) reduces to excluding the
// remaining kernel shapes at q0=4 (the q0=6 shape (-3,3,0) is dead by
// K3341/K3344). All q0=4 kernel shapes have D_x = 2, and EQ-CONF (K3328, proved)
// forces a gap-2 x-pair, i.e. two class points whose A-coordinates differ by 8
// (A = 4x - w0x). By INERT-FREE + FORM-REDUCTION (K3330, proved), a k=3 class
// with q0=4 and Dx=2 has M in {p^5, p^6, p*q^2} (p, q primes = 1 mod 4).
//
// Odd-A lemma (used throughout): A = 4x - w0x with w0x in {1,3}, so A is odd.
// The class is invariant under pi -> i*conj(pi) (unit/conjugation symmetry,
// verified in p56class/pq2check by construction), so WLOG m odd, n even; then
// Re(w_f) is odd and Im(w_f) is even for every rep w_f, so every class-point
// A-coordinate equals +-Re(w_f) of its source conjugate-pair f. Hence the
// ESSENTIAL kill equations are the 12 Re core equations (3 pairs x diff/sum x
// {p^5, p^6}); the 12 Im core equations and the 16 linear i-mix equations are
// solved as well (bonus, covers the m-even frame redundantly); the 4 quadratic
// i-mix equations (p^6 pair (0,2)) are scoped out (in the m-odd frame their
// values are odd, hence never +-8; see README).
//
// Results proved here (hand proofs in README, machine-verified by this kit):
//   P56-DEATH    M = p^5 / p^6: NO gap-8 pair exists in any class
//                (p prime = 1 mod 4). All 24 core + 16 linear i-mix equations
//                are solved completely over the integers; no solution has
//                p = m^2+n^2 prime = 1 mod 4.
//   PQ2-AC-DEATH M = p*q^2: the (A,C) conjugate pair never carries the gap-8
//                pair (parity death of |4rsn| = 8 and |2m(r^2-s^2)| = 8).
//   PQ2-FORM     M = p*q^2: any gap-8 pair forces q = t^2+4 (t odd), the even
//                component of rho to be +-2, and |2m +- t*n| = 2 (n even).
//
// Modes:
//   p56            — solve all 44 equations exactly (factorization identity
//                    check + complete region scan + solution classification).
//   p56scan B      — brute-force consistency: every |m|,|n| <= B solution of
//                    every equation must appear in the p56 solution set.
//   p56class PMAX  — class-level bounded check: no k=3 class of p^5/p^6 with
//                    p <= PMAX has a gap-8 pair (direct, no equation theory).
//   pq2check B     — class-level bounded check of PQ2-AC + PQ2-FORM over
//                    |m|,|n|,|r|,|s| <= B (all k=3 classes, Dx tracked).
//   pq2fam T N     — family-direct deep scan: q = t^2+4 prime (t <= T odd),
//                    (r,s) = (t,2), m = (t*n +- 2)/2, n even in [-N,N];
//                    full shape analysis (kernel hits, z/D distribution).
// All arithmetic is exact (integers < 2^53; BigInt for polynomial recovery and
// primality of large p). Deterministic; stdlib only; no timestamps in outputs.
'use strict';
const fs = require('fs');
const path = require('path');
const OUT = path.resolve(__dirname, '..', 'outputs');

// ---------- primality ----------
function isPrime(n) {
  if (n < 2) return false;
  if (n % 2 === 0) return n === 2;
  for (let d = 3; d * d <= n; d += 2) if (n % d === 0) return false;
  return true;
}
// Deterministic Miller-Rabin, exact for n < 3.3e14 (bases 2,3,5,7,11,13,17).
function isPrimeBig(n) {
  if (!Number.isSafeInteger(n) || n < 2) return false;
  for (const q of [2, 3, 5, 7, 11, 13, 17]) { if (n % q === 0) return n === q; }
  let d = n - 1, r = 0;
  while (d % 2 === 0) { d /= 2; r++; }
  const nn = BigInt(n);
  const powmod = (a, e) => {
    let v = 1n, base = BigInt(a) % nn, ee = BigInt(e);
    while (ee > 0n) { if (ee & 1n) v = v * base % nn; base = base * base % nn; ee >>= 1n; }
    return Number(v);
  };
  for (const a of [2, 3, 5, 7, 11, 13, 17]) {
    let x = powmod(a, d);
    if (x === 1 || x === n - 1) continue;
    let ok = false;
    for (let i = 0; i < r - 1; i++) { x = powmod(x, 2); if (x === n - 1) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}

// ---------- Gaussian integers [re, im] ----------
const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];

// Reps of M for the three Lemma-C1 forms (same as k3form5.js).
function formReps(kind, m, n, r, s) {
  const pib = [m, -n];
  const p = m * m + n * n;
  if (kind === 'p5') {
    const b2 = gmul(pib, pib), b3 = gmul(b2, pib), b5 = gmul(b3, b2);
    return [b5, gmul([p, 0], b3), gmul([p * p, 0], pib)];
  } else if (kind === 'p6') {
    const b2 = gmul(pib, pib), b4 = gmul(b2, b2), b6 = gmul(b4, b2);
    return [b6, gmul([p, 0], b4), gmul([p * p, 0], b2)];
  } else if (kind === 'pq2') {
    const rhob = [r, -s], rho = [r, s];
    const q = r * r + s * s;
    return [gmul(pib, gmul(rhob, rhob)), gmul([q, 0], pib), gmul(pib, gmul(rho, rho))];
  }
  throw new Error('kind');
}

// Value of one pair equation at (m,n): reps u,v; combo; component.
//   diff: Re/Im(w_u - w_v)   sum: Re/Im(w_u + w_v)
//   idiff: Re/Im(w_u - i*w_v)   isum: Re/Im(w_u + i*w_v)
function eqVal(kind, m, n, i, j, combo, comp) {
  const reps = formReps(kind, m, n, 0, 0);
  const wu = reps[i], wv = reps[j];
  let z;
  if (combo === 'diff') z = [wu[0] - wv[0], wu[1] - wv[1]];
  else if (combo === 'sum') z = [wu[0] + wv[0], wu[1] + wv[1]];
  else if (combo === 'idiff') { const t = gmul([0, 1], wv); z = [wu[0] - t[0], wu[1] - t[1]]; }
  else if (combo === 'isum') { const t = gmul([0, 1], wv); z = [wu[0] + t[0], wu[1] + t[1]]; }
  else throw new Error('combo');
  return comp === 're' ? z[0] : z[1];
}

// ---------- equation table ----------
// region types:
//   box{m,n}: |value| = 8 pins every factor to a divisor of 8; the claimed
//             factorization forces |m| <= m, |n| <= n (justification in note).
//   dead:     value = p * F (p = m^2+n^2) or 16 * F; |value| = 8 forces
//             p | 8 (p in {1,2,4,8}) => |m|,|n| <= 2, scanned; or 16 - never.
//   lin{var, vals}: a linear factor L (var or var^2) divides 8; for each fixed
//             value, value is a univariate integer polynomial (deg <= 6) in the
//             free variable, recovered exactly and Cauchy-bounded.
//   line{lin: 'msn'|'mdn'}: the linear factor (m+n) or (m-n) divides 8
//             (vals {1,2,4,8}); on each line the value is a univariate
//             polynomial (deg <= 6), recovered exactly and Cauchy-bounded.
//   scoped-out: not needed for the kill (odd-A lemma); identity still checked.
// cf: claimed factorization (machine-checked against eqVal on a grid).
const A4 = (m, n) => m ** 4 - 6 * m * m * n * n + n ** 4;          // Re(pi_bar^4)
const B4 = (m, n) => -4 * m * n * (m * m - n * n);                  // Im(pi_bar^4)
const A5 = (m, n) => m ** 5 - 10 * m ** 3 * n * n + 5 * m * n ** 4; // Re(pi_bar^5)
const B5 = (m, n) => -(5 * m ** 4 * n - 10 * m * m * n ** 3 + n ** 5); // Im(pi_bar^5)
const A3 = (m, n) => m ** 3 - 3 * m * n * n;                        // Re(pi_bar^3)
const B3 = (m, n) => n ** 3 - 3 * m * m * n;                        // Im(pi_bar^3)
const A2 = (m, n) => m * m - n * n;                                 // Re(pi_bar^2)
const B2 = (m, n) => -2 * m * n;                                    // Im(pi_bar^2)

function p56Equations() {
  const E = [];
  const add = (id, kind, pair, combo, comp, region, cf, group, note) =>
    E.push({ id, kind, pair, combo, comp, region, cf, group, note });
  const deadP = (id, kind, pair, combo, comp, cf, group, note) =>
    add(id, kind, pair, combo, comp, { type: 'dead', by: 'p' }, cf, group, note);
  const box = (id, kind, pair, combo, comp, bm, bn, cf, group, note) =>
    add(id, kind, pair, combo, comp, { type: 'box', m: bm, n: bn }, cf, group, note);
  const lin = (id, kind, pair, combo, comp, vr, vals, cf, group, note) =>
    add(id, kind, pair, combo, comp, { type: 'lin', var: vr, vals }, cf, group, note);
  const line = (id, kind, pair, combo, comp, lnn, cf, group, note) =>
    add(id, kind, pair, combo, comp, { type: 'line', lin: lnn }, cf, group, note);

  // ===== p^5 core (w0 = pi_bar^5, w1 = p*pi_bar^3, w2 = p^2*pi_bar) =====
  // w0 - w1 = -2in*pi_bar^4 ; w0 + w1 = 2m*pi_bar^4
  box('p5-01-rediff', 'p5', [0, 1], 'diff', 're', 1, 1,
    (m, n) => -8 * m * n * n * (m * m - n * n), 'core-Re',
    '|mn^2(m^2-n^2)| = 1 forces |m| = |n| = 1 (then value = 0)');
  lin('p5-01-imdiff', 'p5', [0, 1], 'diff', 'im', 'n', [1, 2, 4],
    (m, n) => -2 * n * A4(m, n), 'core-Im',
    '|2n| in {2,4,8}; quartic in m');
  lin('p5-01-resum', 'p5', [0, 1], 'sum', 're', 'm', [1, 2, 4],
    (m, n) => 2 * m * A4(m, n), 'core-Re',
    '|2m| in {2,4,8}; quartic in n');
  box('p5-01-imsum', 'p5', [0, 1], 'sum', 'im', 1, 1,
    (m, n) => -8 * m * m * n * (m * m - n * n), 'core-Im',
    '|m^2 n (m^2-n^2)| = 1 forces |m| = |n| = 1 (then value = 0)');
  // w0 - w2 = -4mn*pi_bar*(2mn + i(m^2-n^2)); Re/Im via n(3m^2-n^2) + i m(m^2-3n^2)
  box('p5-02-rediff', 'p5', [0, 2], 'diff', 're', 2, 1,
    (m, n) => -4 * m * n * n * (3 * m * m - n * n), 'core-Re',
    '|mn^2(3m^2-n^2)| = 2 forces |m| <= 2, |n| = 1');
  box('p5-02-imdiff', 'p5', [0, 2], 'diff', 'im', 1, 2,
    (m, n) => -4 * m * m * n * (m * m - 3 * n * n), 'core-Im',
    '|m^2 n (m^2-3n^2)| = 2 forces |m| = 1, |n| <= 2');
  lin('p5-02-resum', 'p5', [0, 2], 'sum', 're', 'm', [1, 2, 4],
    (m, n) => 2 * m * (m * m - n * n) * (m * m - 3 * n * n), 'core-Re',
    'w0+w2 = 2(m^2-n^2)pi_bar^3; |2m| in {2,4,8}; quartic in n');
  lin('p5-02-imsum', 'p5', [0, 2], 'sum', 'im', 'n', [1, 2, 4],
    (m, n) => -2 * n * (m * m - n * n) * (3 * m * m - n * n), 'core-Im',
    '|2n| in {2,4,8}; quartic in m');
  // w1 - w2 = -2inp*pi_bar^2 ; w1 + w2 = 2mp*pi_bar^2
  deadP('p5-12-rediff', 'p5', [1, 2], 'diff', 're',
    (m, n) => -4 * (m * m + n * n) * m * n * n, 'core-Re',
    'value = p*(-4mn^2); p >= 5 does not divide 8');
  deadP('p5-12-imdiff', 'p5', [1, 2], 'diff', 'im',
    (m, n) => -2 * (m * m + n * n) * n * (m * m - n * n), 'core-Im',
    'value = p*(-2n(m^2-n^2))');
  deadP('p5-12-resum', 'p5', [1, 2], 'sum', 're',
    (m, n) => 2 * (m * m + n * n) * m * (m * m - n * n), 'core-Re',
    'value = p*(2m(m^2-n^2))');
  deadP('p5-12-imsum', 'p5', [1, 2], 'sum', 'im',
    (m, n) => -4 * (m * m + n * n) * m * m * n, 'core-Im',
    'value = p*(-4m^2 n)');

  // ===== p^6 core (w0 = pi_bar^6, w1 = p*pi_bar^4, w2 = p^2*pi_bar^2) =====
  // w0 - w1 = -2in*pi_bar^5 ; w0 + w1 = 2m*pi_bar^5
  lin('p6-01-rediff', 'p6', [0, 1], 'diff', 're', 'n2', [1, 4],
    (m, n) => -2 * n * n * (5 * m ** 4 - 10 * m * m * n * n + n ** 4), 'core-Re',
    '|2n^2| in {2,4,8} => |n| in {1,2}; quartic in m');
  lin('p6-01-imdiff', 'p6', [0, 1], 'diff', 'im', 'n', [1, 2, 4],
    (m, n) => -2 * n * A5(m, n), 'core-Im',
    '|2n| in {2,4,8}; quintic in m');
  lin('p6-01-resum', 'p6', [0, 1], 'sum', 're', 'm', [1, 2, 4],
    (m, n) => 2 * m * A5(m, n), 'core-Re',
    '|2m| in {2,4,8}; quartic in n (5m n^4 - 10 m^3 n^2 + m^5)');
  lin('p6-01-imsum', 'p6', [0, 1], 'sum', 'im', 'm', [1, 2, 4],
    (m, n) => 2 * m * B5(m, n), 'core-Im',
    '|2m| in {2,4,8}; quartic in n');
  // w0 - w2 = -4mn*pi_bar^2*(2mn + i(m^2-n^2)); w0 + w2 = 2(m^2-n^2)*pi_bar^4
  add('p6-02-rediff', 'p6', [0, 2], 'diff', 're', { type: 'dead', by: '16' },
    (m, n) => -16 * m * m * n * n * (m * m - n * n), 'core-Re',
    'value divisible by 16; 16 does not divide 8 (no solutions at all)');
  box('p6-02-imdiff', 'p6', [0, 2], 'diff', 'im', 2, 2,
    (m, n) => -4 * m * n * A4(m, n), 'core-Im',
    '|mn*A4| = 2 forces |mn| in {1,2} => |m|,|n| <= 2');
  box('p6-02-resum', 'p6', [0, 2], 'sum', 're', 4, 4,
    (m, n) => 2 * (m * m - n * n) * A4(m, n), 'core-Re',
    '|m^2-n^2| in {1,2,4} forces |m+n|,|m-n| <= 4 => |m|,|n| <= 4');
  box('p6-02-imsum', 'p6', [0, 2], 'sum', 'im', 1, 1,
    (m, n) => -8 * m * n * (m * m - n * n) ** 2, 'core-Im',
    '|mn(m^2-n^2)^2| = 1 forces |m| = |n| = 1 (then value = 0)');
  // w1 - w2 = -2inp*pi_bar^3 ; w1 + w2 = 2mp*pi_bar^3
  deadP('p6-12-rediff', 'p6', [1, 2], 'diff', 're',
    (m, n) => -2 * (m * m + n * n) * n * n * (3 * m * m - n * n), 'core-Re',
    'value = p*(-2n^2(3m^2-n^2))');
  deadP('p6-12-imdiff', 'p6', [1, 2], 'diff', 'im',
    (m, n) => -2 * (m * m + n * n) * m * n * (m * m - 3 * n * n), 'core-Im',
    'value = p*(-2mn(m^2-3n^2))');
  deadP('p6-12-resum', 'p6', [1, 2], 'sum', 're',
    (m, n) => 2 * (m * m + n * n) * m * m * (m * m - 3 * n * n), 'core-Re',
    'value = p*(2m^2(m^2-3n^2))');
  deadP('p6-12-imsum', 'p6', [1, 2], 'sum', 'im',
    (m, n) => 2 * (m * m + n * n) * m * n * (n * n - 3 * m * m), 'core-Im',
    'value = p*(2mn(n^2-3m^2))');

  // ===== i-mix bonus: w_f +- i*w_g (rotation-mixed A-coordinates) =====
  // p5 (0,1): w0 - i*w1 = (1-i)(m+n)*pi_bar^4 ; w0 + i*w1 = (1+i)(m-n)*pi_bar^4
  line('p5-01-imix-a', 'p5', [0, 1], 'idiff', 're', 'msn',
    (m, n) => (m + n) * (A4(m, n) + B4(m, n)), 'imix',
    'Re(w0-i w1) = (m+n)(A4+B4); |m+n| in {1,2,4,8}; quartic on the line');
  line('p5-01-imix-b', 'p5', [0, 1], 'idiff', 'im', 'msn',
    (m, n) => (m + n) * (B4(m, n) - A4(m, n)), 'imix', 'Im(w0-i w1) = (m+n)(B4-A4)');
  line('p5-01-imix-c', 'p5', [0, 1], 'isum', 're', 'mdn',
    (m, n) => (m - n) * (A4(m, n) - B4(m, n)), 'imix', 'Re(w0+i w1) = (m-n)(A4-B4)');
  line('p5-01-imix-d', 'p5', [0, 1], 'isum', 'im', 'mdn',
    (m, n) => (m - n) * (B4(m, n) + A4(m, n)), 'imix', 'Im(w0+i w1) = (m-n)(B4+A4)');
  // p5 (0,2): w0 - i*w2 = (1-i)(m^2+2mn-n^2)*pi_bar^3 ; w0 + i*w2 = (1+i)(m^2-2mn-n^2)*pi_bar^3
  line('p5-02-imix-a', 'p5', [0, 2], 'idiff', 're', 'msn',
    (m, n) => (m * m + 2 * m * n - n * n) * (m + n) * (m * m - 4 * m * n + n * n), 'imix',
    'Re(w0-i w2) = (m^2+2mn-n^2)(m+n)(m^2-4mn+n^2); |m+n| in {1,2,4,8}');
  line('p5-02-imix-b', 'p5', [0, 2], 'idiff', 'im', 'mdn',
    (m, n) => -(m * m + 2 * m * n - n * n) * (m - n) * (m * m + 4 * m * n + n * n), 'imix',
    'Im(w0-i w2) = -(m^2+2mn-n^2)(m-n)(m^2+4mn+n^2); |m-n| in {1,2,4,8}');
  line('p5-02-imix-c', 'p5', [0, 2], 'isum', 're', 'mdn',
    (m, n) => (m * m - 2 * m * n - n * n) * (m - n) * (m * m + 4 * m * n + n * n), 'imix',
    'Re(w0+i w2) = (m^2-2mn-n^2)(m-n)(m^2+4mn+n^2); |m-n| in {1,2,4,8}');
  line('p5-02-imix-d', 'p5', [0, 2], 'isum', 'im', 'msn',
    (m, n) => (m * m - 2 * m * n - n * n) * (m + n) * (m * m - 4 * m * n + n * n), 'imix',
    'Im(w0+i w2) = (m^2-2mn-n^2)(m+n)(m^2-4mn+n^2); |m+n| in {1,2,4,8}');
  // p5 (1,2): w1 - i*w2 = p(1-i)(m+n)*pi_bar^2 ; w1 + i*w2 = p(1+i)(m-n)*pi_bar^2
  deadP('p5-12-imix-a', 'p5', [1, 2], 'idiff', 're',
    (m, n) => (m * m + n * n) * (m + n) * (m * m - 2 * m * n - n * n), 'imix',
    'value = p(m+n)(m^2-2mn-n^2); p >= 5 does not divide 8');
  deadP('p5-12-imix-b', 'p5', [1, 2], 'idiff', 'im',
    (m, n) => -(m * m + n * n) * (m + n) * (m * m + 2 * m * n - n * n), 'imix',
    'value = -p(m+n)(m^2+2mn-n^2)');
  deadP('p5-12-imix-c', 'p5', [1, 2], 'isum', 're',
    (m, n) => (m * m + n * n) * (m - n) * (m * m + 2 * m * n - n * n), 'imix',
    'value = p(m-n)(m^2+2mn-n^2)');
  deadP('p5-12-imix-d', 'p5', [1, 2], 'isum', 'im',
    (m, n) => (m * m + n * n) * (m - n) * (m * m - 2 * m * n - n * n), 'imix',
    'value = p(m-n)(m^2-2mn-n^2)');
  // p6 (0,1): w0 - i*w1 = (1-i)(m+n)*pi_bar^5 ; w0 + i*w1 = (1+i)(m-n)*pi_bar^5
  line('p6-01-imix-a', 'p6', [0, 1], 'idiff', 're', 'msn',
    (m, n) => (m + n) * (A5(m, n) + B5(m, n)), 'imix',
    'Re(w0-i w1) = (m+n)(A5+B5); |m+n| in {1,2,4,8}; quartic on the line');
  line('p6-01-imix-b', 'p6', [0, 1], 'idiff', 'im', 'msn',
    (m, n) => (m + n) * (B5(m, n) - A5(m, n)), 'imix', 'Im(w0-i w1) = (m+n)(B5-A5)');
  line('p6-01-imix-c', 'p6', [0, 1], 'isum', 're', 'mdn',
    (m, n) => (m - n) * (A5(m, n) - B5(m, n)), 'imix', 'Re(w0+i w1) = (m-n)(A5-B5)');
  line('p6-01-imix-d', 'p6', [0, 1], 'isum', 'im', 'mdn',
    (m, n) => (m - n) * (B5(m, n) + A5(m, n)), 'imix', 'Im(w0+i w1) = (m-n)(B5+A5)');
  // p6 (0,2): w0 - i*w2 = (1-i)(m^2+2mn-n^2)*pi_bar^4 ; w0 + i*w2 = (1+i)(m^2-2mn-n^2)*pi_bar^4
  //   -> quadratic factor only: scoped out (odd-A lemma makes them unnecessary;
  //      in the m-odd frame their values are odd, hence never +-8).
  add('p6-02-imix-a', 'p6', [0, 2], 'idiff', 're', { type: 'scoped-out' },
    (m, n) => (m * m + 2 * m * n - n * n) * (A4(m, n) + B4(m, n)), 'imix-scoped',
    'quadratic*quartic Thue; unnecessary (odd-A lemma)');
  add('p6-02-imix-b', 'p6', [0, 2], 'idiff', 'im', { type: 'scoped-out' },
    (m, n) => (m * m + 2 * m * n - n * n) * (B4(m, n) - A4(m, n)), 'imix-scoped',
    'quadratic*quartic Thue; unnecessary (odd-A lemma)');
  add('p6-02-imix-c', 'p6', [0, 2], 'isum', 're', { type: 'scoped-out' },
    (m, n) => (m * m - 2 * m * n - n * n) * (A4(m, n) - B4(m, n)), 'imix-scoped',
    'quadratic*quartic Thue; unnecessary (odd-A lemma)');
  add('p6-02-imix-d', 'p6', [0, 2], 'isum', 'im', { type: 'scoped-out' },
    (m, n) => (m * m - 2 * m * n - n * n) * (B4(m, n) + A4(m, n)), 'imix-scoped',
    'quadratic*quartic Thue; unnecessary (odd-A lemma)');
  // p6 (1,2): w1 - i*w2 = p(1-i)(m+n)*pi_bar^3 ; w1 + i*w2 = p(1+i)(m-n)*pi_bar^3
  deadP('p6-12-imix-a', 'p6', [1, 2], 'idiff', 're',
    (m, n) => (m * m + n * n) * (m + n) * (m + n) * (m * m - 4 * m * n + n * n), 'imix',
    'value = p(m+n)^2(m^2-4mn+n^2); p >= 5 does not divide 8');
  deadP('p6-12-imix-b', 'p6', [1, 2], 'idiff', 'im',
    (m, n) => -(m * m + n * n) * (m + n) * (m - n) * (m * m + 4 * m * n + n * n), 'imix',
    'value = -p(m+n)(m-n)(m^2+4mn+n^2)');
  deadP('p6-12-imix-c', 'p6', [1, 2], 'isum', 're',
    (m, n) => (m * m + n * n) * (m - n) * (m - n) * (m * m + 4 * m * n + n * n), 'imix',
    'value = p(m-n)^2(m^2+4mn+n^2)');
  deadP('p6-12-imix-d', 'p6', [1, 2], 'isum', 'im',
    (m, n) => (m * m + n * n) * (m - n) * (m + n) * (m * m - 4 * m * n + n * n), 'imix',
    'value = p(m-n)(m+n)(m^2-4mn+n^2)');
  return E;
}

// ---------- exact univariate polynomial recovery (BigInt, deg <= 6) ----------
// Solves the Vandermonde system at x = 0..K-1 exactly; returns BigInt coeffs
// [c0..c_{K-1}] or null if not integer-exact.
function polyRecover(vals) {
  const K = vals.length;
  const A = [];
  for (let i = 0; i < K; i++) {
    const row = [];
    for (let k = 0; k < K; k++) row.push(BigInt(Math.pow(i, k)));
    row.push(BigInt(vals[i]));
    A.push(row);
  }
  for (let col = 0; col < K; col++) {
    let piv = -1;
    for (let r = col; r < K; r++) if (A[r][col] !== 0n) { piv = r; break; }
    if (piv === -1) return null;
    [A[col], A[piv]] = [A[piv], A[col]];
    for (let r = 0; r < K; r++) if (r !== col && A[r][col] !== 0n) {
      const f = A[r][col], g = A[col][col];
      for (let c = 0; c <= K; c++) A[r][c] = A[r][c] * g - A[col][c] * f;
    }
  }
  const out = [];
  for (let i = 0; i < K; i++) {
    if (A[i][i] === 0n) return null;
    if (A[i][K] % A[i][i] !== 0n) return null;
    out.push(A[i][K] / A[i][i]);
  }
  return out;
}
const babs = x => (x < 0n ? -x : x);
// Generous Cauchy bound for roots of Q(t) -+ 8 where Q has BigInt coeffs:
// |t| <= 1 + (sum_{i<d} |c_i| + 8) / |c_d|.
function cauchyBound(coefs) {
  let d = coefs.length - 1;
  while (d > 0 && coefs[d] === 0n) d--;
  if (d === 0) return null; // constant polynomial (handled by caller)
  let s = 8n;
  for (let i = 0; i < d; i++) s += babs(coefs[i]);
  return Number(1n + s / babs(coefs[d]) + 1n);
}

// ---------- p56 mode ----------
function solveP56() {
  const eqs = p56Equations();
  const results = [];
  let factFails = 0;
  for (const eq of eqs) {
    const rec = { id: eq.id, group: eq.group, note: eq.note, status: '', factCheck: '', solutions: [] };
    // 1. factorization identity check on a grid (machine-verifies the hand proof)
    let factOk = true;
    for (let m = -12; m <= 12 && factOk; m++)
      for (let n = -12; n <= 12; n++) {
        if (eqVal(eq.kind, m, n, eq.pair[0], eq.pair[1], eq.combo, eq.comp) !== eq.cf(m, n)) {
          factOk = false; break;
        }
      }
    rec.factCheck = factOk ? 'PASS' : 'FAIL';
    if (!factOk) { rec.status = 'FACT-CHECK-FAIL'; factFails++; results.push(rec); continue; }
    // 2. complete region scan
    const sols = new Map();
    const test = (m, n) => {
      if (Math.abs(eqVal(eq.kind, m, n, eq.pair[0], eq.pair[1], eq.combo, eq.comp)) === 8) {
        const k = m + ',' + n;
        if (!sols.has(k)) sols.set(k, { m, n });
      }
    };
    // generic: parameterized lines (lin / line types). Each entry:
    //   pts(t) -> [m, n]; the value along it is a deg<=6 integer polynomial.
    const lines = [];
    if (eq.region.type === 'box') {
      for (let m = -eq.region.m; m <= eq.region.m; m++)
        for (let n = -eq.region.n; n <= eq.region.n; n++) test(m, n);
    } else if (eq.region.type === 'dead') {
      if (eq.region.by === 'p') {
        for (let m = -2; m <= 2; m++) for (let n = -2; n <= 2; n++) test(m, n);
      } // by === '16': no solutions possible at all
    } else if (eq.region.type === 'lin') {
      for (const av of eq.region.vals) for (const sg of [1, -1]) {
        const c = sg * av;
        if (eq.region.var === 'n') lines.push(t => [t, c]);
        else if (eq.region.var === 'm') lines.push(t => [c, t]);
        else if (eq.region.var === 'n2') {
          const nn = Math.round(Math.sqrt(av)) * sg;
          lines.push(t => [t, nn]);
        }
      }
    } else if (eq.region.type === 'line') {
      for (const d of [1, 2, 4, 8]) for (const sg of [1, -1]) {
        const dd = sg * d;
        if (eq.region.lin === 'msn') lines.push(t => [t, dd - t]);
        else lines.push(t => [t, t - dd]);
      }
    }
    let boundInfo = [];
    for (const P of lines) {
      // sample t = 0..6, recover exact polynomial, Cauchy bound, scan
      const vals = [];
      for (let t = 0; t < 7; t++) {
        const [m, n] = P(t);
        vals.push(eqVal(eq.kind, m, n, eq.pair[0], eq.pair[1], eq.combo, eq.comp));
      }
      const coefs = polyRecover(vals);
      if (coefs === null) { rec.status = 'POLY-RECOVER-FAIL'; break; }
      if (coefs.every(c => c === 0n)) continue; // identically 0 on this line
      let d = coefs.length - 1;
      while (d > 0 && coefs[d] === 0n) d--;
      if (d === 0) {
        // constant on the line: solutions only if |c0| = 8 (flag if so)
        if (babs(coefs[0]) === 8n) { rec.status = 'CONSTANT-8-LINE'; }
        continue;
      }
      const B = cauchyBound(coefs);
      boundInfo.push(B);
      for (let t = -B; t <= B; t++) { const [m, n] = P(t); test(m, n); }
    }
    rec.solutions = [...sols.values()];
    if (!rec.status) rec.status = rec.solutions.length === 0 ? 'NO-SOLUTIONS' : 'HAS-SOLUTIONS';
    if (boundInfo.length) rec.maxScanBound = Math.max(...boundInfo);
    results.push(rec);
  }
  // classify solutions by p = m^2 + n^2
  const cls = [];
  for (const rec of results) for (const s of rec.solutions) {
    const p = s.m * s.m + s.n * s.n;
    let kind;
    if (s.m === 0 || s.n === 0) kind = 'zero-coordinate';
    else if (p === 1) kind = 'unit';
    else if (p === 2) kind = 'p2';
    else if (isPrime(p) && p % 4 === 1) kind = 'PRIME-1mod4';
    else if (isPrime(p)) kind = 'prime-3mod4';
    else kind = 'composite';
    cls.push({ eq: rec.id, group: rec.group, m: s.m, n: s.n, p, kind });
  }
  const primeSols = cls.filter(c => c.kind === 'PRIME-1mod4');
  const byGroup = {};
  for (const g of ['core-Re', 'core-Im', 'imix', 'imix-scoped']) {
    const grp = results.filter(r => r.group === g);
    byGroup[g] = {
      equations: grp.length,
      factFails: grp.filter(r => r.factCheck === 'FAIL').length,
      noSolutions: grp.filter(r => r.status === 'NO-SOLUTIONS').length,
      primeSolutions: cls.filter(c => c.group === g && c.kind === 'PRIME-1mod4').length,
      solutionKinds: tally(cls.filter(c => c.group === g).map(c => c.kind)),
    };
  }
  return {
    mode: 'p56',
    equations: results.length,
    factCheckFails: factFails,
    byGroup,
    solutionClasses: tally(cls.map(c => c.kind)),
    allSolutions: cls,
    primeSolutions: primeSols,
    perEquation: results.map(r => ({ id: r.id, status: r.status, factCheck: r.factCheck, n: r.solutions.length, maxScanBound: r.maxScanBound || null })),
    verdict: (factFails === 0 && primeSols.length === 0)
      ? 'P56-DEATH: all factorizations verified; no equation has a solution with p = m^2+n^2 prime = 1 mod 4'
      : 'FAIL',
  };
}
function tally(arr) { const t = {}; for (const a of arr) t[a] = (t[a] || 0) + 1; return t; }

// ---------- p56scan mode: brute-force consistency ----------
function p56scan(B) {
  const eqs = p56Equations();
  const p56 = solveP56(); // reference solution set
  const ref = new Set(p56.allSolutions.map(s => s.eq + '|' + s.m + ',' + s.n));
  const found = [];
  const scopedOut = [];
  for (const eq of eqs) {
    for (let m = -B; m <= B; m++) for (let n = -B; n <= B; n++) {
      if (Math.abs(eqVal(eq.kind, m, n, eq.pair[0], eq.pair[1], eq.combo, eq.comp)) === 8)
        (eq.region.type === 'scoped-out' ? scopedOut : found).push({ eq: eq.id, m, n });
    }
  }
  const extras = found.filter(f => !ref.has(f.eq + '|' + f.m + ',' + f.n));
  const inside = found.filter(f => ref.has(f.eq + '|' + f.m + ',' + f.n));
  return {
    mode: 'p56scan', B,
    bruteSolutions: found.length,
    subsetOfP56: inside.length,
    missedByP56: extras,
    scopedOutBruteSolutions: scopedOut,
    verdict: extras.length === 0
      ? 'PASS: every brute-force solution of the solved equations (|m|,|n| <= ' + B + ') is contained in the p56 solution set'
      : 'FAIL: p56 region missed solutions',
  };
}

// ---------- class construction (k3form5.js logic + rep-source tracking) ----------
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
const KERNEL4 = [
  { id: 'K42a', z: -2, Dy: 0 }, { id: 'K42b', z: -1, Dy: 0 },
  { id: 'K42c', z: -1, Dy: 1 }, { id: 'K42d', z: -3, Dy: 0 },
];
function kernelHit(an) {
  for (const K of KERNEL4) if (an.z === K.z && an.Dy === K.Dy && an.D <= 3) return K.id;
  return null;
}
function gap8Pairs(pts) {
  const out = [];
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++)
    if (Math.abs(pts[i].A - pts[j].A) === 8) {
      const names = [];
      for (const u of pts[i].src) for (const v of pts[j].src) if (u !== v) names.push('ABC'[u] + 'ABC'[v]);
      out.push({ i, j, names, A: [pts[i].A, pts[j].A] });
    }
  return out;
}
// enumerate pi over m^2+n^2 = p prime = 1 mod 4 (same as k3form5.js)
function pisOf(p) {
  const out = [];
  for (let m = 1; m * m < p; m++) {
    const n2 = p - m * m, n = Math.sqrt(n2);
    if (Number.isInteger(n) && n > 0) { out.push([m, n]); if (n !== m) out.push([m, -n]); }
  }
  return out;
}

// ---------- p56class mode: class-level bounded check for p^5 / p^6 ----------
function p56class(PMAX) {
  const res = { mode: 'p56class', PMAX, classes: 0, k3: 0, dx2: 0, gap8: 0, kernelHits: [], dx2sample: [] };
  for (let p = 5; p <= PMAX; p += 4) {
    if (!isPrime(p)) continue;
    for (const [m, n] of pisOf(p)) {
      for (const kind of ['p5', 'p6']) {
        const reps = formReps(kind, m, n, 0, 0);
        for (const w0x of [1, 3]) {
          const pts = classPointsFromReps(reps, 4, w0x);
          if (pts.length === 0) continue;
          res.classes++;
          if (pts.length !== 3) continue;
          res.k3++;
          const an = analyze(pts);
          const gaps = gap8Pairs(pts);
          if (gaps.length > 0) {
            res.gap8++;
            res.kernelHits.push({ kind, p, m, n, w0x, gaps, shape: [an.z, an.Dx, an.Dy], D: an.D });
          }
          if (an.Dx !== 2) continue;
          res.dx2++;
          if (res.dx2sample.length < 400)
            res.dx2sample.push({ kind, p, m, n, w0x, z: an.z, Dy: an.Dy, D: an.D, gaps: gaps.length });
        }
      }
    }
  }
  res.verdict = res.gap8 === 0
    ? 'PASS: no k=3 class of p^5/p^6 (p <= ' + PMAX + ') contains a gap-8 pair'
    : 'FAIL: gap-8 pairs found at class level';
  return res;
}

// ---------- pq2check mode: bounded exhaustive PQ2-AC + PQ2-FORM ----------
function familyCheck(m, n, r, s, q) {
  // Normalize to m odd (class(m,n) = class(n,m) by the i*conj(pi) symmetry).
  const mm = (m % 2 === 0) ? n : m, nn = (m % 2 === 0) ? m : n;
  // t = odd component of rho (either placement), even component must be 2.
  const cands = [];
  if (Math.abs(r) % 2 === 1) cands.push([Math.abs(r), Math.abs(s)]);
  if (Math.abs(s) % 2 === 1) cands.push([Math.abs(s), Math.abs(r)]);
  for (const [t, ev] of cands) {
    if (q !== t * t + 4) continue;
    if (ev !== 2) continue;
    if (Math.abs(2 * mm - t * nn) === 2 || Math.abs(2 * mm + t * nn) === 2)
      return { t, mOdd: mm, nEven: nn };
  }
  return null;
}
function pq2check(B) {
  const res = { mode: 'pq2check', B, classes: 0, k3: 0, dx2: 0, gap8: 0,
    acPairs: 0, nonFamily: 0, kernelHits: [], violations: [], dx2gap8: [], famTally: {} };
  for (let m = -B; m <= B; m++) for (let n = -B; n <= B; n++) {
    const p = m * m + n * n;
    if (p < 5 || !isPrime(p) || p % 4 !== 1) continue;
    for (let r = -B; r <= B; r++) for (let s = -B; s <= B; s++) {
      const q = r * r + s * s;
      if (q < 5 || !isPrime(q) || q % 4 !== 1 || q === p) continue;
      const reps = formReps('pq2', m, n, r, s);
      for (const w0x of [1, 3]) {
        const pts = classPointsFromReps(reps, 4, w0x);
        if (pts.length === 0) continue;
        res.classes++;
        if (pts.length !== 3) continue;
        res.k3++;
        const an = analyze(pts);
        const gaps = gap8Pairs(pts);
        const kh = kernelHit(an);
        if (kh) res.kernelHits.push({ m, n, r, s, w0x, kernel: kh, shape: [an.z, an.Dx, an.Dy], D: an.D });
        if (an.Dx === 2) {
          res.dx2++;
          if (gaps.length) res.dx2gap8.push({ m, n, r, s, w0x, gaps, shape: [an.z, an.Dx, an.Dy], D: an.D });
        }
        if (gaps.length === 0) continue;
        res.gap8++;
        // PQ2-AC: no gap-8 pair may be carried by the (A,C) pair (sources 0,2)
        const ac = gaps.some(g => g.names.length > 0 && g.names.every(x => x === 'AC' || x === 'CA'));
        if (ac) { res.acPairs++; res.violations.push({ type: 'AC-pair', m, n, r, s, w0x, gaps }); }
        // PQ2-FORM: family forced
        const fam = familyCheck(m, n, r, s, q);
        if (fam) { res.famTally[fam.t] = (res.famTally[fam.t] || 0) + 1; }
        else { res.nonFamily++; res.violations.push({ type: 'non-family', m, n, r, s, w0x, gaps, shape: [an.z, an.Dx, an.Dy], D: an.D }); }
      }
    }
  }
  res.verdict = (res.acPairs === 0 && res.nonFamily === 0 && res.kernelHits.length === 0)
    ? 'PASS: 0 (A,C) gap-8 pairs; every gap-8 class in-family; 0 kernel hits (|m|,|n|,|r|,|s| <= ' + B + ')'
    : 'FAIL';
  return res;
}

// ---------- pq2fam mode: family-direct deep scan ----------
function pq2fam(TMAX, NMAX) {
  const res = { mode: 'pq2fam', TMAX, NMAX, tList: [], famCandidates: 0, classes: 0,
    k3: 0, kNot3: 0, dx2: 0, dx2gap8: 0, kernelHits: [], zHist: {}, dyHist: {},
    dHist: {}, pairTally: {}, minZ: null, maxZ: null, dx2sample: [] };
  for (let t = 1; t <= TMAX; t += 2) {
    const q = t * t + 4;
    if (!isPrimeBig(q) || q % 4 !== 1) continue;
    res.tList.push(t);
    for (let n = -NMAX; n <= NMAX; n += 2) {
      if (n === 0) continue;
      for (const branch of [2, -2]) {
        const num = t * n + branch;
        if (num % 2 !== 0) continue;
        const m = num / 2;
        if (m === 0) continue;
        const p = m * m + n * n;
        if (p < 5 || p === q || !isPrimeBig(p) || p % 4 !== 1) continue;
        res.famCandidates++;
        const reps = formReps('pq2', m, n, t, 2);
        for (const w0x of [1, 3]) {
          const pts = classPointsFromReps(reps, 4, w0x);
          if (pts.length === 0) continue;
          res.classes++;
          if (pts.length !== 3) { res.kNot3++; continue; }
          res.k3++;
          const an = analyze(pts);
          const gaps = gap8Pairs(pts);
          const kh = kernelHit(an);
          if (kh) res.kernelHits.push({ t, m, n, w0x, kernel: kh, shape: [an.z, an.Dx, an.Dy], D: an.D });
          for (const g of gaps) for (const nm of g.names) res.pairTally[nm] = (res.pairTally[nm] || 0) + 1;
          if (an.Dx !== 2) continue;
          res.dx2++;
          if (gaps.length) res.dx2gap8++;
          const zk = an.z <= -11 ? 'z<=-11' : an.z >= 0 ? 'z>=0' : 'z in (-11,0)';
          res.zHist[zk] = (res.zHist[zk] || 0) + 1;
          res.dyHist[an.Dy] = (res.dyHist[an.Dy] || 0) + 1;
          res.dHist[an.D <= 3 ? 'D<=3' : 'D>=4'] = (res.dHist[an.D <= 3 ? 'D<=3' : 'D>=4'] || 0) + 1;
          if (res.minZ === null || an.z < res.minZ) res.minZ = an.z;
          if (res.maxZ === null || an.z > res.maxZ) res.maxZ = an.z;
          if (res.dx2sample.length < 600)
            res.dx2sample.push({ t, m, n, w0x, z: an.z, Dy: an.Dy, D: an.D, gaps: gaps.map(g => g.names) });
        }
      }
    }
  }
  res.verdict = res.kernelHits.length === 0
    ? 'PASS: 0 kernel hits in family scan (t <= ' + TMAX + ', |n| <= ' + NMAX + ')'
    : 'FAIL: kernel hits found';
  return res;
}

function main() {
  const mode = process.argv[2] || 'p56';
  let res;
  if (mode === 'p56') res = solveP56();
  else if (mode === 'p56scan') res = p56scan(parseInt(process.argv[3] || '60', 10));
  else if (mode === 'p56class') res = p56class(parseInt(process.argv[3] || '300', 10));
  else if (mode === 'pq2check') res = pq2check(parseInt(process.argv[3] || '24', 10));
  else if (mode === 'pq2fam') res = pq2fam(parseInt(process.argv[3] || '300', 10), parseInt(process.argv[4] || '6000', 10));
  else { console.error('unknown mode'); process.exit(1); }
  fs.mkdirSync(OUT, { recursive: true });
  const args = process.argv.slice(3).join('-');
  const fname = `${mode}${args ? '-' + args : ''}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 1000 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
