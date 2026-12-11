// d3_meaning.js -- pin down the published c3 "cond" column and the eligible
// population's 3-adic structure. CRT prediction: P(v_3 even | rest-eligible)
// = P(v_3 even) = 1/2 EXACTLY (rest-eligible is a residue condition on
// n mod q^k for q != 3, independent of n mod 3^j).
'use strict';
const X = parseInt(process.env.X || '30000', 10);
function sievePrimes(N) {
  const comp = new Uint8Array(N + 1); const ps = [];
  for (let i = 2; i <= N; i++) { if (!comp[i]) { ps.push(i); if (i <= N / i) for (let j = i * i; j <= N; j += i) comp[j] = 1; } }
  return ps;
}
const primes = sievePrimes(X);
function factorize(v) {
  const f = [];
  for (const p of primes) { if (p * p > v) break; if (v % p === 0) { let e = 0; while (v % p === 0) { v /= p; e++; } f.push([p, e]); } }
  if (v > 1) f.push([v, 1]);
  return f;
}
// adic class: 'ok' (2-adic), v3, restEl (all conditions except q=3), elig
let n_all = 0, n_adic = 0, n_restEl = 0, n_elig = 0;
let v3even_all = 0, v3even_restEl = 0, v3even_elig = 0;
let v3even_adic = 0;
const v3distElig = new Map(); // v3 -> count among eligible
let logq3elig = 0; // sum of log(q3part) over eligible (excluding cofactor>X? include all q3)
for (let n = 1; n <= X; n++) {
  const adicOK = (n % 2 === 1 || n % 8 === 0);
  let v = n * n + 8; while (v % 2 === 0) v /= 2;
  const f = factorize(v);
  let v3 = 0; for (const [p, e] of f) if (p === 3) v3 = e;
  let restEl = adicOK, elig = adicOK;
  let logq3 = 0;
  for (const [p, e] of f) {
    if (p === 3) { logq3 += e * Math.log(3); continue; }
    if (p % 8 === 3) { if (e % 2 === 1) { restEl = false; elig = false; } else logq3 += e * Math.log(p); }
    else if (p % 8 === 1) { if (p > X) { /* big q1 prime: fine */ } }
    else { restEl = false; elig = false; } // 5,7 mod 8: cannot happen
  }
  n_all++;
  if (adicOK) { n_adic++; if (v3 % 2 === 0) v3even_adic++; }
  if (v3 % 2 === 0) v3even_all++;
  if (restEl) { n_restEl++; if (v3 % 2 === 0) v3even_restEl++; }
  if (elig) { n_elig++; if (v3 % 2 === 0) v3even_elig++; v3distElig.set(v3, (v3distElig.get(v3) || 0) + 1); logq3elig += logq3; }
}
console.log('X=' + X);
console.log('all=' + n_all + ' adicOK=' + n_adic + ' restEl=' + n_restEl + ' elig=' + n_elig);
console.log('P(v3 even | all)=' + (v3even_all / n_all).toFixed(6));
console.log('P(v3 even | adicOK)=' + (v3even_adic / n_adic).toFixed(6));
console.log('P(v3 even | restEl)=' + (n_restEl ? v3even_restEl / n_restEl : 0).toFixed(6) + '   <-- CRT says = P(v3 even)');
console.log('P(v3 even | elig)=' + (n_elig ? v3even_elig / n_elig : 0).toFixed(6) + '   <-- must be 1.0');
console.log('v3 distribution among eligible:');
const ks = [...v3distElig.keys()].sort((a, b) => a - b);
for (const k of ks) console.log('  v3=' + k + ': ' + v3distElig.get(k) + '  (' + (v3distElig.get(k) / n_elig).toFixed(4) + ')');
console.log('E[log q3part|elig] (incl. q3 cofactor>if any)=' + (logq3elig / n_elig).toFixed(4) + ' (published 1.0413)');
// also: P(v3 even | restEl) restricted to adicOK
