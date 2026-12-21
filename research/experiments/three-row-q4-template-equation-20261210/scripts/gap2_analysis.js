// gap2_analysis.js -- K2085 amend 6 candidate: localize the gap between the naive
// per-prime model and the measured Sum_{n<=X} A(n).
//
// Background (K2085 amends 3-5, all published):
//   A(n) = 2*tau(m(n)) for eligible n, where n^2+8 = 2^a * m * b^2 with
//   m a q=1(8)-number, b a q=3(8)-number, a in {0,3}; A(n) = 0 otherwise.
//   Support theorem: eligible => n odd or 8|n  (2-adic density 5/8, NOT 3/4).
//   Conjecture: Sum A ~ 4cX with 4c = (5/2) P(inf),
//   P(inf) = 2 log(1+sqrt2)/(sqrt2 pi) = 0.3967575105 (amend 5 theorem).
//   Naive per-prime model with the CORRECT 2-adic density 5/8:
//     Sum A/X -> 2 * (5/8) * Prod_{q=1(8)}(q+1)/(q-1) * Prod_{q=3(8)}(q-1)/(q+1)
//              = (5/4) P(inf).
//   The amend-4 note "naive = 3/2" used 3/4 for the 2-part, contradicting the
//   published support theorem; the corrected naive is (5/4) P(inf) and the
//   measured gap is exactly 2 (v1 run: 2.0011 @1e5, 1.9992 @1e6).
//
// v2 measures WHERE the factor 2 lives:
//   (a) R_dens = (elig/X) / ((5/8)*P3(X^2)), R_tau = E[tau(m)|elig] / P1(X^2),
//       R_total = R_dens * R_tau = (sumA/X) / ((5/4) P)  (exact identity).
//   (b) per-prime conditional profiles for q <= QSTAT2 (=1e4):
//         c(q) = E[(v_q+1)|elig] / ((q+1)/(q-1))            q = 1 mod 8
//         d(q) = P(v_q even | elig_{-q}) / ((q-1)/(q+1))     q = 3 mod 8
//       v1 finding: d(q) = 1 + 3/(2(q-1)) + O(1/q^2) for q >= 11 (q=3 anomalous),
//       c(q) = 1 + K(q)/q with K(q) rising 0.105 (q=17) -> ~0.35 (q~1000).
//   (c) size conservation: E[log m|elig] ~ 2 log X - O(1) vs marginal ~ log X;
//       E[log q3part|elig] = O(1) (1.03) vs marginal ~ log X.
//   (d) tau split: E[tau_small|elig] (q<=QPAIR) and E[tau/tau_small|elig]
//       (tail factor) vs the naive tail product -- where R_tau comes from.
//   (e) pair-level conditional independence given eligibility (smallest
//       q=1(8) primes): v1 found ratios 1.0000+-0.0001 (66 pairs).
// Cross-checks against published values:
//   sumA(1000)=996, sumA(3000)=2954, elig(3000)=520,
//   A-histogram at 20000 = {2:4,4:1741,6:2,8:1161,12:29,16:183,20:1,24:6,32:3},
//   sumA/X at 1e6 = 0.991536 (orbit_density.js).
'use strict';
const XLIST = (process.env.XLIST || '30000,100000,300000,1000000').split(',').map(Number);
const QSTAT2 = parseInt(process.env.QSTAT2 || '10000', '10'); // per-prime profile bound
const QPAIR = parseInt(process.env.QPAIR || '300', '10');      // vStat/pair-stat bound
const NPAIR = parseInt(process.env.NPAIR || '12', '10');
const PINF = 2 * Math.log(1 + Math.SQRT2) / (Math.SQRT2 * Math.PI); // 0.3967575105

function powMod(a, e, m) { a %= m; let r = 1; while (e > 0) { if (e & 1) r = r * a % m; a = a * a % m; e = Math.floor(e / 2); } return r; }
function sqrtMod(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0) return 0;
  if (p === 2) return a;
  if (powMod(a, (p - 1) / 2, p) !== 1) return -1;
  if (p % 4 === 3) return powMod(a, (p + 1) / 4, p);
  let q = p - 1, s = 0; while (q % 2 === 0) { q /= 2; s++; }
  let z = 2; while (powMod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t; while (t2 !== 1) { t2 = t2 * t2 % p; i++; if (i >= m) return -2; }
    let b = c; for (let j = 0; j < m - i - 1; j++) b = b * b % p;
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  return r;
}

// ---- exact products over primes <= 1e7, PCT tail beyond ----
function computeProducts() {
  const Y = 10000000;
  const comp = new Uint8Array(Y + 1);
  let logP1 = 0, logP3 = 0;
  for (let i = 2; i <= Y; i++) {
    if (!comp[i]) {
      if (i <= Math.floor(Y / i)) for (let j = i * i; j <= Y; j += i) comp[j] = 1;
      if (i % 8 === 1) logP1 += Math.log((i + 1) / (i - 1));
      else if (i % 8 === 3) logP3 += Math.log((i - 1) / (i + 1));
    }
  }
  return { logP1, logP3, Y, loglogY: Math.log(Math.log(Y)) };
}
const PROD = computeProducts();
console.log('# exact products at 1e7: P1=' + Math.exp(PROD.logP1).toPrecision(10) + ' P3=' + Math.exp(PROD.logP3).toPrecision(10) + ' P=' + Math.exp(PROD.logP1 + PROD.logP3).toPrecision(10));
console.log('# P(inf) = ' + PINF.toFixed(10) + '   4c = ' + (5 * Math.asinh(1) / (Math.SQRT2 * Math.PI)).toFixed(10));

function analyze(X) {
  const t0 = Date.now();
  const comp = new Uint8Array(X + 1);
  const primes = [];
  for (let i = 2; i <= X; i++) {
    if (!comp[i]) { primes.push(i); if (i <= Math.floor(X / i)) for (let j = i * i; j <= X; j += i) comp[j] = 1; }
  }
  // stat primes
  const statPrimes = primes.filter(p => p <= QSTAT2 && (p % 8 === 1 || p % 8 === 3));
  const pairPrimesAll = statPrimes.filter(p => p <= QPAIR);
  const pairIdx = new Map(); pairPrimesAll.forEach((p, i) => pairIdx.set(p, i));
  const nPair = pairPrimesAll.length;
  const vStat = new Int8Array(nPair * (X + 1)); // valuations at pair-stat primes (all n)

  // pass 1: factorization sieve
  const M = new Float64Array(X + 1);
  const prod1 = new Float64Array(X + 1);
  const prodMid = new Float64Array(X + 1); // prod (f+1) over q=1(8), q <= QSTAT2
  const badCount = new Int32Array(X + 1);
  const twoOk = new Uint8Array(X + 1);
  const logm = new Float64Array(X + 1);
  const logb = new Float64Array(X + 1);
  const omega1 = new Int32Array(X + 1);
  const omega3 = new Int32Array(X + 1);
  for (let n = 1; n <= X; n++) {
    let N = n * n + 8;
    while (N % 2 === 0) N /= 2;
    M[n] = N; prod1[n] = 1; prodMid[n] = 1; twoOk[n] = (n % 4 === 2) ? 0 : 1;
  }
  let sanityFails = 0;
  const roots = new Map(); // cache sqrt(-8) mod p for pass 2
  for (const p of primes) {
    if (p === 2 || (p % 8 !== 1 && p % 8 !== 3)) continue;
    const r = sqrtMod(p - 8 % p, p);
    if (r < 0) { sanityFails++; continue; }
    roots.set(p, r);
    const split = (p % 8 === 1);
    const pi = pairIdx.has(p) ? pairIdx.get(p) : -1;
    const lp = Math.log(p);
    for (const r0 of [r, p - r]) {
      if (r0 === 0) continue;
      for (let n = r0; n <= X; n += p) {
        let f = 0; while (M[n] % p === 0) { M[n] /= p; f++; }
        if (f === 0) continue;
        if (pi >= 0) vStat[pi * (X + 1) + n] = f;
        if (split) { prod1[n] *= (f + 1); logm[n] += f * lp; omega1[n]++; if (p <= QSTAT2) prodMid[n] *= (f + 1); }
        else { logb[n] += f * lp; omega3[n]++; if (f % 2 === 1) badCount[n]++; }
      }
    }
  }
  // finalize
  const A = new Float64Array(X + 1);
  let sumA = 0, elig = 0;
  let sumA_odd = 0, elig_odd = 0, sumA_8 = 0, elig_8 = 0;
  let sumLogm_elig = 0, sumLogb_elig = 0, sumOm1_elig = 0, sumOm3_elig = 0;
  let sumLogm_all = 0, sumLogb_all = 0, sumOm1_all = 0, sumOm3_all = 0;
  let badLeftover = 0;
  // tau split accumulators (eligible only)
  let sumTauSmall = 0, sumTailFactor = 0, sumTauSmallTimesTail = 0;
  // mid split (q<=QSTAT2, exact, no PCT) + cofactor stats
  let sumTauMid = 0, sumTauOverMid = 0, sumTauMidTimesOver = 0;
  let sumOverNoCof = 0, sumCofContrib = 0, sumOverTimesCof = 0;
  let cofAll = 0, cof1All = 0, cofElig = 0, cof1Elig = 0, cof3Elig = 0;
  for (let n = 1; n <= X; n++) {
    const m = M[n];
    const overNoCof = prod1[n] / prodMid[n]; // q=1(8) in (QSTAT2, X], cofactor NOT included
    const cofContrib = (m > 1 && m % 8 === 1) ? 2 : 1;
    if (m > 1) {
      if (m % 8 === 1) { prod1[n] *= 2; logm[n] += Math.log(m); omega1[n]++; }
      else if (m % 8 === 3) { badCount[n]++; logb[n] += Math.log(m); omega3[n]++; badLeftover++; }
      else { sanityFails++; badCount[n] += 2; }
      cofAll++; if (m % 8 === 1) cof1All++;
    }
    sumLogm_all += logm[n]; sumLogb_all += logb[n]; sumOm1_all += omega1[n]; sumOm3_all += omega3[n];
    if (twoOk[n] && badCount[n] === 0) {
      A[n] = 2 * prod1[n];
      sumA += A[n]; elig++;
      sumLogm_elig += logm[n]; sumLogb_elig += logb[n]; sumOm1_elig += omega1[n]; sumOm3_elig += omega3[n];
      if (n % 2 === 1) { sumA_odd += A[n]; elig_odd++; } else { sumA_8 += A[n]; elig_8++; }
      if (m > 1) { cofElig++; if (m % 8 === 1) cof1Elig++; else if (m % 8 === 3) cof3Elig++; }
      // tau split: tau_small over pair-stat q=1(8) primes
      let tauSmall = 1;
      for (let i = 0; i < nPair; i++) { if (pairPrimesAll[i] % 8 === 1) tauSmall *= (vStat[i * (X + 1) + n] + 1); }
      const tailF = prod1[n] / tauSmall;
      sumTauSmall += tauSmall; sumTailFactor += tailF; sumTauSmallTimesTail += tauSmall * tailF;
      // mid split: tauMid = prod over q=1(8), q<=QSTAT2 (cofactor NOT included)
      const tauMid = prodMid[n];
      const overMid = prod1[n] / tauMid; // q=1(8) in (QSTAT2, X] plus cofactor(=2 if 1(8))
      sumTauMid += tauMid; sumTauOverMid += overMid; sumTauMidTimesOver += tauMid * overMid;
      sumOverNoCof += overNoCof; sumCofContrib += cofContrib; sumOverTimesCof += overNoCof * cofContrib;
    }
  }
  // cross-checks
  const checks = [];
  let s1000 = 0, s3000 = 0, e3000 = 0;
  for (let n = 1; n <= Math.min(X, 3000); n++) { s3000 += A[n]; if (A[n] > 0) e3000++; if (n <= 1000) s1000 += A[n]; }
  if (X >= 3000) {
    checks.push(['sumA(1000)=996', s1000 === 996]);
    checks.push(['sumA(3000)=2954', s3000 === 2954]);
    checks.push(['elig(3000)=520', e3000 === 520]);
  }
  if (X >= 20000) {
    const h = {};
    for (let n = 1; n <= 20000; n++) if (A[n] > 0 && A[n] <= 64) h[A[n]] = (h[A[n]] || 0) + 1;
    const pub = { 2: 4, 4: 1741, 6: 2, 8: 1161, 12: 29, 16: 183, 20: 1, 24: 6, 32: 3 };
    let ok = true;
    for (const k of Object.keys(pub)) if (h[k] !== pub[k]) ok = false;
    for (const k of Object.keys(h)) if (!(k in pub)) ok = false;
    checks.push(['A-hist@20000', ok]);
  }
  // pass 2: per-prime profile for q <= QSTAT2
  const rows = [];
  for (const q of statPrimes) {
    const r = roots.get(q);
    const split = (q % 8 === 1);
    let sumVall = 0, sumVelig = 0, oddOnly = 0, nHit = 0;
    for (const r0 of [r, q - r]) {
      if (r0 === 0) continue;
      for (let n = r0; n <= X; n += q) {
        let N = n * n + 8, v = 0;
        while (N % q === 0) { N /= q; v++; }
        nHit++; sumVall += v;
        if (A[n] > 0) sumVelig += v;
        if (!split && v % 2 === 1 && twoOk[n] && badCount[n] === 1) oddOnly++;
      }
    }
    if (split) {
      const naive = (q + 1) / (q - 1);
      const marg = 1 + sumVall / X;
      const cond = 1 + sumVelig / elig;
      rows.push({ q, cls: 1, naive, marg, cond, c: cond / naive, EvElig: sumVelig / elig });
    } else {
      const naive = (q - 1) / (q + 1);
      const marg = 1 - (nHit - 0) / X * 0; // placeholder, computed below
      // marginal P(even) = 1 - P(odd); P(odd) = (#hits with odd v)/X
      // recompute odd count in the same walk: we need it; do a second mini-walk
      let oddAll = 0;
      for (const r0 of [r, q - r]) {
        if (r0 === 0) continue;
        for (let n = r0; n <= X; n += q) {
          let N = n * n + 8, v = 0;
          while (N % q === 0) { N /= q; v++; }
          if (v % 2 === 1) oddAll++;
        }
      }
      const margE = 1 - oddAll / X;
      const cond = elig / (elig + oddOnly); // P(v even | elig_{-q})
      rows.push({ q, cls: 3, naive, marg: margE, cond, d: cond / naive });
    }
  }
  // pair stats: NPAIR smallest q=1(8) pair-stat primes, conditional on elig
  const pairPrimes = pairPrimesAll.filter(p => p % 8 === 1).slice(0, NPAIR);
  const pairOut = [];
  for (let a = 0; a < pairPrimes.length; a++) {
    for (let b = a + 1; b < pairPrimes.length; b++) {
      const ia = pairIdx.get(pairPrimes[a]), ib = pairIdx.get(pairPrimes[b]);
      const ba = ia * (X + 1), bb = ib * (X + 1);
      let s = 0;
      for (let n = 1; n <= X; n++) if (A[n] > 0) s += (vStat[ba + n] + 1) * (vStat[bb + n] + 1);
      const meas = s / elig;
      const ra = rows.find(r => r.q === pairPrimes[a]), rb = rows.find(r => r.q === pairPrimes[b]);
      const pred = ra.cond * rb.cond;
      pairOut.push({ qa: pairPrimes[a], qb: pairPrimes[b], meas, pred, ratio: meas / pred });
    }
  }
  // naive predictions with PCT tail from 1e7 to X^2
  const tY = 0.25 * (Math.log(Math.log(X * X)) - PROD.loglogY);
  const P1X2 = Math.exp(PROD.logP1 + 2 * tY);
  const P3X2 = Math.exp(PROD.logP3 - 2 * tY);
  const PX2 = Math.exp(PROD.logP1 + PROD.logP3);
  const naiveSumA = 1.25 * PX2;
  const naiveElig = 0.625 * P3X2;
  const naiveTau = P1X2;
  const measSumA = sumA / X;
  const measElig = elig / X;
  const measTau = sumA / (2 * elig);
  const R_total = measSumA / naiveSumA;
  const R_dens = measElig / naiveElig;
  const R_tau = measTau / naiveTau;
  // tau split naive: small product over pair-stat q=1(8) primes, tail = rest
  let logP1small = 0;
  for (const q of pairPrimesAll) if (q % 8 === 1) logP1small += Math.log((q + 1) / (q - 1));
  const naiveTauSmall = Math.exp(logP1small);
  const naiveTail = naiveTau / naiveTauSmall;
  // mid split: exact product over q=1(8), q<=QSTAT2 (no PCT error)
  let logP1mid = 0;
  for (const q of statPrimes) if (q % 8 === 1) logP1mid += Math.log((q + 1) / (q - 1));
  const naiveTauMid = Math.exp(logP1mid);
  const naiveOverMid = naiveTau / naiveTauMid; // q=1(8) in (QSTAT2, X^2], PCT only for (X, X^2]
  // exact product up to X (sieve primes) -> three-way split with NO PCT except cofactor sqrt2
  let logP1X = 0;
  for (const p of primes) if (p !== 2 && p % 8 === 1) logP1X += Math.log((p + 1) / (p - 1));
  const naiveUpper = Math.exp(logP1X - logP1mid); // q=1(8) in (QSTAT2, X], exact
  const naiveCof = Math.SQRT2; // q=1(8) in (X, X^2]: exp(2*0.25*(loglog X^2 - loglog X)) = sqrt(2)

  const out = [];
  out.push('=== X=' + X + '  (' + ((Date.now() - t0) / 1000).toFixed(1) + 's) ===');
  out.push('sumA=' + sumA + '  sumA/X=' + measSumA.toFixed(6) + '  elig=' + elig + '  elig/X=' + measElig.toFixed(6));
  out.push('E[A|elig]=' + (sumA / elig).toFixed(4) + '  E[tau(m)|elig]=' + measTau.toFixed(4) + '  naiveTau=' + naiveTau.toFixed(4) + '  R_tau=' + R_tau.toFixed(4));
  out.push('naive: sumA/X=' + naiveSumA.toFixed(6) + ' (5/4*P)  elig/X=' + naiveElig.toFixed(6) + ' (5/8*P3(X^2))');
  out.push('R_total=' + R_total.toFixed(4) + '  R_dens=' + R_dens.toFixed(4) + '  R_tau=' + R_tau.toFixed(4) + '  (R_dens*R_tau=' + (R_dens * R_tau).toFixed(4) + ')');
  out.push('tau split: E[tauSmall|elig]=' + (sumTauSmall / elig).toFixed(4) + ' (naive ' + naiveTauSmall.toFixed(4) + ', ratio ' + (sumTauSmall / elig / naiveTauSmall).toFixed(4) + ')  E[tailFactor|elig]=' + (sumTailFactor / elig).toFixed(4) + ' (naive tail ' + naiveTail.toFixed(4) + ', ratio ' + (sumTailFactor / elig / naiveTail).toFixed(4) + ')  splitIndependence: E[ts]*E[tf]/E[tau]=' + ((sumTauSmall / elig) * (sumTailFactor / elig) / measTau).toFixed(4));
  out.push('mid split (q<=QSTAT2 exact): E[tauMid|elig]=' + (sumTauMid / elig).toFixed(4) + ' (naive ' + naiveTauMid.toFixed(4) + ', ratio ' + (sumTauMid / elig / naiveTauMid).toFixed(4) + ')  E[tau/tauMid|elig]=' + (sumTauOverMid / elig).toFixed(4) + ' (naive ' + naiveOverMid.toFixed(4) + ', ratio ' + (sumTauOverMid / elig / naiveOverMid).toFixed(4) + ')  midIndependence=' + ((sumTauMid / elig) * (sumTauOverMid / elig) / measTau).toFixed(4));
  out.push('cofactor: P(cof|all)=' + (cofAll / X).toFixed(6) + ' P(cof|elig)=' + (cofElig / elig).toFixed(6) + ' P(cof=1(8)|all)=' + (cofAll ? (cof1All / cofAll).toFixed(6) : '-') + ' P(cof=1(8)|elig)=' + (cofElig ? (cof1Elig / cofElig).toFixed(6) : '-') + ' P(cof=3(8)|elig)=' + (cofElig ? (cof3Elig / cofElig).toFixed(6) : '-') + ' (cofElig=' + cofElig + ')');
  out.push('3-way tau split: mid(<=QSTAT2)=' + (sumTauMid / elig / naiveTauMid).toFixed(4) + ' (exact naive ' + naiveTauMid.toFixed(4) + ')  upper((QSTAT2,X])=' + (sumOverNoCof / elig / naiveUpper).toFixed(4) + ' (exact naive ' + naiveUpper.toFixed(4) + ')  cofactor((X,X^2])=' + (sumCofContrib / elig / naiveCof).toFixed(4) + ' (naive sqrt2=' + naiveCof.toFixed(4) + ', E[cofContrib|elig]=' + (sumCofContrib / elig).toFixed(4) + ')  upper*cof independence=' + ((sumOverNoCof / elig) * (sumCofContrib / elig) / (sumTauOverMid / elig)).toFixed(4));
  out.push('mod8 split: odd elig=' + elig_odd + ' E[A|odd,elig]=' + (elig_odd ? (sumA_odd / elig_odd).toFixed(4) : '-') + ' | 8|n elig=' + elig_8 + ' E[A|8,elig]=' + (elig_8 ? (sumA_8 / elig_8).toFixed(4) : '-'));
  out.push('size: E[log m|elig]=' + (sumLogm_elig / elig).toFixed(4) + ' vs marginal ' + (sumLogm_all / X).toFixed(4) + ' | E[log q3part|elig]=' + (sumLogb_elig / elig).toFixed(4) + ' vs marginal ' + (sumLogb_all / X).toFixed(4) + ' | log X=' + Math.log(X).toFixed(4) + ' 2logX-2=' + (2 * Math.log(X) - 2).toFixed(4));
  out.push('omega: E[w1|elig]=' + (sumOm1_elig / elig).toFixed(4) + ' vs marginal ' + (sumOm1_all / X).toFixed(4) + ' | E[w3|elig]=' + (sumOm3_elig / elig).toFixed(4) + ' vs marginal ' + (sumOm3_all / X).toFixed(4));
  out.push('sanityFails=' + sanityFails + ' inertOddLeftover=' + badLeftover);
  for (const [name, ok] of checks) out.push('CHECK ' + name + ': ' + (ok ? 'PASS' : 'FAIL'));
  out.push('-- per-prime profile (q <= ' + QSTAT2 + ') --');
  out.push('# q=1(8): q naive marg cond c(q) (c-1)*q');
  for (const r of rows) if (r.cls === 1) out.push('c1 ' + r.q + ' ' + r.naive.toFixed(6) + ' ' + r.marg.toFixed(6) + ' ' + r.cond.toFixed(6) + ' ' + r.c.toFixed(5) + ' ' + ((r.c - 1) * r.q).toFixed(4));
  out.push('# q=3(8): q naive marg cond d(q) (d-1)*(q-1)');
  for (const r of rows) if (r.cls === 3) out.push('c3 ' + r.q + ' ' + r.naive.toFixed(6) + ' ' + r.marg.toFixed(6) + ' ' + r.cond.toFixed(6) + ' ' + r.d.toFixed(5) + ' ' + ((r.d - 1) * (r.q - 1)).toFixed(4));
  out.push('-- pair conditional independence (smallest ' + pairPrimes.length + ' q=1(8) primes, ' + pairOut.length + ' pairs) --');
  let prMin = 1e9, prMax = 0, prSum = 0;
  for (const p of pairOut) { prMin = Math.min(prMin, p.ratio); prMax = Math.max(prMax, p.ratio); prSum += p.ratio; }
  out.push('pair ratio (meas/pred): min=' + prMin.toFixed(4) + ' max=' + prMax.toFixed(4) + ' mean=' + (prSum / Math.max(1, pairOut.length)).toFixed(4));
  return out.join('\n');
}

console.log('# gap2_analysis.js v2  QSTAT2=' + QSTAT2 + ' QPAIR=' + QPAIR + '  XLIST=' + XLIST.join(','));
const results = [];
for (const X of XLIST) results.push(analyze(X));
console.log(results.join('\n'));
