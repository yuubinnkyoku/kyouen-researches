// Constructive Z[sqrt2] combo -> window system (K8269 kit, third
// independent system).  For each span s (factorization dump from
// factor_mult.js), build ALL norm-(s^2+8) elements from the divisor
// combos (prime elements above each split prime p = 1 (mod 8), inert
// squares, the (sqrt2)^a part), reduce each combo orbit into the
// fundamental window (0 < W < X/2) by unit steps eps^{+-2}, and count
// window hits.  Every hit is converted back through the published Pell
// bijection to a canonical solution (a1, a2) and compared with the
// root-class census solution sets.
//
// All element arithmetic in BigInt.
'use strict';

// BigInt Tonelli-Shanks: sqrt of a mod p (p odd prime, a QR).
function sqrtModPBig(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0n) return 0n;
  function powmod(b, e, m) { b %= m; let r = 1n; while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; } return r; }
  if (powmod(a, (p - 1n) / 2n, p) !== 1n) return null;
  if (p % 4n === 3n) return powmod(a, (p + 1n) / 4n, p);
  let q = p - 1n, s = 0n;
  while (q % 2n === 0n) { q /= 2n; s++; }
  let z = 2n;
  while (powmod(z, (p - 1n) / 2n, p) !== p - 1n) z++;
  let m = s, c = powmod(z, q, p), t = powmod(a, q, p), r = powmod(a, (q + 1n) / 2n, p);
  while (t !== 1n) {
    let i = 0n, tt = t;
    while (tt !== 1n) { tt = (tt * tt) % p; i++; }
    const b = powmod(c, 1n << (m - i - 1n), p);
    m = i; c = (b * b) % p; t = (t * c) % p; r = (r * b) % p;
  }
  return r;
}

// floor division for BigInt (native / truncates toward zero)
function floorDiv(c, d) { let q = c / d; if ((c % d !== 0n) && ((c < 0n) !== (d < 0n))) q -= 1n; return q; }
// divide c by d, rounded to nearest (floor((2c+d)/(2d)))
function divRound(c, d) {
  return floorDiv(2n * c + d, 2n * d);
}

// Norm-Euclidean gcd in Z[sqrt2] of (p, z+sqrt2): returns [A, B] with
// A + B*sqrt2 of norm +p or -p (prime element above p).
function primeElementAbove(p) {
  const z = sqrtModPBig(2n, p);
  if (z === null) throw new Error("2 not QR mod " + p);
  let a = [p, 0n], b = [z, 1n];
  for (let it = 0; it < 500; it++) {
    const [b0, b1] = b;
    if (b0 === 0n && b1 === 0n) break;
    const Nb = b0 * b0 - 2n * b1 * b1;
    const c0 = a[0] * b0 - 2n * a[1] * b1;
    const c1 = a[1] * b0 - a[0] * b1;
    const q0 = divRound(c0, Nb), q1 = divRound(c1, Nb);
    const r = [a[0] - (q0 * b0 + 2n * q1 * b1), a[1] - (q0 * b1 + q1 * b0)];
    if (r[0] === 0n && r[1] === 0n) { a = b; break; }
    a = b; b = r;
  }
  // a should now be the gcd, of norm +-p
  const N = a[0] * a[0] - 2n * a[1] * a[1];
  const absN = N < 0n ? -N : N;
  if (absN !== p) throw new Error("prime element fail p=" + p + " got N=" + N);
  if (N < 0n) {
    // multiply by eps = 1+sqrt2 (norm -1) to flip sign
    a = [a[0] + 2n * a[1], a[0] + a[1]];
  }
  return a;
}

// element multiply: (a0+a1 sqrt2)(b0+b1 sqrt2)
function emul(a, b) { return [a[0] * b[0] + 2n * a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }

// Reduce an element (norm n) to the fundamental window member
// (X > 0, 0 < W < X/2) of its orbit under +-eps^{2k}; returns [X, W] or
// null if the orbit has no such member (conjugate-pair loser /
// self-conjugate orbit).  eps^2 = (3, 2), eps^{-2} = (3, -2).
function windowRep(core, n) {
  let [X, W] = core;
  const seen = new Set();
  for (let it = 0; it < 500; it++) {
    if (X < 0n) { X = -X; W = -W; }
    if (X * X - 2n * W * W !== n) throw new Error("norm drift");
    if (W > 0n && 2n * W < X) return [X, W];
    const key = X.toString() + "/" + W.toString();
    if (seen.has(key)) return null;
    seen.add(key);
    if (W <= 0n) { [X, W] = [3n * X + 4n * W, 2n * X + 3n * W]; }
    else { [X, W] = [3n * X - 4n * W, -2n * X + 3n * W]; }
  }
  return null;
}

// For one span s with factorization [[p, e], ...] (p=2 included) and
// n = s^2+8: enumerate all combos, return { hits: [[a1,a2,u,X,W], ...],
// combos, losers, selfConj }
function spanCombos(s, n, fac) {
  let a2 = 0; const split = [], inert = [];
  for (const [p, e] of fac) {
    if (p === 2) { a2 = e; continue; }
    const m8 = p % 8;
    if (m8 === 1) split.push([BigInt(p), e]);
    else if (m8 === 3) { if (e % 2 === 1) return { hits: [], combos: 0, losers: 0, selfConj: 0, inertOdd: true }; inert.push([BigInt(p), e / 2]); }
    else throw new Error("impossible prime residue p=" + p);
  }
  // base: (sqrt2)^a2 * inert part
  let base;
  if (a2 % 2 === 0) base = [1n << BigInt(a2 / 2), 0n];
  else base = [0n, 1n << BigInt((a2 - 1) / 2)];
  for (const [q, f] of inert) { let qf = 1n; for (let i = 0; i < f; i++) qf *= q; base = emul(base, [qf, 0n]); }
  // prime elements (memoized outside)
  const pis = split.map(([p]) => primeElementAbove(p));
  const pisC = pis.map(([A, B]) => [A, -B]);
  // enumerate combos
  const D = split.reduce((acc, [, e]) => acc * (e + 1), 1);
  const hits = []; let losers = 0, selfConj = 0;
  const idx = split.map(() => 0);
  for (let c = 0; c < D; c++) {
    // combo -> element
    let el = base;
    let isSelf = true;
    for (let j = 0; j < split.length; j++) {
      const e = split[j][1], i = idx[j];
      if (2 * i !== e) isSelf = false;
      el = emul(el, emul(powEl(pis[j], i), powEl(pisC[j], e - i)));
    }
    // fix norm sign: N(el) should be +n (N(pi_p) = +p each, inert q^{2f} = +q^{2f},
    // (sqrt2)^a2 has norm (-2)^a2 -> sign (-1)^a2; multiply by eps if needed)
    if (a2 % 2 === 1) el = emul([1n, 1n], el); // eps flips norm sign
    const rep = windowRep(el, n);
    if (rep === null) { losers++; if (isSelf) selfConj++; }
    else {
      const [X, W] = rep;
      // window assertions (theorem: automatic) - recorded, not assumed
      const Xn = X, Wn = W;
      const u = (Xn - BigInt(s)) / 2n, a2v = Wn - u, a1v = (Wn - Xn + BigInt(s)) / 2n;
      hits.push({ X: Xn, W: Wn, u, a1: a1v, a2: a2v, self: isSelf });
    }
    // odometer
    for (let j = split.length - 1; j >= 0; j--) {
      idx[j]++;
      if (idx[j] <= split[j][1]) break;
      idx[j] = 0;
    }
  }
  return { hits, combos: D, losers, selfConj, inertOdd: false };
}
function powEl(el, k) { let r = [1n, 0n]; for (let i = 0; i < k; i++) r = emul(r, el); return r; }

module.exports = { primeElementAbove, windowRep, spanCombos, emul, sqrtModPBig };

if (require.main === module) {
  // smoke test: s=3 (n=17), s=915 (n=17^2*2897), s=63 (41*97), s=48 (2^3*17^2)
  const tests = [
    [3, 17n, [[2, 0], [17, 1]]],
    [63, 3977n, [[2, 0], [41, 1], [97, 1]]],
    [915, 837233n, [[2, 0], [17, 2], [2897, 1]]],
    [48, 2312n, [[2, 3], [17, 2]]],
  ];
  for (const [s, n, fac] of tests) {
    const r = spanCombos(s, n, fac);
    console.log("s=" + s, "combos=" + r.combos, "hits=" + r.hits.length, "losers=" + r.losers,
      "sols=" + JSON.stringify(r.hits.map(h => [h.a1.toString(), h.a2.toString()])));
  }
}
