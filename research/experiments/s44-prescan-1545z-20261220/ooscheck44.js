'use strict';
// ooscheck44.js — K2741 (WITNESS-ABOVE) out-of-sample check on the k=23 data.
// The 1805z battery (ooscheck/pincheck) covered published prescan kits
// k=7..25 EXCEPT k=23 (kit did not exist). This script closes that gap:
//   (1) no single-atom form (±1·atom, ±2·atom) appears in belowForms at any
//       spot (never-below, K2741);
//   (2) the never-below achieved single-atom forms are exactly the K2736
//       witness lists: ep- {+2g_2r : r=1..k-1} U {+2f_2k} (G-pattern),
//       ep+ {+2g_2r : r=1..k-2} U {+2f_2k-2, +2f_2k} (F-pattern), n = k.
const fs = require('fs');
const K = 23;
const pre = JSON.parse(fs.readFileSync('outputs/prescan44.json', 'utf8'));
const singleAtom = f => /^[+-][12]?(f\d+|g\d+|1)$/.test(f);
function expectedWitness(win) {
  const list = [];
  const gMax = win === 'epminus' ? K - 1 : K - 2;
  for (let r = 1; r <= gMax; r++) list.push('+2g' + (2 * r));
  list.push('+2f' + (2 * K));
  if (win === 'epplus') list.push('+2f' + (2 * K - 2));
  return list.sort();
}
const out = { script: 'ooscheck44.js', k: K, windows: {}, allOK: true };
let spots = 0, viol = 0;
for (const wname of ['epminus', 'epplus']) {
  const w = pre.windows[wname];
  let wViol = 0;
  for (const p of w.perSpot) {
    spots++;
    for (const f of p.belowForms) if (singleAtom(f)) { wViol++; console.error('VIOL', wname, p.A + '/' + p.B, f); }
  }
  const witness = w.neverBelowAchieved.filter(f => singleAtom(f) && f.startsWith('+'));
  const exp = expectedWitness(wname);
  const exact = witness.length === exp.length && witness.every((x, i) => x === exp[i]);
  if (wViol > 0 || !exact) out.allOK = false;
  viol += wViol;
  out.windows[wname] = {
    spots: w.perSpot.length, singleAtomBelowViolations: wViol,
    neverBelowSingleAtomForms: witness.length, expectedWitnessForms: exp.length,
    witnessListExact: exact,
  };
}
out.totalSpots = spots; out.totalViolations = viol;
console.log(JSON.stringify(out));
