// merge_and_verify.js — merge chunk outputs into the master family list and run
// the verification battery (F1-F5 + determinism support + relaxed crosscheck).
// usage: node merge_and_verify.js merged.json chunkA.json chunkB.json ... groundtruth.txt [relaxed.json]
'use strict';
const fs = require('fs');
const [outPath, ...rest] = process.argv.slice(2);
const chunkPaths = rest.filter(p => p.endsWith('.json'));
const gtPath = rest.find(p => p.endsWith('.txt'));
const relaxedPath = rest.find(p => p.includes('relaxed'));
const map = new Map();
for (const p of chunkPaths) {
  for (const f of JSON.parse(fs.readFileSync(p, 'utf8'))) {
    const k = f.R + ',' + f.b;
    if (map.has(k)) { const o = map.get(k); if (JSON.stringify(o) !== JSON.stringify(f)) console.log('DUP-DIFF', k); }
    else map.set(k, f);
  }
}
const fam = [...map.values()].sort((x, y) => (x.R < y.R ? -1 : x.R > y.R ? 1 : x.b - y.b));
fs.writeFileSync(outPath, JSON.stringify(fam));
function countAt(occ, m) {
  const S = 2 * (m - 1), n = occ.length; let c = 0;
  for (let s = 0; s <= S; s++) {
    let N = 0; const sp = s & 1;
    for (let i = 0; i < n; i++) {
      const tt = occ[i];
      if ((tt & 1) === sp) { if (tt <= s) N++; if (tt <= S - s) N++; }
    }
    if (N === 7) c++;
  }
  return c;
}
const formula = (f, m) => (m < f.m0 ? 0 : 2 * Math.min(f.w, m - f.m0 + 1));
const M = 98049;
const inRange = fam.filter(f => f.m0 <= M);
const report = { merged: fam.length, inRange: inRange.length, checks: {} };
let f1bad = [];
for (const f of fam) { if (f.tie) continue; for (const [m, c] of Object.entries(f.formulaCounts)) if (c !== formula(f, +m)) f1bad.push([f.R, f.b, m]); }
report.checks.F1_formulaAtRecordedPoints = { bad: f1bad.length };
const spotMs = [20000, 50000, 98049];
let f2bad = [], directTot = {}, formulaTot = {};
for (const m of spotMs) { directTot[m] = 0; formulaTot[m] = 0; }
for (const f of inRange) for (const m of spotMs) {
  if (m < f.m0) { if (formula(f, m) !== 0) f2bad.push([f.R, f.b, m, 'formula>0']); continue; }
  const c = countAt(f.occ, m);
  directTot[m] += c; formulaTot[m] += formula(f, m);
  if (c !== formula(f, m)) f2bad.push([f.R, f.b, m, c, formula(f, m)]);
}
report.checks.F2_spotCountsVsFormula = { bad: f2bad.length, examples: f2bad.slice(0, 3) };
report.checks.F3_totals = {};
for (const m of spotMs) report.checks.F3_totals[m] = { direct: directTot[m], formula: formulaTot[m], match: directTot[m] === formulaTot[m] };
report.NT = {};
for (const m of spotMs) report.NT[m] = { nontangent: directTot[m], tangent: 2 * (m - 10), total7point: directTot[m] + 2 * (m - 10) };
const gtMap = new Map(fs.readFileSync(gtPath, 'utf8').trim().split('\n').map(l => { const g = l.split(','); return [g[0] + ',' + g[1], parseInt(g[2])]; }));
const old = fam.filter(f => f.firstM <= 12500);
report.checks.F4_old96 = { ok: old.length === 96 && old.every(f => gtMap.get(f.R + ',' + f.b) === f.firstM) && [...gtMap].every(([k]) => old.some(f => f.R + ',' + f.b === k)), count: old.length };
let reduced = 0;
for (const f of inRange) { if (f.m0 === 12694) continue; reduced += formula(f, 20000); }
report.checks.F5_negativeControl = { NT20000_reducedFormula: reduced, NT20000_direct: directTot[20000], detects: reduced !== directTot[20000] };
if (relaxedPath) {
  const rel = JSON.parse(fs.readFileSync(relaxedPath, 'utf8'));
  const mine = new Set(inRange.map(f => f.R + ',' + f.b));
  const relIn = rel.filter(f => f.m0 <= 12500 || (f.firstM && f.firstM <= 12500));
  const relKeys = new Set(rel.filter(f => f.firstM !== null && f.firstM <= 25000).map(f => f.R + ',' + f.b));
  const fastKeys = new Set(fam.filter(f => f.firstM !== null && f.firstM <= 25000 && f.tstar <= 25000).map(f => f.R + ',' + f.b));
  const missing = [...relKeys].filter(k => !mine.has(k));
  const extra = [...fastKeys].filter(k => !relKeys.has(k));
  report.checks.F6_relaxedCrosscheck = {
    relaxedFamilies: rel.length, relaxedInRange: relKeys.size, fastInRange: fastKeys.size,
    missingInFast: missing, extraInFast: extra,
    occMatch: rel.filter(f => fastKeys.has(f.R + ',' + f.b)).every(f => {
      const g = fam.find(x => x.R === f.R && x.b === f.b);
      return g && JSON.stringify(g.occ) === JSON.stringify(f.occ);
    }),
  };
}
const nw = fam.filter(f => f.firstM > 12500);
report.newSummary = {
  newPlacements: nw.length,
  newInRangePlacements: inRange.filter(f => f.firstM > 12500).length,
  newRClasses: [...new Set(nw.map(f => f.R))].length,
  beyondRangeRClasses: [...new Set(fam.filter(f => f.m0 > M).map(f => f.R))],
};
console.log(JSON.stringify(report, null, 1));
