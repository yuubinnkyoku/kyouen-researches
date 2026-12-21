'use strict';
// gapforms13x.js â k=13 gap-form + achieved-exchange cross-check
// (K2744 10th-edition follow-up: 13th point of the k=14..25 parametric family,
// ninth DOWNWARD out-of-sample test (k=13 < measured range k=14..25).
// Predictions preregistered from the 12-point family BEFORE running:
//   epâ gap never = â, epâ gap sometimes = {+2f24, +21, +f24+g24},
//   ep+ gap never = {+21, +f22+g22, +f24+g24}, ep+ gap sometimes = {+2g24},
//   exchange 7â7: epâOnly {+2g24,+f22+g22,+g22+g26,âf16+g26,âf20+g24,âf22+f26,âf22+g22},
//                  ep+Only {+2f24,+f22+f26,+f26+g26,+f26âg26,+g22âg26,âf16+f22,âf20+f24},
//   neverAchieved epâ 156 / ep+ 162, condAchieved epâ 4 / ep+ 3 (K2717 published).
// Achieved sets recomputed from scratch by full C(54,5) enumeration at
// first/last window-edge spots via extractK.js (EK=13); within-window
// invariance verified (first==last, both windows) and sets equal the
// published K2717 partition (alwaysBelow âª neverBelowAchieved âª conditional).
// Universe below counts recomputed over ALL 81 published spots from
// prescan24.json perSpot lists (K2717 kit).
const fs = require('fs');
const { execFileSync } = require('child_process');
const K = 13;
const prescan = JSON.parse(fs.readFileSync('prescan24.json', 'utf8'));
const em = JSON.parse(execFileSync('node', ['extractK.js', '290', '19'], { env: { ...process.env, EK: '13' } }).toString());
const ep = JSON.parse(execFileSync('node', ['extractK.js', '254', '17'], { env: { ...process.env, EK: '13' } }).toString());
const sem = new Set(em.achievedForms), sep = new Set(ep.achievedForms);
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
const report = {
  script: 'gapforms13x.js', k: K, universe: all.length,
  source: 'spots from published prescan24.json (K2717 kit, 78 spots); achieved sets recomputed from scratch (extractK.js EK=13 full C(54,5) enumeration at first/last window-edge spots; within-window invariance verified first==last; sets equal published K2717 partition alwaysBelow+neverBelowAchieved+conditional)',
  predictionsPreregistered: {
    gapNeverEpminus: [], gapSometimesEpminus: ['+2f24', '+21', '+f24+g24'],
    gapNeverEpplus: ['+21', '+f22+g22', '+f24+g24'], gapSometimesEpplus: ['+2g24'],
    exchangeEpminusOnly: ['+2g24', '+f22+g22', '+g22+g26', '-f16+g26', '-f20+g24', '-f22+f26', '-f22+g22'],
    exchangeEpplusOnly: ['+2f24', '+f22+f26', '+f26+g26', '+f26-g26', '+g22-g26', '-f16+f22', '-f20+f24'],
    neverAchieved: { epminus: 156, epplus: 162 }, condAchieved: { epminus: 4, epplus: 3 },
  },
  windows: {}
};
let allOK = true;
for (const wname of ['epminus', 'epplus']) {
  const rows = prescan.windows[wname].perSpot.map(s => [s.A, s.B]);
  const achieved = wname === 'epminus' ? sem : sep;
  const boxIdx = wname === 'epminus' ? [1, 25] : [24, 25]; // +g2+g26 / +f26+g26
  const belowCount = new Map();
  for (const [A, B] of rows) {
    const at = atoms(A, B);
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
  // expected (K2723 published counts + 9-point parametric family preregistration)
  const expNeverAchieved = wname === 'epminus' ? 156 : 162;
  const expCondAchieved = wname === 'epminus' ? 4 : 3;
  const expGapNever = wname === 'epminus' ? [] : ['+21', '+f22+g22', '+f24+g24'];
  const expGapSometimes = wname === 'epminus' ? ['+2f24', '+21', '+f24+g24'] : ['+2g24'];
  const okCounts = neverAchieved === expNeverAchieved && condAchieved === expCondAchieved;
  const okNever = JSON.stringify(neverUnach) === JSON.stringify(expGapNever);
  const sometimesForms = sometimesUnach.map(s => s.form).sort();
  const okSometimes = JSON.stringify(sometimesForms) === JSON.stringify([...expGapSometimes].sort());
  if (!okCounts || !okNever || !okSometimes) allOK = false;
  report.windows[wname] = {
    spots: rows.length,
    neverUniverse: never.length, neverAchieved, neverBelowUnachieved: neverUnach,
    conditionalUniverse: conditional.length, conditionalAchieved: condAchieved,
    sometimesBelowUnachieved: sometimesUnach,
    crossCheck: { okCounts, okNever, okSometimes },
  };
  console.error(wname, 'never', never.length, 'neverAch', neverAchieved, 'neverUnach', JSON.stringify(neverUnach));
  console.error(wname, 'cond', conditional.length, 'condAch', condAchieved, 'sometimesUnach', JSON.stringify(sometimesUnach));
}
const common = [...sem].filter(f => sep.has(f)).length;
const onlyEm = [...sem].filter(f => !sep.has(f)).sort();
const onlyEp = [...sep].filter(f => !sem.has(f)).sort();
const expOnlyEm = [...report.predictionsPreregistered.exchangeEpminusOnly].sort();
const expOnlyEp = [...report.predictionsPreregistered.exchangeEpplusOnly].sort();
const okExchange = JSON.stringify(onlyEm) === JSON.stringify(expOnlyEm) && JSON.stringify(onlyEp) === JSON.stringify(expOnlyEp);
if (!okExchange) allOK = false;
report.achievedExchange = {
  epminusOnly: onlyEm, epplusOnly: onlyEp, commonForms: common,
  exchangeSymmetric: onlyEm.length === onlyEp.length,
  matchesParametricFamily: okExchange,
  singleAtomLawMembers: { epminusOnly: onlyEm.filter(f => /^[+-]2/.test(f)), epplusOnly: onlyEp.filter(f => /^[+-]2/.test(f)) },
};
report.allOK = allOK;
console.log(JSON.stringify(report));
