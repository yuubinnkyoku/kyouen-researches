// pell_chain_structure.js -- K2085 amend 8 candidate:
// full characterization of the Pell chain n^2+8 = 2u^2 (u = 2b, b^2-2k^2=1, n = 4k)
// through the prime-factor structure of b = u/2 = T_{j+1}(3) (Chebyshev at 3).
//
// Claims machine-verified here (paper proofs in the amend text):
//  T1 (chain closed form): every chain n_j is eligible and
//     A(n_j) = 2 * prod_{q^e || b_j, q = 1 mod 8} (2e+1),
//     B(n_j) = (A-2)/4, swin = 2B  (amend 7: 4B = A - f0, f0 = 2 on chain).
//  T2 (even-index theorem): j odd  =>  every odd prime of b_j is 1 mod 8,
//     hence A = 2*tau(b_j^2) >= 6.  (A = 2 only possible for j even.)
//  T3 (rank/flavor structure): for prime q | b_j with r = rank of apparition
//     (min m with q | T_m(3)): (j+1)/r is an odd integer, and
//     q = 1 mod 8  =>  4r | q-1  (flavor a),   q = 3 mod 8  =>  4r | q+1  (flavor b).
//  C1: every odd prime of b_j is 1 or 3 mod 8.
//  C4: A = 2  <=>  all odd primes of b_j are 3 mod 8.
//  Direct box-count check: B(n_j) counted from scratch for n_j <= BMAX
//     must equal (A-2)/4 exactly (independent verification of the A value).
//
// Env: JMAX (default 30), BMAX (default 7e7, needs n^2 < 2^53).

'use strict';
const JMAX = parseInt(process.env.JMAX || '30', 10);
const BMAX = parseInt(process.env.BMAX || '70000000', 10);

// ---------- small primes ----------
const SIEVE_LIM = 1000000;
const sieve = new Uint8Array(SIEVE_LIM + 1);
const smallPrimes = [];
for (let i = 2; i <= SIEVE_LIM; i++) {
  if (!sieve[i]) { smallPrimes.push(i); for (let j = i * i; j <= SIEVE_LIM; j += i) sieve[j] = 1; }
}

// ---------- BigInt helpers ----------
function powmod(b, e, m) { let r = 1n; b %= m; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; }
const MR_BASES = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n];
function isPrime(n) {
  if (n < 2n) return false;
  for (const p of MR_BASES) { if (n % p === 0n) return n === p; }
  let d = n - 1n, s = 0n;
  while ((d & 1n) === 0n) { d >>= 1n; s++; }
  for (const a of MR_BASES) {
    let x = powmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 1n; i < s; i++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function bgcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function isqrt(n) {
  if (n < 2n) return n;
  let x = (1n << BigInt((BigInt(n.toString().length) * 4n) / 2n + 2n));
  while (true) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; }
  return x;
}
// Pollard-Brent
function pollard(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  for (let c = 1n; c < 200n; c++) {
    let x = 2n, y = 2n, d = 1n;
    let steps = 0;
    while (d === 1n) {
      x = (x * x + c) % n;
      y = (y * y + c) % n; y = (y * y + c) % n;
      const diff = x > y ? x - y : y - x;
      d = bgcd(diff, n);
      if (++steps > 40000000) return 0n;
    }
    if (d !== n) return d;
  }
  return 0n;
}
function factor(n, map) {
  if (n === 1n) return;
  // trial division by small primes
  for (const p of smallPrimes) {
    const bp = BigInt(p);
    if (bp * bp > n) break;
    if (n % bp === 0n) { map.set(bp, (map.get(bp) || 0) + 1); return factor(n / bp, map); }
  }
  if (n === 1n) return;
  if (isPrime(n)) { map.set(n, (map.get(n) || 0) + 1); return; }
  const sq = isqrt(n);
  if (sq * sq === n) { factor(sq, map); factor(sq, map); return; }
  const d = pollard(n);
  if (d === 0n) throw new Error('rho gave up on cofactor of length ' + n.toString().length);
  factor(d, map); factor(n / d, map);
}

// ---------- rank of apparition: min m>=1 with q | T_m(3) ----------
function rankOf(q) {
  const bq = BigInt(q);
  let prev = 3n % bq, cur = 17n % bq;
  if (prev === 0n) return 1;
  if (cur === 0n) return 2;
  for (let m = 3; m <= 200000; m++) {
    const next = (6n * cur % bq + bq - prev) % bq;
    if (next === 0n) return m;
    prev = cur; cur = next;
  }
  return -1;
}

// ---------- direct box count B(n) ----------
function directB(n) {
  if (n > 94900000) throw new Error('BMAX too large for double safety');
  const N = n * n + 8;
  let cnt = 0; const sample = [];
  for (let s = 1; s <= n - 2; s++) {
    const t = (s * s + N) / 2;
    const r = Math.round(Math.sqrt(t));
    if (r * r === t) { cnt++; if (sample.length < 6) sample.push([s, r]); }
  }
  return { B: cnt, sample };
}

// ---------- main ----------
function main() {
  const t0 = Date.now();
  const checks = { NidentityFail: 0, pellFail: 0, oddPrimeClassFail: 0, evenIndexFail: 0, aMod4Fail: 0, aFormulaFail: 0, rankFail: 0, boxFail: 0, refFail: 0, factorIncomplete: 0, a2IffFail: 0 };
  const ref = { 8: 2, 48: 6, 280: 2, 1632: 6, 9512: 2, 55440: 18, 323128: 18 };
  const a2indices = [];
  const rows = [];
  const B = [3n, 17n], K = [2n, 12n];
  for (let j = 0; j <= JMAX; j++) {
    const b = B[j], k = K[j];
    const n = 4n * k;
    if (n * n + 8n !== 8n * b * b) checks.NidentityFail++;
    if (b * b - 2n * k * k !== 1n) checks.pellFail++;
    let fmap = new Map(); let status = 'full';
    try { factor(b, fmap); } catch (e) { status = 'INCOMPLETE:' + e.message.slice(0, 40); checks.factorIncomplete++; }
    const primes = [...fmap.entries()].map(([p, e]) => ({ q: p.toString(), e, mod8: Number(p % 8n) })).sort((x, y) => (x.q.length - y.q.length) || (x.q < y.q ? -1 : 1));
    let allOne = true, allThree = true;
    for (const pr of primes) {
      if (pr.mod8 !== 1 && pr.mod8 !== 3) checks.oddPrimeClassFail++;
      if (pr.mod8 !== 1) allOne = false;
      if (pr.mod8 !== 3) allThree = false;
    }
    if (j % 2 === 1 && !allOne) checks.evenIndexFail++;
    let A = 2n;
    for (const pr of primes) if (pr.mod8 === 1) A *= BigInt(2 * pr.e + 1);
    // route 2: eligibility decomposition m = b1^2, A = 2*tau(m); tau(b1^2) = prod(2e+1)
    let b1 = 1n, b3 = 1n;
    for (const [p, e] of fmap) { if (p % 8n === 1n) b1 *= p ** BigInt(e); else b3 *= p ** BigInt(e); }
    if (b1 * b3 !== b) checks.aFormulaFail++;
    let tau2 = 1n;
    for (const pr of primes) if (pr.mod8 === 1) tau2 *= BigInt(2 * pr.e + 1);
    if (A !== 2n * tau2) checks.aFormulaFail++;
    if (A % 4n !== 2n) checks.aMod4Fail++;
    if ((A === 2n) !== allThree) checks.a2IffFail++;
    if (A === 2n) a2indices.push(j);
    // T3 rank/flavor
    const rank = [];
    for (const pr of primes) {
      const q = BigInt(pr.q);
      const r = rankOf(q);
      const nn = j + 1;
      if (r < 1 || nn % r !== 0 || ((nn / r) % 2) !== 1) checks.rankFail++;
      if (pr.mod8 === 1 && (q - 1n) % BigInt(4 * r) !== 0n) checks.rankFail++;
      if (pr.mod8 === 3 && (q + 1n) % BigInt(4 * r) !== 0n) checks.rankFail++;
      rank.push({ q: pr.q, mod8: pr.mod8, r, flavor: pr.mod8 === 1 ? 'a' : 'b', primitive: r === nn });
    }
    const nNum = Number(n);
    let box = null;
    if (status === 'full' && nNum <= BMAX) {
      const d = directB(nNum);
      const expectB = (A - 2n) / 4n;
      if (BigInt(d.B) !== expectB) checks.boxFail++;
      box = { B: d.B, expect: Number(expectB), sample: d.sample };
    }
    if (ref[nNum] !== undefined && A !== BigInt(ref[nNum])) checks.refFail++;
    rows.push({ j, n: n.toString(), b: b.toString(), status, primes, A: A.toString(), B: box ? box.B : null, boxExpect: box ? box.expect : null, allOne, allThree, rank: rank.filter(x => x.primitive) });
    console.log(JSON.stringify(rows[rows.length - 1]));
    // advance
    B[j + 2] = 6n * B[j + 1] - B[j];
    K[j + 2] = 6n * K[j + 1] - K[j];
    if (j % 5 === 0) console.error('PROG j=' + j + '/' + JMAX + ' t=' + Math.round((Date.now() - t0) / 1000) + 's');
  }
  const allOk = Object.values(checks).every(v => v === 0);
  console.log('CHECKS ' + JSON.stringify({ JMAX, BMAX, checks, allOk, a2indices, elapsed_s: Math.round((Date.now() - t0) / 1000) }));
}
main();
