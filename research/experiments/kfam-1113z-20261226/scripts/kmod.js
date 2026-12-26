#!/usr/bin/env node
// kmod.js — modular obstruction search for small k (k ∈ {2..11}).
//
// THEOREM CANDIDATE (K-LOW): for fixed k, the system
//   (E)  (k-1)tb + kh(t+b) = kh^2(2k-1)      [kscan equation, exact]
//   (P2) t ≡ b (mod 2)
//   (D)  k | tb
//   (A1) tb + h^2 odd
//   (PR) gcd(tb + h^2, 2h) = 1
// has no integer solutions (h, t, b) with t > h, b > t.
// Sound finite route: any exact solution induces a residue solution mod M of
//   (E') (k-1)tb + kh(t+b) ≡ kh^2(2k-1) (mod M)
//   (P2') t ≡ b (mod 2); (D') tb ≡ 0 (mod k); (A1') tb + h^2 ≡ 1 (mod 2)
//   (PR') for every prime p | M: p | h ⟹ tb + h^2 ≢ 0 (mod p)
// If the residue system is EMPTY mod M for some M, the exact system is empty over Z.
//
// Search: for each (h, t) mod M solve (E') for b (linear congruence in b),
// then check the remaining conditions on all b-lifts.
'use strict';

function primeFactors(n) { const s = new Set(); let x = n; for (let p = 2; p * p <= x; p++) while (x % p === 0) { s.add(p); x /= p; } if (x > 1) s.add(x); return [...s]; }
function egcd(a, b) { if (b === 0n) return [a, 1n, 0n]; const [g, x, y] = egcd(b, a % b); return [g, y, x - (a / b) * y]; }

// solve b * L ≡ R (mod M); return array of solutions b mod M (or null)
function solveLinear(L, R, M) {
  L = ((L % M) + M) % M; R = ((R % M) + M) % M;
  if (L === 0n) { if (R === 0n) return 'ALL'; return null; }
  const [g, x] = [egcd(L, M)[0], egcd(L, M)[1]];
  if (R % g !== 0n) return null;
  const Mg = M / g;
  const b0 = ((R / g) * ((x % Mg) + Mg)) % Mg;
  const out = [];
  for (let i = 0n; i < g; i++) out.push((b0 + i * Mg) % M);
  return out;
}

function search(k, M) {
  M = BigInt(M);
  const primes = primeFactors(Number(M));
  const Bk = BigInt(k), Bk1 = BigInt(k - 1);
  // filter checker for a residue triple
  const pass = (h, t, b) => {
    const tb = t * b, h2 = h * h;
    if (((t - b) % 2n + 2n) % 2n !== 0n) return false;       // (P2')
    if (tb % Bk !== 0n) return false;                        // (D')
    if ((tb + h2) % 2n !== 1n) return false;                  // (A1')
    for (const p of primes) { const P = BigInt(p); if (h % P === 0n && (tb + h2) % P === 0n) return false; } // (PR')
    return true;
  };
  // modulus on which the filters depend: 2k and every prime of M
  let Lf = 2 * k; for (const p of primes) if (2 * k % p !== 0) Lf *= p;
  const LfB = BigInt(Lf);
  let solutions = 0;
  const samples = [];
  for (let h = 0n; h < M; h++) {
    const kh = Bk * h, h2 = h * h;
    for (let t = 0n; t < M; t++) {
      // (E'): b * ((k-1)t + kh) ≡ kh*h*(2k-1) - kh*t (mod M)
      const L = Bk1 * t + kh;
      const R = kh * h * (2n * Bk - 1n) - kh * t;
      const bs = solveLinear(L, R, M);
      if (bs === null) continue;
      if (bs === 'ALL') {
        // degenerate: every b mod M solves (E'); the filters only depend on b mod Lf
        let found = false;
        for (let b = 0n; b < LfB; b++) if (pass(h, t, b)) { found = true; if (samples.length < 5) samples.push({ h: h.toString(), t: t.toString(), b: (b % M).toString(), degenerate: true }); break; }
        if (found) solutions++;
        continue;
      }
      for (const b of bs) {
        if (!pass(h, t, b)) continue;
        solutions++;
        if (samples.length < 5) samples.push({ h: h.toString(), t: t.toString(), b: b.toString() });
      }
    }
  }
  return { k, M: Number(M), status: solutions === 0 ? 'EMPTY' : solutions + ' residue solutions', solutions, samples };
}

// M ladder: 8k, 8k*rad(C_k), 8k*rad(C_k)*3*5, ...
function rad(n) { let r = 1; for (const p of primeFactors(n)) r *= p; return r; }
if (process.argv[2] === "one") { console.log(JSON.stringify(search(+process.argv[3], +process.argv[4]))); process.exit(0); }
const kmax = +(process.argv[2] || 11);
for (let k = 2; k <= kmax; k++) {
  const Ck = 2 * k * k - 2 * k + 1;
  const ladder = [8 * k, 8 * k * rad(Ck), 8 * k * rad(Ck) * 3 * 5 * 7].filter((v, i, a) => a.indexOf(v) === i && v <= 5e6);
  for (const M of ladder) {
    const r = search(k, M);
    console.log(JSON.stringify(r));
    if (r.status === 'EMPTY') break;
    if (r.status.startsWith('DEGENERATE')) break;
  }
}
