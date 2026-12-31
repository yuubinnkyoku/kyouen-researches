// model_v3.js — K8268 window model modelAt ported to large S.
// Rebuild of the 0520z session's model_v2.js (lost to a sandbox reset), same
// mathematical spec, re-calibrated against fast_census.js modelAt at S=1e6.
//
// For each S: M(S) = mo + me1 + me2 over valid columns:
//   odd u (all prime factors 1 mod 4):
//     a2max = isqrt(2u^2 + 2uS - 4) - u
//     thr   = (2u^2 - 4 < 0) ? u : u + isqrt(2u^2 - 4) + 1
//     mo   += 2^w * (a2max - thr + 1) / (2u)          when a2max >= thr
//   even d (odd part all 1 mod 4, v2 <= 1), d = u (odd) or d = 2u:
//     kmax = isqrt(dS + 2d^2 - 1) - d
//     thr  = d + isqrt(2d^2 - 1) + 1
//     me   += 2^w * (kmax - thr + 1) / d              when kmax >= thr
//     (denominator: d odd -> d; d even -> 2*oddPart(d) = d)
//   w = number of distinct odd prime factors.
//
// isqrt: double fast path with EXACT BigInt fallback when sqrt(D) is within
// 1e-5 of an integer (D up to ~1.12e18 > 2^53, double rel err <= 4.4e-16
// => sqrt error <= 3e-7 << 1e-5). Kahan-Neumaier compensated summation.
//
// Usage: node model_v3.js <S1> [S2 ...]
'use strict';

function isqrtApprox(D) { // D > 0, D <= 1.2e18, D given as (possibly rounded) double
  const sq = Math.sqrt(D);
  const r = Math.floor(sq);
  const frac = sq - r;
  if (frac > 1e-5 && frac < 1 - 1e-5) return r; // certain (sqrt error <= 3e-7)
  // exact fallback
  const Db = BigInt(Math.round(D)); // hmm: D double may not be the exact integer!
  return -1; // replaced below
}

// Exact isqrt for D <= 1.2e18 where the double Dd = D(1+eps), |eps| <= 5e-16.
// We reconstruct D exactly from its defining formula via BigInt at the call
// site, so here we take (Dd, Db) pairs.
function isqrtExact(Db, r0) {
  let r = BigInt(r0);
  if (r * r > Db) { r--; if (r * r > Db) { r--; } }
  const rp = r + 1n;
  if (rp * rp <= Db) { r = rp; const rp2 = r + 1n; if (rp2 * rp2 <= Db) r = rp2; }
  return Number(r);
}

function makeIsqrt(exprBig) {
  // exprBig: (u, S) -> BigInt exact D; exprDouble: (u, S) -> double approx
  return (u, S, Dd) => {
    const sq = Math.sqrt(Dd);
    const r = Math.floor(sq);
    const frac = sq - r;
    if (frac > 1e-5 && frac < 1 - 1e-5) return r;
    return isqrtExact(exprBig(u, S), r);
  };
}

// The four D expressions:
// odd a2max: D = 2u^2 + 2uS - 4
const bigOddA2 = (u, S) => 2n * BigInt(u) * BigInt(u) + 2n * BigInt(u) * BigInt(S) - 4n;
const dblOddA2 = (u, S) => 2 * u * u + 2 * u * S - 4;
// odd thr: D = 2u^2 - 4 (>= 0 required; caller handles u=1)
const bigOddT = (u, S) => 2n * BigInt(u) * BigInt(u) - 4n;
const dblOddT = (u) => 2 * u * u - 4;
// even kmax: D = dS + 2d^2 - 1
const bigEvenK = (d, S) => BigInt(d) * BigInt(S) + 2n * BigInt(d) * BigInt(d) - 1n;
const dblEvenK = (d, S) => d * S + 2 * d * d - 1;
// even thr: D = 2d^2 - 1
const bigEvenT = (d) => 2n * BigInt(d) * BigInt(d) - 1n;
const dblEvenT = (d) => 2 * d * d - 1;

function isqrt4(Dd, Db) { // generic: double approx + exact BigInt
  const sq = Math.sqrt(Dd);
  let r = Math.floor(sq);
  const frac = sq - r;
  if (frac > 1e-5 && frac < 1 - 1e-5) return r;
  let rb = BigInt(r);
  while (rb * rb > Db) rb--;
  const rp = rb + 1n;
  if (rp * rp <= Db) rb = rp;
  return Number(rb);
}

// primes 1 mod 4 up to Umax via segmented sieve (Uint32Array)
function primes1mod4(Umax) {
  const sq = Math.ceil(Math.sqrt(Umax)) + 1;
  const comp = new Uint8Array(sq + 1);
  const base = [];
  for (let i = 2; i <= sq; i++) { if (!comp[i]) { base.push(i); for (let j = i * i; j <= sq; j += i) comp[j] = 1; } }
  const cap = Math.ceil(Umax / Math.log(Umax) * 0.55) + 100;
  const out = new Uint32Array(cap);
  let cnt = 0;
  const SEG = 1 << 24;
  const seg = new Uint8Array(SEG);
  for (let lo = 5; lo <= Umax; lo += SEG) {
    const hi = Math.min(lo + SEG, Umax + 1);
    seg.fill(0);
    for (let j = lo + 1; j < hi; j += 2) seg[j - lo] = 1; // mark evens (lo is odd)
    for (let qi = 1; qi < base.length; qi++) {
      const q = base[qi];
      let start = Math.max(q * q, Math.ceil(lo / q) * q);
      if ((start & 1) === 0) start += q;
      for (let j = start; j < hi; j += 2 * q) seg[j - lo] = 1;
    }
    for (let p = lo; p < hi; p += 2) {
      if (!seg[p - lo] && (p & 3) === 1) { out[cnt++] = p; if (cnt >= cap) throw new Error("cap"); }
    }
  }
  return { P: out, cnt };
}

// DFS: collect all valid odd u <= Umax (all prime factors 1 mod 4) with w.
// Count of integers <= x with all prime factors 1 mod 4 grows like
// ~ c*x/sqrt(log x) (Landau-type, since half the primes are excluded),
// i.e. much denser than 5% for moderate x. Use dynamic growth.
function collectValidU(Umax) {
  const { P, cnt } = primes1mod4(Umax);
  let capU = 1 << 16;
  let uA = new Uint32Array(capU), wA = new Uint8Array(capU);
  let n = 0;
  const grow = () => {
    const ncap = capU * 2;
    const u2 = new Uint32Array(ncap); u2.set(uA);
    const w2 = new Uint8Array(ncap); w2.set(wA);
    uA = u2; wA = w2; capU = ncap;
  };
  const push = (u, w) => {
    if (n >= capU) grow();
    uA[n] = u; wA[n] = w; n++;
  };
  push(1, 0); // root u=1
  const dfs = (startIdx, u, w) => {
    for (let k = startIdx; k < cnt; k++) {
      const p = P[k];
      let un = u * p;
      if (un > Umax) break; // primes ascending: all further exceed
      let ww = w + 1;
      while (un <= Umax) {
        push(un, ww);
        dfs(k + 1, un, ww);
        un *= p;
      }
    }
  };
  dfs(0, 1, 0);
  return { uA, wA, n };
}

function modelAt(S, cols) {
  const { uA, wA, n } = cols;
  const Umax = Math.floor(0.4 * S) + 100;
  // Kahan-Neumaier accumulators
  let moS = 0, moC = 0, me1S = 0, me1C = 0, me2S = 0, me2C = 0;
  const KN = (sum, comp, x) => {
    const t = sum + x;
    if (Math.abs(sum) >= Math.abs(x)) comp += (sum - t) + x; else comp += (x - t) + sum;
    return [t, comp];
  };
  for (let i = 0; i < n; i++) {
    const u = uA[i];
    if (u > Umax) continue; // DFS order is not sorted; no early break
    const w = wA[i], pw = Math.pow(2, w);
    // odd column
    {
      const T2 = 2 * u * u - 4;
      const thr = (T2 < 0) ? u : u + isqrt4(T2, bigOddT(u)) + 1;
      const Dd = dblOddA2(u, S);
      const a2max = isqrt4(Dd, bigOddA2(u, S)) - u;
      if (a2max >= thr) {
        const x = pw * (a2max - thr + 1) / (2 * u);
        const r = KN(moS, moC, x); moS = r[0]; moC = r[1];
      }
    }
    // even column d = u (odd)
    {
      const D2 = dblEvenT(u);
      const thr = u + isqrt4(D2, bigEvenT(u)) + 1;
      const kmax = isqrt4(dblEvenK(u, S), bigEvenK(u, S)) - u;
      if (kmax >= thr) {
        const x = pw * (kmax - thr + 1) / u;
        const r = KN(me1S, me1C, x); me1S = r[0]; me1C = r[1];
      }
    }
    // even column d = 2u
    if (2 * u <= Umax) {
      const d = 2 * u;
      const D2 = dblEvenT(d);
      const thr = d + isqrt4(D2, bigEvenT(d)) + 1;
      const kmax = isqrt4(dblEvenK(d, S), bigEvenK(d, S)) - d;
      if (kmax >= thr) {
        const x = pw * (kmax - thr + 1) / d;
        const r = KN(me2S, me2C, x); me2S = r[0]; me2C = r[1];
      }
    }
  }
  return { S, mo: moS + moC, me1: me1S + me1C, me2: me2S + me2C, M: moS + moC + me1S + me1C + me2S + me2C };
}

if (require.main === module) {
  const args = process.argv.slice(2).map(Number).filter(x => x > 0);
  const Smax = Math.max(...args);
  const Umax = Math.floor(0.4 * Smax) + 100;
  process.stderr.write("collecting valid u <= " + Umax + "...\n");
  const t0 = Date.now();
  const cols = collectValidU(Umax);
  process.stderr.write("valid odd u: " + cols.n + " in " + (Date.now() - t0) + " ms\n");
  for (const S of args) {
    const r = modelAt(S, cols);
    console.log("S=" + S + " mo=" + r.mo.toFixed(3) + " me1=" + r.me1.toFixed(3) + " me2=" + r.me2.toFixed(3) +
      " M=" + r.M.toFixed(3) + " M/S=" + (r.M / S).toFixed(12));
  }
}

module.exports = { modelAt, collectValidU, isqrt4 };
