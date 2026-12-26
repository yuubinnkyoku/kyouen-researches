#!/usr/bin/env node
// kstage.js — staged filter analysis for fixed small k (raw bilinear t-scan).
//
// For fixed k, scan ALL integer solutions of the kscan bilinear equation
//   ((k-1)t + kh) * b = kh(h(2k-1) - t)          (complete: t < h(2k-1), b = num/den)
// through the filter ladder:
//   R0   raw integer solution (equation only)
//   R1   R0 + t > h + b > t + parity t ≡ b (mod 2)   [window + parity]
//   R2   R1 + A1 = tb + h^2 odd                       [odd-center]
//   R3   R2 + gcd(A1, 2h) = 1                         [primitivity]
//   R4   R3 + k | tb, disc = (n-m)^2 square, n = 2kh^2, y3 = kh - y2 identity,
//        y3-order, A3 < A2, half-filter                [full geometric = kscan survivor]
// Usage: node kstage.js HMIN HMAX k1,k2,...   (comma-separated k values; h parity per K-2ADIC is NOT assumed)
'use strict';
function gcd(a, b) { a = Math.abs(a); while (b) { [a, b] = [b, a % b]; } return a; }

function stages(h, t, b, k) {
  if (b <= t || (t - b) % 2 !== 0) return null;         // R1 partial checks handled by caller
  return true;
}

function scan(hmin, hmax, k) {
  let R0 = 0, R1 = 0, R2 = 0, R3 = 0, R4 = 0;
  const surv4 = [];
  for (let h = Math.max(2, hmin); h <= hmax; h++) {
    for (let t = 1; t < h * (2 * k - 1); t++) {
      const den = (k - 1) * t + k * h, num = k * h * (h * (2 * k - 1) - t);
      if (num <= 0 || num % den !== 0) continue;
      const b = num / den;
      R0++;
      if (t <= h || b <= t || (t - b) % 2 !== 0) continue;
      R1++;
      const A1 = t * b + h * h;
      if (A1 % 2 !== 1) continue;
      R2++;
      const q0 = 2 * h, kx = ((A1 % q0) + q0) % q0;
      if (kx === 0 || gcd(kx, q0) !== 1) continue;
      R3++;
      const P = t * b, U = (t + h) * (b + h), disc = U * U - 8 * h * h * P;
      const s = Math.round(Math.sqrt(disc));
      if (s * s !== disc) continue;
      const m = (U - s) / 2, n = (U + s) / 2;
      if (!Number.isInteger(m) || !Number.isInteger(n) || m < 1 || P % m !== 0 || P / m !== k || n !== 2 * k * h * h) continue;
      const y1 = (b - t) / 2, y2 = (b + t) / 2, y3 = k * h - y2;
      if (y3 !== (n - h * (t + b)) / (2 * h)) continue;
      if (y3 <= y1 || y3 === y2) continue;
      const A2 = P - h * h, A3 = A1 - 2 * h * (y2 + y3);
      if (A3 >= A2) continue;
      if (y3 < y2 && 2 * y3 <= h) continue;
      R4++;
      if (surv4.length < 20) surv4.push({ h, t, b, k });
    }
  }
  return { k, hmin: Math.max(2, hmin), hmax, R0, R1, R2, R3, R4, surv4 };
}

const hmin = +process.argv[2], hmax = +process.argv[3];
const ks = process.argv[4].split(',').map(Number);
console.log(JSON.stringify({ mode: 'kstage', hmin: Math.max(2, hmin), hmax, bands: ks.map(k => scan(hmin, hmax, k)) }));
