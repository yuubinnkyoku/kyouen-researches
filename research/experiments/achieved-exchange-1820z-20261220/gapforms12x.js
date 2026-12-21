'use strict';
// gapforms12x.js â k=12 gap-form + achieved-exchange cross-check
// (K2744 11th-edition follow-up: 14th point of the k=13..25 parametric family,
// tenth DOWNWARD out-of-sample test (k=12 < measured range k=13..25).
// Predictions preregistered from the 13-point family BEFORE running:
//   epâ gap never = â, epâ gap sometimes = {+2f22, +21, +f22+g22},
//   ep+ gap never = {+21, +f20+g20, +f22+g22}, ep+ gap sometimes = {+2g22},
//   exchange 7â7: epâOnly {+2g22,+f20+g20,+g20+g24,âf14+g24,âf18+g22,âf20+f24,âf20+g20},
//                  ep+Only {+2f22,+f20+f24,+f24+g24,+f24âg24,+g20âg24,âf14+f20,âf18+f22},
//   neverAchieved epâ 136 / ep+ 142, condAchieved epâ 4 / ep+ 1 (K2716 published).
// Achieved sets recomputed from scratch by full C(50,5) enumeration at
// first/last window-edge spots via extractK.js (EK=12); within-window
// invariance verified (first==last, both windows) and sets equal the
// published K2716 partition (alwaysBelow âª neverBelowAchieved âª conditional).
// Universe below counts recomputed over ALL 81 published spots from
// prescan22.json perSpot lists (K2716 kit).
const fs = require('fs');
const { execFileSync } = require('child_process');
const K = 12;
const prescan = JSON.parse(fs.readFileSync('prescan22.json', 'utf8'));
const em = JSON.parse(execFileSync('node', ['extractK.js', '14', '1'], { env: { ...process.env, EK: '12' } }).toString());
const ep = JSON.parse(execFileSync('node', ['extractK.js', '41', '3'], { env: { ...process.env, EK: '12' } }).toString());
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
  script: 'gapforms12x.js', k: K, universe: all.length,
  source: 'spots from published prescan22.json (K2716 kit, 81 spots); achieved sets recomputed from scratch (extractK.js EK=12 full C(50,5) enumeration at first/last window-edge spots; within-window invariance verified first==last; sets equal published K2716 partition alwaysBelow+neverBelowAchieved+conditional)',
  predictionsPreregistered: {
    gapNeverEpminus: [], gapSometimesEpminus: ['+2f22', '+21', '+f22+g22'],
    gapNeverEpplus: ['+21', '+f20+g20', '+f22+g22'], gapSometimesEpplus: ['+2g22'],
    exchangeEpminusOnly: ['+2g22', '+f20+g20', '+g20+g24', '-f14+g24', '-f18+g22', '-f20+f24', '-f20+g20'],
    exchangeEpplusOnly: ['+2f22', '+f20+f24', '+f24+g24', '+f24-g24', '+g20-g24', '-f14+f20', '-f18+f22'],
    neverAchieved: { epminus: 136, epplus: 142 }, condAchieved: { epminus: 4, epplus: 1 },
  },
  windows: {}
};
let allOK = true;
for (const wname of ['epminus', 'epplus']) {
  const rows = prescan.windows[wname].perSpot.map(s => [s.A, s.B]);
  const achieved = wname === 'epminus' ? sem : sep;
  const boxIdx = wname === 'epminus' ? [1, 23] : [22, 23]; // +g2+g24 / +f24+g24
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
  // expected (K2716 published counts + 13-point parametric family preregistration)
  const expNeverAchieved = wname === 'epminus' ? 136 : 142;
  const expCondAchieved = wname === 'epminus' ? 4 : 1;
  const expGapNever = wname === 'epminus' ? [] : ['+21', '+f20+g20', '+f22+g22'];
  const expGapSometimes = wname === 'epminus' ? ['+2f22', '+21', '+f22+g22'] : ['+2g22'];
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
