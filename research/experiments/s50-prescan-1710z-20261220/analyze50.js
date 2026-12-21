'use strict';
// analyze50.js — extract window-level summary from outputs/prescan50.json for README/K-item
const fs = require('fs');
const pre = JSON.parse(fs.readFileSync(process.argv[2] || 'outputs/prescan50.json', 'utf8'));
for (const wname of ['epminus', 'epplus']) {
  const w = pre.windows[wname];
  console.log('=== ' + wname + ' ===');
  console.log('spots', w.spots, 'tRange', w.tRange, 'boxq0', w.boxq0);
  console.log('allOK-window invariants: distinct', JSON.stringify(w.achievedDistinctValues), 'q0count', JSON.stringify(w.q0countValues));
  console.log('always', w.alwaysBelow.length, 'conditional', w.conditionalCandidates.length, 'never', w.neverBelowAchieved.length);
  console.log('minCounts', JSON.stringify(w.minCounts), 'minForms', JSON.stringify(w.minForms), 'singleAchTotal', w.singleAtomAchievedTotal);
  for (const cd of w.conditionalCandidates) {
    console.log('  cond', cd.form, 'below', cd.below, 'above', cd.above, 'bracket', JSON.stringify(cd.bracket), 'mono', cd.monotoneBelow);
  }
  const ranks = w.rankByT.map(r => r.rank);
  // compress rank series
  const seq = []; let last = null, cnt = 0;
  for (const r of ranks) { if (r === last) cnt++; else { if (last !== null) seq.push(last + 'x' + cnt); last = r; cnt = 1; } }
  seq.push(last + 'x' + cnt);
  console.log('rankSeries', seq.join(' -> '));
  console.log('pin', w.perSpot.find(s => s.A === (wname === 'epminus' ? 307 : 395)).rank);
  console.log('predictionMatch', JSON.stringify(w.predictionMatch));
  console.log('observed', JSON.stringify(w.observed));
}
console.log('allOK', pre.allOK);
