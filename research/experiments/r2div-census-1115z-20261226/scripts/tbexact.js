// tbexact.js — TB-EXACT / FAIL-LOCUS / AUTO-DIV verifier (K3451)
//
// Universal identity (hand-proved): for every MN-solution with h | m
// (m = h*sig, Case A so g = 2h-sig >= 1), for every prime p:
//     v_p(t*b) = v_p(h) + v_p(sig) - v_p(2h-sig) + v_p(t+b-(sig-h))
// derived from g*tb = sig*h*(t+b-sig+h) (the (C) identity of DIV-CENSUS).
//
// Consequences checked here for every canonical Case-A root-2 integral
// solution (h=2..HMAX, divisor census) and every PNEG (den<0) solution:
//   (1) IDENTITY: the valuation identity holds for every p | h.
//   (2) IFF:      v_p(tb) < v_p(h)  <=>  v_p(g) > v_p(sig) + v_p(t+b-k).
//   (3) FAIL-LOCUS: if v_p(tb) < v_p(h) (failure of h | tb at p, p^a || h)
//       then p odd => p^a | sig, and p = 2 => 2^(a+1) | sig.
//   (4) AUTO-DIV: if no prime p | h has the locus condition, then h | tb
//       (i.e. d = gcd(tb,h) = h). Violations must be 0.
//   (5) cross-tabs explaining the d=h dominance quantitatively.
//
// Deterministic; BigInt MN verification of every canonical row.

'use strict';

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function vp(x, p) { let v = 0; while (x % p === 0) { x /= p; v++; } return v; }
function primesOf(h) { const ps = []; let x = h; for (let p = 2; p * p <= x; p++) { if (x % p === 0) { ps.push(p); while (x % p === 0) x /= p; } } if (x > 1) ps.push(x); return ps; }

const HMIN = +(process.argv[2] || 2), HMAX = +(process.argv[3] || 200);
const PNEG_FILE = process.argv[4] || null;

// per-prime record for one solution row
function analyze(h, sig, t, b) {
  const g = 2 * h - sig;
  const k = sig - h;
  const S = t + b - k;              // = t+b-sig+h, never 0 (else g*tb=0)
  const ps = primesOf(h);
  const d = gcd(t * b, h);
  const e = gcd(sig, h);
  let identityViol = 0, iffViol = 0, locusViol = 0;
  let locusNonempty = false, congrPossible = false, failed = false;
  const failPrimes = [];
  for (const p of ps) {
    const a = vp(h, p), vs = vp(sig, p), vg = vp(g, p), vS = vp(S, p);
    const vtb = vp(t * b, p);
    const rhs = a + vs - vg + vS;
    if (vtb !== rhs) identityViol++;
    const fail = vtb < a;
    const exact = vg > vs + vS;
    if (fail !== exact) iffViol++;
    const locus = (p === 2) ? (vs >= a + 1) : (vs >= a);
    if (fail && !locus) locusViol++;
    if (locus) locusNonempty = true;
    if (locus && vg > vs) congrPossible = true;
    if (fail) { failed = true; failPrimes.push(p); }
  }
  return { d, e, identityViol, iffViol, locusViol, locusNonempty, congrPossible, failed, failPrimes };
}

// ---------- canonical census (divisor enumeration, congruence-stepped) ----------
let T = 0, dEqH = 0, dLtH = 0;
let idViol = 0, iffV = 0, locV = 0, jStructureViol = 0;
let locusEmpty = 0, locusEmptyFail = 0;
let L = 0, Lfail = 0, M = 0, Mfail = 0, Msurvive = 0;
let sigEqH = 0, sigEqHauto = 0, sigEqHdH = 0;
let mnChecked = 0;
const failPrimeDist = {};
const failEx = [];
const pairStat = {}; // "h,sig" -> {n, locus, congr, fail}

for (let h = HMIN; h <= HMAX; h++) {
  for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
    const g = 2 * h - sig;
    const N = h * sig * ((sig - h) * (sig - h) + h * h);
    const d1Min = Math.max(1, 2 * h * (h - sig) + 1);
    // d1 must be congruent to -sig*h mod g; step only through that class
    const r = ((-sig * h) % g + g) % g;
    let start = d1Min + ((r - d1Min) % g + g) % g;
    if (start < d1Min) start += g;
    for (let d1 = start; d1 * d1 < N; d1 += g) {
      if (N % d1 !== 0) continue;
      const d2 = N / d1;
      if ((d2 + sig * h) % g !== 0) continue;
      if ((d1 - d2) % (2 * g) !== 0) continue;
      const t = (d1 + sig * h) / g;
      const b = (d2 + sig * h) / g;
      if (t <= h || b <= t) continue;
      if ((b - t) % 2 !== 0) continue;
      // canonical Case-A root-2 integral solution; BigInt MN verification
      const B = (x) => BigInt(x);
      const m = h * sig;
      const tbB = B(t) * B(b);
      const n = (2n * B(h) * tbB) / B(sig);
      if (B(m) + n !== B(t + h) * B(b + h)) throw new Error('m+n mismatch');
      if (B(m) * n !== 2n * B(h * h) * tbB) throw new Error('mn mismatch');
      mnChecked++;
      const A = analyze(h, sig, t, b);
      T++;
      if (A.d === h) dEqH++; else dLtH++;
      idViol += A.identityViol; iffV += A.iffViol; locV += A.locusViol;
      // j-structure: gcd(tb,h) = (h/e)*j with j | e  <=>  (h/d) | e
      if (A.e % (h / A.d) !== 0) jStructureViol++;
      if (!A.locusNonempty) { locusEmpty++; if (A.failed) locusEmptyFail++; }
      else { L++; if (A.failed) Lfail++; }
      if (A.congrPossible) { M++; if (A.failed) Mfail++; else Msurvive++; }
      if (A.failed) {
        for (const p of A.failPrimes) failPrimeDist[p] = (failPrimeDist[p] || 0) + 1;
        if (failEx.length < 10) failEx.push({ h, sig, t, b, d: A.d, e: A.e, fp: A.failPrimes });
      }
      if (sig === h) {
        sigEqH++;
        // auto check: v_p(g) === v_p(sig) for all p | h  (g = h here)
        let auto = true;
        for (const p of primesOf(h)) if (vp(g, p) !== vp(sig, p)) auto = false;
        if (auto) sigEqHauto++;
        if (A.d === h) sigEqHdH++;
      }
      const key = h + ',' + sig;
      if (!pairStat[key]) pairStat[key] = { n: 0, locus: A.locusNonempty, congr: A.congrPossible, fail: false };
      pairStat[key].n++;
      if (A.failed) pairStat[key].fail = true;
    }
  }
}

// pair-level aggregation
let pairs = 0, pairsLocus = 0, pairsCongr = 0, pairsFail = 0, pairsLocusNoFail = 0;
for (const key of Object.keys(pairStat)) {
  const s = pairStat[key];
  pairs++;
  if (s.locus) pairsLocus++;
  if (s.congr) pairsCongr++;
  if (s.fail) pairsFail++;
  if (s.locus && !s.fail) pairsLocusNoFail++;
}

const out = {
  HMIN, HMAX,
  canonical: {
    T, dEqH, dLtH, mnChecked,
    identityViol: idViol, iffViol: iffV, failLocusViol: locV,
    autoDivViol: locusEmptyFail,        // locus-empty solutions with h !| tb
    jStructureViol,                    // rows where (h/d) does not divide e
    locusEmpty, locusEmptyFail,
    locusNonempty: L, locusNonemptyFail: Lfail,
    congrPossible: M, congrPossibleFail: Mfail, congrPossibleSurvive: Msurvive,
    sigEqH: { n: sigEqH, auto: sigEqHauto, dEqH: sigEqHdH },
    pairs: { total: pairs, locus: pairsLocus, congr: pairsCongr, fail: pairsFail, locusNoFail: pairsLocusNoFail },
    failPrimeDist,
    failEx,
  },
};

// ---------- PNEG (den<0) rows ----------
if (PNEG_FILE) {
  const rows = require(PNEG_FILE).rows;
  let pn = 0, pnId = 0, pnIff = 0, pnLoc = 0, pnAuto = 0, pnDh = 0, pnFail = 0;
  const pnFailEx = [];
  for (const row of rows) {
    const { h, sig, t, b } = row;
    const B = (x) => BigInt(x);
    const m = B(h) * B(sig);
    const tbB = B(t) * B(b);
    const n = (2n * B(h) * tbB) / B(sig);
    if (m + n !== B(t + h) * B(b + h)) throw new Error('pneg m+n mismatch');
    if (m * n !== 2n * B(h * h) * tbB) throw new Error('pneg mn mismatch');
    const A = analyze(h, sig, t, b);
    pn++;
    pnId += A.identityViol; pnIff += A.iffViol; pnLoc += A.locusViol;
    if (!A.locusNonempty && A.failed) pnAuto++;
    if (A.d === h) pnDh++;
    if (A.failed) { pnFail++; if (pnFailEx.length < 8) pnFailEx.push({ h, sig, t, b, d: A.d, e: A.e, fp: A.failPrimes }); }
  }
  out.pneg = { n: pn, identityViol: pnId, iffViol: pnIff, failLocusViol: pnLoc, autoDivViol: pnAuto, dEqH: pnDh, failed: pnFail, failEx: pnFailEx };
}

console.log(JSON.stringify(out, null, 1));
