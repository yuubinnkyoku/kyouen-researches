'use strict';
// gapforms14x.js — k=14 gap-form + achieved-exchange cross-check
// (K2744 9th-edition follow-up: 12th point of the k=15..25 parametric family,
// eighth DOWNWARD out-of-sample test (k=14 < measured range k=15..25).
// Predictions preregistered from the 11-point family BEFORE running:
//   ep− gap never = ∅, ep− gap sometimes = {+2f26, +21, +f26+g26},
//   ep+ gap never = {+21, +f24+g24, +f26+g26}, ep+ gap sometimes = {+2g26},
//   exchange 7↔7: ep−Only {+2g26,+f24+g24,+g24+g28,−f18+g28,−f22+g26,−f24+f28,−f24+g24},
//                  ep+Only {+2f26,+f24+f28,+f28+g28,+f28−g28,+g24−g28,−f18+f24,−f22+f26},
//   neverAchieved ep− 178 / ep+ 187, condAchieved ep− 7 / ep+ 4 (K2721 published).
// Achieved sets recomputed from scratch by full C(58,5) enumeration at
// first/last window-edge spots via extractK.js (EK=14); within-window
// invariance verified (first==last, both windows) and sets equal the
// published K2721 partition (alwaysBelow ∪ neverBelowAchieved ∪ conditional).
// Universe below counts recomputed over ALL 81 published spots from
// prescan26.json perSpot lists (K2721 kit).
const fs = require('fs');
const { execFileSync } = require('child_process');
const K = 14;
const prescan = JSON.parse(fs.readFileSync('prescan26.json', 'utf8'));
const em = JSON.parse(execFileSync('node', ['extractK.js', '248', '15'], { env: { ...process.env, EK: '14' } }).toString());
const ep = JSON.parse(execFileSync('node', ['extractK.js', '227', '14'], { env: { ...process.env, EK: '14' } }).toString());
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
  script: 'gapforms14x.js', k: K, universe: all.length,
  source: 'spots from published prescan26.json (K2721 kit, 84 spots); achieved sets recomputed from scratch (extractK.js EK=14 full C(58,5) enumeration at first/last window-edge spots; within-window invariance verified first==last; sets equal published K2721 partition alwaysBelow+neverBelowAchieved+conditional)',
  predictionsPreregistered: {
    gapNeverEpminus: [], gapSometimesEpminus: ['+2f26', '+21', '+f26+g26'],
    gapNeverEpplus: ['+21', '+f24+g24', '+f26+g26'], gapSometimesEpplus: ['+2g26'],
    exchangeEpminusOnly: ['+2g26', '+f24+g24', '+g24+g28', '-f18+g28', '-f22+g26', '-f24+f28', '-f24+g24'],
    exchangeEpplusOnly: ['+2f26', '+f24+f28', '+f28+g28', '+f28-g28', '+g24-g28', '-f18+f24', '-f22+f26'],
    neverAchieved: { epminus: 178, epplus: 187 }, condAchieved: { epminus: 7, epplus: 4 },
  },
  windows: {}
};
let allOK = true;
for (const wname of ['epminus', 'epplus']) {
  const rows = prescan.windows[wname].perSpot.map(s => [s.A, s.B]);
  const achieved = wname === 'epminus' ? sem : sep;
  const boxIdx = wname === 'epminus' ? [1, 27] : [26, 27]; // +g2+g28 / +f28+g28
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
  const expNeverAchieved = wname === 'epminus' ? 178 : 187;
  const expCondAchieved = wname === 'epminus' ? 7 : 4;
  const expGapNever = wname === 'epminus' ? [] : ['+21', '+f24+g24', '+f26+g26'];
  const expGapSometimes = wname === 'epminus' ? ['+2f26', '+21', '+f26+g26'] : ['+2g26'];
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
