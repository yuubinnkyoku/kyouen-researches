// resolve_unres.js — factor the unresolved cofactor from a scan, then classify the candidate
// usage: node resolve_unres.js <s> <rem>
'use strict';
function bigPowmod(b, e, m) { b = ((b % m) + m) % m; let r = 1n; while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; } return r; }
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n]) { if (n % p === 0n) return n === p; }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n]) {
    let x = bigPowmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 0n; i < r - 1n; i++) { x = (x * x) % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function isqrtBig(n) {
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n)))); if (x < 1n) x = 1n;
  for (let i = 0; i < 12; i++) { x = (x + n / x) >> 1n; if (x * x <= n) break; }
  let lo = x - 4n, hi = x + 4n; if (lo < 0n) lo = 0n;
  while (lo < hi) { const mid = (lo + hi + 1n) >> 1n; if (mid * mid <= n) lo = mid; else hi = mid - 1n; }
  return lo;
}
function isSquareBig(n) { if (n < 0n) return false; const r = isqrtBig(n); return r * r === n; }
function bigGcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; }
function rho(n) {
  if (n % 2n === 0n) return 2n; if (n % 3n === 0n) return 3n;
  for (let c = 1n; c < 400n; c++) {
    let x = 2n, y = 2n, d = 1n; const f = (v) => ((v * v) % n + c) % n; let prod = 1n, count = 0;
    while (d === 1n) {
      for (let i = 0; i < 128; i++) {
        x = f(x); y = f(f(y)); const diff = x > y ? x - y : y - x;
        if (diff === 0n) { d = bigGcd(prod, n); if (d === 1n) { c++; x = 2n; y = 2n; prod = 1n; count = 0; } break; }
        prod = (prod * diff) % n; if (++count === 64) { d = bigGcd(prod, n); prod = 1n; count = 0; }
      }
      if (d === 1n && count !== 0) { d = bigGcd(prod, n); prod = 1n; count = 0; }
    }
    if (d !== n) return d;
  }
  throw new Error('rho fail');
}
function factor(m) {
  const out = []; const st = [m];
  while (st.length) { let v = st.pop(); if (v === 1n) continue; if (isPrimeBig(v)) { out.push(v); continue; } if (isSquareBig(v)) { const r = isqrtBig(v); st.push(r, r); continue; } const d = rho(v); st.push(d, v / d); }
  return out.sort((a, b) => a < b ? -1 : a > b ? 1 : 0);
}
const s = BigInt(process.argv[2]);
const rem = BigInt(process.argv[3]);
const t0 = Date.now();
const fr = factor(rem);
console.log('cofactor factors:', fr.map(String).join(' * '), '(' + ((Date.now() - t0) / 1000).toFixed(1) + 's)');
// classify: residues and parity
let D = 1, allEven = true, inertOdd = false;
const fac = [];
for (const p of fr) { let e = 0; let r = rem; while (r % p === 0n) { r /= p; e++; } fac.push([p, e]); }
for (const [p, e] of fac) {
  const m8 = p % 8n;
  if (m8 === 1n) { D *= (e + 1); if (e & 1) allEven = false; }
  else if (m8 === 3n) { if (e & 1) inertOdd = true; }
  else { console.log('IMPOSSIBLE residue prime', p.toString()); process.exit(1); }
}
console.log('cofactor classification: D_contrib=' + D + ' inertOdd=' + inertOdd + ' allEven=' + allEven);
console.log(inertOdd ? '=> candidate is a NON-SPAN (inert odd exponent in cofactor)' : '=> cofactor is span-compatible; D_contrib=' + D + ' (candidate span iff earlier D_partial * ' + D + ' <= 401)');
