// band_profile.js -- decisive diagnostic for the size-conditioned model:
// empirical P(eligible | budget band s = 2 log n) vs the model's R(s).
// Eligibility (published support theorem): n eligible iff
//   (n odd or 8|n) AND q3-part of odd(n^2+8) is a perfect square AND
//   the remaining m-part has all prime factors <= X congruent to 1 mod 8
//   plus at most one prime factor > X congruent to 1 mod 8.
// Cross-check: total elig/X must match the published ladder.
'use strict';
const X = parseInt(process.env.X || '30000', 10);
const NBAND = parseInt(process.env.NBAND || '10', 10); // geometric bands

// sieve smallest-prime-factor up to X^2 is impossible; factor odd(n^2+8)
// directly by trial division up to sqrt(odd) -- fine for X=30000 (odd <= 9e8,
// sqrt ~ 30000) and X=100000 (odd <= 1e10, sqrt 1e5). Use Pollard for safety?
// Trial division by primes up to 31623 covers X=30000 fully; for X=100000
// the cofactor > X after removing primes <= X: remaining is 0, 1, or prime.
function sievePrimes(N) {
  const comp = new Uint8Array(N + 1);
  const ps = [];
  for (let i = 2; i <= N; i++) {
    if (!comp[i]) { ps.push(i); if (i <= N / i) for (let j = i * i; j <= N; j += i) comp[j] = 1; }
  }
  return ps;
}
const primes = sievePrimes(Math.max(X, Math.ceil(Math.sqrt(X * X + 8))));

function factorize(v) { // v odd
  const f = [];
  for (const p of primes) {
    if (p * p > v) break;
    if (v % p === 0) { let e = 0; while (v % p === 0) { v /= p; e++; } f.push([p, e]); }
  }
  if (v > 1) f.push([v, 1]);
  return f;
}

function eligible(n) {
  if (!(n % 2 === 1 || n % 8 === 0)) return false;
  let v = n * n + 8;
  while (v % 2 === 0) v /= 2;
  const f = factorize(v);
  let m = 1n;
  let bigCount = 0, bigOK = true;
  for (const [p, e] of f) {
    if (p % 8 === 3) { if (e % 2 === 1) return false; }
    else if (p % 8 === 1) {
      if (p > X) { bigCount++; if (bigCount > 1) return false; } // at most one big
      else m *= BigInt(p) ** BigInt(e);
    } else return false; // 5,7 mod 8 cannot divide (shouldn't happen)
  }
  // all small q1 factors already counted; bigCount<=1 checked; classes ok
  return true;
}

// geometric bands: n in (X/2^k, X/2^(k-1)]
const bands = [];
for (let k = 0; k < NBAND; k++) bands.push([Math.floor(X / Math.pow(2, k)) + 1, Math.floor(X / Math.pow(2, k - 1)) || X]);
let eligTotal = 0;
const counts = bands.map(() => 0), tots = bands.map(() => 0);
const countsO = bands.map(() => 0), totsO = bands.map(() => 0);
const counts8 = bands.map(() => 0), tots8 = bands.map(() => 0);
for (let n = 1; n <= X; n++) {
  const el = eligible(n);
  if (el) eligTotal++;
  let k = NBAND - 1;
  for (let b = 0; b < NBAND; k = ++b) { if (n > bands[b][0]) { k = b; break; } }
  tots[k]++; if (el) counts[k]++;
  if (n % 2 === 1) { totsO[k]++; if (el) countsO[k]++; }
  else if (n % 8 === 0) { tots8[k]++; if (el) counts8[k]++; }
}
console.log('X=' + X + ' elig=' + eligTotal + ' elig/X=' + (eligTotal / X).toFixed(6) + ' (published ' + (X === 30000 ? '0.152500' : X === 100000 ? '0.143720' : '?') + ')');
let eo = 0, no = 0, e8 = 0, n8 = 0;
for (let b = 0; b < NBAND; b++) { eo += countsO[b]; no += totsO[b]; e8 += counts8[b]; n8 += tots8[b]; }
console.log('odd: elig=' + eo + '/' + no + ' P=' + (eo / no).toFixed(6) + ' | 8|n: elig=' + e8 + '/' + n8 + ' P=' + (e8 / n8).toFixed(6));
for (let b = 0; b < NBAND; b++) {
  const lo = bands[b][0], hi = b === 0 ? X : bands[b][1];
  const sMid = 2 * Math.log(Math.sqrt(lo * Math.max(hi, lo + 1)));
  const p = tots[b] ? counts[b] / tots[b] : 0;
  const po = totsO[b] ? countsO[b] / totsO[b] : 0;
  const p8 = tots8[b] ? counts8[b] / tots8[b] : 0;
  console.log('band ' + b + ': n in (' + lo + ', ' + hi + ']  P(elig)=' + p.toFixed(4) + '  P(elig|odd)=' + po.toFixed(4) + ' (' + countsO[b] + '/' + totsO[b] + ')  P(elig|8|n)=' + p8.toFixed(4) + ' (' + counts8[b] + '/' + tots8[b] + ')  s_mid=' + sMid.toFixed(3));
}
