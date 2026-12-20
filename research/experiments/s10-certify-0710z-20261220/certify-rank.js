'use strict';
// certify-rank.js — merge certify10.js achieved-set output with the K2697/K2698 formscan
// below-classification to emit the final universal rank formula (fast lane s11, 0710z task 6).
// Inputs: certifyout.json (certify10.js), formout_m1.json (ep- formscan = K2698 kit output),
// formscan10p.json (ep+ formscan = K2697 kit output).
const fs = require('fs');
const cert = JSON.parse(fs.readFileSync(process.argv[2] || 'certifyout.json', 'utf8'));
const fsm = JSON.parse(fs.readFileSync(process.argv[3] || 'formout_m1.json', 'utf8'));
const fsp = JSON.parse(fs.readFileSync(process.argv[4] || 'stage/s10epplus-formscan-0630z-20261220/outputs/formscan10p.json', 'utf8'));
function clsmap(d) { const m = {}; for (const f of d.forms) m[f.name] = { cls: f.cls, belowSubs: f.belowSubs }; return m; }
const CLS = { epminus: clsmap(fsm), epplus: clsmap(fsp) };
const COND = {
  epminus: [ // achieved conditional forms with 1e-15 crossing brackets (K2698), below iff t > cross
    { name: '+f10+1', lo: '6486054846776653', hi: '6486054846776654' },
    { name: '+g4+f8', lo: '6548211459234561', hi: '6548211459234562' },
    { name: '+g6+f8', lo: '6571333056963856', hi: '6571333056963857' },
  ],
  epplus: [ // below iff t > cross (-f2+g8) resp. t < cross (+2g10, NOT achieved)
    { name: '-f2+g8', lo: '6212146214304908', hi: '6212146214304909' },
  ],
};
const out = { generated: new Date().toISOString(), script: 'certify-rank.js', windows: {}, allOK: true };
for (const [wn, rec] of Object.entries(cert.windows)) {
  const cls = CLS[wn];
  const ach = rec.achievedList;
  const groups = { 'always-below': [], 'never-below': [], conditional: [], 'identical-to-box': [] };
  let unknown = [];
  for (const f of ach) {
    const c = cls[f];
    if (!c) unknown.push(f);
    else if (c.cls === 'always-below') groups['always-below'].push(f);
    else if (c.cls === 'never-below') groups['never-below'].push(f);
    else if (c.cls.startsWith('conditional')) groups.conditional.push(f);
    else if (c.cls === 'identical-to-box') groups['identical-to-box'].push(f);
    else unknown.push(f);
  }
  groups['always-below'].sort(); groups['never-below'].sort(); groups.conditional.sort();
  // conditional achieved forms must match COND[wn] (and only those)
  const condNames = groups.conditional;
  const expectedCond = COND[wn].map(c => c.name);
  const condMatch = condNames.length === expectedCond.length && condNames.every((f, i) => f === expectedCond[i]);
  const boxName = rec.boxName;
  const boxIdentical = groups['identical-to-box'].length === 1 && groups['identical-to-box'][0] === boxName;
  const total = ach.length;
  const ok = unknown.length === 0 && condMatch && boxIdentical && total === 67;
  const w = {
    achievedForms: total,
    alwaysBelow: groups['always-below'], alwaysBelowCount: groups['always-below'].length,
    conditionalAchieved: condNames, conditionalCrossings15: COND[wn],
    neverBelowCount: groups['never-below'].length,
    box: boxName, boxIdentical, boxSubsetCount: rec.boxSubsetCount,
    q0countConstant: rec.boxSubsetCount, // box not in any flip pair => constant (certify10)
    unknown,
    rankFormula: wn === 'epminus'
      ? 'rank(t) = 27 + #{c in {+f10+1,+g4+f8,+g6+f8} : t > cross_c} in {27,28,29,30}, every rational spot t in (cot(pi/20), cot(pi/21))'
      : 'rank(t) = 23 + [t > 6.2121462143049089...] in {23,24}, every rational spot t in (cot(pi/19), cot(pi/20))',
    condMatch, ok,
  };
  if (!ok) out.allOK = false;
  out.windows[wn] = w;
}
console.log(JSON.stringify(out));
