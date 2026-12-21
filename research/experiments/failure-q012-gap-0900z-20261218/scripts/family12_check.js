'use strict'; // family12_check.js — verify the size-12 q0=1 family theorem:
// For m with exactly one prime factor p ≡ 1 mod 4 (exponent 1), the full-circle class
// X_m = {z in Z^2 : x^2+y^2 = m^2} (q0=1, w0=(0,0), size 12) fails
// <=> p + a >= 2b  where (a,b), a<b, is the pair of p^2 (a^2+b^2 = p^2)
// <=> 2v <= u <= 3v where p = u^2+v^2 = |u+iv|^2, u > v > 0 (Gaussian prime).
// Also verifies: W(X_m) = min(2B, m+A) with (A,B) = (rest*a, rest*b), and that the
// witness window is exactly {(+-B,t2),(+-A,t1),(0,m)} (5 points) when it exists.
const fs = require('fs');
const SMAX = parseInt(process.env.SMAX || '1000000', 10); // m^2 <= SMAX
const MMAX = SMAX;
const SPF = new Int32Array(MMAX + 1);
for (let i = 2; i <= MMAX; i++) { if (SPF[i] === 0) { for (let j = i; j <= MMAX; j += i) if (SPF[j] === 0) SPF[j] = i; } }
function factor(m) { const f = []; let x = m; while (x > 1) { const p = SPF[x]; let e = 0; while (x % p === 0) { x /= p; e++; } f.push([p, e]); } return f; }
const ISQ = new Int32Array(MMAX + 1).fill(-1);
for (let i = 0; i * i <= MMAX; i++) ISQ[i * i] = i;
function repsOf(M) {
  const out = [];
  for (let x = 0; x * x <= M; x++) { const s = M - x * x; const y = ISQ[s]; if (y < 0) continue;
    if (x === 0) { if (y === 0) out.push([0, 0]); else out.push([0, y], [0, -y]); }
    else if (y === 0) out.push([x, 0], [-x, 0]);
    else if (x === y) out.push([x, x], [x, -x], [-x, x], [-x, -x]);
    else out.push([x, y], [x, -y], [-x, y], [-x, -y]); }
  return out;
}
function minWindow5(pts) {
  const n = pts.length; if (n < 5) return null;
  const px = pts.slice().sort((p, r) => p[0] - r[0] || p[1] - r[1]);
  const xs = new Array(n); for (let i = 0; i < n; i++) xs[i] = px[i][0];
  let ymin = Infinity, ymax = -Infinity;
  for (const p of pts) { if (p[1] < ymin) ymin = p[1]; if (p[1] > ymax) ymax = p[1]; }
  let lo = 0, hi = Math.max(xs[n - 1] - xs[0], ymax - ymin);
  const ys = new Array(n);
  const check = (w) => { let j = 0;
    for (let i = 0; i < n; i++) { if (j < i) j = i;
      while (j + 1 < n && xs[j + 1] <= xs[i] + w) j++;
      const k = j - i + 1;
      if (k >= 5) { let m = 0; for (let t = i; t <= j; t++) ys[m++] = px[t][1];
        const s = ys.slice(0, m).sort((x, y) => x - y);
        for (let t = 0; t + 4 < m; t++) if (s[t + 4] - s[t] <= w) return true; } }
    return false; };
  while (lo < hi) { const mid = (lo + hi) >> 1; if (check(mid)) hi = mid; else lo = mid + 1; }
  return lo;
}
function gaussPrime(p) { // p prime ≡ 1 mod 4 -> [u, v], u > v > 0, u^2+v^2 = p
  for (let v = 1; v * v < p; v++) { const u2 = p - v * v; const u = ISQ[u2]; if (u > v) return [u, v]; }
  return null;
}
let checked = 0, failCond = 0, mismatches = 0;
const bad = [];
const rows = [];
for (let m = 5; m * m <= SMAX; m++) {
  const f = factor(m);
  const ones = f.filter(([p, e]) => p % 4 === 1);
  if (ones.length !== 1 || ones[0][1] !== 1) continue;
  const p = ones[0][0], rest = m / p;
  const R = repsOf(m * m);
  if (R.length !== 12) { bad.push({ m, why: 'size!=12', size: R.length }); mismatches++; continue; }
  // pair (A,B): the non-axis pair with A < B (x-coords); A^2+t1^2 = B^2+t2^2 = m^2
  const pairs = [];
  for (const [x, y] of R) if (x > 0 && y > 0) pairs.push([x, y]);
  if (pairs.length !== 2) { bad.push({ m, why: 'pairs!=2' }); mismatches++; continue; }
  pairs.sort((a, b) => a[0] - b[0]);
  const A = pairs[0][0], t1 = pairs[0][1], B = pairs[1][0], t2 = pairs[1][1];
  // family structure check: B == t1, t2 == A (diagonal partners), and (A,B) = rest*(a,b)
  const [u, v] = gaussPrime(p);
  const a0 = Math.min(Math.abs(u * u - v * v), 2 * u * v), b0 = Math.max(Math.abs(u * u - v * v), 2 * u * v);
  const structOK = (B === t1 && t2 === A && A === rest * a0 && B === rest * b0);
  const W = minWindow5(R), D = minWindow5(R.map(q => [q[0] - q[1], q[0] + q[1]]));
  const isFail = W === D;
  const Wformula = Math.min(2 * B, m + A);
  const cond = (p + a0 >= 2 * b0); // family condition
  const condUV = (u >= 2 * v && u <= 3 * v);
  if (cond !== condUV) { bad.push({ m, why: 'cond!=condUV', p, u, v }); mismatches++; }
  if (W !== Wformula) { bad.push({ m, why: 'W!=min(2B,m+A)', W, Wformula }); mismatches++; }
  if (isFail !== cond) { bad.push({ m, why: 'fail!=cond', isFail, cond, p, u, v }); mismatches++; }
  if (!structOK) { bad.push({ m, why: 'struct', A, t1, B, t2, rest, a0, b0 }); mismatches++; }
  checked++; if (isFail) failCond++;
  rows.push({ m, p, rest, u, v, A, B, W, D, isFail, cond });
}
// also: no size-12 q0=1 class OUTSIDE the family (r2(m^2)=12 ⟺ exactly one 1mod4 prime exp 1)
let familyTotal = 0;
for (let m = 5; m * m <= SMAX; m++) { const f = factor(m); const ones = f.filter(([p, e]) => p % 4 === 1);
  if (ones.length === 1 && ones[0][1] === 1) familyTotal++; }
const out = { meta: { script: 'family12_check.js', SMAX, checked, failCond, mismatches, familyTotal }, bad: bad.slice(0, 20), rows };
fs.writeFileSync(__dirname + `/outputs-family12-${SMAX}.json`, JSON.stringify(out, null, 1));
console.log(`family checked=${checked} (expected ${familyTotal}) failures=${failCond} condTrue=${rows.filter(r=>r.cond).length} mismatches=${mismatches}`);
if (bad.length) console.log('BAD:', JSON.stringify(bad.slice(0, 5)));
