#!/usr/bin/env node
// conic-census.js — CLASS-CONIC census (h === 3 mod 4, HMIN..HMAX).
// Extends the published LADDER-CLASS census (h<=9999, Gaussian method) with the
// factorization-free conic oracle. Per candidate:
//   - universal asserts (kdiv/mn/disc/y3closed/y3minus/order/A3-NEG) — all
//     proved universal; any violation is a discovery and is recorded.
//   - class size = number of integer points of the CLASS-CONIC ellipse.
//   - failures (classSize != 3) recorded with ALL points (c,y,o,ray).
// Usage: node conic-census.js HMIN HMAX OUT.json
'use strict';
const { famBand, classPointsConic, standardAndAssert } = require('./conic-class.js');
const fs = require('fs');

const HMIN = Number(process.argv[2] || 3);
const HMAX = Number(process.argv[3]);
const OUT = process.argv[4];
if (!HMAX || !OUT) { console.error('usage: node conic-census.js HMIN HMAX OUT.json'); process.exit(1); }

const stats = { HMIN, HMAX, bands: 0, cand: 0, wit: 0, fail: 0,
  assertViol: {}, witIcDist: {}, failIcDist: {}, failures: [], ms: 0 };
const t0 = Date.now();

for (let h = HMIN; h <= HMAX; h += 4) {
  const cands = famBand(h);
  if (!cands.length) continue;
  stats.bands++;
  for (const cand of cands) {
    stats.cand++;
    const { t, b } = cand;
    const sa = standardAndAssert(h, t, b);
    if (sa.viol) {
      stats.assertViol[sa.viol] = (stats.assertViol[sa.viol] || 0) + 1;
      console.error('ASSERT viol ' + sa.viol + ' h=' + h + ' F=' + cand.F);
      continue;
    }
    const { pts, A1 } = classPointsConic(h, t, b);
    const ic = pts.length;
    if (ic === 3) { stats.wit++; stats.witIcDist[3] = (stats.witIcDist[3] || 0) + 1; }
    else {
      stats.fail++;
      stats.failIcDist[ic] = (stats.failIcDist[ic] || 0) + 1;
      let v2F = 0, ff = Number(BigInt(cand.F));
      while (ff % 2 === 0) { v2F++; ff /= 2; }
      stats.failures.push({
        h, F: cand.F, t, b, ic,
        A1: A1.toString(),
        v2F,
        pts: pts.map(p => ({ c: p.c, y: p.y, o: p.o.toString(), ray: p.ray })),
      });
    }
  }
}
stats.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(stats, null, 1) + '\n');
console.error(JSON.stringify({ HMIN, HMAX, bands: stats.bands, cand: stats.cand, wit: stats.wit, fail: stats.fail, assertViol: stats.assertViol, failIcDist: stats.failIcDist, ms: stats.ms }));
