// Lambda trajectory: sum_{valid odd u <= X} 2^w(u) / X, valid = all odd prime factors 1 mod 4.
// Constants: c1 (Mertens for p=1 mod 4), K = sum chi4(p)/p, P = prod (1-p^-2) over p=1 mod 4.
'use strict';

function lambdaTrajectory(Xmax, checkpoints) {
  // sieve: valid[u] = 1 if all odd prime factors of u are 1 mod 4 (u odd)
  const valid = new Uint8Array(Xmax + 1).fill(1);
  valid[0] = 0;
  for (let u = 2; u <= Xmax; u += 2) valid[u] = 0; // even -> invalid for odd set
  // smallest-prime-factor omega sieve
  const omega = new Int32Array(Xmax + 1);
  const spf = new Int32Array(Xmax + 1);
  for (let i = 2; i <= Xmax; i++) {
    if (spf[i] === 0) {
      for (let j = i; j <= Xmax; j += i) if (spf[j] === 0) spf[j] = i;
    }
  }
  omega[1] = 0;
  let sum = 0; // 2^omega over valid
  const out = [];
  let ci = 0;
  const cps = checkpoints.slice().sort((a, b) => a - b);
  for (let u = 1; u <= Xmax; u += 2) {
    if (u > 1) {
      const p = spf[u];
      if (p % 4 !== 1) { /* invalid: mark via spf check each time? need persistent validity */ }
    }
    // simpler: precompute validity in first pass
  }
  // pass 1+2: validity via full spf walk; omega via u = p^e * m
  for (let u = 3; u <= Xmax; u += 2) {
    const p = spf[u];
    let m = u, e = 0;
    while (m % p === 0) { m /= p; e++; }
    omega[u] = omega[m] + 1;
    valid[u] = (valid[m] === 1) && (p % 4 === 1) ? 1 : 0;
  }
  // pass 3: running sum
  for (let u = 1; u <= Xmax; u += 2) {
    if (valid[u]) sum += 2 ** omega[u];
    if (ci < cps.length && u === cps[ci]) { out.push({ X: u, lambdaSum: sum, lambda: sum / u }); ci++; }
  }
  return out;
}

// segmented prime sieve to N, accumulate Mertens-type sums
function mertensConstants(N) {
  const segSize = 1 << 20;
  const base = Math.ceil(Math.sqrt(N)) + 1;
  // simple sieve for base primes
  const isC = new Uint8Array(base + 1);
  const basePrimes = [];
  for (let i = 2; i <= base; i++) {
    if (!isC[i]) { basePrimes.push(i); for (let j = i * i; j <= base; j += i) isC[j] = 1; }
  }
  let sum1 = 0, sumAll = 0, sumChi = 0, logP = 0;
  const checkpoints = [1e6, 1e7, 3e7, 1e8];
  const out = [];
  let ci = 0;
  for (let lo = 2; lo <= N; lo += segSize) {
    const hi = Math.min(lo + segSize - 1, N);
    const seg = new Uint8Array(hi - lo + 1);
    for (const p of basePrimes) {
      if (p * p > hi) break;
      let st = Math.max(p * p, Math.ceil(lo / p) * p);
      for (let j = st; j <= hi; j += p) seg[j - lo] = 1;
    }
    for (let n = lo; n <= hi; n++) {
      if (seg[n - lo]) continue;
      // n prime
      sumAll += 1 / n;
      if (n % 4 === 1) { sum1 += 1 / n; sumChi += 1 / n; logP += Math.log(1 - 1 / (n * n)); }
      else if (n % 4 === 3) { sumChi -= 1 / n; }
      while (ci < checkpoints.length && n >= checkpoints[ci]) {
        out.push({
          x: n, sumP1: sum1, sumAll: sumAll, sumChi: sumChi,
          c1: sum1 - 0.5 * Math.log(Math.log(n)),
          K_partial: sumChi,
          P_partial: Math.exp(logP)
        });
        ci++;
      }
    }
  }
  return out;
}

if (require.main === module) {
  const t0 = Date.now();
  const cps = [999, 3161, 9999, 31621, 99999, 316227, 999999, 3162275, 9999999];
  const lam = lambdaTrajectory(1e7, cps);
  for (const r of lam) console.log("LAMBDA X=" + r.X + " sum=" + r.lambdaSum + " Lambda=" + r.lambda.toFixed(5));
  const m = mertensConstants(1e8);
  for (const r of m) console.log("MERTENS x=" + r.x + " c1=" + r.c1.toFixed(5) + " K_partial=" + r.K_partial.toFixed(5) + " P_partial=" + r.P_partial.toFixed(6) + " sumAll-1/2=" + (r.sumAll - 0.5).toFixed(5));
  console.log("ms=" + (Date.now() - t0));
}
module.exports = { lambdaTrajectory, mertensConstants };
