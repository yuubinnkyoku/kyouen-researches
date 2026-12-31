// combo_verify.js — constructive verification of mult(s) for candidate winners.
// Adapted from the K8269 kit combo_windows.js to accept BigInt prime entries
// (winners of the 1e12/1e15 search have split primes up to ~5e17, beyond Number
// safety for the p % 8 comparisons).  Element arithmetic is BigInt throughout.
//
// For a span s with n = s^2+8 and full factorization fac = [[p(BigInt), e], ...]:
//   - build ALL norm-n elements from divisor combos (prime elements above each
//     split prime p = 1 mod 8, inert squares, the (sqrt2)^a part),
//   - reduce each combo orbit into the fundamental window (X > 0, 0 < W < X/2),
//   - convert each hit through the Pell bijection to a canonical solution
//     (a1, a2) and verify the canonical equation a2*(s-a2) = 2*a1*(s-a1) + 2
//     directly in BigInt.
// Gate: hits.length === mult(s) from the closed form, solutions distinct.
'use strict';
const { factorS, multFromFac } = require('./first_occurrence.js');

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
function floorDiv(c, d) { let q = c / d; if ((c % d !== 0n) && ((c < 0n) !== (d < 0n))) q -= 1n; return q; }
function divRound(c, d) { return floorDiv(2n * c + d, 2n * d); }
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
  const N = a[0] * a[0] - 2n * a[1] * a[1];
  const absN = N < 0n ? -N : N;
  if (absN !== p) throw new Error("prime element fail p=" + p + " got N=" + N);
  if (N < 0n) a = [a[0] + 2n * a[1], a[0] + a[1]];
  return a;
}
function emul(a, b) { return [a[0] * b[0] + 2n * a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function powEl(el, k) { let r = [1n, 0n]; for (let i = 0; i < k; i++) r = emul(r, el); return r; }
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
function spanCombosBig(s, n, fac) {
  // fac: [[p(BigInt), e(Number)], ...] including the 2-part
  let a2 = 0; const split = [], inert = [];
  for (const [p, e] of fac) {
    if (p === 2n) { a2 = e; continue; }
    const m8 = p % 8n;
    if (m8 === 1n) split.push([p, e]);
    else if (m8 === 3n) { if (e % 2 === 1) return { hits: [], combos: 0, losers: 0, selfConj: 0, inertOdd: true }; inert.push([p, e / 2]); }
    else throw new Error("impossible prime residue p=" + p);
  }
  let base;
  if (a2 % 2 === 0) base = [1n << BigInt(a2 / 2), 0n];
  else base = [0n, 1n << BigInt((a2 - 1) / 2)];
  for (const [q, f] of inert) { let qf = 1n; for (let i = 0; i < f; i++) qf *= q; base = emul(base, [qf, 0n]); }
  const pis = split.map(([p]) => primeElementAbove(p));
  const pisC = pis.map(([A, B]) => [A, -B]);
  const D = split.reduce((acc, [, e]) => acc * (e + 1), 1);
  const hits = []; let losers = 0, selfConj = 0;
  const idx = split.map(() => 0);
  for (let c = 0; c < D; c++) {
    let el = base;
    let isSelf = true;
    for (let j = 0; j < split.length; j++) {
      const e = split[j][1], i = idx[j];
      if (2 * i !== e) isSelf = false;
      el = emul(el, emul(powEl(pis[j], i), powEl(pisC[j], e - i)));
    }
    if (a2 % 2 === 1) el = emul([1n, 1n], el);
    const rep = windowRep(el, n);
    if (rep === null) { losers++; if (isSelf) selfConj++; }
    else {
      const [X, W] = rep;
      const u = (X - BigInt(s)) / 2n, a2v = W - u, a1v = (W - X + BigInt(s)) / 2n;
      hits.push({ X, W, u, a1: a1v, a2: a2v, self: isSelf });
    }
    for (let j = split.length - 1; j >= 0; j--) {
      idx[j]++;
      if (idx[j] <= split[j][1]) break;
      idx[j] = 0;
    }
  }
  return { hits, combos: D, losers, selfConj, inertOdd: false };
}

function verifySpan(s, opts) {
  opts = opts || {};
  const { n, fac } = factorS(s);
  const { mult, D, S } = multFromFac(fac);
  const r = spanCombosBig(s, n, fac);
  const sb = BigInt(s);
  // canonical equation + bounds + distinctness for every hit
  const seen = new Set();
  for (const h of r.hits) {
    const lhs = h.a2 * (sb - h.a2);
    const rhs = 2n * h.a1 * (sb - h.a1) + 2n;
    if (lhs !== rhs) throw new Error(`canonical equation FAIL s=${s} a1=${h.a1} a2=${h.a2}`);
    if (h.a1 < 0n || h.a2 < 1n || 2n * h.a2 >= sb) throw new Error(`bounds FAIL s=${s}`);
    const key = h.a1.toString() + '/' + h.a2.toString();
    if (seen.has(key)) throw new Error(`duplicate solution s=${s}`);
    seen.add(key);
  }
  if (r.inertOdd) {
    if (r.hits.length !== 0) throw new Error(`inertOdd but hits s=${s}`);
  } else {
    if (r.hits.length !== mult) throw new Error(`hits=${r.hits.length} != mult=${mult} s=${s}`);
    if (r.selfConj !== S) throw new Error(`selfConj=${r.selfConj} != S=${S} s=${s}`);
    if (r.combos !== D) throw new Error(`combos=${r.combos} != D=${D} s=${s}`);
  }
  if (opts.verbose) {
    console.log(`s=${s} n=${n} mult=${mult} D=${D} S=${S}: combos=${r.combos} hits=${r.hits.length} losers=${r.losers} selfConj=${r.selfConj} -> VERIFIED`);
    for (const h of r.hits) console.log(`   (a1,a2)=(${h.a1},${h.a2})  [X,W]=(${h.X},${h.W}) u=${h.u}${h.self ? ' SELF' : ''}`);
  }
  return { s, n, fac, mult, D, S, hits: r.hits, selfConj: r.selfConj, combos: r.combos };
}

if (require.main === module) {
  const args = process.argv.slice(2);
  const selftest = args[0] === 'selftest';
  const spans = selftest
    ? [3, 63, 915, 48, 309, 14487, 2248083, 73923069, 63977712]
    : args.map(Number);
  for (const s of spans) verifySpan(s, { verbose: true });
  console.log('ALL VERIFIED (' + spans.length + ' spans)');
}
module.exports = { verifySpan, spanCombosBig, primeElementAbove, windowRep };
