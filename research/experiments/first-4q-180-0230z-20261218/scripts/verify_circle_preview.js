#!/usr/bin/env node
// verify_circle_preview.js — independent direct-scan verification of a single
// circle |q0*P - g|^2 = M over the box [-s,s]^2, with C(n,5) brute-force
// minSpan5. Third-party logic (no shared code with config_enum_chunk.js).
'use strict';
const q0 = parseInt(process.argv[2], 10);
const gx = parseInt(process.argv[3], 10);
const gy = parseInt(process.argv[4], 10);
const s = parseInt(process.argv[5], 10);
const M = gx * gx + gy * gy;
const pts = [];
for (let x = -s; x <= s; x++) {
  const ax = q0 * x - gx;
  const c = ax * ax + gy * gy - M;
  const b = -2 * q0 * gy;
  const A = q0 * q0;
  const disc = b * b - 4 * A * c;
  if (disc < 0) continue;
  const r = Math.round(Math.sqrt(disc));
  if (r * r !== disc) continue;
  for (const num of [(-b + r), (-b - r)]) {
    if (num % (2 * A) !== 0) continue;
    const y = num / (2 * A);
    if (y < -s || y > s) continue;
    if (!pts.some(p => p[0] === x && p[1] === y)) pts.push([x, y]);
  }
}
pts.sort((p, r) => p[0] - r[0] || p[1] - r[1]);
let best = null; let bestSub = null;
const n = pts.length;
if (n >= 5) {
  const idx = [0, 1, 2, 3, 4];
  for (;;) {
    let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
    for (const k of idx) { const p = pts[k]; if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0]; if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
    const sp = Math.max(maxx - minx, maxy - miny);
    if (best === null || sp < best) { best = sp; bestSub = idx.map(k => pts[k]); }
    let i = 4;
    while (i >= 0 && idx[i] === n - 5 + i) i--;
    if (i < 0) break;
    idx[i]++;
    for (let j = i + 1; j < 5; j++) idx[j] = idx[j - 1] + 1;
  }
}
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
const rx = ((gx % q0) + q0) % q0, ry = ((gy % q0) + q0) % q0;
const isSq = Math.round(Math.sqrt(M)) ** 2 === M;
console.log(JSON.stringify({ q0, g: [gx, gy], M, squareM: isSq, denomExact: gcd(gcd(rx, ry), q0) === 1, nPoints: n, minSpan5: best, subset: bestSub, points: pts }, null, 1));
