#!/usr/bin/env node
// conic-verify.js — CLASS-CONIC oracle vs published Gaussian method, h<=HMAX.
// For every pre-ladder candidate (famBand, published generator):
//   1. Gaussian inClass set: repRoster + goodPairsFromRoster + o === ±kx mod 2h
//      (published method, ksmall-lib.js).
//   2. Conic point set: classPointsConic.
//   3. Assert the two SETS of (o,y) are equal (not just counts).
//   4. Assert standard elements at c=0,1,k match (A1,y1),(A2,y2),(|A3|,y3).
//   5. Cross-check the failure list against the published survey999.json
//      (h,t,b,ic) when HMAX=999.
//   6. famBand vs rawBand candidate-set equivalence (structural filters vs
//      explicit pipeline) for h <= HMAX.
'use strict';
const { repRoster, goodPairsFromRoster } = require('./ksmall-lib.js');
const { famBand, rawBand, classPointsConic, standardAndAssert } = require('./conic-class.js');

const HMAX = Number(process.argv[2] || 999);
const SURVEY = process.argv[3] || null;
const fs = require('fs');

const stats = { HMAX, cand: 0, setMismatch: 0, stdMismatch: 0, assertViol: {},
  famRawMismatch: 0, icDist: {}, fails: [], ms: 0 };
const t0 = Date.now();

for (let h = 3; h <= HMAX; h += 4) {
  // (6) structural-filter equivalence
  const fb = famBand(h).map(c => c.F + ':' + c.t + ':' + c.b).sort();
  const rb = rawBand(h).map(c => c.F + ':' + c.t + ':' + c.b).sort();
  if (fb.join(',') !== rb.join(',')) {
    stats.famRawMismatch++;
    console.error('famBand/rawBand mismatch h=' + h);
  }
  for (const cand of famBand(h)) {
    stats.cand++;
    const { t, b } = cand;
    const q0 = 2 * h;
    const A1 = BigInt(t) * BigInt(b) + BigInt(h * h);
    const kx = Number(A1 % BigInt(q0));
    // (1) Gaussian inClass (published method)
    const roster = repRoster(h, t, b);
    const pairs = goodPairsFromRoster(roster, h);
    const inClass = pairs.filter(([o]) => {
      const r = Number(o % BigInt(q0));
      return r === kx || r === (q0 - kx) % q0;
    });
    const gaussSet = new Set(inClass.map(([o, y]) => o.toString() + '/' + y.toString()));
    // (2) conic points
    const { pts } = classPointsConic(h, t, b);
    const conicSet = new Set(pts.map(p => p.o.toString() + '/' + p.y));
    // (3) set equality
    let eq = gaussSet.size === conicSet.size;
    if (eq) for (const k2 of gaussSet) if (!conicSet.has(k2)) eq = false;
    if (!eq) {
      stats.setMismatch++;
      console.error('SET MISMATCH h=' + h + ' F=' + cand.F + ' gauss=' + [...gaussSet] + ' conic=' + [...conicSet]);
    }
    // (4) standard elements
    const sa = standardAndAssert(h, t, b);
    if (sa.viol) { stats.assertViol[sa.viol] = (stats.assertViol[sa.viol] || 0) + 1; console.error('ASSERT viol ' + sa.viol + ' h=' + h + ' F=' + cand.F); continue; }
    const byC = new Map(pts.map(p => [p.c, p]));
    let stdOK = true;
    for (const s of sa.std) {
      const p = byC.get(s.c);
      if (!p || p.o !== s.o || p.y !== s.y) stdOK = false;
    }
    if (pts.length !== 3 && stdOK) { /* excess: standard 3 still present */ }
    if (!stdOK) {
      stats.stdMismatch++;
      console.error('STD MISMATCH h=' + h + ' F=' + cand.F + ' pts=' + JSON.stringify(pts.map(p => [p.c, p.o.toString(), p.y])) + ' std=' + JSON.stringify(sa.std.map(s => [s.c, s.o.toString(), s.y])));
    }
    const ic = pts.length;
    stats.icDist[ic] = (stats.icDist[ic] || 0) + 1;
    if (ic !== 3) stats.fails.push({ h, F: cand.F, t, b, ic, pts: pts.map(p => ({ c: p.c, y: p.y, o: p.o.toString(), ray: p.ray })) });
  }
}
stats.ms = Date.now() - t0;

// (5) cross-check vs published survey999.json
if (SURVEY && fs.existsSync(SURVEY)) {
  const pub = JSON.parse(fs.readFileSync(SURVEY, 'utf8'));
  const pubFails = pub.failures.map(f => f.h + ':' + f.t + ':' + f.b + ':' + f.ic).sort();
  const myFails = stats.fails.map(f => f.h + ':' + f.t + ':' + f.b + ':' + f.ic).sort();
  stats.surveyCand = pub.cand;
  stats.surveyFailMatch = pubFails.join(',') === myFails.join(',');
  stats.surveyWit = pub.wit;
  stats.myWit = stats.cand - stats.fails.length;
  if (!stats.surveyFailMatch) {
    const pf = new Set(pubFails), mf = new Set(myFails);
    stats.onlyPub = [...pf].filter(x => !mf.has(x));
    stats.onlyMine = [...mf].filter(x => !pf.has(x));
  }
}
console.log(JSON.stringify(stats, null, 1));
