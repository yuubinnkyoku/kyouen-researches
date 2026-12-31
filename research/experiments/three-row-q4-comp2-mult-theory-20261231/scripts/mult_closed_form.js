// Closed form for the span multiplicity mult(s) of the three-row q=4 game.
//
// Census convention (fast_census.js, K8268 window): solutions (a1,a2) mapped to
//   X = 2u+s, W = a2+u with window  s < X < 2s, X = s mod 2, X-s <= W < X/2 (strict!), W even.
//
// Machine-verified theorem (all spans s <= 1e6, two independent systems):
//   mult(s) = ceil( prod_{p = 1 mod 8, p^f || s^2+8} (f+1) / 2 ) - pell(s)
// where pell(s) = 1 iff s = 4y with x^2 - 2y^2 = 1 (Pell equation).
//
// The Pell correction accounts for the self-conjugate "middle" class, whose only
// window point lies ON the boundary W = X/2 (a2 = s/2), excluded by the strict window.
// With the INCLUSIVE window (W <= X/2) the formula loses the correction:
//   mult+(s) = ceil( prod (f+1) / 2 )   for every s passing the inert-even filter
//              (all primes p = 3 mod 8 have even exponent in s^2+8).
// Under the inclusive convention s = 8, 280, 9512 (= 4*Pell y <= 1e5) become spans
// with mult+ = 1; no other non-span passes the filter.
'use strict';
const { enumerate } = require('./fast_census.js');

function powm(b, e, m) { let r = 1n; b %= m; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function isPrime(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n]) { if (n % p === 0n) return n === p; }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = powm(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 1n; i < r; i++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function pollard(n) {
  if (n % 2n === 0n) return 2n;
  let x = 2n, y = 2n, d = 1n, c = 1n;
  while (d === 1n) {
    x = (x * x + c) % n; y = (y * y + c) % n; y = (y * y + c) % n;
    d = gcd(x > y ? x - y : y - x, n);
  }
  return d;
}
function factor(n, out) {
  if (n === 1n) return;
  if (isPrime(n)) { out.push(n); return; }
  const d = pollard(n);
  if (d === n || d === 1n) { for (let p = 2n; p * p <= n; p++) while (n % p === 0n) { out.push(p); n /= p; } if (n > 1n) out.push(n); return; }
  factor(d, out); factor(n / d, out);
}
// Pell spans 4y <= Smax for x^2-2y^2=1 (y = 2,12,70,408,...)
function pellSet(Smax) {
  const set = new Set();
  let x = 3n, y = 2n;
  while (4 * Number(y) <= Smax) { set.add(4 * Number(y)); const nx = 3n * x + 4n * y, ny = 2n * x + 3n * y; x = nx; y = ny; }
  return set;
}

function main() {
  const Smax = Number(process.argv[2] || 1000000);
  const t0 = Date.now();
  const { mult } = enumerate(Smax);
  const pells = pellSet(Smax);
  console.log("Smax=" + Smax + " spans=" + mult.size + " census_ms=" + (Date.now() - t0));
  console.log("Pell spans (4y <= Smax): " + [...pells].join(","));
  let pass = 0, fail = 0; const fails = [];
  for (const [s, mC] of mult) {
    const N = BigInt(s) * BigInt(s) + 8n;
    const out = []; factor(N, out);
    out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
    let bound = 1n, i = 0;
    while (i < out.length) {
      let j = i; while (j < out.length && out[j] === out[i]) j++;
      const p = out[i], f = j - i;
      if (p !== 2n && p % 8n === 1n) bound *= BigInt(f + 1);
      i = j;
    }
    const pred = Number((bound + 1n) / 2n) - (pells.has(s) ? 1 : 0); // ceil(bound/2) - pell
    if (mC === pred) pass++;
    else { fail++; if (fails.length < 20) fails.push("s=" + s + " mult=" + mC + " pred=" + pred + " N=" + N + " fs=" + out.join("*")); }
  }
  console.log("mult == ceil(bound/2) - pell(s) : " + pass + " PASS / " + fail + " FAIL (of " + mult.size + " spans)");
  if (fails.length) console.log("FAILS:\n" + fails.join("\n"));
  else console.log("CLOSED FORM VERIFIED.");
  console.log("total_ms=" + (Date.now() - t0));
}
main();
