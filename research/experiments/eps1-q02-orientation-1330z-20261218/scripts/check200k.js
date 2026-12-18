#!/usr/bin/env node
'use strict';
// check200k.js â theorem predictions on ALL failing pairs of the m<=200000 census,
// recomputed from scratch (no stored analysis reuse).
const fs = require('fs');

function isqrt(n) {
  if (n < 0) return -1;
  let r = Math.floor(Math.sqrt(n));
  while (r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}
function circlePoints(m) {
  const m2 = m * m, pts = [];
  for (let x = 0; x <= m; x++) {
    const r = m2 - x * x;
    const y = isqrt(r);
    if (y * y === r) {
      pts.push([x, y]);
      if (y > 0) pts.push([x, -y]);
      if (x > 0) { pts.push([-x, y]); if (y > 0) pts.push([-x, -y]); }
    }
  }
  return pts;
}
function spanW(pts) {
  const n = pts.length;
  if (n < 5) return -1;
  const byY = pts.slice().sort((a, b) => a[1] - b[1] || a[0] - b[0]);
  const ys = new Int32Array(n), yx = new Int32Array(n);
  for (let j = 0; j < n; j++) { ys[j] = byY[j][1]; yx[j] = byY[j][0]; }
  const xs = new Int32Array(n);
  for (let i = 0; i < n; i++) xs[i] = pts[i][0];
  let maxR = 0;
  for (let i = 0; i < n; i++) {
    if (pts[i][0] > maxR) maxR = pts[i][0];
    if (-pts[i][0] > maxR) maxR = -pts[i][0];
    if (pts[i][1] > maxR) maxR = pts[i][1];
    if (-pts[i][1] > maxR) maxR = -pts[i][1];
  }
  const col = new Int32Array(n);
  function check(w) {
    for (let i = 0; i < n; i++) {
      const x0 = xs[i], x1 = x0 + w;
      let k = 0;
      for (let j = 0; j < n; j++) { const xx = yx[j]; if (xx >= x0 && xx <= x1) col[k++] = ys[j]; }
      if (k < 5) continue;
      let lo = 0;
      for (let hi = 0; hi < k; hi++) {
        while (col[hi] - col[lo] > w) lo++;
        if (hi - lo + 1 >= 5) return true;
      }
    }
    return false;
  }
  let lo = 0, hi = 2 * maxR;
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (check(mid)) hi = mid; else lo = mid + 1;
  }
  return lo;
}
function windowCount(S, cx, cy, r) {
  let c = 0;
  for (const p of S) if (Math.abs(p[0] - cx) + Math.abs(p[1] - cy) <= r) c++;
  return c;
}

const ext = JSON.parse(fs.readFileSync(process.argv[2] || 'ext-200000.json', 'utf8'));
const errors = [];
let n = 0;
for (const f of ext.failures) {
  const m = f.m;
  const pts = circlePoints(m);
  const A = pts.filter(p => (p[0] & 1) === 1);
  const B = pts.filter(p => (p[0] & 1) === 0);
  const T = S => S.map(p => [p[0] - p[1], p[0] + p[1]]);
  const WB = spanW(B), DB = spanW(T(B)), WA = spanW(A), DA = spanW(T(A));
  if (WB !== f.WB || DB !== f.DB || WA !== f.WA || DA !== f.DA) errors.push(`m=${m}: value mismatch`);
  if (WB !== DB || WA !== DA) errors.push(`m=${m}: recomputed non-failure`);
  if (WB % 8 !== 0 || WA % 8 !== 0) errors.push(`m=${m}: W%8 != 0`);
  // type c horizontal witness
  {
    const half = WB / 2, t = isqrt(m * m - half * half);
    if (t * t !== m * m - half * half || t === 0) errors.push(`m=${m}: B chord square missing`);
    else {
      const inB = (x, y) => B.some(p => p[0] === x && p[1] === y);
      if (!inB(half, t)) errors.push(`m=${m}: B horiz chord not in B`);
      if (half % 4 !== 0) errors.push(`m=${m}: B witness half%4!=0`);
      const cpos = windowCount(B, 0, t, half), cneg = windowCount(B, 0, -t, half);
      if (cpos < 5 && cneg < 5) errors.push(`m=${m}: B witness window<5`);
      if ((cpos >= 5 && cpos % 2 !== 1) || (cneg >= 5 && cneg % 2 !== 1)) errors.push(`m=${m}: B witness window even`);
      if (cpos >= 5 && (Math.abs(m - t) <= half) === (Math.abs(-m - t) <= half)) errors.push(`m=${m}: B y-axis not exactly one`);
    }
  }
  // type d vertical witness
  {
    const half = WA / 2, t = isqrt(m * m - half * half);
    if (t * t !== m * m - half * half || t === 0) errors.push(`m=${m}: A chord square missing`);
    else {
      const inA = (x, y) => A.some(p => p[0] === x && p[1] === y);
      if (!inA(t, half)) errors.push(`m=${m}: A vert chord not in A`);
      if (half % 4 !== 0) errors.push(`m=${m}: A witness half%4!=0`);
      const cpos = windowCount(A, t, 0, half), cneg = windowCount(A, -t, 0, half);
      if (cpos < 5 && cneg < 5) errors.push(`m=${m}: A witness window<5`);
      if ((cpos >= 5 && cpos % 2 !== 1) || (cneg >= 5 && cneg % 2 !== 1)) errors.push(`m=${m}: A witness window even`);
    }
  }
  n++;
  if (errors.length > 20) break;
}
console.log(JSON.stringify({ pairs: n, errors: errors.length, sample: errors.slice(0, 10) }));
