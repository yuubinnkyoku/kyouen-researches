// !! LEGACY / KNOWN-INEXACT !!
// This float version's c2 check (2*W2^2 - W1^2 - 8) exceeds 2^53 once
// W2 > 6.7e7, and its rep dedupe key (hi*1e8+lo) once hi > 9e7.
// At B=1.52e8 it LOST the 9/1 member-5 mirror (reported 16 templates).
// Use census_reps_exact.js instead. Kept to document the failure mode.
// census_reps.js — COMPLETE enumeration of 4-row 8-point-circle chord templates
// (W0,W1,W2,W3) with max chord <= B, via sum-of-two-squares reps.
//
// Math: template <=> c1: W2^2 = 2*W1^2 - W0^2 - 8 ; c2: W3^2 = 2*W2^2 - W1^2 - 8
//   (equivalent to W_r^2 = A + B r - 4 r^2, i.e. squares with constant 2nd diff -8).
// For q = W1: (W0, W2) satisfies W0^2 + W2^2 = 2 q^2 - 8 = 2 (q-2)(q+2).
// Parity is automatic: q odd <=> W0,W2 odd; q even <=> W0,W2 even; then c2 forces
// W3 same parity. So enumeration over reps of n = 2(q-2)(q+2) is COMPLETE.
// A rep (x,y) of n gives candidate templates (x,q,y,*) and (y,q,x,*); the 4th
// chord is checked by c2. All values < 2^53 so double arithmetic is exact.
'use strict';
const B = parseInt(process.argv[2], 10);
const t0 = Date.now();

// ---------- SPF sieve ----------
const N = B + 2;
const spf = new Int32Array(N + 1);
for (let i = 2; i * i <= N; i++) {
  if (spf[i] === 0) {
    for (let j = i * i; j <= N; j += i) if (spf[j] === 0) spf[j] = i;
  }
}
// validity flag: all primes p===3 mod 4 have even exponent
const valid = new Uint8Array(N + 1);
valid[1] = 1;
for (let m = 2; m <= N; m++) {
  let x = m, ok = true;
  while (x > 1) {
    const p = spf[x] || x;
    let e = 0;
    while (x % p === 0) { x /= p; e++; }
    if ((p & 3) === 3 && (e & 1)) { ok = false; break; }
  }
  valid[m] = ok ? 1 : 0;
}
const tSieve = Date.now();

// ---------- helpers ----------
function isqrt(v) { // v < 2^53, v >= 0
  let r = Math.floor(Math.sqrt(v));
  while (r * r > v) r--;
  while ((r + 1) * (r + 1) <= v) r++;
  return r;
}
function modpow(b, e, m) {
  let r = 1; b %= m;
  while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e = Math.floor(e / 2); }
  return r;
}
const cornCache = new Map();
function cornacchia(p) { // p ≡ 1 mod 4 prime -> [x, y], x>=y>=0, x^2+y^2=p
  let c = cornCache.get(p);
  if (c) return c;
  let res = null;
  let x0 = -1;
  for (let a = 2; a < 40; a++) {
    const y = modpow(a, (p - 1) / 4, p);
    if ((y * y) % p === p - 1) { x0 = y; break; }
  }
  if (x0 >= 0) {
    let a = p, b = x0 % p;
    while (b * b > p) { const t = a % b; a = b; b = t; }
    const y2 = p - b * b, y = isqrt(y2);
    if (b * b + y * y === p) res = [Math.max(b, y), Math.min(b, y)];
  }
  if (!res) { // fallback brute (should not happen for p≡1 mod 4)
    for (let u = isqrt(p); u >= 1; u--) { const y2 = p - u * u, y = isqrt(y2); if (y * y === y2) { res = [u, y]; break; } }
  }
  cornCache.set(p, res);
  return res;
}
function gmul(g1, g2) { return [g1[0]*g2[0]-g1[1]*g2[1], g1[0]*g2[1]+g1[1]*g2[0]]; }
function gpowbar(pi, b, e) { // pi^b * conj(pi)^(e-b)
  let r = [1, 0], z = pi, zb = [pi[0], -pi[1]];
  let eb = b, ec = e - b;
  while (eb > 0) { if (eb & 1) r = gmul(r, z); z = gmul(z, z); eb = Math.floor(eb/2); }
  while (ec > 0) { if (ec & 1) r = gmul(r, zb); zb = gmul(zb, zb); ec = Math.floor(ec/2); }
  return r;
}
function factorize(m) { // -> Map prime->exp (spf-based)
  const f = new Map();
  let x = m;
  while (x > 1) {
    const p = spf[x] || x;
    let e = 0;
    while (x % p === 0) { x /= p; e++; }
    f.set(p, e);
  }
  return f;
}
// all reps of n (factorization fn) as [x,y] x>=y>=0, distinct
function repsOf(fn) {
  const twoExp = fn.get(2) || 0;
  let R = 1; // 3mod4 even-part product r^(e/2)
  const ones = []; // [pi, e] for p≡1 mod 4
  for (const [p, e] of fn) {
    if (p === 2) continue;
    if ((p & 3) === 3) { for (let i = 0; i < e / 2; i++) R *= p; }
    else ones.push([cornacchia(p), e]);
  }
  let base;
  if (twoExp % 2 === 0) base = [Math.pow(2, twoExp / 2), 0];
  else base = [Math.pow(2, (twoExp - 1) / 2), Math.pow(2, (twoExp - 1) / 2)];
  let combos = [[1, 0]];
  for (const [pi, e] of ones) {
    const next = [];
    for (const g of combos) for (let b = 0; b <= e; b++) next.push(gmul(g, gpowbar(pi, b, e)));
    combos = next;
  }
  const out = new Map();
  for (const g of combos) {
    const pr = gmul(g, base); // full Gaussian product with the 2-part
    const x = Math.abs(pr[0]) * R, y = Math.abs(pr[1]) * R;
    const hi = Math.max(x, y), lo = Math.min(x, y);
    // key exact for B <= 6e7 (hi < 1.5e8 -> hi*1e8+lo < 2^53)
    out.set(hi * 1e8 + lo, [hi, lo]);
  }
  return [...out.values()];
}

// ---------- main enumeration ----------
const found = new Map();
let qValid = 0, repCount = 0;
for (let q = 3; q <= B; q++) {
  const m1 = q - 2, m2 = q + 2;
  if (!valid[m1] || !valid[m2]) continue;
  qValid++;
  const f1 = factorize(m1), f2 = factorize(m2);
  const fn = new Map();
  for (const [p, e] of f1) fn.set(p, e);
  for (const [p, e] of f2) fn.set(p, (fn.get(p) || 0) + e);
  fn.set(2, (fn.get(2) || 0) + 1);
  const reps = repsOf(fn);
  repCount += reps.length;
  const q2 = q * q;
  for (const [x, y] of reps) {
    if (y < 1) continue; // both chords must be >= 1
    let t2 = 2 * y * y - q2 - 8;
    if (t2 >= 1) {
      const t = isqrt(t2);
      if (t * t === t2 && t >= 1 && x <= B && y <= B && t <= B) {
        found.set(x + ',' + q + ',' + y + ',' + t, [x, q, y, t]);
      }
    }
    t2 = 2 * x * x - q2 - 8;
    if (t2 >= 1) {
      const t = isqrt(t2);
      if (t * t === t2 && t >= 1 && x <= B && y <= B && t <= B) {
        found.set(y + ',' + q + ',' + x + ',' + t, [y, q, x, t]);
      }
    }
  }
}
const t1 = Date.now();
const list = [...found.values()].sort((a, b) => a[3] - b[3] || a[0] - b[0]);
function sig27(w) { return w.map(v => (v * v) % 27).join(','); }
console.error('B=' + B + ' sieve_ms=' + (tSieve - t0) + ' main_ms=' + (t1 - tSieve) +
  ' q_valid=' + qValid + ' reps=' + repCount + ' templates=' + list.length);
for (const w of list) console.log(w.join(',') + ' sig27=(' + sig27(w) + ') par=' + (w[0] & 1));