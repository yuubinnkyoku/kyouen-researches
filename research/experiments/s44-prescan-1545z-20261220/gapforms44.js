'use strict';
// gapforms44.js — identify the unachieved universe forms behind the
// atlas/prescan count gaps (K2740 result 10 lane, k=23 point):
//   neverBelowUnachieved    = (universe forms never below pin) \ (achieved)
//   sometimesBelowUnachieved = (universe conditional forms) \ (achieved)
// Also measures the cross-window achieved-set exchange (new at k=23):
// the achieved form set is invariant within each window but differs across
// windows by a symmetric m<->m exchange (7<->7 at k=23), which includes the
// K2736 single-atom law members (+2g44 ep- only / +2f44 ep+ only).
// Universe below counts are recomputed exactly (BigInt) over
// all window spots, independent of prescan44.js aggregation.
const fs = require('fs');
const K = 23;
const pre = JSON.parse(fs.readFileSync('outputs/prescan44.json', 'utf8'));
// achieved forms per window from the raw run-1 JSONL (MERGE JSON keeps counts only)
function loadSpots(file) {
  const rows = fs.readFileSync(file, 'utf8').split('\n').filter(Boolean).map(JSON.parse);
  const byKey = new Map();
  for (const r of rows) byKey.set(r.window + ':' + r.A + '/' + r.B, r); // last wins (MERGE semantics)
  return [...byKey.values()];
}
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const names = [], vals = [];
  for (let r = 1; r <= K; r++) {
    const z = [BigInt(A), BigInt(B)]; let x = 1n, y = 0n;
    for (let i = 0; i < 2 * r; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; }
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    names.push('f' + (2 * r)); vals.push(np * (y - x));
    names.push('g' + (2 * r)); vals.push(np * (y + x));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  names.push('1'); vals.push(nk);
  return { names, vals };
}
function atomName(i) { return i === 2 * K ? '1' : (i % 2 === 0 ? 'f' : 'g') + (2 * (Math.floor(i / 2) + 1)); }
const singles = [], pairs = [];
for (let i = 0; i <= 2 * K; i++) for (const c of [1, 2, -1, -2]) singles.push({ name: (c === 1 ? '+' : c === -1 ? '-' : (c > 0 ? '+' : '') + c) + atomName(i), terms: [[i, c]] });
for (let i = 0; i <= 2 * K; i++) for (let j = i + 1; j <= 2 * K; j++) for (const [c1, c2] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) pairs.push({ name: (c1 > 0 ? '+' : '-') + atomName(i) + (c2 > 0 ? '+' : '-') + atomName(j), terms: [[i, c1], [j, c2]] });
const all = singles.concat(pairs);
console.error('universe size:', all.length);
const report = { script: 'gapforms44.js', universe: all.length, windows: {} };
let allOK = true;
const spotsFiles = { epminus: loadSpots('outputs/run1-epminus.jsonl'), epplus: loadSpots('outputs/run1-epplus.jsonl') };
// achieved-form invariance checks (within window) + cross-window exchange
const inv = {};
const achievedSets = {};
for (const [w, rows] of Object.entries(spotsFiles)) {
  const sets = rows.map(r => r.achievedForms.join(','));
  const unique = new Set(sets);
  inv[w] = { spots: rows.length, invariantWithinWindow: unique.size === 1, achievedCount: rows[0].achievedForms.length };
  if (unique.size !== 1 || rows[0].achievedFormCount !== 1053) allOK = false;
  achievedSets[w] = new Set(rows[0].achievedForms);
}
const common = [...achievedSets.epminus].filter(f => achievedSets.epplus.has(f)).length;
const onlyEpminus = [...achievedSets.epminus].filter(f => !achievedSets.epplus.has(f)).sort();
const onlyEpplus = [...achievedSets.epplus].filter(f => !achievedSets.epminus.has(f)).sort();
report.achievedInvariance = {
  ...inv,
  crossWindow: {
    commonForms: common, onlyEpminus, onlyEpplus,
    exchangeSymmetric: onlyEpminus.length === onlyEpplus.length,
    singleAtomLawMembers: { epminusOnly: onlyEpminus.filter(f => /^[+-]2/.test(f)), epplusOnly: onlyEpplus.filter(f => /^[+-]2/.test(f)) },
  },
};
for (const wname of ['epminus', 'epplus']) {
  const rows = spotsFiles[wname];
  const achieved = new Set(rows[0].achievedForms);
  const boxIdx = wname === 'epminus' ? [1, 45] : [44, 45]; // +g2+g46 / +f46+g46
  const belowCount = new Map();
  for (const r of rows) {
    const at = atoms(r.A, r.B);
    const pin = at.vals[boxIdx[0]] + at.vals[boxIdx[1]];
    for (const f of all) {
      let v = 0n; for (const [i, c] of f.terms) v += at.vals[i] * BigInt(c);
      if (v < pin) belowCount.set(f.name, (belowCount.get(f.name) || 0) + 1);
    }
  }
  const never = [], conditional = [];
  for (const f of all) {
    const c = belowCount.get(f.name) || 0;
    if (c === 0) never.push(f.name);
    else if (c < rows.length) conditional.push({ form: f.name, below: c });
  }
  const neverUnach = never.filter(f => !achieved.has(f)).sort();
  const sometimesUnach = conditional.filter(c => !achieved.has(c.form)).map(c => ({ form: c.form, below: c.below, above: rows.length - c.below }));
  const neverAchieved = never.length - neverUnach.length;
  const condAchieved = conditional.length - sometimesUnach.length;
  // cross-check against prescan observed (achieved level)
  const obs = pre.windows[wname].observed;
  const ok = neverAchieved === obs.neverBelowAchieved && condAchieved === pre.windows[wname].observed.conditionalCount &&
    achieved.size === obs.achievedDistinct;
  if (!ok) allOK = false;
  report.windows[wname] = {
    spots: rows.length,
    neverUniverse: never.length, neverAchieved, neverBelowUnachieved: neverUnach,
    conditionalUniverse: conditional.length, conditionalAchieved: condAchieved,
    sometimesBelowUnachieved: sometimesUnach,
    prescanObserved: obs, crossCheckOK: ok,
  };
  console.error('=== ' + wname + ' ===');
  console.error('neverUniverse', never.length, 'neverAchieved', neverAchieved, 'neverBelowUnachieved', JSON.stringify(neverUnach));
  console.error('condUniverse', conditional.length, 'condAchieved', condAchieved, 'sometimesBelowUnachieved', JSON.stringify(sometimesUnach));
}
report.allOK = allOK;
console.log(JSON.stringify(report));
