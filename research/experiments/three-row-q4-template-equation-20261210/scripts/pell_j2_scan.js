// pell_j2_scan.js  (v2, clean rewrite)
// K2085 amend 10 kit: J2 = { j : b_j = T_{j+1}(3) has NO prime factor == 1 (mod 8) }
// (A(n_j) = 2). Extends the published cap J2 cap [0,30] (amend 8) via the
// Chebyshev-cyclotomic decomposition, valid for ODD n = j+1:
//   T_n(3) = Prod_{d | n} Psi_d,  Psi_d = Prod_{e | d, e sqfree} T_{d/e}(3)^{mu(e)}
// (Psi_d integers for odd d; e.g. Psi_1=3, Psi_3=33, Psi_9=39201, Psi_33=T_33*T_1/(T_3*T_11)).
// For EVEN n (odd j) there is no such product (T_1=3 does not divide T_even);
// b_j is factored directly there, only to extend the amend-8 T2 check
// (odd j => all odd prime factors == 1 mod 8) and A values.
// Primality: deterministic Miller-Rabin (first 13 primes, valid n < 3.317e24,
// the boundary cited in amend 8). Larger cofactors: BPSW (base-2 strong MR +
// strong Lucas) + 24 MR bases => reported PRP, never claimed proven.
// J2 membership is asserted only when the full factorization is proven.
// Checks:
//   R1: j <= 30 J2 set == published {0,2,4,12,24,30}; n_j == published.
//   R2: T_25 == T_5 * 44465699 * 46025899 (published b_24 factorization).
//   R3: every prime q of every Psi_d (n odd): rank r = min{m: q | T_m(3)},
//       r | n with n/r odd; q=1(8) => 4r | q-1; q=3(8) => 4r | q+1.
//   R4: j odd => every (proven) odd prime factor of b_j == 1 (mod 8) (T2).
//   R5: Prod_{d|n} Psi_d == T_n exactly; (b^2-1)/2 is a perfect square (k).
//   R6: A = 2*Prod_{q^e || b_j, q=1(8)}(2e+1) satisfies A = 2 (mod 4),
//       B = (A-2)/4 and swin = (A-2)/2 integers.
//   R7: Lucas LTE identity for EVERY prime q^e || b_j: with rank
//       r = min{m: q | T_m(3)} (r | n, n/r odd), e == v_q(T_r) + v_q(n/r).
//       (classical Lucas-LTE; machine-verified here on every factorization)
// Output: one JSON line per j on stdout; CHECKS line at the end.
// 11x11 empty-board outcome: UNKNOWN; verdicts not consumed.
'use strict';

// ---------- small primes ----------
const SMALL_LIMIT = 100000;
const smallPrimes = (() => {
  const sieve = new Uint8Array(SMALL_LIMIT + 1);
  const ps = [];
  for (let i = 2; i <= SMALL_LIMIT; i++) {
    if (!sieve[i]) { ps.push(BigInt(i)); for (let j = i * i; j <= SMALL_LIMIT; j += i) sieve[j] = 1; }
  }
  return ps;
})();

// ---------- modular / primality ----------
function powmod(b, e, m) {
  b %= m; let r = 1n;
  while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; }
  return r;
}
const MR_BOUND = 3317044064679887385961981n; // first 13 primes deterministic below this
function mrBases(n) {
  const first13 = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n];
  if (n < MR_BOUND) return first13;
  return [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n, 43n, 47n, 53n, 59n, 61n, 67n, 71n, 73n, 79n, 83n, 89n, 97n];
}
function isStrongMR(n, a) {
  let d = n - 1n, s = 0n;
  while ((d & 1n) === 0n) { d >>= 1n; s++; }
  let x = powmod(a, d, n);
  if (x === 1n || x === n - 1n) return true;
  for (let i = 1n; i < s; i++) {
    x = x * x % n;
    if (x === n - 1n) return true;
    if (x === 1n) return false;
  }
  return false;
}
function isPrime(n) {
  if (n < 2n) return false;
  for (const p of smallPrimes) { if (n === p) return true; if (n % p === 0n) return false; if (p * p > n) return true; }
  for (const a of mrBases(n)) if (!isStrongMR(n, a)) return false;
  return true;
}
function provenPrime(n) { return n < MR_BOUND && isPrime(n); }
function jacobi(a, n) {
  let A = a % n, N = n, j = 1n;
  while (A !== 0n) {
    while ((A & 1n) === 0n) { A >>= 1n; if ((N & 3n) === 3n || (N & 7n) === 3n) j = -j; }
    [A, N] = [N, A];
    if ((A & 3n) === 3n && (N & 3n) === 3n) j = -j;
    A %= N;
  }
  return N === 1n ? j : 0n;
}
function isStrongLucasPRP(n) {
  if (n % 2n === 0n) return n === 2n;
  let D = 5n;
  while (jacobi(D % n, n) !== -1n) {
    D = D > 0n ? -(D + 2n) : -(D - 2n);
    if (D > 2000n || D < -2000n) return false;
  }
  const P = 1n, Q = (1n - D) / 4n;
  let d = n + 1n, s = 0n;
  while ((d & 1n) === 0n) { d >>= 1n; s++; }
  let U = 0n, V = 2n, Qk = 1n;
  const bits = [];
  let dd = d;
  while (dd > 0n) { bits.push(dd & 1n); dd >>= 1n; }
  const inv2 = (n + 1n) / 2n;
  for (let i = bits.length - 1; i >= 0; i--) {
    U = U * V % n;
    V = (V * V - 2n * Qk) % n;
    Qk = Qk * Qk % n;
    if (bits[i] === 1n) {
      const Uo = U;
      U = ((P * U + V) % n) * inv2 % n;
      V = ((D * Uo + P * V) % n) * inv2 % n;
      Qk = Qk * Q % n;
    }
    if (U < 0n) U += n;
    if (V < 0n) V += n;
  }
  if (U === 0n || V === 0n) return true;
  for (let i = 0n; i < s; i++) {
    if (V === 0n) return true;
    V = (V * V - 2n * Qk) % n;
    Qk = Qk * Qk % n;
    if (V < 0n) V += n;
  }
  return false;
}
function isBPSW(n) { return isStrongMR(n, 2n) && isStrongLucasPRP(n); }

// ---------- Pollard rho (Floyd, batched gcd) ----------
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function rho(n, maxIters) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  for (let c = 1n; c < 200n; c++) {
    let x = 2n, y = 2n, prod = 1n, d = 1n, count = 0;
    const f = (v) => (v * v + c) % n;
    while (count < maxIters) {
      x = f(x); y = f(f(y));
      if (x === y) break;
      const diff = x > y ? x - y : y - x;
      if (diff === 0n) break;
      prod = prod * diff % n;
      count++;
      if (count % 96 === 0) { d = gcd(prod, n); if (d !== 1n) break; prod = 1n; }
    }
    d = gcd(prod, n);
    if (d !== 1n && d !== n) return d;
  }
  return null;
}

// ---------- factorization driver ----------
const RHO_ITERS = parseInt(process.env.RHO_ITERS || '30000000', 10);
const RHO_TIMEBOX_MS = parseInt(process.env.RHO_TIMEBOX_MS || '150000', 10);
function factorize(n) {
  const factors = new Map();
  let proven = true;
  const notes = [];
  let stack = [n];
  const t0 = Date.now();
  while (stack.length) {
    let c = stack.pop();
    if (c === 1n) continue;
    for (const p of smallPrimes) {
      if (p * p > c) break;
      while (c % p === 0n) { factors.set(p, (factors.get(p) || 0n) + 1n); c /= p; }
    }
    if (c === 1n) continue;
    if (provenPrime(c)) { factors.set(c, (factors.get(c) || 0n) + 1n); continue; }
    if (Date.now() - t0 > RHO_TIMEBOX_MS) {
      // last resort: if BPSW passes and no factor found, report PRP
      if (c >= MR_BOUND && isBPSW(c)) {
        factors.set(c, (factors.get(c) || 0n) + 1n);
        notes.push('PRP-unproven:' + c.toString());
      } else notes.push('unfactored:' + c.toString());
      proven = false;
      continue;
    }
    if (c >= MR_BOUND && isBPSW(c)) {
      // probably prime; still try rho briefly for a hidden semiprime split
      const d = rho(c, RHO_ITERS);
      if (d && d !== c) { stack.push(d); stack.push(c / d); continue; }
      factors.set(c, (factors.get(c) || 0n) + 1n);
      proven = false;
      notes.push('PRP-unproven:' + c.toString());
      continue;
    }
    const d = rho(c, RHO_ITERS);
    if (!d) {
      factors.set(c, (factors.get(c) || 0n) + 1n);
      proven = false;
      notes.push('rho-fail:' + c.toString());
      continue;
    }
    stack.push(d); stack.push(c / d);
  }
  const fl = [...factors.entries()].map(([p, e]) => [p, Number(e)]).sort((a, b) => (a[0] < b[0] ? -1 : 1));
  return { factors: fl, proven, notes };
}

// ---------- Chebyshev T chain & helpers ----------
function tchain(nmax) {
  const T = [1n, 3n];
  for (let k = 2; k <= nmax; k++) T[k] = 6n * T[k - 1] - T[k - 2];
  return T;
}
function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) { if (n % d === 0) { ds.push(d); if (d !== n / d) ds.push(n / d); } }
  return ds.sort((a, b) => a - b);
}
function mu(e) {
  if (e === 1) return 1;
  let m = 1, x = e;
  for (let p = 2; p * p <= x; p++) {
    if (x % p === 0) { x /= p; if (x % p === 0) return 0; m = -m; }
  }
  if (x > 1) m = -m;
  return m;
}
function isqrt(n) {
  if (n < 2n) return n;
  let x = 1n << (BigInt(n.toString(2).length) / 2n + 1n);
  while (true) {
    const y = (x + n / x) >> 1n;
    if (y >= x) return x;
    x = y;
  }
}

// ---------- main ----------
function main() {
  const JMIN = parseInt(process.env.JMIN || '0', 10);
  const JMAX = parseInt(process.env.JMAX || '40', 10);
  const JREG = parseInt(process.env.JREG || '30', 10);
  const T = tchain(JMAX + 3);
  const checks = { regJ2: true, regN: true, b24: true, rankFail: 0, evenFail: 0, psiDivFail: 0, psiProdFail: 0, abFail: 0, prpCount: 0, lteFail: 0 };
  const pubJ2 = new Set([0, 2, 4, 12, 24, 30]);
  const pubN = { 0: '8', 2: '280', 4: '9512', 12: '12667263848', 24: '19467010571696614088', 30: '763145747935068588431608' };
  for (let j = JMIN; j <= JMAX; j++) {
    const t0 = Date.now();
    const n = j + 1;
    const b = T[n];
    const k = isqrt((b * b - 1n) / 2n);
    const nj = 4n * k;
    const okSqrt = 2n * k * k + 1n === b * b;
    // factor b via Psi decomposition (n odd) or directly (n even)
    const agg = new Map(); // q -> {e, proven}
    const psiParts = [];
    let allProven = true;
    if (n % 2 === 1) {
      const ds = divisors(n);
      let prod = 1n;
      for (const d of ds) {
        let num = 1n, den = 1n;
        for (const e of divisors(d)) {
          const m = mu(e);
          if (m === 0) continue;
          if (m === 1) num *= T[d / e]; else den *= T[d / e];
        }
        if (num % den !== 0n) { checks.psiDivFail++; continue; }
        const psi = num / den;
        prod *= psi;
        if (psi === 1n) continue;
        const fr = factorize(psi);
        if (!fr.proven) allProven = false;
        psiParts.push({ d, psi: psi.toString(), proven: fr.proven, factors: fr.factors.map(([p, e]) => p.toString() + '^' + e), notes: fr.notes });
        for (const [q, e] of fr.factors) {
          const cur = agg.get(q.toString()) || { q, e: 0, proven: true };
          cur.e += e;
          if (!fr.proven) cur.proven = false;
          agg.set(q.toString(), cur);
        }
      }
      if (prod !== b) checks.psiProdFail++;
    } else {
      const fr = factorize(b);
      if (!fr.proven) allProven = false;
      psiParts.push({ d: 0, psi: b.toString(), proven: fr.proven, factors: fr.factors.map(([p, e]) => p.toString() + '^' + e), notes: fr.notes });
      for (const [q, e] of fr.factors) {
        const cur = agg.get(q.toString()) || { q, e: 0, proven: true };
        cur.e += e;
        if (!fr.proven) cur.proven = false;
        agg.set(q.toString(), cur);
      }
    }
    // rank/flavor checks (all j) + Lucas LTE exponent check (R7)
    const primeInfo = [];
    for (const { q, e, proven } of agg.values()) {
      let r = -1;
      for (let m = 1; m <= n; m++) { if (T[m] % q === 0n) { r = m; break; } }
      const q8 = Number(q % 8n);
      let flavorOK = true;
      if (r > 0) {
        if (n % r !== 0 || ((n / r) % 2 !== 1)) flavorOK = false;
        if (q8 === 1 && (q - 1n) % BigInt(4 * r) !== 0n) flavorOK = false;
        if (q8 === 3 && (q + 1n) % BigInt(4 * r) !== 0n) flavorOK = false;
        if (q8 !== 1 && q8 !== 3) flavorOK = false;
      } else flavorOK = false;
      if (!flavorOK && proven) checks.rankFail++;
      // R7: e == v_q(T_r) + v_q(n/r)
      if (r > 0 && proven) {
        let vTr = 0n, x = T[r];
        while (x % q === 0n) { vTr++; x /= q; }
        let m2 = BigInt(n / r), vNr = 0n;
        while (m2 % q === 0n) { vNr++; m2 /= q; }
        if (BigInt(e) !== vTr + vNr) checks.lteFail++;
      }
      primeInfo.push({ q: q.toString(), q8, rank: r, flavorOK: String(flavorOK) });
    }
    // A, B, swin
    let A = 2n;
    let has18 = false;
    for (const { q, e } of agg.values()) if (q % 8n === 1n) A *= BigInt(2 * e + 1);
    for (const { q } of agg.values()) if (q % 8n === 1n) has18 = true;
    const Bok = (A - 2n) % 4n === 0n;
    const B = (A - 2n) / 4n;
    const swin = (A - 2n) / 2n;
    if (!okSqrt || (A - 2n) % 4n !== 0n) checks.abFail++;
    const inJ2 = allProven && !has18;
    // R4: j odd => all proven odd primes 1(8)
    if (j % 2 === 1) {
      for (const { q, proven } of agg.values()) if (proven && q % 8n === 3n) checks.evenFail++;
    }
    if (j <= JREG) {
      if (pubJ2.has(j) !== inJ2) checks.regJ2 = false;
      if (pubJ2.has(j) && pubN[j] !== nj.toString()) checks.regN = false;
    }
    if (j === 24 && T[25] !== T[5] * 44465699n * 46025899n) checks.b24 = false;
    if (!allProven) checks.prpCount++;
    const rec = {
      j, n, b: b.toString(), digits: b.toString().length, n_j: nj.toString(),
      sqrtOK: String(okSqrt), A: A.toString(), B: B.toString(), swin: swin.toString(),
      J2: String(inJ2), proven: String(allProven),
      primes: [...agg.values()].map(({ q, e }) => ({ q: q.toString(), e, q8: Number(q % 8n) })).sort((a, b2) => (a.q < b2.q ? -1 : 1)),
      psi: psiParts,
      ms: Date.now() - t0,
    };
    console.log(JSON.stringify(rec));
  }
  console.log('CHECKS ' + JSON.stringify(checks));
}
main();
