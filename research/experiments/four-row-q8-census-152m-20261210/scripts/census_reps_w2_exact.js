// census_reps_w2_exact.js — W2-loop independent enumerator, exact pair arithmetic — COMPLETE enumeration of 4-row 8-point-circle chord templates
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

// ---------- SPF sieve (ODD numbers only: spf[k] = spf of 2k+1; halves memory) ----------
const N = B + 2;
const spf = new Int32Array((N >> 1) + 1); // index k <-> odd number 2k+1
for (let i = 3; i * i <= N; i += 2) {
  if (spf[i >> 1] === 0) { // i is prime (odd index i>>1)
    for (let j = i * i; j <= N; j += 2 * i) {
      const k = j >> 1;
      if (spf[k] === 0) spf[k] = i;
    }
  }
}
// validity flag: all primes p===3 mod 4 have even exponent
// (bit-packed: 1 bit per integer, saves ~7/8 memory for large B)
const valid = new Uint8Array((N >> 3) + 2);
function setValid(m) { valid[m >> 3] |= 1 << (m & 7); }
function isValid(m) { return (valid[m >> 3] >> (m & 7)) & 1; }
// valid(m) for even m equals valid(odd part): 2-exponents never affect the
// p===3 mod 4 parity condition. Reduce before lookup so even q is covered.
function isValidAny(m) {
  while ((m & 1) === 0 && m > 1) m >>= 1;
  return isValid(m);
}
setValid(1);
setValid(2);
for (let m = 3; m <= N; m += 2) {
  let x = m, ok = true;
  while (x > 1) {
    const p = spf[x >> 1] || x;
    let e = 0;
    while (x % p === 0) { x /= p; e++; }
    if ((p & 3) === 3 && (e & 1)) { ok = false; break; }
  }
  if (ok) setValid(m);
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
function factorize(m) { // -> Map prime->exp (odd-SPF based; 2 handled separately)
  const f = new Map();
  let x = m;
  if ((x & 1) === 0) {
    let e = 0;
    while ((x & 1) === 0) { x >>= 1; e++; }
    f.set(2, e);
  }
  while (x > 1) {
    const p = spf[x >> 1] || x;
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
    out.set(hi, [hi, lo]); // hi alone is a valid key: lo = sqrt(n-hi^2) is determined
  }
  return [...out.values()];
}

// ---------- exact pair arithmetic (values < 2^28, squares < 2^56) ----------
// A pair (h, l) represents h*2^28 + l exactly. Needed because 2*W^2 and
// W^2 exceed 2^53 for W > ~6.7e7 / 9.5e7, where double arithmetic rounds.
const PAIR_BASE = 268435456; // 2^28
function sqPair(v) { // v in [0, 2^28) -> [h, l] with h*2^28 + l = v*v
  const v1 = v >>> 14, v0 = v & 16383;
  const A = v1 * v1;                    // < 2^28
  const Bm = 2 * v1 * v0;              // < 2^29
  const d = (Bm & 16383) * 16384 + v0 * v0; // < 2^29
  return [A + (Bm >>> 14) + (d >>> 28), d & (PAIR_BASE - 1)];
}
// exact W3 with W3^2 = 2*y^2 - q^2 - 8, given sq = sqPair(q); 0 if not a perfect square / < 1
function c2exact(y, sq) {
  const sy = sqPair(y);
  // double sy
  let h = sy[0] * 2, l = sy[1] * 2;
  if (l >= PAIR_BASE) { l -= PAIR_BASE; h += 1; }
  // subtract sq
  if (h < sq[0] || (h === sq[0] && l < sq[1])) return 0; // negative
  l -= sq[1];
  if (l < 0) { l += PAIR_BASE; h -= 1; }
  h -= sq[0];
  // subtract 8
  l -= 8;
  if (l < 0) { l += PAIR_BASE; h -= 1; }
  if (h < 0 || (h === 0 && l === 0)) return 0; // t2 < 1
  // guess sqrt from the rounded double value (error < 1 for t >= 32)
  let g = Math.floor(Math.sqrt(h * PAIR_BASE + l));
  if (g > 32) {
    for (let tt = g - 1; tt <= g + 1; tt++) {
      if (tt < 1) continue;
      const p = sqPair(tt);
      if (p[0] === h && p[1] === l) return tt;
    }
  } else {
    for (let tt = 0; tt <= 40; tt++) {
      const p = sqPair(tt);
      if (p[0] === h && p[1] === l) return tt;
    }
  }
  return 0;
}

// ---------- main enumeration ----------
const found = new Map();
let qValid = 0, repCount = 0;
for (let q = 3; q <= B; q++) {
  const m1 = q - 2, m2 = q + 2;
  if (!isValidAny(m1) || !isValidAny(m2)) continue;
  qValid++;
  const f1 = factorize(m1), f2 = factorize(m2);
  const fn = new Map();
  for (const [p, e] of f1) fn.set(p, e);
  for (const [p, e] of f2) fn.set(p, (fn.get(p) || 0) + e);
  fn.set(2, (fn.get(2) || 0) + 1);
  const reps = repsOf(fn);
  repCount += reps.length;
  const sq = sqPair(q); // exact q^2 as a pair (q = W2 here)
  for (const [x, y] of reps) { // (x, y) = candidate (W1, W3) in both orders
    if (y < 1) continue;
    // order 1: W1 = x, W3 = y; W0^2 = 2*W1^2 - W2^2 - 8
    let w0 = c2exact(x, sq);
    if (w0 >= 1 && w0 <= B && x <= B && y <= B) {
      found.set(w0 + ',' + x + ',' + q + ',' + y, [w0, x, q, y]);
    }
    // order 2: W1 = y, W3 = x
    w0 = c2exact(y, sq);
    if (w0 >= 1 && w0 <= B && x <= B && y <= B) {
      found.set(w0 + ',' + y + ',' + q + ',' + x, [w0, y, q, x]);
    }
  }
}
const t1 = Date.now();
const list = [...found.values()].sort((a, b) => a[3] - b[3] || a[0] - b[0]);
function sig27(w) { return w.map(v => (v * v) % 27).join(','); }
console.error('B=' + B + ' sieve_ms=' + (tSieve - t0) + ' main_ms=' + (t1 - tSieve) +
  ' q_valid=' + qValid + ' reps=' + repCount + ' templates=' + list.length);
for (const w of list) console.log(w.join(',') + ' sig27=(' + sig27(w) + ') par=' + (w[0] & 1));