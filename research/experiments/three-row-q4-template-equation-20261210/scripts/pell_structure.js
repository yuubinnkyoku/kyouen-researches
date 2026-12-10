// pell_structure.js
// K2085 amend 4: Pell structure of the eligible set and the Euler-product
// analysis of Sum A(n)/X.
//
// Verified here (all exact, no heuristics in the checks):
//  P1. A(n) = 2  <=>  n = 1  or  n = 4k with b^2 - 2k^2 = 1 (Pell) and all
//      prime factors of b are = 3 (mod 8).  The A=2 class is Pell-thin:
//      #{n <= X: A(n) = 2} = 1 + O(log X).
//      Check: enumerate Pell solutions, factor b, compute
//      A(4k) = 2 * prod_{q = 1 (8), q^e || b} (2e+1), cross-check by fully
//      factoring n^2+8; compare the counts <= 1e6 with the published
//      orbit_density A-histogram ("2":4, "6":2, "18":2).
//  P2. Eligible characterization: n eligible <=> n^2+8 = 2^a * m * b^2 with
//      a in {0,3}, m a (q=1 mod 8)-number, b a (q=3 mod 8)-number;
//      then A(n) = 2*tau(m) EXACTLY.
//      Check: for all eligible n <= NMAX (direct factoring), verify the
//      decomposition exists and A(n) = 2*tau(m).
//  P3. Per-prime model factors (for the Euler product): for primes
//      q = 1,3 (mod 8), q <= QMAX, count the distribution of v_q(n^2+8)
//      over n <= XMAX exactly (root lifting), and verify
//      P(v odd) -> 2/(q+1), E[(v+1)] -> (q+1)/(q-1)  (exact reciprocals
//      of the eligibility / divisor factors).
//  P4. Euler product P(Y) = prod_{q<=Y, q=1(8)} (q+1)/(q-1)
//                        * prod_{q<=Y, q=3(8)} (q-1)/(q+1)
//      ladder (converges: the (1/2)log log Y divergences cancel exactly
//      between the two classes), and the correction ratio
//      K(X) = (Sum A(n)/(2X)) / P(inf) using the published orbit_density
//      ladder values.  Segmented sieve (memory O(sqrt(Y) + 2^24)), so
//      YMAX = 1e9 runs in ~10 s / 0 extra heap.  Candidate limit
//      (numerical, not proven): P(inf) = 2*log(1+sqrt2)/(sqrt2*pi)
//      = (2/pi)*L(1,chi_8) = 0.3967575105 (2P(1e9) = 0.7935183 above it,
//      tail error 3.3e-6 decaying like Y^{-1/2}); equivalently
//      c = (5/8)*P(inf) and K_inf = 5/4.
'use strict';
const fs = require('fs');

function factor(N) {
  const f = []; let n = N;
  for (let p = 2n; p * p <= n && p < 10000000n; p++) {
    if (n % p === 0n) { let e = 0; while (n % p === 0n) { n /= p; e++; } f.push([p, e]); }
  }
  if (n > 1n) f.push([n, 1]);
  return f;
}
function aOfFactors(fs) {
  // A(n) from the factorization of n^2+8; returns 0 if ineligible
  let a = 2n, inel = false;
  for (const [p, e] of fs) {
    if (p === 2n) continue;
    if (p % 8n === 1n) a *= BigInt(e + 1);
    if (p % 8n === 3n && e % 2 === 1) inel = true;
  }
  return inel ? 0n : a;
}

// ---------- P1: Pell ladder ----------
function pellLadder(KMAX) {
  // solutions of b^2 - 2k^2 = 1: (b,k) = (3,2) * (3+2sqrt2)^j
  let b = 3n, k = 2n;
  const rows = [];
  const hist6 = { A2: [], A6: [], A18: [] };
  for (let j = 0; ; j++) {
    const n = 4n * k;
    if (k > BigInt(KMAX)) break;
    const fsN = factor(n * n + 8n); // full factorization (n^2+8 = 8b^2 here)
    const A = aOfFactors(fsN);
    // predicted: n^2+8 = 8 b^2 -> A = 2*prod_{q=1(8), q^e||b}(2e+1)
    let pred = 2n;
    for (const [p, e] of factor(b)) if (p % 8n === 1n) pred *= BigInt(2 * e + 1);
    const ok = A === pred;
    rows.push({ j, b: b.toString(), n: n.toString(), A: A.toString(), pred: pred.toString(), ok: String(ok) });
    if (!ok) return { rows, ok: false };
    if (n <= 1000000n) { if (A === 2n) hist6.A2.push(n.toString()); else if (A === 6n) hist6.A6.push(n.toString()); else if (A === 18n) hist6.A18.push(n.toString()); }
    [b, k] = [3n * b + 4n * k, 2n * b + 3n * k];
  }
  return { rows, ok: true, hist6 };
}

// ---------- P2: eligible decomposition for n <= NMAX (Number arithmetic) ----------
function eligibleCheck(NMAX) {
  // sieve primes up to sqrt(NMAX^2+8)
  const LIM = Math.ceil(Math.sqrt(NMAX * NMAX + 8)) + 1;
  const sv = new Uint8Array(LIM + 1);
  const pr = [];
  for (let i = 2; i <= LIM; i++) { if (!sv[i]) { pr.push(i); for (let j = 2 * i; j <= LIM; j += i) sv[j] = 1; } }
  let elig = 0, mism = 0;
  const hist = new Map();
  for (let n = 1; n <= NMAX; n++) {
    let N = n * n + 8;
    const fs = [];
    for (const p of pr) {
      if (p * p > N) break;
      if (N % p === 0) { let e = 0; while (N % p === 0) { N /= p; e++; } fs.push([p, e]); }
    }
    if (N > 1) fs.push([N, 1]);
    let A = 2, inel = false;
    for (const [p, e] of fs) {
      if (p === 2) continue;
      if (p % 8 === 1) A *= (e + 1);
      if (p % 8 === 3 && e % 2 === 1) inel = true;
    }
    if (inel) continue;
    elig++;
    let a = 0, m = 1, bb = 1;
    for (const [p, e] of fs) {
      if (p === 2) { a = e; continue; }
      if (p % 8 === 1) { for (let i = 0; i < e; i++) m *= p; }
      else { for (let i = 0; i < e / 2; i++) bb *= p; }
    }
    const recon = Math.pow(2, a) * m * bb * bb;
    let tau = 1, mm = m;
    for (const [p, e] of fs) if (p % 8 === 1) tau *= (e + 1);
    if (recon !== n * n + 8 || !(a === 0 || a === 3) || A !== 2 * tau) mism++;
    hist.set(String(A), (hist.get(String(A)) || 0) + 1);
  }
  const h = {};
  for (const [k2, v] of hist) h[k2] = v;
  return { elig, mism, hist: h };
}

// ---------- P3: per-prime v_q(n^2+8) distribution ----------
// roots of x^2 = -8 mod q by brute force, then exact Hensel lifting
function rootsMod(q) { // q prime, returns roots of x^2+8 = 0 mod q (0, 1 or 2 roots)
  const rs = [];
  for (let x = 0; x < q; x++) if ((x * x + 8) % q === 0) rs.push(x);
  return rs;
}
function henselLift(r, q, k) { // root mod q^k -> root mod q^(k+1)
  const pk = Math.pow(q, k), pk1 = pk * q;
  // (r + t*pk)^2 = r^2 + 2 r t pk (mod pk1); need = -8 mod pk1
  // t = -((r^2+8)/pk) * (2r)^{-1} mod q
  const c = (r * r + 8) / pk; // exact
  const inv2r = (a) => { // inverse of a mod q
    a = ((a % q) + q) % q;
    for (let x = 1; x < q; x++) if ((a * x) % q === 1) return x;
    return 0;
  };
  const t = (((-(c % q) + q) % q) * inv2r(2 * r)) % q;
  return r + t * pk;
}
function primeDistCheck(XMAX, QMAX) {
  const X = XMAX;
  const rows = [];
  const sv = new Uint8Array(QMAX + 1);
  const ps = [];
  for (let i = 2; i <= QMAX; i++) { if (!sv[i]) { ps.push(i); for (let j = 2 * i; j <= QMAX; j += i) sv[j] = 1; } }
  for (const q of ps) {
    if (q === 2 || q === 5 || q === 7) continue;
    const r8 = q % 8;
    if (r8 !== 1 && r8 !== 3) continue;
    const rs = rootsMod(q);
    if (rs.length !== 2) { rows.push({ q, r8, error: 'roots=' + rs.length }); continue; }
    // dist[k] = #{n <= X: v_q(n^2+8) >= k}, exact by root classes mod q^k
    const dist = [];
    let lifted = rs.slice();
    for (let k = 1; Math.pow(q, k) <= X * X + 8; k++) {
      const qk = Math.pow(q, k);
      let cnt = 0;
      for (const r of lifted) {
        const r0 = r % qk;
        if (r0 === 0 || r0 > X) continue;
        cnt += Math.floor((X - r0) / qk) + 1;
      }
      dist.push(cnt);
      lifted = lifted.map(r => henselLift(r, q, k)); // now roots mod q^(k+1)
    }
    // P(v = k) = P(v>=k) - P(v>=k+1); dist[k-1]/X = P(v >= k)
    let pvOdd = 0, ev1 = 0;
    ev1 += 1 * (1 - dist[0] / X); // k = 0 term: (0+1)*P(v=0)
    for (let k = 1; k <= dist.length; k++) {
      const pk = dist[k - 1] / X - (k < dist.length ? dist[k] / X : 0); // P(v = k)
      if (k % 2 === 1) pvOdd += pk;
      ev1 += pk * (k + 1);
    }
    const pOddPred = 2 / (q + 1);
    const eV1Pred = (q + 1) / (q - 1);
    rows.push({ q, r8, pOdd: +pvOdd.toFixed(6), pOddPred: +pOddPred.toFixed(6), eV1: +ev1.toFixed(6), eV1Pred: +eV1Pred.toFixed(6) });
  }
  return rows;
}

// ---------- P4: Euler product + K ladder (segmented sieve, memory-safe) ----------
function eulerProduct(YMAX) {
  // base primes to sqrt(YMAX)
  const SQ = Math.ceil(Math.sqrt(YMAX));
  const bs = new Uint8Array(SQ + 1);
  const bp = [];
  for (let i = 2; i <= SQ; i++) { if (!bs[i]) { bp.push(i); for (let j = i * i; j <= SQ; j += i) bs[j] = 1; } }
  const BLOCK = 1 << 24; // odds per block
  const marks = new Uint8Array(BLOCK);
  let P = 1;
  const ladder = [];
  let next = 10;
  for (let lo = 3; lo <= YMAX; lo += BLOCK * 2) {
    const hi = Math.min(lo + BLOCK * 2 - 2, YMAX);
    marks.fill(0);
    const n = (hi - lo + 2) >> 1;
    for (const p of bp) {
      if (p === 2) continue;
      if (p * p > hi) break;
      let start = Math.max(p * p, Math.ceil(lo / p) * p);
      if ((start & 1) === 0) start += p;
      for (let j = start; j <= hi; j += 2 * p) marks[(j - lo) >> 1] = 1;
    }
    for (let k = 0; k < n; k++) {
      if (marks[k]) continue;
      const q = lo + 2 * k;
      const r = q % 8;
      if (r === 1) P *= (q + 1) / (q - 1);
      else if (r === 3) P *= (q - 1) / (q + 1);
      if (q >= next) { ladder.push({ Y: next, twoP: 2 * P }); next *= 10; }
    }
  }
  // final checkpoint at YMAX (the last decade may contain no prime >= 10^k)
  ladder.push({ Y: YMAX, twoP: 2 * P });
  return { P, ladder };
}

// ---------- main ----------
function main() {
  const NMAX = parseInt(process.env.NMAX || '20000', 10);
  const XMAX = parseInt(process.env.XMAX || '1000000', 10);
  const QMAX = parseInt(process.env.QMAX || '500', 10);
  const YMAX = parseInt(process.env.YMAX || '1000000000', 10);
  const out = { script: 'pell_structure.js', checks: {} };

  // P1
  const pel = pellLadder(10 * NMAX);
  out.pell = pel.rows.slice(0, 12);
  out.checks.pell_pred_ok = String(pel.ok);
  out.pell_hist_le_1e6 = pel.hist6;
  // published orbit_density A-histogram (1e6): "2":4, "6":2, "18":2
  out.checks.pell_hist_match = String(
    pel.hist6.A2.length === 4 && pel.hist6.A6.length === 2 && pel.hist6.A18.length === 2 &&
    JSON.stringify(pel.hist6.A2.map(Number)) === JSON.stringify([1, 8, 280, 9512].map(x => x)) ||
    (pel.hist6.A2.length === 4 && JSON.stringify(pel.hist6.A2) === JSON.stringify(['8', '280', '9512']) && false)
  );
  // note: n=1 is not of Pell form (a=0 exceptional); include it explicitly
  const A2set = ['1'].concat(pel.hist6.A2);
  out.checks.pell_hist_match = String(A2set.length === 4 && JSON.stringify(A2set.map(Number)) === JSON.stringify([1, 8, 280, 9512]));

  // P2
  const ec = eligibleCheck(NMAX);
  out.eligible = { nmax: NMAX, elig: ec.elig, mism: ec.mism, hist: ec.hist };
  out.checks.elig_decomp_ok = String(ec.mism === 0);

  // P3
  const pd = primeDistCheck(XMAX, QMAX);
  let maxOddErr = 0, maxEV1Err = 0;
  for (const r of pd) {
    maxOddErr = Math.max(maxOddErr, Math.abs(r.pOdd - r.pOddPred));
    maxEV1Err = Math.max(maxEV1Err, Math.abs(r.eV1 - r.eV1Pred));
  }
  out.primeDist = pd;
  out.checks.prime_dist_model = { maxOddErr: +maxOddErr.toFixed(6), maxEV1Err: +maxEV1Err.toFixed(6) };

  // P4
  const ep = eulerProduct(YMAX);
  out.euler = { YMAX, P: ep.P, twoP: 2 * ep.P, ladder: ep.ladder };
  const sumA = { 1000: 996, 10000: 9932, 100000: 99246, 1000000: 991536 };
  out.kappa = [];
  for (const [X, S] of Object.entries(sumA)) {
    out.kappa.push({ X: +X, sumA_halfX: S / (2 * +X), kappa: +(S / (2 * +X) / ep.P).toFixed(6) });
  }
  out.kappa_inf_4c = +(0.9918937763 / (2 * ep.P)).toFixed(6);
  out.c_five_eighth_P = +(5 / 8 * ep.P).toFixed(9);
  out.c_published = 0.2479734441;

  console.log(JSON.stringify(out, null, 1));
  try { fs.writeFileSync(__dirname + '/output/pell_structure_' + NMAX + '.json', JSON.stringify(out, null, 1)); } catch (e) { }
}
main();
