// Kyouen coset fast-lane: case D / S0 reduction validation + family A/B exploration
// Common utilities: factorization, sum-of-two-squares reps, rungs, W/D computation.
'use strict';
const fs = require('fs');

// ---------- integer sqrt (BigInt) ----------
function bisqrt(n) { // n >= 0 BigInt
  if (n < 2n) return n;
  let x = n, y = (x + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}
function isPerfectSquare(n) { // n Number, n < 2^53
  if (n < 0) return false;
  const r = Math.round(Math.sqrt(n));
  return r * r === n || (r + 1) * (r + 1) === n || (r - 1) * (r - 1) === n;
}

// ---------- prime sieve ----------
let PRIMES = null;
function getPrimes(limit) {
  if (PRIMES && PRIMES[PRIMES.length - 1] >= limit) return PRIMES;
  const sz = limit + 1;
  const comp = new Uint8Array(sz);
  const out = [];
  for (let i = 2; i <= limit; i++) {
    if (!comp[i]) { out.push(i); if (i <= limit / i) for (let j = i * i; j <= limit; j += i) comp[j] = 1; }
  }
  PRIMES = out;
  return out;
}

// factorize n (n <= 1e12): returns Map prime->exp
function factorize(n) {
  const primes = getPrimes(1000000);
  const f = new Map();
  let N = n;
  for (const p of primes) {
    if (p * p > N) break;
    if (N % p === 0) { let e = 0; while (N % p === 0) { N /= p; e++; } f.set(p, e); }
  }
  if (N > 1) f.set(N, (f.get(N) || 0) + 1); // remaining is prime (n <= 1e12)
  return f;
}

// find (a,b) with a^2+b^2=p, p prime ≡ 1 mod 4
function sumSqPrime(p) {
  if (p === 2) return [1, 1];
  for (let a = 1; a * a * 2 <= p; a++) {
    const b2 = p - a * a;
    const b = Math.round(Math.sqrt(b2));
    if (b * b === b2) return [a, b];
  }
  // fallback: a from 0
  for (let a = 0; a * a <= p; a++) {
    const b2 = p - a * a;
    const b = Math.round(Math.sqrt(b2));
    if (b * b === b2) return [a, b];
  }
  throw new Error('sumSqPrime failed for ' + p);
}

// Gaussian multiply
function gmul(z1, z2) { return [z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0]]; }
function gpow(z, e) { let r = [1, 0]; let b = z; while (e > 0) { if (e & 1) r = gmul(r, b); b = gmul(b, b); e >>= 1; } return r; }

// All reps of m^2 = x^2 + y^2 (m odd). Returns array of [x, y] with x,y >= 0, including [0, m] and [m, 0].
// Uses Gaussian integer enumeration over primes ≡ 1 mod 4.
function repsOfM2(m) {
  const f = factorize(m);
  let D = 1; // product of q^f for q ≡ 3 mod 4
  const p1 = []; // [p, e] for p ≡ 1 mod 4
  for (const [p, e] of f) {
    if (p % 4 === 3) { let q = 1; for (let i = 0; i < e; i++) q *= p; D *= q; }
    else if (p % 4 === 1) p1.push([p, e]);
  }
  const base = m / D;
  // enumerate Gaussian divisors of base^2
  let reps = [[0, 0]]; // start accumulating
  let acc = [[1, 0]];
  // build list of (pi, piBar) powers
  const parts = [];
  for (const [p, e] of p1) {
    const [a, b] = sumSqPrime(p);
    const pi = [a, b], piB = [a, -b];
    const choices = [];
    for (let al = 0; al <= 2 * e; al++) choices.push(gmul(gpow(pi, al), gpow(piB, 2 * e - al)));
    parts.push(choices);
  }
  // cartesian product
  let cur = [[1, 0]];
  for (const choices of parts) {
    const nxt = [];
    for (const c of cur) for (const ch of choices) nxt.push(gmul(c, ch));
    cur = nxt;
  }
  const out = [];
  for (const [x, y] of cur) out.push([Math.abs(D * x), Math.abs(D * y)]);
  return out;
}

// B-rungs of coset (x ≡ 0 mod 4, y odd) on C_m, m odd.
// Returns Map rung x (>=0) -> height (odd). Includes rung 0 -> m.
function rungsOf(m) {
  const reps = repsOfM2(m);
  const rungs = new Map();
  rungs.set(0, m);
  for (const [x, y] of reps) {
    // x^2 + y^2 = m^2, one even one odd (m odd). Even coordinate is the rung.
    if (x % 4 === 0 && y % 2 === 1) { if (!rungs.has(x)) rungs.set(x, y); else if (rungs.get(x) !== y) throw new Error('rung mismatch m=' + m + ' x=' + x); }
    if (y % 4 === 0 && x % 2 === 1) { if (!rungs.has(y)) rungs.set(y, x); else if (rungs.get(y) !== x) throw new Error('rung mismatch m=' + m + ' x=' + y); }
  }
  return rungs;
}

// points of B (all (x, ±h) for each rung x, plus mirror x<0)
function pointsOf(m) {
  const rungs = rungsOf(m);
  const pts = [];
  for (const [x, h] of rungs) {
    if (x === 0) { pts.push([0, h], [0, -h]); }
    else { pts.push([x, h], [x, -h], [-x, h], [-x, -h]); }
  }
  return pts;
}

// W and D by brute force over 5-subsets (n points). Returns [W, D] or null if n<5.
function WD(pts) {
  const n = pts.length;
  if (n < 5) return null;
  const xs = new Array(n), ys = new Array(n), us = new Array(n), vs = new Array(n);
  for (let i = 0; i < n; i++) { xs[i] = pts[i][0]; ys[i] = pts[i][1]; us[i] = pts[i][0] - pts[i][1]; vs[i] = pts[i][0] + pts[i][1]; }
  let W = Infinity, D = Infinity;
  const idx = [0, 0, 0, 0, 0];
  // enumerate combinations
  const c = [0, 1, 2, 3, 4];
  while (true) {
    let xmin = Infinity, xmax = -Infinity, ymin = Infinity, ymax = -Infinity, umin = Infinity, umax = -Infinity, vmin = Infinity, vmax = -Infinity;
    for (let k = 0; k < 5; k++) {
      const i = c[k];
      if (xs[i] < xmin) xmin = xs[i];
      if (xs[i] > xmax) xmax = xs[i];
      if (ys[i] < ymin) ymin = ys[i];
      if (ys[i] > ymax) ymax = ys[i];
      if (us[i] < umin) umin = us[i];
      if (us[i] > umax) umax = us[i];
      if (vs[i] < vmin) vmin = vs[i];
      if (vs[i] > vmax) vmax = vs[i];
    }
    const span = Math.max(xmax - xmin, ymax - ymin);
    if (span < W) W = span;
    const srot = Math.max(umax - umin, vmax - vmin);
    if (srot < D) D = srot;
    // next combination
    let k = 4;
    while (k >= 0 && c[k] === n - 5 + k) k--;
    if (k < 0) break;
    c[k]++;
    for (let j = k + 1; j < 5; j++) c[j] = c[j - 1] + 1;
  }
  return [W, D];
}

// ---------- main dispatch ----------
const mode = process.argv[2];
const OUT = __dirname + '/';

if (mode === 'validate') {
  const ms = [5, 25, 65, 85, 425, 1325, 445, 1165, 7985, 20905, 143285];
  const res = [];
  for (const m of ms) {
    const pts = pointsOf(m);
    const wd = WD(pts);
    const rungs = [...rungsOf(m)].sort((a, b) => a[0] - b[0]);
    res.push({ m, npts: pts.length, W: wd[0], D: wd[1], gap: wd[1] - wd[0], Wmod4: wd[0] % 4, rungs: rungs.map(r => r[0] + ':' + r[1]).join(',') });
    console.log(JSON.stringify(res[res.length - 1]));
  }
  fs.writeFileSync(OUT + 'validate.json', JSON.stringify(res, null, 1));
}
