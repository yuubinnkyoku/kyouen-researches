#!/usr/bin/env node
// merge slice summaries of the 1e7 sweep into a final aggregate
'use strict';
const fs = require('fs');
const path = require('path');
const dir = process.argv[2];
const files = fs.readdirSync(dir).filter(f => f.startsWith('summary-') && f.endsWith('.json')).sort();
const agg = {
  classes: 0, w2: 0, w0: 0, failure: 0,
  failWmod8: [0, 0, 0, 0, 0, 0, 0, 0],
  gap8w2: 0, gapLess8w2: 0, gapLe2w2: 0,
  starViolations: 0, nm4: 0,
  k1: 0, k1Mismatch: 0,
  collW2: 0, collW0: 0,
  nmHist: {}, posHist: {},
  gapMod8w2: [0, 0, 0, 0, 0, 0, 0, 0],
  rHist: {},
  minGapW2: null, minNmW2: null, minGapW0: null,
  slices: [],
};
const recs = {
  violations: [], gap8: [], nm4: [], w0small: [], fail: [],
  k1mismatch: [], starV: [], collExamples: [], nearmiss: [],
};
for (const f of files) {
  const s = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
  const a = s.agg;
  agg.slices.push({ mStart: s.mStart, mEnd: s.mEnd, classes: a.classes, w2: a.w2, failure: a.failure, minGapW2: a.minGapW2, minNmW2: a.minNmW2 });
  for (const k of ['classes', 'w2', 'w0', 'failure', 'gap8w2', 'gapLess8w2', 'gapLe2w2', 'starViolations', 'nm4', 'k1', 'k1Mismatch', 'collW2', 'collW0'])
    agg[k] += a[k] || 0;
  for (let i = 0; i < 8; i++) { agg.failWmod8[i] += a.failWmod8[i]; agg.gapMod8w2[i] += a.gapMod8w2[i]; }
  for (const [k, v] of Object.entries(a.nmHist || {})) agg.nmHist[k] = (agg.nmHist[k] || 0) + v;
  for (const [k, v] of Object.entries(a.posHist || {})) agg.posHist[k] = (agg.posHist[k] || 0) + v;
  for (const [k, v] of Object.entries(a.rHist || {})) agg.rHist[k] = (agg.rHist[k] || 0) + v;
  if (a.minGapW2 !== null && (agg.minGapW2 === null || a.minGapW2 < agg.minGapW2)) agg.minGapW2 = a.minGapW2;
  if (a.minNmW2 !== null && (agg.minNmW2 === null || a.minNmW2 < agg.minNmW2)) agg.minNmW2 = a.minNmW2;
  if (a.minGapW0 !== null && (agg.minGapW0 === null || a.minGapW0 < agg.minGapW0)) agg.minGapW0 = a.minGapW0;
  for (const key of ['violations', 'gap8', 'nm4', 'w0small', 'k1mismatch', 'starV', 'collExamples'])
    for (const r of s.recs[key] || []) recs[key].push(r);
  for (const r of s.recs.nearmiss || []) recs.nearmiss.push(r);
}
recs.nearmiss.sort((x, y) => x.nm - y.nm || x.m - y.m);
recs.nearmiss = recs.nearmiss.slice(0, 2000);
recs.gap8.sort((x, y) => x.m - y.m);
recs.w0small.sort((x, y) => x.m - y.m);
// w0small: keep only gap<=16 and cap
recs.w0small = recs.w0small.filter(r => r.gap <= 16).slice(0, 400);
fs.writeFileSync(path.join(dir, 'merged-summary.json'), JSON.stringify({ agg, recs }, null, 1));
const a = agg;
console.log('classes', a.classes, 'w2', a.w2, 'w0', a.w0, 'failure', a.failure);
console.log('failWmod8', a.failWmod8);
console.log('minGapW2', a.minGapW2, 'minNmW2', a.minNmW2, 'minGapW0', a.minGapW0);
console.log('starViolations', a.starViolations, 'nm4', a.nm4, 'gapLess8w2', a.gapLess8w2, 'gapLe2w2', a.gapLe2w2, 'gap8w2', a.gap8w2);
console.log('k1', a.k1, 'k1Mismatch', a.k1Mismatch, 'collW2', a.collW2, 'collW0', a.collW0);
console.log('gap8 list:', JSON.stringify(recs.gap8));
console.log('violations:', JSON.stringify(recs.violations.map(r => ({ m: r.m, W: r.W, D: r.D, gap: r.gap }))));
console.log('starV:', JSON.stringify(recs.starV.map(r => r.m)));
console.log('nmHist small:', JSON.stringify(Object.fromEntries(Object.entries(a.nmHist).map(([k, v]) => [k, v]).sort((x, y) => x[0] - y[0]).slice(0, 10))));
console.log('posHist:', JSON.stringify(Object.fromEntries(Object.entries(a.posHist).sort((x, y) => x[0] - y[0]))));
console.log('gapMod8w2', a.gapMod8w2);
console.log('nearmiss top12:', JSON.stringify(recs.nearmiss.slice(0, 12)));
console.log('w0small(gap<=16) count kept:', recs.w0small.length, 'first:', JSON.stringify(recs.w0small.slice(0, 8)));
