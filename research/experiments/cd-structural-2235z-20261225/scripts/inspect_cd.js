#!/usr/bin/env node
// inspect_cd.js — reconstruct specific classes, print geometry of argmins.
// Usage: node inspect_cd.js
'use strict';
const fs = require('fs');
// reuse functions from analyze_cd.js by inlining the needed ones
function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}
function reps(M) {
  const out = [];
  for (let x = -Math.ceil(Math.sqrt(M)); x <= Math.ceil(Math.sqrt(M)); x++) {
    for (let y = -Math.ceil(Math.sqrt(M)); y <= Math.ceil(Math.sqrt(M)); y++) {
      if (x * x + y * y === M) out.push([x, y]);
    }
  }
  return out;
}
function classesOf(repsL, q0) {
  const map = new Map();
  for (const [x, y] of repsL) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    const key = kx + ',' + ky;
    if (!map.has(key)) map.set(key, { rho: [kx, ky], reps: [] });
    map.get(key).reps.push([x, y]);
  }
  const res = [];
  for (const { rho, reps: rs } of map.values()) {
    if (gcd3(rho[0], rho[1], q0) !== 1) continue;
    const wx = (q0 - rho[0]) % q0, wy = (q0 - rho[1]) % q0;
    const pts = rs.map(([x, y]) => [(x + wx) / q0, (y + wy) / q0]);
    res.push({ rho, w0: [wx, wy], pts });
  }
  return res;
}
function spanOf(chosen) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const p of chosen) { if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0]; if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
  return Math.max(maxx - minx, maxy - miny);
}
function subsets5(pts) { // all 5-subsets (assumes small size)
  const res = [];
  const n = pts.length;
  const idx = [0, 1, 2, 3, 4];
  function rec(start, depth) {
    if (depth === 5) { res.push(idx.map(i => pts[i])); return; }
    for (let i = start; i < n; i++) { idx[depth] = i; rec(i + 1, depth + 1); }
  }
  rec(0, 0);
  return res;
}
function uvOf(p) { return [p[0] - p[1], p[0] + p[1]]; }
function uvSpan(chosen) {
  let minu = Infinity, maxu = -Infinity, minv = Infinity, maxv = -Infinity;
  for (const p of chosen) { if (p[0] < minu) minu = p[0]; if (p[0] > maxu) maxu = p[0]; if (p[1] < minv) minv = p[1]; if (p[1] > maxv) maxv = p[1]; }
  return Math.max(maxu - minu, maxv - minv);
}

function inspect(M, q0, wx, wy) {
  const rs = reps(M);
  const cls = classesOf(rs, q0).find(c => c.w0[0] === wx && c.w0[1] === wy);
  if (!cls) { console.log('class not found'); return; }
  const pts = cls.pts;
  const subs = subsets5(pts);
  let bestSpan = Infinity, bestNd = Infinity;
  const spanSubs = [], ndSubs = [];
  for (const T of subs) {
    const sp = spanOf(T);
    if (sp < bestSpan) { bestSpan = sp; spanSubs.length = 0; }
    if (sp === bestSpan) spanSubs.push(T);
    const nd = uvSpan(T.map(uvOf));
    if (nd < bestNd) { bestNd = nd; ndSubs.length = 0; }
    if (nd === bestNd) ndSubs.push(T);
  }
  const n = bestSpan + 1, nd = bestNd, s = 2 * n - 4 - nd;
  console.log(`M=${M} q0=${q0} w0=(${wx},${wy}) size=${pts.length} n=${n} nd=${nd} slack=${s} 2n-8=${2 * n - 8}`);
  console.log('points:', JSON.stringify(pts));
  console.log(`span-argmin count=${spanSubs.length}, first:`, JSON.stringify(spanSubs[0]));
  const W = Math.max(...spanSubs[0].map(p => p[0])) - Math.min(...spanSubs[0].map(p => p[0]));
  const H = Math.max(...spanSubs[0].map(p => p[1])) - Math.min(...spanSubs[0].map(p => p[1]));
  console.log(`span-argmin box W=${W} H=${H} (span=${bestSpan})`);
  console.log(`ndiag-argmin count=${ndSubs.length}, first (xy):`, JSON.stringify(ndSubs[0]));
  const ndUV = ndSubs[0].map(uvOf);
  console.log('ndiag-argmin (uv):', JSON.stringify(ndUV));
  // u/v values of whole class
  const uvs = pts.map(uvOf);
  const us = uvs.map(p => p[0]).sort((a, b) => a - b), vs = uvs.map(p => p[1]).sort((a, b) => a - b);
  console.log('u-values:', JSON.stringify(us));
  console.log('v-values:', JSON.stringify(vs));
  // doubled class D
  const isE = pts.every(p => (p[0] % 2 + 2) % 2 === (p[1] % 2 + 2) % 2);
  console.log('uniform-E:', isE);
}

const cases = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
for (const c of cases) inspect(c.M, c.q0, c.w0[0], c.w0[1]);