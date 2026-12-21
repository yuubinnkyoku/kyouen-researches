#!/usr/bin/env node
// scan_case2_thin.js — COMPLETE enumeration of the case-2 saturation family
// for M <= BOUND (default 9e8), closing the K2606 caveat "k outside [0,2Q]
// (thin arcs) unscanned, so 58 is a lower bound, not an enumeration".
//
// Case-2 saturation = a primitive class C (|C|>=5) with ncut5(C) = n whose
// span-argmin 5-subset Q* has bbox W = n-1, H = n-2 and ndiag(Q*) = 2n-3
// (L4 violation iff additionally ndiagMin(C) = 2n-3).
//
// COMPLETE parametrization at even q0 (q0 odd is killed by L1 parity):
// WLOG range_v saturation: SW=(0,0), NE=(m,m-1) in C, bbox m x (m-1).
// Center w0/q0 on the SW-NE bisector: 2(m*a + (m-1)*b) = q0*(m^2+(m-1)^2).
// With q0 = 2Q and t = k - Q (k the original parameter):
//   a = Q*m + t*(m-1),  b = Q*(m-1) - t*m,  M = a^2 + b^2 = (Q^2+t^2)*(2m^2-2m+1).
// t = 0 is the bbox center -> 4 corners -> imprimitive (auto-skip).
// The original 0120z scan covered t in [-Q, Q] ("fat arc" band) with
// m <= 30000/q0, which is exactly M <= ~9e8 inside that band. This scan
// covers ALL t != 0 with M <= BOUND: the fat band (t must reproduce the
// published 58 hits exactly — cross-check) plus the thin arcs |t| > Q.
//
// Phase 1 (cheap, O(m) per candidate): column-scan the bbox for class points.
// Phase 2 (only when the bbox holds >= 5 class points): full rep enumeration,
// ncut5, ndiagMin; hit iff ncut5 == m+1 && ndiagMin == 2m-1.
'use strict';
function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function gcd3(a, b, c) { return gcd2(gcd2(a, b), c); }
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }

function spanOf(pts) {
  let mn0 = Infinity, mx0 = -Infinity, mn1 = Infinity, mx1 = -Infinity;
  for (const p of pts) { if (p[0] < mn0) mn0 = p[0]; if (p[0] > mx0) mx0 = p[0]; if (p[1] < mn1) mn1 = p[1]; if (p[1] > mx1) mx1 = p[1]; }
  return Math.max(mx0 - mn0, mx1 - mn1);
}
function ncut5(pts) {
  if (pts.length < 5) return Infinity;
  let best = Infinity;
  for (const key of [0, 1]) {
    const s = pts.slice().sort((a, b) => a[key] - b[key]);
    for (let i = 0; i + 4 < s.length; i++) { const v = spanOf(s.slice(i, i + 5)) + 1; if (v < best) best = v; }
  }
  const n = pts.length;
  const byX = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  for (let lo = 0; lo < n; lo++) {
    let hi = lo;
    while (hi < n && byX[hi][0] - byX[lo][0] <= best - 1) hi++;
    const win = byX.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    function rec(start, chosen, minx, maxx, miny, maxy) {
      if (chosen === 5) { const s = Math.max(maxx - minx, maxy - miny) + 1; if (s < best) best = s; return; }
      if (m - start < 5 - chosen) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        const nx0 = Math.min(minx, p[0]), nx1 = Math.max(maxx, p[0]);
        const ny0 = Math.min(miny, p[1]), ny1 = Math.max(maxy, p[1]);
        if (Math.max(nx1 - nx0, ny1 - ny0) + 1 >= best) continue;
        rec(i + 1, chosen + 1, nx0, nx1, ny0, ny1);
      }
    }
    rec(0, 0, Infinity, -Infinity, Infinity, -Infinity);
  }
  return best;
}
function ndiagMin(pts) {
  if (pts.length < 5) return Infinity;
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  let best = Infinity;
  for (const key of [0, 1]) {
    const s = uv.slice().sort((a, b) => a[key] - b[key]);
    for (let i = 0; i + 4 < s.length; i++) { const v = spanOf(s.slice(i, i + 5)); if (v < best) best = v; }
  }
  const n = uv.length;
  const byU = uv.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  for (let lo = 0; lo < n; lo++) {
    let hi = lo;
    while (hi < n && byU[hi][0] - byU[lo][0] <= best) hi++;
    const win = byU.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    function rec(start, chosen, minu, maxu, minv, maxv) {
      if (chosen === 5) { const s = Math.max(maxu - minu, maxv - minv); if (s < best) best = s; return; }
      if (m - start < 5 - chosen) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        const nu0 = Math.min(minu, p[0]), nu1 = Math.max(maxu, p[0]);
        const nv0 = Math.min(minv, p[1]), nv1 = Math.max(maxv, p[1]);
        if (Math.max(nu1 - nu0, nv1 - nv0) >= best) continue;
        rec(i + 1, chosen + 1, nu0, nu1, nv0, nv1);
      }
    }
    rec(0, 0, Infinity, -Infinity, Infinity, -Infinity);
  }
  return best;
}

function main() {
  const BOUND = parseInt(process.env.BOUND || '900000000', 10);
  const Q0MAX = parseInt(process.env.Q0MAX || '64', 10);
  const t0 = Date.now();
  const stats = { bound: BOUND, q0max: Q0MAX, candidates: 0, primitive: 0, fatCand: 0, thinCand: 0, bboxGe5: 0, checked: 0, hits: [], nearHits: [], maxM: 0 };
  const seen = new Set();
  for (let q0 = 4; q0 <= Q0MAX; q0 += 2) {
    const Q = q0 / 2;
    // m loop: need at least t=1 in range: (Q^2+1)*(2m^2-2m+1) <= BOUND
    let m = 2;
    while (true) {
      const B = 2 * m * m - 2 * m + 1;
      if ((Q * Q + 1) * B > BOUND) break;
      const tSqMax = Math.floor(BOUND / B) - Q * Q; // t^2 <= tSqMax
      if (tSqMax >= 1) {
        const tMax = isqrt(tSqMax);
        for (let t = -tMax; t <= tMax; t++) {
          if (t === 0) continue;
          stats.candidates++;
          if (Math.abs(t) <= Q) stats.fatCand++; else stats.thinCand++;
          const a = Q * m + t * (m - 1), b = Q * (m - 1) - t * m;
          if (gcd3(a, b, q0) !== 1) continue;
          stats.primitive++;
          const M = a * a + b * b;
          if (M > stats.maxM) stats.maxM = M;
          // Phase 1: column-scan the bbox [0,m] x [0,m-1]
          let inBbox = 0;
          for (let x = 0; x <= m; x++) {
            const zx = q0 * x - a;
            const rem = M - zx * zx;
            if (rem < 0) continue;
            const s = isqrt(rem);
            if (s * s !== rem) continue;
            for (const zy of (s === 0 ? [0] : [s, -s])) {
              if ((zy + b) % q0 !== 0) continue;
              const y = (zy + b) / q0;
              if (y >= 0 && y <= m - 1) inBbox++;
            }
          }
          if (inBbox < 5) continue;
          stats.bboxGe5++;
          // dedupe by class
          const w0x = ((a % q0) + q0) % q0, w0y = ((b % q0) + q0) % q0;
          const key = q0 + ',' + M + ',' + w0x + ',' + w0y;
          if (seen.has(key)) continue;
          seen.add(key);
          stats.checked++;
          // Phase 2: full class (points P with |q0*P - (a,b)|^2 = M, ORIGINAL lift)
          const pts = [];
          const r = isqrt(M);
          for (let zx = -r; zx <= r; zx++) {
            const rem = M - zx * zx;
            if (rem < 0) continue;
            const s = isqrt(rem);
            if (s * s !== rem) continue;
            for (const zy of (s === 0 ? [0] : [s, -s])) {
              if ((zx + a) % q0 !== 0 || (zy + b) % q0 !== 0) continue;
              pts.push([(zx + a) / q0, (zy + b) / q0]);
            }
          }
          if (pts.length < 5) continue;
          const n = ncut5(pts);
          const nd = ndiagMin(pts);
          const band = Math.abs(t) <= Q ? 'fat' : 'THIN';
          const rec = { q0, m, t, band, M, v2: M % 2 === 0 ? 1 : 0, size: pts.length, n, nd, bboxPts: inBbox, slack: 2 * n - 4 - nd };
          if (n === m + 1 && nd === 2 * m - 1) stats.hits.push(rec);
          else if (2 * n - 4 - nd < 0) stats.nearHits.push(rec); // L4 violation via another route
        }
      }
      m++;
    }
    process.stderr.write('q0=' + q0 + ' cand=' + stats.candidates + ' (fat=' + stats.fatCand + ' thin=' + stats.thinCand + ') bboxGe5=' + stats.bboxGe5 + ' checked=' + stats.checked + ' hits=' + stats.hits.length + ' t=' + ((Date.now() - t0) / 1000).toFixed(0) + 's\n');
  }
  stats.runtimeSec = (Date.now() - t0) / 1000;
  delete stats.candidates; delete stats.primitive;
  require('fs').writeFileSync(__dirname + '/../outputs/scan-case2-thin.json', JSON.stringify(stats, null, 1));
  console.log(JSON.stringify({ bound: BOUND, q0max: Q0MAX, fatCand: stats.fatCand, thinCand: stats.thinCand, bboxGe5: stats.bboxGe5, checked: stats.checked, hits: stats.hits.length, nearHits: stats.nearHits.length, maxM: stats.maxM, runtimeSec: stats.runtimeSec }));
}
main();
