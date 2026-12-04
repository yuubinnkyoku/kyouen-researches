#!/usr/bin/env node
'use strict';
// Independent full-configuration brute force for 4 x m, parameter q.
// Structurally independent of enum_mu4m_q.js: no DFS, no pruning, no
// cov/active-list machinery. Plain quadruple loop over per-row subsets
// (each row subset has <= cap = min(m, q-1) stones), direct per-config
// safety + maximality check against an independently built exact catalog.
//
// Usage: node brute_js_q67.js <q> <m> <S>
// Prints size histogram for maximal safe configs with total <= S.

const q = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const S = parseInt(process.argv[4], 10);
const CAP = Math.min(m, q - 1);

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// catalog: circles through >= q board points (integer-normalized, exact)
const pts = [];
for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++) pts.push([x, y]);
const seen = new Set();
const circles = [];
for (let i = 0; i < pts.length; i++)
  for (let j = i + 1; j < pts.length; j++)
    for (let k = j + 1; k < pts.length; k++) {
      const [x1, y1] = pts[i], [x2, y2] = pts[j], [x3, y3] = pts[k];
      const a11 = x2 - x1, a12 = y2 - y1, a21 = x3 - x1, a22 = y3 - y1;
      const det = a11 * a22 - a12 * a21;
      if (det === 0) continue;
      const r1 = x1 * x1 + y1 * y1, r2 = x2 * x2 + y2 * y2, r3 = x3 * x3 + y3 * y3;
      const b1 = -(r2 - r1), b2 = -(r3 - r1);
      const nB = b1 * a22 - b2 * a12;
      const nC = a11 * b2 - a21 * b1;
      const nD = -(r1 * det + nB * x1 + nC * y1);
      let g = gcd(gcd(Math.abs(det), Math.abs(nB)), gcd(Math.abs(nC), Math.abs(nD)));
      if (g === 0) g = 1;
      let D = det / g, B = nB / g, C = nC / g, E = nD / g;
      if (D < 0) { D = -D; B = -B; C = -C; E = -E; }
      const key = D + ',' + B + ',' + C + ',' + E;
      if (seen.has(key)) continue;
      seen.add(key);
      const on = pts.filter(([x, y]) => D * (x * x + y * y) + B * x + C * y + E === 0);
      if (on.length >= q) circles.push(on);
    }
const numCir = circles.length;

// per-row masks of each circle
const cirRowMask = circles.map(on => {
  const r = [0, 0, 0, 0];
  for (const [x, y] of on) r[y] |= 1 << x;
  return r;
});
// per-cell circle lists
const cellCir = [];
for (let c = 0; c < 4 * m; c++) cellCir.push([]);
circles.forEach((on, ci) => { for (const [x, y] of on) cellCir[y * m + x].push(ci); });

// row subsets with <= CAP stones
const rowSubs = [];
for (let mask = 0; mask < (1 << m); mask++) {
  let pc = 0; for (let x = 0; x < m; x++) if ((mask >> x) & 1) pc++;
  if (pc <= CAP) rowSubs.push(mask);
}
const pcOf = new Int8Array(1 << m);
for (let mask = 0; mask < (1 << m); mask++) { let pc = 0; for (let x = 0; x < m; x++) if ((mask >> x) & 1) pc++; pcOf[mask] = pc; }

// T[mask][c][y]: |circle c ∩ row-mask restricted to row y|
const T = new Int8Array((1 << m) * numCir * 4);
for (let mask = 0; mask < (1 << m); mask++) {
  for (let c = 0; c < numCir; c++) {
    for (let y = 0; y < 4; y++) {
      let v = mask & cirRowMask[c][y], pc = 0;
      while (v) { pc += v & 1; v >>= 1; }
      T[(mask * numCir + c) * 4 + y] = pc;
    }
  }
}

const hist = {};
const cntBuf = new Int8Array(numCir);
let n = rowSubs.length;
for (let i0 = 0; i0 < n; i0++) {
  const m0 = rowSubs[i0], p0 = pcOf[m0];
  for (let i1 = 0; i1 < n; i1++) {
    const m1 = rowSubs[i1], p1 = p0 + pcOf[m1];
    if (p1 > S) continue;
    for (let i2 = 0; i2 < n; i2++) {
      const m2 = rowSubs[i2], p2 = p1 + pcOf[m2];
      if (p2 > S) continue;
      for (let i3 = 0; i3 < n; i3++) {
        const m3 = rowSubs[i3];
        const total = p2 + pcOf[m3];
        if (total === 0 || total > S) continue;
        // circle counts
        let ok = true;
        for (let c = 0; c < numCir; c++) {
          const b = c * 4;
          const v = T[(m0 * numCir + c) * 4] + T[(m1 * numCir + c) * 4 + 1] + T[(m2 * numCir + c) * 4 + 2] + T[(m3 * numCir + c) * 4 + 3];
          if (v >= q) { ok = false; break; }
          cntBuf[c] = v;
        }
        if (!ok) continue;
        // maximality
        const rows = [m0, m1, m2, m3];
        let maximal = true;
        for (let y = 0; y < 4 && maximal; y++) {
          const rowfull = pcOf[rows[y]] === CAP;
          for (let x = 0; x < m; x++) {
            if ((rows[y] >> x) & 1) continue;
            if (rowfull) continue;
            let blocked = false;
            const list = cellCir[y * m + x];
            for (let li = 0; li < list.length; li++) {
              if (cntBuf[list[li]] >= q - 1) { blocked = true; break; }
            }
            if (!blocked) { maximal = false; break; }
          }
        }
        if (!maximal) continue;
        hist[total] = (hist[total] || 0) + 1;
      }
    }
  }
}
const histSorted = {};
for (const k of Object.keys(hist).map(Number).sort((a, b) => a - b)) histSorted[k] = hist[k];
console.log('BRUTE ' + JSON.stringify({ q, m, S, cap: CAP, numCircles: numCir, hist: histSorted }));
