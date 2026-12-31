// pell_span_verify.js — constructive verification of the Pell-family members
// s_k = 2*x_k with x_k + W_k*sqrt(2) = sqrt(2)*(3+2sqrt(2))^k (k >= 1),
// realizing mult values 22/40/121/364/1093/9841 (K8274's k<=60 table).
//
// For each target k: factor W_k completely (trial + Pollard rho + MR), build the
// full factorization of s_k^2+8 = 2^3 * W_k^2, and run the K8270 G4 constructive
// gate (combo_verify_big.verifySpanBig): combos === D, hits === mult, selfConj
// === S = 1. A PASS means s_k is a span with that mult (winner combos solved in
// Z[sqrt(2)] in BigInt, canonical equation a2*(s-a2) = 2*a1*(s-a1)+2).
//
// Usage: node pell_span_verify.js <k1,k2,...>
'use strict';
const { verifySpanBig } = require('./combo_verify_big.js');

function bigPowmod(b, e, m) { b = ((b % m) + m) % m; let r = 1n; while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; } return r; }
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) { if (n % p === 0n) return n === p; }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = bigPowmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 0n; i < r - 1n; i++) { x = (x * x) % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function bigGcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; }
function isqrtBig(n) {
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n))));
  while (true) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; }
  while (x * x > n) x -= 1n;
  while ((x + 1n) * (x + 1n) <= n) x += 1n;
  return x;
}
function pollardRho(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  for (let c = 1n; c < 3000n; c++) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => ((v * v) % n + c) % n;
    let prod = 1n, count = 0, restarted = false;
    while (d === 1n) {
      for (let i = 0; i < 128; i++) {
        x = f(x); y = f(f(y));
        const diff = x > y ? x - y : y - x;
        if (diff === 0n) { restarted = true; break; }
        prod = (prod * diff) % n;
        if (++count === 64) { d = bigGcd(prod, n); prod = 1n; count = 0; }
      }
      if (restarted) break;
      if (d === 1n && count !== 0) { d = bigGcd(prod, n); prod = 1n; count = 0; }
    }
    if (d !== n && d !== 1n) return d;
  }
  throw new Error('rho failed ' + n.toString());
}
function factorBig(m) {
  const out = [];
  const stack = [m];
  while (stack.length) {
    let v = stack.pop();
    if (v === 1n) continue;
    if (isPrimeBig(v)) { out.push(v); continue; }
    const d = pollardRho(v);
    stack.push(d, v / d);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}
function factorWithTrial(m, trial) {
  let rest = m;
  const out = [];
  for (const p of trial) {
    const pb = BigInt(p);
    if (pb * pb > rest) break;
    while (rest % pb === 0n) { out.push(pb); rest /= pb; }
  }
  if (rest > 1n) {
    if (isPrimeBig(rest)) out.push(rest);
    else for (const f of factorBig(rest)) out.push(f);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}
function sievePrimes(B) {
  const comp = new Uint8Array(B + 1);
  const primes = [];
  for (let i = 2; i <= B; i++) if (!comp[i]) { primes.push(i); for (let j = i * i; j <= B && j >= 0; j += i) comp[j] = 1; }
  return primes;
}
const TRIAL = sievePrimes(100000);

// Pell recurrence: [x, W] = [0, 1] at k=0; multiply by (3+2sqrt2)
function pellMember(k) {
  let x = 0n, W = 1n;
  for (let i = 0; i < k; i++) { const nx = 3n * x + 4n * W; const nW = 2n * x + 3n * W; x = nx; W = nW; }
  return { x, W, s: 2n * x };
}

const targets = process.argv[2] ? process.argv[2].split(',').map(Number) : [18, 30, 34, 36, 42, 45, 46, 48, 50, 51, 54, 55, 56, 57, 58, 60];
const results = [];
for (const k of targets) {
  const t0 = Date.now();
  const { x, W, s } = pellMember(k);
  // sanity: x^2 - 2W^2 = -2, s^2+8 = 8*W^2
  if (x * x - 2n * W * W !== -2n) throw new Error('Pell identity FAIL k=' + k);
  if (s * s + 8n !== 8n * W * W) throw new Error('s^2+8 = 8W^2 FAIL k=' + k);
  // factor W completely
  const wf = factorWithTrial(W, TRIAL);
  // build fac of s^2+8 = 2^3 * prod p^(2e)
  const fac = [[2n, 3n]];
  let i = 0;
  while (i < wf.length) {
    let j = i;
    while (j < wf.length && wf[j] === wf[i]) j++;
    fac.push([wf[i], BigInt(2 * (j - i))]);
    i = j;
  }
  // D, S, mult from split part
  let D = 1, allEven = true;
  for (const [p, e] of fac) if (p % 8n === 1n) { D *= Number(e) + 1; if (e % 2n === 1n) allEven = false; }
  const S = allEven ? 1 : 0;
  const mult = (D - S) / 2;
  // constructive gate
  const facN = fac.map(([p, e]) => [p, Number(e)]);
  const r = verifySpanBig(s, facN, { verbose: false });
  const pass = r.combos === D && r.hits.length === mult && r.selfConj === S;
  console.log(`k=${k} s=${s} D=${D} S=${S} mult=${mult}: combos=${r.combos} hits=${r.hits.length} selfConj=${r.selfConj} -> ${pass ? 'VERIFIED' : 'FAIL'} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  if (!pass) throw new Error('gate FAIL k=' + k);
  results.push({ k, s: s.toString(), mult, D, S, split: wf.filter(p => p % 8n === 1n).map(p => p.toString()).join(','), wFac: wf.map(p => p.toString()).join('*') });
}
console.log('JSON ' + JSON.stringify(results));
