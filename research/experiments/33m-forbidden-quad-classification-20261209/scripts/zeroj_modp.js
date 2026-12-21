#!/usr/bin/env node
'use strict';
// zeroj_modp.js — zeroJ軌道の P4(k,c)=0 の mod p 可解性検査（全 p ≤ PMAX）
// P4(k,c) = 64k⁴ −120k³c +100k²c² −44kc³ +8c⁴ −56kc +56k² +20c² +12
// ある p でアフィン解が1つもなければ整数解不存在の完全証明になる
// （整数解は mod p の解に落ちるため）。全 p で解があれば局所法の限界を記録。
const PMAX = parseInt(process.argv[2] || '500', 10);
function P4(k, c) {
  return 64n*k**4n - 120n*k**3n*c + 100n*k*k*c*c - 44n*k*c**3n + 8n*c**4n
       - 56n*k*c + 56n*k*k + 20n*c*c + 12n;
}
function isPrime(n) { if (n < 2n) return false; for (let d = 2n; d*d <= n; d++) if (n % d === 0n) return false; return true; }
const lines = [];
let emptyPrimes = [];
for (let p = 2n; p <= BigInt(PMAX); p++) {
  if (!isPrime(p)) continue;
  let cnt = 0; const samples = [];
  for (let k = 0n; k < p; k++) for (let c = 0n; c < p; c++) {
    if (P4(k, c) % p === 0n) { cnt++; if (samples.length < 3) samples.push([Number(k), Number(c)]); }
  }
  if (cnt === 0) { emptyPrimes.push(p); lines.push(`p=${p}: 0 solutions  *** EMPTY ***`); }
  else if (p <= 23 || cnt <= 4) lines.push(`p=${p}: ${cnt} solutions ${JSON.stringify(samples)}`);
}
console.log(lines.join('\n'));
console.log(`\nprimes checked: up to ${PMAX}`);
console.log(`EMPTY primes (=> full nonexistence proof): ${emptyPrimes.length ? JSON.stringify(emptyPrimes) : 'none'}`);
