#!/usr/bin/env node
// verify_merged_q180.js — third-party independent verification of the merged
// q0=180 enumeration output (s=539 determination run, 0230z long lane).
// Adapted from xcheck_k2607_0230z.js with NO shared code against
// config_enum_chunk.js / merge_chunks.js: configs (if any) are re-derived by a
// direct full-box scan of |q0*P - g|^2 = M and C(n,5) brute-force minSpan5;
// the NO_CONFIG case is checked structurally (coverage, tiling, accounting,
// minSpan5OverCircles > s).
// Usage: node verify_merged_q180.js merged.json
'use strict';
const fs = require('fs');
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function scanPoints(q0, g, s) {
  const [gx, gy] = g;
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
  return pts;
}
function bruteMinSpan5(pts) {
  const n = pts.length;
  if (n < 5) return null;
  let best = null;
  const idx = [0, 1, 2, 3, 4];
  for (;;) {
    let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
    for (const k of idx) { const p = pts[k]; if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0]; if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
    const sp = Math.max(maxx - minx, maxy - miny);
    if (best === null || sp < best) best = sp;
    let i = 4;
    while (i >= 0 && idx[i] === n - 5 + i) i--;
    if (i < 0) break;
    idx[i]++;
    for (let j = i + 1; j < 5; j++) idx[j] = idx[j - 1] + 1;
  }
  return best;
}
function main() {
  const d = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const q0 = d.q0, s = d.s;
  let checks = 0; const fails = [];
  const ok = (name, cond, info) => { checks++; if (!cond) fails.push(name + (info ? ' [' + info + ']' : '')); };
  ok('q0=180', q0 === 180);
  ok('coverageOK', d.coverageOK === true);
  ok('uvFails=0', d.uvOnCircleFails === 0);
  ok('dupConflicts=0', d.dupConflicts === 0);
  ok('chunkFiles==ranges', Array.isArray(d.chunkFiles) && d.chunkFiles.length === d.ranges.length, (d.chunkFiles || []).length + ' vs ' + (d.ranges || []).length);
  const rs = d.ranges.slice().sort((a, b) => a[0] - b[0]);
  let expect = 1, tile = true;
  for (const [lo, hi] of rs) { if (lo !== expect) { tile = false; break; } expect = hi + 1; }
  ok('ranges tile [1..s]', tile && expect === s + 1, 'expect=' + expect);
  ok('configsFound==configs.length', d.configsFound === d.configs.length, d.configsFound + ' vs ' + d.configs.length);
  let minOverConfigs = null;
  for (const c of d.configs) {
    const M = c.g[0] * c.g[0] + c.g[1] * c.g[1];
    ok('M=g·g', M === c.M, 'g=' + c.g);
    const rx = ((c.g[0] % q0) + q0) % q0, ry = ((c.g[1] % q0) + q0) % q0;
    ok('denomExact', gcd(gcd(rx, ry), q0) === 1, 'g=' + c.g);
    const pts = scanPoints(q0, c.g, s);
    ok('point set matches', JSON.stringify(pts) === JSON.stringify(c.points.slice().sort((p, r) => p[0] - r[0] || p[1] - r[1])), 'g=' + c.g);
    ok('nPoints', pts.length === c.nPoints, 'g=' + c.g);
    const ms = bruteMinSpan5(pts);
    ok('minSpan5 brute', ms === c.minSpan5, 'g=' + c.g + ' ' + ms + ' vs ' + c.minSpan5);
    const sub = c.subset;
    ok('subset size 5', sub.length === 5, 'g=' + c.g);
    const inPts = sub.every(p => pts.some(q => q[0] === p[0] && q[1] === p[1]));
    ok('subset in points', inPts, 'g=' + c.g);
    if (inPts) {
      const xs = sub.map(p => p[0]), ys = sub.map(p => p[1]);
      const sp = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
      ok('subset span == minSpan5', sp === c.minSpan5, 'g=' + c.g);
    }
    ok('config span <= s', c.minSpan5 <= s, 'g=' + c.g);
    if (minOverConfigs === null || c.minSpan5 < minOverConfigs) minOverConfigs = c.minSpan5;
  }
  if (d.configs.length > 0) {
    ok('verdict CONFIG_FOUND', d.verdict === 'CONFIG_FOUND');
    ok('minSpan5OverCircles == min over configs', d.minSpan5OverCircles === minOverConfigs, d.minSpan5OverCircles + ' vs ' + minOverConfigs);
    ok('minSpan5Circle span', d.minSpan5Circle && d.minSpan5Circle.minSpan5 === minOverConfigs);
  } else {
    ok('verdict NO_CONFIG', d.verdict === 'NO_CONFIG');
    ok('minSpan5OverCircles > s', d.minSpan5OverCircles !== null && d.minSpan5OverCircles > s, String(d.minSpan5OverCircles));
    ok('minSpan5Circle span', d.minSpan5Circle && d.minSpan5Circle.minSpan5 === d.minSpan5OverCircles);
  }
  console.log(JSON.stringify({ q0, s, checks, fails, configs: d.configs.length, verdict: d.verdict, minSpan5OverCircles: d.minSpan5OverCircles, minImplied: d.configs.length ? minOverConfigs + 1 : null }));
  console.log('VERIFY_MERGED_Q180 ' + (fails.length === 0 ? 'OK' : 'BAD') + ' checks=' + checks + ' bad=' + fails.length);
  if (fails.length) { for (const f of fails.slice(0, 20)) console.log('  FAIL ' + f); process.exit(1); }
}
main();
