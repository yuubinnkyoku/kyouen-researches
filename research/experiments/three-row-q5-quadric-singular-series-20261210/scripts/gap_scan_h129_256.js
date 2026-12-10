// gap_scan_h129_256.js — empirical correlation constants c_h for h=129..256
// c_h(x) = (1/x) * sum_{n<=x} f(n) f(n+h),  f = chi4 * 1 = r2/4
// sieve f up to x+256, then measure. Compares against closed form
// c_h = kappa(v2(h)) * sig1odd(h), kappa(0)=1/2, kappa(v)=1-3/2^{v+1}.
// Extension of gap_scan_h65_128.js (h=65..128, worst |diff| 0.00076):
// v2=8 first occurs at h=256 (kappa(8)=509/512).
'use strict';
const X = 1_000_000, HMAX = 256;
const N = X + HMAX + 2;
// sieve f = sum_{d|n} chi4(d): chi4(d)=0 for even d
const f = new Int32Array(N + 1);
for (let d = 1; d <= N; d += 2) {
  const c = (d % 4 === 1) ? 1 : -1;
  for (let m = d; m <= N; m += d) f[m] += c;
}
function v2(h) { let v = 0, x = h; while ((x & 1) === 0) { v++; x >>= 1; } return v; }
function kappa(v) { return v === 0 ? 0.5 : 1 - 3 / Math.pow(2, v + 1); }
function sig1odd(h) { let s = 0; for (let d = 1; d <= h; d += 2) if (h % d === 0) s += 1 / d; return s; }
const out = { x: X, hmin: 129, hmax: HMAX, rows: [] };
let worst = 0;
for (let h = 129; h <= HMAX; h++) {
  let s = 0;
  for (let n = 1; n <= X; n++) s += f[n] * f[n + h];
  const meas = s / X;
  const v = v2(h);
  const pred = kappa(v) * sig1odd(h);
  const diff = Math.abs(meas - pred);
  if (diff > worst) worst = diff;
  out.rows.push({ h, v2: v, measured: meas, predicted: pred, diff });
}
out.worst = worst;
console.log(JSON.stringify(out));
