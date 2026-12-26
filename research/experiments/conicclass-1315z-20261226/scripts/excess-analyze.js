#!/usr/bin/env node
// excess-analyze.js — ray-excess structure analysis over the conic census outputs.
// Reads census chunk JSONs, combines, and produces:
//   - global inClass distribution, failure counts by h-decade
//   - excess points (c not in {0,1,k=h+1}): c-position stats (c, c-1, c-k,
//     negative c, ray split, c vs c*=A1/(2h^2))
//   - cross-candidate standard-element sharing: is an excess (o,y) of candidate F
//     equal to a standard element (A1',y1')/(A2',y2')/(|A3'|,y3') of another
//     candidate F' at the same h?
//   - multiplicity of excess c values overall (K3452 unres-2 data)
// Usage: node excess-analyze.js OUT.json chunk1.json chunk2.json ...
'use strict';
const fs = require('fs');
const { famBand } = require('./conic-class.js');

const OUT = process.argv[2];
const chunks = process.argv.slice(3).map(p => JSON.parse(fs.readFileSync(p, 'utf8')));

const all = { HMIN: Infinity, HMAX: 0, bands: 0, cand: 0, wit: 0, fail: 0, failIcDist: {}, failures: [] };
for (const c of chunks) {
  all.HMIN = Math.min(all.HMIN, c.HMIN); all.HMAX = Math.max(all.HMAX, c.HMAX);
  all.bands += c.bands; all.cand += c.cand; all.wit += c.wit; all.fail += c.fail;
  for (const [k, v] of Object.entries(c.failIcDist)) all.failIcDist[k] = (all.failIcDist[k] || 0) + v;
  all.failures.push(...c.failures);
}

// ---- excess point extraction -------------------------------------------------
const excess = []; // {h, F, t, b, ic, c, y, o, ray, k, cStarStr}
let stdAtC = { 0: 0, 1: 0 };  // excess at c=0/1 impossible but count anyway
for (const f of all.failures) {
  const k = f.h + 1;
  for (const p of f.pts) {
    if (p.c === 0 || p.c === 1 || p.c === k) { stdAtC[p.c]++; continue; }
    excess.push({ h: f.h, F: f.F, t: f.t, b: f.b, ic: f.ic, ...p, k });
  }
}

// c-position stats
const cDist = {};          // raw c value -> count
const cMinusK = {};         // c - k -> count
const cMinus1 = {};         // c - 1 -> count
let negC = 0, posC = 0, rayPlus = 0, rayMinus = 0;
let cLtK = 0, cGtK = 0, cEqKstar = 0;
let belowCstar = 0, aboveCstar = 0; // c < c* (+ray) vs c > c* (-ray); ray field already tells
for (const e of excess) {
  cDist[e.c] = (cDist[e.c] || 0) + 1;
  cMinusK[e.c - e.k] = (cMinusK[e.c - e.k] || 0) + 1;
  cMinus1[e.c - 1] = (cMinus1[e.c - 1] || 0) + 1;
  if (e.c < 0) negC++; else posC++;
  if (e.ray === '+') rayPlus++; else rayMinus++;
  if (e.c < e.k) cLtK++; else if (e.c > e.k) cGtK++;
}

// ---- cross-candidate standard sharing ----------------------------------------
// for each h with failures: standard elements of ALL candidates at h; check
// whether each excess (o,y) coincides with a standard element of another cand.
const failHs = [...new Set(all.failures.map(f => f.h))];
let shared = 0, sharedDetails = [];
let sharedOonly = 0; // o matches a standard o' of another candidate (y differs)
const stdMap = new Map(); // h -> Map "o/y" -> F
for (const h of failHs) {
  const m = new Map();
  for (const cand of famBand(h)) {
    const { t, b } = cand;
    const k = h + 1;
    const y1 = (b - t) / 2, y2 = (t + b) / 2, y3 = k * h - y2;
    const A1 = BigInt(t) * BigInt(b) + BigInt(h * h);
    const A2 = BigInt(t) * BigInt(b) - BigInt(h * h);
    const A3 = A1 - 2n * BigInt(k) * BigInt(h * h);
    for (const [o, y] of [[A1, y1], [A2, y2], [-A3, y3]]) {
      const key = o.toString() + '/' + y;
      if (!m.has(key)) m.set(key, cand.F);
    }
  }
  stdMap.set(h, m);
}
for (const e of excess) {
  const m = stdMap.get(e.h);
  const key = e.o + '/' + e.y;
  if (m.has(key) && m.get(key) !== e.F) { shared++; sharedDetails.push({ h: e.h, F: e.F, o: e.o, y: e.y, otherF: m.get(key) }); }
  else if (m.has(key) && m.get(key) === e.F) { shared++; sharedDetails.push({ h: e.h, F: e.F, o: e.o, y: e.y, otherF: 'SAME' }); }
}
// o-only sharing
for (const e of excess) {
  const m = stdMap.get(e.h);
  for (const [key, F] of m) {
    const [o, y] = key.split('/');
    if (o === e.o && F !== e.F) { sharedOonly++; break; }
  }
}

// ---- failure count by h-decade ----------------------------------------------
const byDecade = {};
for (const f of all.failures) {
  const d = Math.floor(f.h / 10000) * 10000;
  byDecade[d] = (byDecade[d] || 0) + 1;
}

// ---- h factorization of failure bands vs all bands ---------------------------
// is failure correlated with h being prime / semiprime / having many factors?
const res = {
  total: { HMIN: all.HMIN, HMAX: all.HMAX, bands: all.bands, cand: all.cand, wit: all.wit, fail: all.fail, failIcDist: all.failIcDist },
  excessCount: excess.length,
  stdAtC, negC, posC, rayPlus, rayMinus, cLtK, cGtK,
  cDist, cMinusK, cMinus1,
  byDecade,
  crossCandShared: shared, crossCandSharedOonly: sharedOonly,
  sharedDetailsSample: sharedDetails.slice(0, 20),
  failHsCount: failHs.length,
};
fs.writeFileSync(OUT, JSON.stringify(res, null, 1) + '\n');
console.error(JSON.stringify({ excess: excess.length, rayPlus, rayMinus, negC, shared, sharedOonly, cDist, cMinusK }, null, 1));
