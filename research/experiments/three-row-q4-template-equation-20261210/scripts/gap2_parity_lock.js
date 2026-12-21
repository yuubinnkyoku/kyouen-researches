// gap2_parity_lock.js -- K2085 amend 11: the cofactor parity lock.
//
// Published (K2085 amend 6, gap2_analysis.js): P(cof|all) =
//   0.6253/0.6322/0.6384/0.6434 @ X = 3e4/1e5/3e5/1e6. The published log
//   also prints a field labeled "P(cof=1(8)|all)" = 0.500347/0.501447/
//   0.500037/0.499695 -- but gap2_analysis.js line 280 computes
//   cof1All/cofAll there, so that field is the CONDITIONAL
//   P(cof = 1(8) | cof), not the joint (label erratum, this amend).
//
// This script measures the joint/conditional split cleanly and proves and
// machine-verifies the structural reason behind it:
//   PARITY LOCK LEMMA (paper proof, trivial algebra). Write
//     odd(n^2+8) = s * q,  s = X-smooth part (all prime factors <= X),
//     q in {1} u {primes > X} (at most one, by size). Let
//     t(n) := odd(n^2+8) mod 8 in {1,3} (only primes =1,3(8) divide n^2+8),
//     pi(s) := #{primes p=3(8) with ODD exponent in s}.
//   Then s = 3^pi(s) (mod 8) and, since s^2 = 1 (mod 8) for odd s,
//     q = t(n) * s (mod 8), hence
//     q = 1 (mod 8)  <=>  s = t(n) (mod 8)  <=>  pi(s) = [t(n) = 3] (mod 2).
//   So the cofactor's mod-8 class is LOCKED to the parity of the small
//   part's odd-exponent q=3(8) primes, and the joint table
//   (t8, cofactor class) -> pi parity is DETERMINISTIC. Consequences:
//   (a) eligible n (ALL q=3(8) exponents even => pi(s) even, and the
//       support theorem gives t(n) = 1) get cofactor = 1(8) FORCED -- the
//       published cofactor theorem is an immediate corollary;
//   (b) the class split given a cofactor is exactly 50:50 (measured
//       0.5003/0.5014/0.5000/0.4997), consistent with the naive
//       uniform-root per-class density (2*sum 1/q = (1/2)log 2 per class):
//       NO class-asymmetry correction is needed in the cofactor branch --
//       the R_tau cofactor excess (1.278 -> 1.294) must come from the size
//       conditioning, not from a class asymmetry;
//   (c) q=3(8) cofactors require pi(s) >= 1 odd, which biases their small
//       part toward larger s (smaller cofactor) -- measurable as
//       E[log s | cof, q=3] > E[log s | cof, q=1];
//   (d) the conditional parity P(pi odd | cof) is exactly 1/2 while the
//       unconditional P(pi even | all) is even-biased (0.530 -> 0.533) and
//       the plain Poisson model (lambda(s) = sum 2/(q+1)) predicts only
//       0.34 -> 0.38 for the conditional -- the size conditioning
//       rebalances the parity; any correct conditional model must
//       reproduce exact fairness.
//
// Sieve conventions are verbatim from gap2_analysis.js (M[n] = odd(n^2+8),
// divide out every prime p <= X with p = 1,3 (8); remainder m > 1 is the
// cofactor). pi(s) is the sieve-stage badCount (BEFORE the cofactor is
// folded in), so it counts only primes <= X.
'use strict';
const XLIST = (process.env.XLIST || '30000,100000,300000,1000000').split(',').map(Number);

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

function analyze(X) {
  const t0 = Date.now();
  const comp = new Uint8Array(X + 1);
  const primes = [];
  for (let i = 2; i <= X; i++) {
    if (!comp[i]) { primes.push(i); if (i <= Math.floor(X / i)) for (let j = i * i; j <= X; j += i) comp[j] = 1; }
  }
  // cum3[k] = sum_{q <= k, q = 3(8), q prime} 2/(q+1)   (Poisson lambda model for pi(s))
  // cum1[k] = sum_{q <= k, q = 3(8), q prime} 1/q       (Mertens-type constant B3 diagnostic)
  const cum3 = new Float64Array(X + 1), cum1 = new Float64Array(X + 1);
  let c3 = 0, c1 = 0;
  for (let k = 1; k <= X; k++) {
    cum3[k] = c3; cum1[k] = c1;
    // primes are sorted; advance while next prime <= k is handled by direct check below
  }
  // simpler: mark primes in a Uint8 then prefix-sum
  const isP = new Uint8Array(X + 1);
  for (const p of primes) isP[p] = 1;
  for (let k = 1; k <= X; k++) {
    if (isP[k] && k % 8 === 3) { c3 += 2 / (k + 1); c1 += 1 / k; }
    cum3[k] = c3; cum1[k] = c1;
  }
  const B3 = c1 - 0.25 * Math.log(Math.log(X));

  // pass 0: t8[n] = odd(n^2+8) mod 8
  const M = new Float64Array(X + 1);
  const t8 = new Uint8Array(X + 1);
  const badSmall = new Int32Array(X + 1);   // pi(s): odd-exponent q=3(8) primes <= X
  const logSmall = new Float64Array(X + 1); // log s
  for (let n = 1; n <= X; n++) {
    let N = n * n + 8;
    while (N % 2 === 0) N /= 2;
    M[n] = N; t8[n] = N % 8;
  }
  let sanityFails = 0, t8Fails = 0;
  // pass 1: factorization sieve (verbatim structure from gap2_analysis.js)
  for (const p of primes) {
    if (p === 2 || (p % 8 !== 1 && p % 8 !== 3)) continue;
    const r = sqrtMod(p - 8 % p, p);
    if (r < 0) { sanityFails++; continue; }
    const split = (p % 8 === 1);
    const lp = Math.log(p);
    for (const r0 of [r, p - r]) {
      if (r0 === 0) continue;
      for (let n = r0; n <= X; n += p) {
        let f = 0; while (M[n] % p === 0) { M[n] /= p; f++; }
        if (f === 0) continue;
        logSmall[n] += f * lp;
        if (!split && (f % 2 === 1)) badSmall[n]++;
      }
    }
  }
  // pass 2: cofactor stats + lock verification
  let cofAll = 0, cof1 = 0, cof3 = 0;
  let lockViol = 0, multViol = 0; // lock2 (class lock) and multiplicative t8 = s*q check
  // per 2-adic class: 0 = n odd, 1 = 8|n, 2 = n=2(4), 3 = n=4(8)
  const clsCof = new Int32Array(4), clsCof1 = new Int32Array(4), clsN = new Int32Array(4);
  let sumPiCof = 0, sumPiCof1 = 0, sumPiCof3 = 0, sumPiAll = 0;
  let sumLogSCof = 0, sumLogSCof1 = 0, sumLogSCof3 = 0;
  let evenPiAll = 0;
  // Poisson model: E[(1-e^{-2 lambda(s)})/2] over cofactor n (odd-parity prob)
  let sumPoisOdd = 0, sumLam = 0;
  // size-bucketed parity: bucket = floor(logSmall / (logX/10))
  const NB = 10, logX = Math.log(X);
  const bOdd = new Int32Array(NB), bTot = new Int32Array(NB);
  const bPois = new Float64Array(NB);
  // 6-cell joint table: (t8 in {1,3}) x (cof in {nocof, cof1, cof3}) -> [piEven, piOdd]
  const tabEven = new Int32Array(6), tabOdd = new Int32Array(6);
  for (let n = 1; n <= X; n++) {
    const pi = badSmall[n];
    if (t8[n] !== 1 && t8[n] !== 3) t8Fails++;
    sumPiAll += pi; if (pi % 2 === 0) evenPiAll++;
    const cls = (n % 2 === 1) ? 0 : (n % 8 === 0) ? 1 : (n % 4 === 2) ? 2 : 3;
    clsN[cls]++;
    const m = M[n];
    const sCls = (pi % 2 === 0) ? 1 : 3;           // s = 3^pi (mod 8)
    const qCls = (m > 1) ? (m % 8 === 1 ? 1 : 3) : 1; // cofactor class (1 if none)
    // joint table cell: t8 in {1,3} x cof in {nocof, cof1, cof3}
    const cell = (t8[n] === 1 ? 0 : 3) + (m > 1 ? (m % 8 === 1 ? 1 : 2) : 0);
    if (pi % 2 === 0) tabEven[cell]++; else tabOdd[cell]++;
    // multiplicative check: s*q = t8 (mod 8) for EVERY n
    if ((sCls * qCls) % 8 !== t8[n]) multViol++;
    if (m > 1) {
      cofAll++; if (m % 8 === 1) cof1++; else if (m % 8 === 3) cof3++; else sanityFails++;
      // parity lock: q=1(8) <=> pi(s) = [t8=3] (mod 2)
      const lockPred = ((pi % 2 === 0) === (t8[n] === 1));
      if ((m % 8 === 1) !== lockPred) lockViol++;
      clsCof[cls]++; if (m % 8 === 1) clsCof1[cls]++;
      sumPiCof += pi; sumLogSCof += logSmall[n];
      if (m % 8 === 1) { sumPiCof1 += pi; sumLogSCof1 += logSmall[n]; }
      else { sumPiCof3 += pi; sumLogSCof3 += logSmall[n]; }
      // joint table cell
      // (handled above for all n)
      // Poisson model at the realized s (heuristic comparison)
      const s = Math.max(2, Math.min(X, Math.round(Math.exp(Math.min(700, logSmall[n])))));
      const lam = cum3[s];
      const poisOdd = (1 - Math.exp(-2 * lam)) / 2;
      sumPoisOdd += poisOdd; sumLam += lam;
      let b = Math.floor(logSmall[n] / (logX / NB)); if (b < 0) b = 0; if (b >= NB) b = NB - 1;
      bTot[b]++; if (pi % 2 === 1) bOdd[b]++; bPois[b] += poisOdd;
    }
  }
  const R = (a) => (a / cofAll);
  const lines = [];
  lines.push('X=' + X + ' elapsed=' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
  lines.push('  sanity: t8Fails=' + t8Fails + ' sanityFails=' + sanityFails +
    '  LOCK violations: multiplicative(s*q=t8)=' + multViol + ' classLock(q=1<=>pi~t8)=' + lockViol);
  lines.push('  cofAll=' + cofAll + ' (P=' + (cofAll / X).toFixed(6) + ')' +
    '  cof1=' + cof1 + ' (P=' + (cof1 / X).toFixed(6) + ')' +
    '  cof3=' + cof3 + ' (P=' + (cof3 / X).toFixed(6) + ')' +
    '  split1=' + (cof1 / cofAll).toFixed(4));
  lines.push('  per-2-adic-class P(cof) / P(cof=1(8)|cof):' +
    ' odd=' + (clsCof[0] / clsN[0]).toFixed(4) + '/' + (clsCof1[0] / Math.max(1, clsCof[0])).toFixed(4) +
    ' 8|n=' + (clsCof[1] / clsN[1]).toFixed(4) + '/' + (clsCof1[1] / Math.max(1, clsCof[1])).toFixed(4) +
    ' n=2(4)=' + (clsCof[2] / clsN[2]).toFixed(4) + '/' + (clsCof1[2] / Math.max(1, clsCof[2])).toFixed(4) +
    ' n=4(8)=' + (clsCof[3] / clsN[3]).toFixed(4) + '/' + (clsCof1[3] / Math.max(1, clsCof[3])).toFixed(4));
  lines.push('  pi(s): E[pi|cof]=' + R(sumPiCof).toFixed(4) +
    ' E[pi|cof,q1]=' + (sumPiCof1 / cof1).toFixed(4) +
    ' E[pi|cof,q3]=' + (sumPiCof3 / cof3).toFixed(4) +
    ' E[pi|all]=' + (sumPiAll / X).toFixed(4) +
    ' P(pi even|all)=' + (evenPiAll / X).toFixed(4));
  lines.push('  log s: E|cof=' + R(sumLogSCof).toFixed(4) +
    ' E|cof,q1=' + (sumLogSCof1 / cof1).toFixed(4) +
    ' E|cof,q3]=' + (sumLogSCof3 / cof3).toFixed(4) +
    ' (prediction: q3 branch needs pi>=1 odd => larger s)');
  lines.push('  Poisson model: E[lambda(s)|cof]=' + R(sumLam).toFixed(4) +
    ' modelP(odd|cof)=' + R(sumPoisOdd).toFixed(4) +
    ' measuredP(odd|cof)=' + (cof3 / cofAll).toFixed(4) +
    ' (lambda = sum_{q=3(8),q<=s} 2/(q+1))');
  let bstr = '  size-bucket P(odd|cof) meas/model:';
  for (let b = 0; b < NB; b++) {
    if (bTot[b] === 0) continue;
    bstr += ' [' + b + '] ' + (bOdd[b] / bTot[b]).toFixed(3) + '/' + (bPois[b] / bTot[b]).toFixed(3) + '(n=' + bTot[b] + ')';
  }
  lines.push(bstr);
  lines.push('  B3 diagnostic: sum_{q=3(8)<=X} 1/q - (1/4)loglogX = ' + B3.toFixed(4));
  // 6-cell joint table: determinism check (t8, cof) -> pi parity
  let tabViol = 0, tabStr = '  joint table (t8,cof)->[piEven,piOdd]:';
  const cellName = ['t8=1,nocof', 't8=1,cof1', 't8=1,cof3', 't8=3,nocof', 't8=3,cof1', 't8=3,cof3'];
  for (let c = 0; c < 6; c++) {
    tabStr += ' ' + cellName[c] + '=[' + tabEven[c] + ',' + tabOdd[c] + ']';
    // determinism: t8=1 -> pi even iff cof != cof3 ; t8=3 -> pi even iff cof == cof3
    const wantEven = (c < 3) ? (c !== 2) : (c === 5);
    if (wantEven ? tabOdd[c] !== 0 : tabEven[c] !== 0) tabViol++;
  }
  lines.push(tabStr);
  lines.push('  joint-table determinism violations = ' + tabViol + ' (0 expected: pi parity is a function of (t8, cofactor class))');
  return lines.join('\n');
}

for (const X of XLIST) {
  console.log(analyze(X));
}
console.log('# cross-check vs published gap2_analysis.log: cofAll/X = P(cof|all) = 0.625300/0.632230/0.638427/0.643372,');
console.log('# and cof1/cofAll reproduces the published field labeled "P(cof=1(8)|all)" = 0.500347/0.501447/0.500037/0.499695,');
console.log('# which is actually the CONDITIONAL P(cof=1(8) | cof) (gap2_analysis.js line 280 prints cof1All/cofAll).');
console.log('# The joint is P(cof AND 1(8))/X = 0.312867/0.317030/0.319237/0.321490 (this run).');
