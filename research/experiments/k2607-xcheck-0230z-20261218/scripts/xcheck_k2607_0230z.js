#!/usr/bin/env node
// xcheck_k2607_0230z.js — third-party independent verification of the K2607
// publication (first(137)=258 / first(151)=280, kit first-odd-137-151-0015z).
// Written by the 0230z long-lane session with NO shared code with
// config_enum_chunk.js / merge_chunks.js / verify_configs.py:
// each published config is re-derived from scratch by a direct scan of the
// circle equation |q0*P - g|^2 = M over the full [-s,s]^2 box, and minSpan5 is
// recomputed by brute force over all C(n,5) subsets.
'use strict';
const fs = require('fs');

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }

// direct full-plane-in-box scan of the circle |q0*P - g|^2 = M
function scanPoints(q0, g, s) {
  const [gx, gy] = g;
  const M = gx * gx + gy * gy;
  const pts = [];
  for (let x = -s; x <= s; x++) {
    // (q0*x - gx)^2 + (q0*y - gy)^2 = M  ->  y quadratic
    const ax = q0 * x - gx;
    const c = ax * ax + gy * gy - M; // (q0*y)^2 - 2*q0*gy*y + c = 0
    const b = -2 * q0 * gy;
    const A = q0 * q0;
    // solve A*y^2 + b*y + c = 0
    const disc = b * b - 4 * A * c;
    if (disc < 0) continue;
    const r = Math.sqrt(disc);
    if (Math.round(r) * Math.round(r) !== disc) continue;
    const rr = Math.round(r);
    for (const num of [(-b + rr), (-b - rr)]) {
      if (num % (2 * A) !== 0) continue;
      const y = num / (2 * A);
      if (y < -s || y > s) continue;
      if (!pts.some(p => p[0] === x && p[1] === y)) pts.push([x, y]);
    }
  }
  pts.sort((p, r) => p[0] - r[0] || p[1] - r[1]);
  return pts;
}

// brute-force min span over all 5-subsets (lexicographic combination walk)
function bruteMinSpan5(pts) {
  const n = pts.length;
  if (n < 5) return null;
  let best = null;
  const idx = [0, 1, 2, 3, 4];
  for (;;) {
    let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
    for (const k of idx) {
      const p = pts[k];
      if (p[0] < minx) minx = p[0];
      if (p[0] > maxx) maxx = p[0];
      if (p[1] < miny) miny = p[1];
      if (p[1] > maxy) maxy = p[1];
    }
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

function eq(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

function xcheckMain(path) {
  const d = JSON.parse(fs.readFileSync(path, 'utf8'));
  const q0 = d.q0, s = d.s;
  const res = { path, q0, s, checks: 0, fails: [] };
  const ok = (name, cond, info) => { res.checks++; if (!cond) res.fails.push(name + (info ? ' [' + info + ']' : '')); };
  ok('coverageOK', d.coverageOK === true);
  ok('uvFails=0', d.uvOnCircleFails === 0);
  ok('dupConflicts=0', d.dupConflicts === 0);
  // ranges tile [1..s]
  const rs = d.ranges.slice().sort((a, b) => a[0] - b[0]);
  let expect = 1, tile = true;
  for (const [lo, hi] of rs) { if (lo !== expect) { tile = false; break; } expect = hi + 1; }
  ok('ranges tile [1..s]', tile && expect === s + 1);
  // configs
  let minOverConfigs = null;
  let cfg = 0;
  for (const c of d.configs) {
    cfg++;
    const M = c.g[0] * c.g[0] + c.g[1] * c.g[1];
    ok('M=g·g', M === c.M, 'g=' + c.g);
    const rx = ((c.g[0] % q0) + q0) % q0, ry = ((c.g[1] % q0) + q0) % q0;
    ok('denomExact', gcd(gcd(rx, ry), q0) === 1, 'g=' + c.g);
    const pts = scanPoints(q0, c.g, s);
    ok('point set matches', eq(pts, c.points.slice().sort((p, r) => p[0] - r[0] || p[1] - r[1])), 'g=' + c.g);
    ok('nPoints', pts.length === c.nPoints, 'g=' + c.g);
    const ms = bruteMinSpan5(pts);
    ok('minSpan5 brute', ms === c.minSpan5, 'g=' + c.g + ' ' + ms + ' vs ' + c.minSpan5);
    // published subset must be a 5-subset of points with span == minSpan5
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
  ok('configsFound == configs.length', d.configsFound === cfg, d.configsFound + ' vs ' + cfg);
  // minSpan5OverCircles: any circle with smaller minSpan5 would be a config
  // (minSpan5 <= s), so min over published configs == global min, given the
  // enumeration's circle set. Cross-check the published global value.
  ok('minSpan5OverCircles == min over configs', d.minSpan5OverCircles === minOverConfigs,
    d.minSpan5OverCircles + ' vs ' + minOverConfigs);
  res.minOverConfigs = minOverConfigs;
  res.firstImplied = minOverConfigs === null ? null : minOverConfigs + 1;
  res.configs = cfg;
  return res;
}

function xcheckBracket(path, expectedMin) {
  const d = JSON.parse(fs.readFileSync(path, 'utf8'));
  const res = { path, q0: d.q0, s: d.s, checks: 0, fails: [] };
  const ok = (name, cond, info) => { res.checks++; if (!cond) res.fails.push(name + (info ? ' [' + info + ']' : '')); };
  ok('coverageOK', d.coverageOK === true);
  ok('NO_CONFIG', d.verdict === 'NO_CONFIG');
  ok('configs=0', d.configsFound === 0 && d.configs.length === 0);
  ok('bracket s == min-1', d.s === expectedMin - 1, d.s + ' vs ' + (expectedMin - 1));
  // minSpan5OverCircles of the bracket run must still report the main-run min
  // (circles with >=5 points exist, just none with span <= s)
  ok('bracket minSpan5 == main min', d.minSpan5OverCircles === expectedMin,
    d.minSpan5OverCircles + ' vs ' + expectedMin);
  return res;
}

const out = [];
const m137 = xcheckMain(process.argv[2] || 'merged-o137m.json');
const m151 = xcheckMain(process.argv[3] || 'merged-o151m.json');
out.push(m137, m151);
if (process.argv[4] && process.argv[5]) {
  out.push(xcheckBracket(process.argv[4], m137.minOverConfigs));
  out.push(xcheckBracket(process.argv[5], m151.minOverConfigs));
}
for (const r of out) {
  console.log(JSON.stringify(r));
}
const allChecks = out.reduce((a, r) => a + r.checks, 0);
const allFails = out.flatMap(r => r.fails);
console.log('XCHECK_K2607_0230Z ' + (allFails.length === 0 ? 'OK' : 'BAD') + ' checks=' + allChecks + ' bad=' + allFails.length);
if (allFails.length) { for (const f of allFails.slice(0, 20)) console.log('  FAIL ' + f); process.exit(1); }
