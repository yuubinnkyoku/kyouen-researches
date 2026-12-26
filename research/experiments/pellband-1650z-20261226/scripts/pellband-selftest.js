// pellband-selftest.js — unit tests for the BAND-DANGER classification logic
// used by pellband-check.js. Validates:
//   (1) danger-form detection on hand-checked cases;
//   (2) the equivalence  danger(q0,q1) <=> X(q0,q1) <= 5  (q0 != q1)
//       by brute force over all 2 <= q0 != q1 <= 350 (X = prod over primes
//       of (v_p(q0)+v_p(q1)+1), the number of divisors of q0*q1);
//   (3) the same equivalence restricted to the band-relevant residue
//       class q = 1 mod 4 (all q0,q1 produced in-band are 1 mod 4).
// Run: node pellband-selftest.js   (exit 0 = all pass)
'use strict';

// ---- same helpers as pellband-check.js (verbatim) ----
function isqrt(n) {
  if (n < 0n) throw new Error('neg');
  if (n < 2n) return n;
  let x = n, y = (n + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}
function icbrt(n) {
  if (n < 0n) throw new Error('neg');
  if (n < 8n) return 1n;
  let x = n, y = (2n * x + n / (x * x)) / 3n;
  while (y < x) { x = y; y = (2n * x + n / (x * x)) / 3n; }
  return x;
}
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (let p = 2n; p * p <= n && p < 100000n; p++) { if (n % p === 0n) return false; }
  if (n < 100000n * 100000n) return true;
  // Miller-Rabin, deterministic below 3.317e24, 28 rounds beyond.
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  const small = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n];
  const witness = n < 3317000000000000000000000n ? small : null;
  const rounds = witness ? witness.length : 28;
  for (let i = 0; i < rounds; i++) {
    const a = witness ? witness[i] : 2n + BigInt(Math.floor(Math.random() * 1e6)) % (n - 4n);
    if (a % n === 0n) continue;
    let x = BigInt.asUintN(0, 1n); // placeholder, replaced below
    x = 1n;
    let e = d;
    let acc = 1n, base = a % n;
    while (e > 0n) { if (e & 1n) acc = acc * base % n; base = base * base % n; e >>= 1n; }
    x = acc;
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let j = 1n; j < r; j++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function isSqOfPrime(n) {
  const r = isqrt(n);
  if (r * r !== n) return false;
  return isPrimeBig(r);
}
function isCubeOfPrime(n) {
  const r = icbrt(n);
  if (r * r * r !== n) return false;
  return isPrimeBig(r);
}

// ---- the classification under test: exact copy of the danger logic ----
// Returns null if safe, or a tag string if (q0,q1) is a danger form.
function dangerForm(q0, q1) {
  if (q0 === q1) return 'q0=q1'; // excluded in-band by BAND-NEQ
  const p0 = isPrimeBig(q0), p1 = isPrimeBig(q1);
  if (p0 && p1) return 'qq-prime';              // {q,q'}
  if (p0 && isSqOfPrime(q1) && isqrt(q1) === q0) return 'q-qsq';   // {q,q^2}
  if (p1 && isSqOfPrime(q0) && isqrt(q0) === q1) return 'qsq-q';
  if (p0 && isCubeOfPrime(q1) && icbrt(q1) === q0) return 'q-qcu'; // {q,q^3}
  if (p1 && isCubeOfPrime(q0) && icbrt(q0) === q1) return 'qcu-q';
  return null;
}

// transcription of the exact predicate used in pellband-check.js
// (multiplication form, MR-based primality): used to cross-check that
// the two independent implementations agree.
function dangerFormMul(q0, q1) {
  if (q0 === q1) return 'q0=q1';
  const p0 = isPrimeBig(q0), p1 = isPrimeBig(q1);
  if (p0 && p1) return 'qq-prime';
  if (p0 && q1 === q0 * q0) return 'q-qsq';
  if (p1 && q0 === q1 * q1) return 'qsq-q';
  if (p0 && q1 === q0 * q0 * q0) return 'q-qcu';
  if (p1 && q0 === q1 * q1 * q1) return 'qcu-q';
  return null;
}

// brute-force X: number of divisors of q0*q1 = prod_p (v_p(q0)+v_p(q1)+1)
function bruteX(q0, q1) {
  let m = q0 * q1, x = 1n;
  for (let p = 2n; p * p <= m; p++) {
    let e = 0n;
    while (m % p === 0n) { m /= p; e++; }
    if (e > 0n) x *= (e + 1n);
  }
  if (m > 1n) x *= 2n;
  return x;
}

// ---- tests ----
let pass = 0, fail = 0;
function check(name, cond) {
  if (cond) { pass++; } else { fail++; console.error('FAIL: ' + name); }
}

// (1) hand cases
check('(5,13) -> qq-prime', dangerForm(5n, 13n) === 'qq-prime');
check('(13,5) -> qq-prime', dangerForm(13n, 5n) === 'qq-prime');
check('(5,25) -> q-qsq', dangerForm(5n, 25n) === 'q-qsq');
check('(25,5) -> qsq-q', dangerForm(25n, 5n) === 'qsq-q');
check('(5,125) -> q-qcu', dangerForm(5n, 125n) === 'q-qcu');
check('(125,5) -> qcu-q', dangerForm(125n, 5n) === 'qcu-q');
check('(25,125) safe (X=6)', dangerForm(25n, 125n) === null);
check('(125,25) safe', dangerForm(125n, 25n) === null);
check('(5,65) safe (X=6)', dangerForm(5n, 65n) === null);
check('(25,13) safe (X=6)', dangerForm(25n, 13n) === null);
check('(65,85) safe (X=12)', dangerForm(65n, 85n) === null);
check('(5,5) flagged q0=q1', dangerForm(5n, 5n) === 'q0=q1');
check('(9,25) safe (X=3*3=9... v3=2,v5=2 => 9)', dangerForm(9n, 25n) === null);
check('bruteX(5,125)=5', bruteX(5n, 125n) === 5n);
check('bruteX(5,13)=4', bruteX(5n, 13n) === 4n);
check('bruteX(25,125)=6', bruteX(25n, 125n) === 6n);

// (2) full equivalence sweep, 2 <= q0 != q1 <= 350
let mism = 0;
for (let q0 = 2n; q0 <= 350n; q0++) {
  for (let q1 = 2n; q1 <= 350n; q1++) {
    if (q0 === q1) continue;
    const X = bruteX(q0, q1);
    const d = dangerForm(q0, q1);
    const isDanger = (d !== null && d !== 'q0=q1');
    if ((X <= 5n) !== isDanger) { mism++; if (mism <= 5) console.error('MISMATCH q0=' + q0 + ' q1=' + q1 + ' X=' + X + ' form=' + d); }
    if (d !== dangerFormMul(q0, q1)) { mism++; if (mism <= 5) console.error('IMPL-DISAGREE q0=' + q0 + ' q1=' + q1); }
  }
}
check('equivalence danger <=> X<=5 over 2..350 (0 mismatches)', mism === 0);

// (3) same sweep restricted to 1 mod 4 (band residue class)
let mismB = 0, cnt = 0;
for (let q0 = 5n; q0 <= 349n; q0 += 4n) {
  for (let q1 = 5n; q1 <= 349n; q1 += 4n) {
    if (q0 === q1) continue;
    cnt++;
    const X = bruteX(q0, q1);
    const d = dangerForm(q0, q1);
    const isDanger = (d !== null && d !== 'q0=q1');
    if ((X <= 5n) !== isDanger) mismB++;
  }
}
check('equivalence on 1 mod 4 class (' + cnt + ' pairs, 0 mismatches)', mismB === 0);

// (4) spot-check the helpers against known values
check('isPrimeBig(4059)=false', isPrimeBig(4059n) === false);
check('isPrimeBig(13558774610046711780701)=true', isPrimeBig(13558774610046711780701n) === true);
check('isSqOfPrime(1369)=true (37^2)', isSqOfPrime(1369n) === true);
check('isSqOfPrime(1363)=false', isSqOfPrime(1363n) === false);
check('isCubeOfPrime(4913)=true (17^3)', isCubeOfPrime(4913n) === true);
check('isCubeOfPrime(4921)=false', isCubeOfPrime(4921n) === false);

console.log('pellband-selftest: ' + pass + ' passed, ' + fail + ' failed');
process.exit(fail === 0 ? 0 : 1);
