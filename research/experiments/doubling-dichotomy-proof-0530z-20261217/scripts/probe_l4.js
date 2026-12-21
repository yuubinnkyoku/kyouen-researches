#!/usr/bin/env node
// probe_l4.js — empirical structure of L4 tightness: for every class, how close
// is ndiagMin to the bound 2*ncut5-4? What do the tight cases look like?
'use strict';
const fs = require('fs');
const V = require('./verify_doubling.js');

function argminSubsets(pts, metric) {
  // return all 5-subsets achieving the metric minimum, with diagnostics
  let best = Infinity;
  const subs = [];
  const n = pts.length;
  const idx = [];
  function rec(start, chosen) {
    if (chosen.length === 5) {
      const m = metric(chosen);
      if (m < best) { best = m; subs.length = 0; subs.push(chosen.slice()); }
      else if (m === best) subs.push(chosen.slice());
      return;
    }
    if (n - start < 5 - chosen.length) return;
    for (let i = start; i < n; i++) { chosen.push(pts[i]); rec(i + 1, chosen); chosen.pop(); }
  }
  rec(0, []);
  return { best, subs };
}

function diag(chosen) {
  let minu = Infinity, maxu = -Infinity, minv = Infinity, maxv = -Infinity;
  for (const p of chosen) { const u = p[0] - p[1], v = p[0] + p[1]; if (u < minu) minu = u; if (u > maxu) maxu = u; if (v < minv) minv = v; if (v > maxv) maxv = v; }
  return Math.max(maxu - minu, maxv - minv);
}
function span(chosen) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const p of chosen) { if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0]; if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
  return Math.max(maxx - minx, maxy - miny);
}

function analyze(M, q0, w0, pts, out) {
  if (pts.length < 5) return;
  const n5 = V.ncut5(pts);
  const nd = V.ndiagMin(pts);
  const slack = (2 * n5 - 4) - nd;
  const A = argminSubsets(pts, span);   // ncut5-optimal subsets
  const B = argminSubsets(pts, diag);   // ndiag-optimal subsets
  // geometry of the first ncut5-optimal subset
  const Q = A.subs[0];
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const p of Q) { if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0]; if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
  const W = maxx - minx, H = maxy - miny;
  const corners = { SW: Q.some(p => p[0] === minx && p[1] === miny), NE: Q.some(p => p[0] === maxx && p[1] === maxy), NW: Q.some(p => p[0] === minx && p[1] === maxy), SE: Q.some(p => p[0] === maxx && p[1] === miny) };
  const ncorners = ['SW', 'NE', 'NW', 'SE'].filter(k => corners[k]);
  out.push({ q0, M, size: pts.length, n5, nd, slack, W, H, ncorners, ndiagOfSpanOpt: diag(Q) });
}

function main() {
  const dataDir = __dirname + '/../data/';
  const outDir = __dirname + '/../outputs/';
  const firstTable = JSON.parse(fs.readFileSync(dataDir + 'first-table-merged.json', 'utf8'));
  const nodeOut = JSON.parse(fs.readFileSync(outDir + 'outputs-verify.json', 'utf8'));
  const out = [];
  // witness classes q0=3..99
  for (const w of nodeOut.witnesses) {
    const M = Array.isArray(w.witnessM) ? w.witnessM[0] : w.witnessM;
    for (const c of V.classesOf(M, w.q0)) analyze(M, w.q0, c.w0, c.pts, out);
  }
  // small scan
  for (let q0 = 3; q0 <= 25; q0 += 2) for (let M = 5; M <= 20000; M += 2) {
    if (M % 4 === 3) continue;
    for (const c of V.classesOf(M, q0)) analyze(M, q0, c.w0, c.pts, out);
  }
  // slack distribution
  const dist = {};
  for (const r of out) { const k = r.slack <= 4 ? String(r.slack) : '5+'; dist[k] = (dist[k] || 0) + 1; }
  console.log('classes analyzed:', out.length, 'slack dist (2n-4 - ndiagMin):', JSON.stringify(dist));
  const tight = out.filter(r => r.slack === 0);
  console.log('tight cases:', tight.length);
  for (const t of tight.slice(0, 40)) console.log(JSON.stringify(t));
  // near-tight geometry summary
  const near = out.filter(r => r.slack <= 1);
  const geo = {};
  for (const r of near) { const k = `W=${r.W},H=${r.H},corners=${r.ncorners.length}`; geo[k] = (geo[k] || 0) + 1; }
  console.log('near-tight (slack<=1) geometry:', JSON.stringify(geo, null, 0));
  fs.writeFileSync(outDir + 'outputs-l4probe.json', JSON.stringify({ count: out.length, dist, tight, near }, null, 1));
}
main();