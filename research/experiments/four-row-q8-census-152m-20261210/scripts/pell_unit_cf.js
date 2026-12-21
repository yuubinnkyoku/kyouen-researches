#!/usr/bin/env node
// pell_unit_cf.js <D0> [maxIter] — minimal unit of x^2 - D0*y^2 = 1 via
// continued fraction of sqrt(D0) (BigInt, arbitrary period).
// Usage: node pell_unit_cf.js 10 1000000
'use strict';
const N = BigInt(process.argv[2]);
const MAX = BigInt(process.argv[3] || '4000000000');

// integer sqrt (BigInt) via double seed + Newton
function isqrt(n) {
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n))));
  if (x * x > n) x -= 1n;
  while ((x + 1n) * (x + 1n) <= n) x += 1n;
  while (x * x > n) x -= 1n;
  return x;
}

const a0 = isqrt(N);
if (a0 * a0 === N) { console.log('D0 is a perfect square'); process.exit(1); }

let m = 0n, d = 1n, a = a0;
// convergents for the unit: track (x, y) of the (p-1)-th convergent
let h0 = 0n, h1 = 1n; // convergent numerators h_{-1}=0? we track h_k of a_k sequence
let k0 = 1n, k1 = 0n;
// standard: x/y = convergent up to index p-1 of [a0; a1, a2, ...]
let p = 0;
const t0 = Date.now();
let lastLog = t0;
while (true) {
  // update convergent with current a
  const h2 = a * h1 + h0;
  const k2 = a * k1 + k0;
  h0 = h1; h1 = h2; k0 = k1; k1 = k2;
  // advance CF
  const m2 = d * a - m;
  const d2 = (N - m2 * m2) / d;
  const a2 = (a0 + m2) / d2;
  m = m2; d = d2; a = a2;
  p++;
  if (a === 2n * a0 && d === 1n) break; // period complete
  if (BigInt(p) > MAX) { console.log('PERIOD NOT FOUND within', MAX.toString(), 'iterations'); process.exit(2); }
  if (p % 50000000 === 0) {
    const now = Date.now();
    console.log('progress: p >=', p, 'elapsed', ((now - t0) / 1000).toFixed(0) + 's', 'rate', (p / ((now - t0) / 1000) / 1e6).toFixed(2) + 'M/s');
    lastLog = now;
  }
}
// period p found. If p is even, the fundamental unit = (h1, k1) [convergent at p-1].
// If p is odd, fundamental unit comes from convergent at 2p-1.
let X = h1, Y = k1, effP = p;
if (p % 2 === 1) {
  // continue one more period
  for (let i = 0; i < p; i++) {
    const h2 = a * h1 + h0;
    const k2 = a * k1 + k0;
    h0 = h1; h1 = h2; k0 = k1; k1 = k2;
    const m2 = d * a - m;
    const d2 = (N - m2 * m2) / d;
    const a2 = (a0 + m2) / d2;
    m = m2; d = d2; a = a2;
  }
  X = h1; Y = k1; effP = 2 * p;
}
const ok = X * X - N * Y * Y === 1n;
console.log('period:', effP, ' (CF period ' + p + ')');
console.log('unit x =', X.toString());
console.log('unit y =', Y.toString());
console.log('digits x/y:', X.toString().length, '/', Y.toString().length);
console.log('Pell check x^2 - D0*y^2 = 1:', ok);
if (!ok) process.exit(3);
console.log('elapsed:', ((Date.now() - t0) / 1000).toFixed(1) + 's');
