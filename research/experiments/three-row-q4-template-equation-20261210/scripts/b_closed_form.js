// b_closed_form.js -- K2085 amend 9 candidate:
// uniform closed form of the boundary function B(n) and its full independent
// verification by pure brute-force box counting.
//
// Definitions (amends 3/4/7 of K2085):
//   N = n^2+8, odd part factored; m = prod_{q^f || odd(N), q = 1 mod 8} q^f.
//   eligible  <=>  n =/= 2 mod 4  and  every q = 3 mod 8 has even f.
//   A(n) = 2*tau(m) (eligible), B(n) = #box solutions
//     box = { (s,u): s^2 - 2u^2 = -N, 1 <= s <= n-2, u >= 1 }.
//
// Uniform closed form (paper proof: amend 4 decomposition + amend 7 identity
//   4B = A - f0, f0 = 2*[m square], plus n=1 direct):
//   ** B(n) = (tau(m) - [m is a perfect square]) / 2   for every eligible n >= 1
//      (n = 1: m = 1, gives 0; on the Pell chain m = b1^2 square: (tau-1)/2;
//       off chain m non-square: tau/2), and B(n) = 0 for ineligible n
//       (no solutions at all). **
//   For n >= 3 eligible: [m square] <=> n^2+8 = 2u^2 (Pell chain).
//
// Machine verification (independent of all orbit machinery):
//   for EVERY n <= X (eligible or not): brute-force box count by scanning
//   s = s0, s0+2, ... (s = n mod 2, proven s = n mod 2) in [1, n-2] and
//   testing (s^2+N)/2 for a perfect square; must equal the closed form.
//   For n <= FULLSCAN_MAX also scan ALL s (both parities) as a guard.
// Cross-checks: eligible count @20000 = 3130 (amend 4), sum B @3000 = 736
//   (amend 7), chain detection (m square & n>=3 <=> n^2+8 = 2u^2), A = 2 tau(m).
//
// Env: X (default 50000), FULLSCAN_MAX (default 2000).

'use strict';
const X = parseInt(process.env.X || '50000', 10);
const FULLSCAN_MAX = parseInt(process.env.FULLSCAN_MAX || '2000', 10);

// primes up to X (trial division of n^2+8 needs primes <= sqrt(2.5e9) ~ 5e4 ~ X)
const LIM = Math.max(X, 100);
const comp = new Uint8Array(LIM + 1);
const primes = [];
for (let i = 2; i <= LIM; i++) {
  if (!comp[i]) { primes.push(i); for (let j = i * i; j <= LIM; j += i) comp[j] = 1; }
}

// factor odd part of N = n^2+8; return {elig, m, tauM, mSquare}
function analyze(n) {
  let N = n * n + 8;
  let v2 = 0;
  while (N % 2 === 0) { N /= 2; v2++; }
  let rest = N;
  let tauM = 1, mSquare = true, elig = true;
  for (const p of primes) {
    if (p * p > rest) break;
    if (rest % p !== 0) continue;
    let f = 0;
    while (rest % p === 0) { rest /= p; f++; }
    const r8 = p % 8;
    if (r8 === 1) { tauM *= (f + 1); if (f % 2 === 1) mSquare = false; }
    else if (r8 === 3) { if (f % 2 === 1) elig = false; }
    else { elig = false; } // q = 5,7 mod 8 must never happen (lemma 1); flag if seen
  }
  if (rest > 1) {
    const r8 = rest % 8;
    if (r8 === 1) { tauM *= 2; mSquare = false; }
    else if (r8 === 3) { elig = false; }
    else { elig = false; }
  }
  if (n % 4 === 2) elig = false;
  return { elig, tauM, mSquare };
}

// brute-force box count with parity step (s === n mod 2, proven)
function boxCount(n) {
  const N = n * n + 8;
  let cnt = 0;
  for (let s = n % 2 === 0 ? 2 : 1; s <= n - 2; s += 2) {
    const t = (s * s + N) / 2;
    const r = Math.round(Math.sqrt(t));
    if (r * r === t) cnt++;
  }
  return cnt;
}
function boxCountFull(n) {
  const N = n * n + 8;
  let cnt = 0;
  for (let s = 1; s <= n - 2; s++) {
    const t = (s * s + N) / 2;
    const r = Math.round(Math.sqrt(t));
    if (r * r === t) cnt++;
  }
  return cnt;
}

function main() {
  const t0 = Date.now();
  const checks = { boxVsClosedFail: 0, fullScanParityFail: 0, chainDetectFail: 0, aMod4Fail: 0, eligCount20000: 0, sumB3000: 0, sumB20000: 0, badPrimeClass: 0 };
  let eligCount = 0, eligCount20k = 0, sumB = 0, sumB3k = 0, sumB20k = 0, sumA = 0;
  const chain = [];
  const bHisto = {};
  const mismatches = [];
  for (let n = 1; n <= X; n++) {
    const { elig, tauM, mSquare } = analyze(n);
    const A = elig ? 2 * tauM : 0;
    let Bclosed;
    if (!elig) Bclosed = 0;
    else Bclosed = (tauM - (mSquare ? 1 : 0)) / 2;
    const Bdirect = n >= 3 ? boxCount(n) : 0;
    if (n <= FULLSCAN_MAX && n >= 3) {
      if (boxCountFull(n) !== Bdirect) checks.fullScanParityFail++;
    }
    if (Bdirect !== Bclosed) {
      checks.boxVsClosedFail++;
      if (mismatches.length < 10) mismatches.push({ n, Bdirect, Bclosed, elig, tauM, mSquare });
    }
    if (elig) {
      eligCount++;
      sumB += Bclosed; sumA += A;
      if (n <= 20000) eligCount20k++;
      if (n <= 3000) sumB3k += Bclosed;
      if (n <= 20000) sumB20k += Bclosed;
      if (A % 4 !== (mSquare ? 2 : 0)) checks.aMod4Fail++;
      bHisto[Bclosed] = (bHisto[Bclosed] || 0) + 1;
      if (mSquare) {
        if (n === 1) { /* n=1: m=1 square, B=0, fine */ }
        else {
          // must be Pell chain: n^2+8 = 2u^2
          const N = n * n + 8;
          if (N % 2 !== 0) checks.chainDetectFail++;
          else { const u = Math.round(Math.sqrt(N / 2)); if (u * u * 2 !== N) checks.chainDetectFail++; else chain.push(n); }
        }
      }
    }
    if (n % 5000 === 0) console.error('PROG n=' + n + '/' + X + ' t=' + Math.round((Date.now() - t0) / 1000) + 's');
  }
  checks.eligCount20000 = eligCount20k;
  checks.sumB3000 = sumB3k;
  checks.sumB20000 = sumB20k;
  if (eligCount20k !== 3130) checks.eligCount20000 = -eligCount20k; // sentinel mismatch
  if (sumB3k !== 736) checks.sumB3000 = -sumB3k;
  if (sumB20k !== 4949) checks.sumB20000 = -sumB20k;
  const allOk = Object.entries(checks).every(([k, v]) => (k === 'eligCount20000' || k === 'sumB3000' || k === 'sumB20000') || v === 0) && checks.eligCount20000 === 3130 && checks.sumB3000 === 736 && checks.sumB20000 === 4949;
  console.log('RESULT ' + JSON.stringify({ X, FULLSCAN_MAX, eligCount, sumA, sumB, chain: chain.slice(0, 12), chainLen: chain.length, checks, allOk, mismatches, bHisto, elapsed_s: Math.round((Date.now() - t0) / 1000) }));
}
main();
