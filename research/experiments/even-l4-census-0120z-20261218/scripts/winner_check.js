#!/usr/bin/env node
// winner_check.js — 2026-12-18 0120z session (high-speed lane).
// Winner-class analysis for all certified even k in {60..88} (the 15/15
// doubling-dichotomy tally): class sizes, L4 slack, (Px-Py)-parity split,
// image fate. Witness M sources (all published):
//   60: 13,926,757 (minq-table, M*=minM, non-loophole)  [0 mod 4, odd M]
//   62: 2,101,250  (minq-table)                          [2 mod 4, v2=1]
//   64: 5,499,125   (minq-table)                          [0 mod 4, odd M]
//   66: 4,333,810   (ext-summary 65..80)                  [2 mod 4, v2=1]
//   68: 10,050,125  ... 88: 32,846,125 (ext-summary / first-table-81-100)
// Checks: min over classes of ncut5 == first(k) (winner achieves first);
// v2(M) pattern (0 mod 4 -> odd, 2 mod 4 -> v2=1); L4 slack per class;
// split sizes; image admissibility (primitive + >=5 points).
'use strict';
const fs = require('fs');

function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }
function reps(M) {
  const out = [];
  const r = isqrt(M);
  for (let x = 0; x <= r; x++) {
    const y2 = M - x * x;
    const y = isqrt(y2);
    if (y * y !== y2) continue;
    if (x === 0) { out.push([0, y], [0, -y]); }
    else if (y === 0) { out.push([x, 0], [-x, 0]); }
    else { out.push([x, y], [x, -y], [-x, y], [-x, -y]); }
  }
  return out;
}
function spanOf(pts) {
  let mn0 = Infinity, mx0 = -Infinity, mn1 = Infinity, mx1 = -Infinity;
  for (const p of pts) { if (p[0] < mn0) mn0 = p[0]; if (p[0] > mx0) mx0 = p[0]; if (p[1] < mn1) mn1 = p[1]; if (p[1] > mx1) mx1 = p[1]; }
  return Math.max(mx0 - mn0, mx1 - mn1);
}
function greedySpan5(pts) {
  let best = Infinity;
  for (const key of [0, 1]) {
    const s = pts.slice().sort((a, b) => a[key] - b[key]);
    for (let i = 0; i + 4 < s.length; i++) { const v = spanOf(s.slice(i, i + 5)) + 1; if (v < best) best = v; }
  }
  return best;
}
function ncut5(pts) {
  if (pts.length < 5) return Infinity;
  let best = greedySpan5(pts);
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
function groupAll(rs, q0) {
  const map = new Map();
  for (const [x, y] of rs) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    const key = kx + ',' + ky;
    if (!map.has(key)) map.set(key, { rho: [kx, ky], reps: [] });
    map.get(key).reps.push([x, y]);
  }
  const out = [];
  for (const { rho, reps: rr } of map.values()) {
    const prim = gcd3(rho[0], rho[1], q0) === 1;
    const wx = (q0 - rho[0]) % q0, wy = (q0 - rho[1]) % q0;
    const pts = rr.map(([x, y]) => [(x + wx) / q0, (y + wy) / q0]);
    out.push({ rho, w0: [wx, wy], prim, pts });
  }
  return out;
}

const WINNERS = {
  60: 13926757, 62: 2101250, 64: 5499125, 66: 4333810, 68: 10050125,
  70: 10277962, 72: 21678485, 74: 4802330, 76: 20661485, 78: 18632450,
  80: 37922053, 82: 8238050, 84: 58003465, 86: 8192210, 88: 32846125,
};
const FIRST = { 60: 125, 62: 41, 64: 72, 66: 60, 68: 88, 70: 90, 72: 117, 74: 59, 76: 114, 78: 94, 80: 147, 82: 66, 84: 169, 86: 62, 88: 127 };

function main() {
  const out = { winners: [], allPass: true };
  for (const k of Object.keys(WINNERS).map(Number).sort((a, b) => a - b)) {
    const M = WINNERS[k];
    const v2 = M % 2 === 0 ? (M % 4 === 0 ? 2 : 1) : 0;
    const expectV2 = k % 4 === 0 ? 0 : 1;
    const v2PatternOK = v2 === expectV2;
    const rs = reps(M);
    const cls = groupAll(rs, k).filter(c => c.prim);
    const rec = { k, M, v2, v2PatternOK, classes: cls.length, classesGE5: 0, minN: Infinity, winners: [], l4: { checked: 0, minSlack: Infinity }, splits: [], imgFate: { prim: 0, imprimitive: 0, ge5: 0, maxImgSize: 0 } };
    for (const c of cls) {
      if (c.pts.length < 5) continue;
      rec.classesGE5++;
      const n = ncut5(c.pts);
      if (n < rec.minN) rec.minN = n;
      if (n === FIRST[k]) {
        const nd = ndiagMin(c.pts);
        const slack = 2 * n - 4 - nd;
        rec.l4.checked++;
        if (slack < rec.l4.minSlack) rec.l4.minSlack = slack;
        let e0 = 0, e1 = 0;
        for (const p of c.pts) (((p[0] - p[1]) % 2 + 2) % 2 === 0) ? e0++ : e1++;
        rec.splits.push({ rho: c.rho, size: c.pts.length, n, nd, slack, e0, e1 });
        // image fate for this winner class
        for (const P of c.pts) {
          const zx = k * P[0] - c.w0[0], zy = k * P[1] - c.w0[1];
          const ax = zx - zy, ay = zx + zy;
          const kx = ((ax % (2 * k)) + 2 * k) % (2 * k), ky = ((ay % (2 * k)) + 2 * k) % (2 * k);
          const g = gcd3(kx, ky, 2 * k);
          if (g === 1) rec.imgFate.prim++; else rec.imgFate.imprimitive++;
        }
        // image class sizes (grouped)
        const hit = new Map();
        for (const P of c.pts) {
          const zx = k * P[0] - c.w0[0], zy = k * P[1] - c.w0[1];
          const ax = zx - zy, ay = zx + zy;
          const kx = ((ax % (2 * k)) + 2 * k) % (2 * k), ky = ((ay % (2 * k)) + 2 * k) % (2 * k);
          const key = kx + ',' + ky;
          hit.set(key, (hit.get(key) || 0) + 1);
        }
        for (const [key, size] of hit) {
          if (size > rec.imgFate.maxImgSize) rec.imgFate.maxImgSize = size;
          if (size >= 5) rec.imgFate.ge5++;
        }
      }
    }
    const achieves = rec.minN === FIRST[k];
    if (!achieves || !v2PatternOK) out.allPass = false;
    rec.achievesFirst = achieves;
    out.winners.push(rec);
  }
  fs.writeFileSync(__dirname + '/../outputs/winner-check.json', JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ allPass: out.allPass, kList: out.winners.map(r => r.k + ':ach=' + r.achievesFirst + ',v2ok=' + r.v2PatternOK + ',minSlack=' + (r.l4.minSlack === Infinity ? null : r.l4.minSlack) + ',splits=' + r.splits.map(s => s.e0 + '+' + s.e1).join('/') + ',maxImg=' + r.imgFate.maxImgSize) }));
}
main();
