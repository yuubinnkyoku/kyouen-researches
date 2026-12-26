#!/usr/bin/env node
// richness-floor.js — RICHNESS-FLOOR verification (Family A, j=1, h === 3 mod 4).
//
// THEOREM (hand proof in the K item): every good pair (o,y) injects into a
// distinct conjugation class of the Gaussian roster of M=(t^2+h^2)(b^2+h^2),
// hence  2*inClass <= R(M) := prod_{p===1 mod 4, p^e || M} (e+1).
// With Y3-AUTO (K3466, inClass >= 3 always):  R >= 6 for every candidate;
// failure (ic >= 4) => R >= 8;  R = 6 => witness.
//
// This script verifies those claims by full enumeration and additionally
// records: r1/r2 (R-factors of t^2+h^2 / b^2+h^2), g = gcd of the two,
// filter-full cases (2*ic === R), and the exact R distribution.
// Usage: node richness-floor.js HMIN HMAX OUT.json
'use strict';
const { famBand, classPointsConic } = require('./conic-class.js');
const { factorBig, gcdBig } = require('./lib-extra.js');
const fs = require('fs');

const HMIN = Number(process.argv[2] || 3);
const HMAX = Number(process.argv[3]);
const OUT = process.argv[4];
if (!HMAX || !OUT) { console.error('usage: node richness-floor.js HMIN HMAX OUT.json'); process.exit(1); }

function rFactor(fac) { // prod (e+1) over p === 1 mod 4
  let r = 1;
  for (const [p, e] of fac) if (Number(p % 4n) === 1) r *= (e + 1);
  return r;
}

const stats = {
  HMIN, HMAX, bands: 0, cand: 0, wit: 0, fail: 0,
  viol: {},                 // theorem violations (must stay empty)
  minR: null, minRcase: null,
  minRfail: null, minRfailCase: null,
  rEq: { 6: 0, 8: 0, 10: 0, 12: 0, 14: 0, 16: 0 }, // small-R counts (witness/fail split below)
  smallR: [],               // all candidates with R <= 32 (full records)
  filterFull: [],           // candidates with 2*ic === R
  failRecords: [],          // all failures with R data
  rHistWit: {}, rHistFail: {},
  gcdDist: { g1: 0, gSplit: 0, gInert: 0 }, // gcd(t^2+h^2, b^2+h^2) profile
  ms: 0,
};
const t0 = Date.now();

for (let h = HMIN; h <= HMAX; h += 4) {
  const cands = famBand(h);
  if (!cands.length) continue;
  stats.bands++;
  for (const cand of cands) {
    stats.cand++;
    const { t, b } = cand;
    const ic = classPointsConic(h, t, b).pts.length;
    const th2 = BigInt(t) * BigInt(t) + BigInt(h * h);
    const bh2 = BigInt(b) * BigInt(b) + BigInt(h * h);
    const fa = factorBig(th2), fb = factorBig(bh2);
    const r1 = rFactor(fa), r2 = rFactor(fb);
    const fall = new Map();
    for (const [p, e] of fa) fall.set(p, (fall.get(p) || 0) + e);
    for (const [p, e] of fb) fall.set(p, (fall.get(p) || 0) + e);
    let R = 1;
    for (const [p, e] of fall) if (Number(p % 4n) === 1) R *= (e + 1);
    const g = gcdBig(th2, bh2);
    let gSplit = 0, gInert = 0;
    if (g > 1n) {
      const fg = factorBig(g);
      for (const [p] of fg) Number(p % 4n) === 1 ? gSplit++ : gInert++;
    }
    if (g === 1n) stats.gcdDist.g1++;
    else if (gSplit > 0) stats.gcdDist.gSplit++;
    else stats.gcdDist.gInert++;

    // theorem checks
    const v = [];
    if (R < 2 * ic) v.push('R<2ic');
    if (R < 6) v.push('R<6');
    if (ic !== 3 && R < 8) v.push('failR<8');
    if (ic < 3) v.push('ic<3');
    if (v.length) stats.viol[v.join('+')] = (stats.viol[v.join('+')] || 0) + 1;

    const rec = { h, F: cand.F, t, b, ic, R, r1, r2, g: g.toString() };
    if (ic === 3) { stats.wit++; stats.rHistWit[R] = (stats.rHistWit[R] || 0) + 1; }
    else {
      stats.fail++; stats.rHistFail[R] = (stats.rHistFail[R] || 0) + 1;
      stats.failRecords.push(rec);
      if (stats.minRfail === null || R < stats.minRfail) { stats.minRfail = R; stats.minRfailCase = rec; }
    }
    if (stats.minR === null || R < stats.minR) { stats.minR = R; stats.minRcase = rec; }
    if (R <= 32) stats.smallR.push(rec);
    if (R === 6 || R === 8 || R === 10 || R === 12 || R === 14 || R === 16) stats.rEq[R]++;
    if (2 * ic === R) stats.filterFull.push(rec);
  }
  if ((h - HMIN) % 400 === 0) console.error('h=' + h + ' cand=' + stats.cand + ' fail=' + stats.fail + ' minR=' + stats.minR);
}
stats.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(stats, null, 1) + '\n');
console.error(JSON.stringify({ HMIN, HMAX, cand: stats.cand, wit: stats.wit, fail: stats.fail, viol: stats.viol, minR: stats.minR, minRfail: stats.minRfail, filterFull: stats.filterFull.length, ms: stats.ms }));
