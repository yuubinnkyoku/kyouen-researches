'use strict';
// w87g.js — general-k full-split criterion for PGL(2,q) k-subset orbits (w87 companion).
//
// Companion verifier to w87.js (k=8,9). Uses the same class analysis with the
// PHI table extended to d <= 13, and asserts the two universal theorems of
// w87 proof.md §3 on ALL prime powers q <= limit and ALL k in 3..13:
//
//   Lemma E (even k >= 4): q odd, q+1 >= k  =>  G_split(k,q) < N_k^PGL(q)
//                      (never full split; and q+1 < k => N_k^PGL = 0)
//   Theorem B (odd k >= 3): q odd, q >= k    =>  [G_split(k,q) = N_k^PGL(q)]
//                                        <=> 2^(v2(k-1)+1) | q-1
//                      (and q < k => N_k^PGL = 0)
//   plus integrality, non-negativity, N^PSL = N^PGL + G_split, gsplit = 0 for q even.
//   (k=2 is excluded: the d<=k truncation of the class sum is invalid there since
//    every split class fixes its 2-point fixed set; k=2 is anyway trivial:
//    PSL(2,q) is 2-transitive, so N_2 = 1 and G_split = 0 for every q.)
//
// All arithmetic in BigInt. No I/O; run(mode, limit) returns a log string.

const PHI = { 2: 1n, 3: 2n, 4: 2n, 5: 4n, 6: 2n, 7: 6n, 8: 4n, 9: 6n, 10: 4n, 11: 10n, 12: 4n, 13: 12n };

function binomB(n, r) {
  if (r < 0n || r > n) return 0n;
  if (r === 0n) return 1n;
  let num = 1n, den = 1n;
  for (let i = 0n; i < r; i++) { num *= (n - i); den *= (i + 1n); }
  return num / den;
}

// same closed forms as w87.js, k generic in 2..13
function closedNumerators(q, k, p) {
  const Q = BigInt(q), K = BigInt(k), qm1 = Q - 1n, qp1 = Q + 1n;
  let fixPar = 0n;
  const qp = Q / BigInt(p);
  for (let b = 0n; b <= 1n; b++) {
    const rem = K - b;
    if (rem >= 0n && rem % BigInt(p) === 0n) fixPar += binomB(1n, b) * binomB(qp, rem / BigInt(p));
  }
  const fixSplit = (d) => {
    const D = BigInt(d), m = qm1 / D; let s = 0n;
    for (let b = 0n; b <= 2n; b++) {
      const rem = K - b;
      if (rem >= 0n && rem % D === 0n) s += binomB(2n, b) * binomB(m, rem / D);
    }
    return s;
  };
  const fixNs = (d) => (K % BigInt(d) === 0n) ? binomB(qp1 / BigInt(d), K / BigInt(d)) : 0n;
  const cntSplit = (d) => d === 2 ? Q * qp1 / 2n : (PHI[d] / 2n) * Q * qp1;
  const cntNs = (d) => d === 2 ? Q * qm1 / 2n : (PHI[d] / 2n) * Q * qm1;
  let pgl = binomB(qp1, K) + (Q * Q - 1n) * fixPar;
  let pslPart = pgl;
  for (let d = 2; d <= k; d++) {
    if ((q - 1) % d === 0) {
      const t = cntSplit(d) * fixSplit(d);
      pgl += t;
      if (q % 2 === 1) { if (((q - 1) / 2) % d === 0) pslPart += t; }
    }
    if ((q + 1) % d === 0) {
      const t = cntNs(d) * fixNs(d);
      pgl += t;
      if (q % 2 === 1) { if (((q + 1) / 2) % d === 0) pslPart += t; }
    }
  }
  if (q % 2 === 0) pslPart = pgl;
  return { pgl, pslPart };
}

function closedCounts(q, k, p) {
  const Q = BigInt(q), G = Q * Q * Q - Q;
  const { pgl, pslPart } = closedNumerators(q, k, p);
  if (pgl % G !== 0n) return { fail: 'PGL numerator not divisible' };
  const nPGL = pgl / G;
  if (q % 2 === 0) return { nPGL, nPSL: nPGL, gsplit: 0n };
  if ((2n * pslPart) % G !== 0n) return { fail: 'PSL numerator not divisible' };
  const nPSL = (2n * pslPart) / G;
  const tw = 2n * pslPart - pgl;
  if (tw % G !== 0n) return { fail: 'twisted numerator not divisible' };
  return { nPGL, nPSL, gsplit: tw / G };
}

function sieve(limit) {
  const composite = new Uint8Array(limit + 1);
  const primes = [];
  for (let i = 2; i <= limit; i++) {
    if (!composite[i]) { primes.push(i); for (let j = i * i; j <= limit; j += i) composite[j] = 1; }
  }
  return primes;
}

function primePowers(limit) {
  const primes = sieve(limit);
  const out = [];
  for (const p of primes) {
    let q = p, f = 1;
    while (q <= limit) { out.push({ q, p, f }); q *= p; f++; }
  }
  out.sort((a, b) => a.q - b.q);
  return out;
}

function v2(n) { let s = 0; while (n % 2 === 0) { n /= 2; s++; } return s; }

function run(mode, arg1) {
  const log = [];
  const t0 = Date.now();
  if (mode === 'gsweep') {
    const limit = arg1 || 1000000;
    const bodies = primePowers(limit);
    let bad = 0, checked = 0;
    for (const { q, p } of bodies) {
      for (let k = 3; k <= 13; k++) {
        const cc = closedCounts(q, k, p);
        checked++;
        const issues = [];
        if (cc.fail) issues.push(cc.fail);
        else {
          if (cc.gsplit < 0n) issues.push('negative gsplit');
          if (cc.nPSL !== cc.nPGL + cc.gsplit) issues.push('NPSL != NPGL+Gsplit');
          if (q % 2 === 0) {
            if (cc.gsplit !== 0n) issues.push('even q gsplit nonzero');
          } else if (k % 2 === 0) {
            if (q + 1 >= k) { if (!(cc.gsplit < cc.nPGL)) issues.push('Lemma E violated'); }
            else if (cc.nPGL !== 0n || cc.gsplit !== 0n) issues.push('vacuous nonzero');
          } else {
            if (q >= k) {
              const fs = cc.gsplit === cc.nPGL;
              const pred = ((q - 1) % (Math.pow(2, v2(k - 1) + 1))) === 0;
              if (fs !== pred) issues.push('Theorem B violated (fullsplit=' + fs + ' pred=' + pred + ')');
            } else if (cc.nPGL !== 0n || cc.gsplit !== 0n) issues.push('vacuous nonzero');
          }
        }
        if (issues.length) { bad++; if (log.length < 40) log.push('q=' + q + ' k=' + k + ' ISSUES: ' + issues.join('; ')); }
      }
    }
    log.unshift('gsweep: prime powers q <= ' + limit + ' (' + bodies.length + ' bodies), k in 3..13, checks=' + checked + ', failures=' + bad + ', ' + (Date.now() - t0) + 'ms');
    return log.join('\n') + (bad ? '\nFAIL' : '\nALL OK');
  }
  if (mode === 'gvalues') { // spot values for the odd-k ladder at the first q with full split
    const out = [];
    for (let k = 3; k <= 13; k += 2) {
      const m = Math.pow(2, v2(k - 1) + 1);
      const row = [];
      for (const q of [m + 1, 2 * m + 1, 4 * m + 1, m + 3]) {
        if (q % 2 === 0 || q < k) continue;
        let isPP = false, p = 0;
        for (const b of primePowers(2000)) if (b.q === q) { isPP = true; p = b.p; }
        if (!isPP) continue; // prime powers only
        const cc = closedCounts(q, k, p);
        row.push(q + ':' + (cc.fail ? 'FAIL' : cc.nPGL + '/' + cc.nPSL + '/' + cc.gsplit + (cc.gsplit === cc.nPGL ? '=full' : '')));
      }
      out.push('k=' + k + ' (full split iff ' + m + ' | q-1): ' + row.join('  '));
    }
    return out.join('\n');
  }
  return 'unknown mode';
}

if (typeof module !== 'undefined' && module.exports) module.exports = { run, closedCounts, closedNumerators };
