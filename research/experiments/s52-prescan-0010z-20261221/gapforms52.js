'use strict';
// gapforms52.js — universe forms never-below (value >= pin at every spot) but
// never achieved, and sometimes-below-but-never-achieved, per window.
// ('1' atom named correctly — gapforms50b.js lineage; explains atlas neverU/condU
// vs prescan achieved never/conditional count gaps: k=26 ep+ 599-596=3 expected,
// condU 5 vs condA 4 difference expected = 1, per the 1815z claim predictions.)
const fs = require('fs');
const K = 26;
const pre = JSON.parse(fs.readFileSync('outputs/prescan52.json', 'utf8'));
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const vals = [];
  for (let r = 1; r <= K; r++) {
    const z = [BigInt(A), BigInt(B)]; let x = 1n, y = 0n;
    for (let i = 0; i < 2 * r; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; }
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    vals.push(np * (y - x)); vals.push(np * (y + x));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  vals.push(nk);
  return vals;
}
function atomName(i) { return i === 2 * K ? '1' : (i % 2 === 0 ? 'f' : 'g') + (2 * (Math.floor(i / 2) + 1)); }
const all = [];
for (let i = 0; i <= 2 * K; i++) for (const c of [1, 2, -1, -2]) all.push({ name: (c === 1 ? '+' : c === -1 ? '-' : (c > 0 ? '+' : '') + c) + atomName(i), terms: [[i, c]] });
for (let i = 0; i <= 2 * K; i++) for (let j = i + 1; j <= 2 * K; j++) for (const [c1, c2] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) all.push({ name: (c1 > 0 ? '+' : '-') + atomName(i) + (c2 > 0 ? '+' : '-') + atomName(j), terms: [[i, c1], [j, c2]] });
const out = { script: 'gapforms52.js', k: K, universe: all.length, windows: {} };
for (const wname of ['epminus', 'epplus']) {
  const w = pre.windows[wname];
  const achieved = new Set([...w.alwaysBelow, ...w.neverBelowAchieved, ...w.conditionalCandidates.map(c => c.form)]);
  const boxIdx = wname === 'epminus' ? [1, 51] : [50, 51];
  const belowCount = new Map();
  for (const s of w.perSpot) {
    const v = atoms(s.A, s.B);
    const pin = v[boxIdx[0]] + v[boxIdx[1]];
    for (const f of all) {
      let val = 0n; for (const [i, c] of f.terms) val += v[i] * BigInt(c);
      if (val < pin) belowCount.set(f.name, (belowCount.get(f.name) || 0) + 1);
    }
  }
  const neverBelowUnach = [], sometimesBelowUnach = [];
  let neverTotal = 0, alwaysTotal = 0;
  for (const f of all) {
    const c = belowCount.get(f.name) || 0;
    if (c === 0) { neverTotal++; if (!achieved.has(f.name)) neverBelowUnach.push(f.name); }
    else if (c === w.perSpot.length) alwaysTotal++;
    else if (!achieved.has(f.name)) sometimesBelowUnach.push(f.name);
  }
  out.windows[wname] = {
    spots: w.perSpot.length, achievedForms: achieved.size,
    universeAlways: alwaysTotal, universeNever: neverTotal,
    neverBelowUnachieved: neverBelowUnach,
    sometimesBelowUnachieved: sometimesBelowUnach,
  };
  console.error(wname, 'neverTotal', neverTotal, 'alwaysTotal', alwaysTotal,
    'neverBelowUnach', neverBelowUnach.length, JSON.stringify(neverBelowUnach),
    'sometimesBelowUnach', sometimesBelowUnach.length, JSON.stringify(sometimesBelowUnach));
}
console.log(JSON.stringify(out));
