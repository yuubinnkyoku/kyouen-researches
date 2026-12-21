'use strict';
// xcheck2703.js — s=12 certify vs K2703 (S12-EP--FORMSCAN) set-level cross-check (fast lane s11, 0730z)
// Verifies that the certify classification of the 93 achieved forms (ep− window) is
// set-consistent with the independent K2703 formscan classification of the full
// 480-form universe, and that the certify 1e-15 crossing brackets refine the
// K2703 1e-12 brackets.
// Requires: outputs_certify12_stage1.json, outputs_certify_rank12.json (this kit),
//           form scan output form scan12m.json (s12-epminus-formscan kit) —
//           pass its path as argv[2] (default: form scan12m.json in cwd).
const fs = require('fs');
function main() {
  const readIn = (f) => fs.readFileSync(fs.existsSync('outputs/' + f) ? 'outputs/' + f : f, 'utf8');
  const fsm = JSON.parse(fs.readFileSync(process.argv[2] || 'formscan12m_output.json', 'utf8'));
  const s1 = JSON.parse(readIn('outputs_certify12_stage1.json'));
  const s2 = JSON.parse(readIn('outputs_certify_rank12.json'));
  const cls = fsm.classification;
  const alwaysU = new Set(cls.alwaysBelow);
  const condU = new Set(cls.conditionals.map(c => c.name));
  const A = new Set(s1.windows.epminus.achievedList);
  const Alw = new Set(s2.windows.epminus.alwaysBelow);
  const Cd = new Set(s2.windows.epminus.conditionals.map(c => c.form));
  const box = '+g2+g14';
  const checks = {};
  const chk = (name, cond) => { checks[name] = cond; };
  chk('always40_subset_universeAlways424', [...Alw].every(f => alwaysU.has(f)));
  chk('cond2_subset_universeCond5', [...Cd].every(f => condU.has(f)));
  const aIA = [...A].filter(f => alwaysU.has(f));
  chk('A93_cap_always_is_myAlways40', aIA.length === 40 && aIA.every(f => Alw.has(f)));
  const aIC = [...A].filter(f => condU.has(f));
  chk('A93_cap_cond_is_myCond2', aIC.length === 2 && aIC.every(f => Cd.has(f)));
  const rest = [...A].filter(f => !alwaysU.has(f) && !condU.has(f) && f !== box);
  // rest = my never-below (50); universe never = 50; same predicate ⟹ set equality by containment+cardinality
  chk('A93_minus_alwaysCondBox_is_50_eq_universeNever', rest.length === 50 && cls.neverBelowCount === 50);
  chk('universe_totals_480', alwaysU.size + cls.neverBelowCount + condU.size + 1 === 480);
  chk('box_not_in_always_not_in_cond', !alwaysU.has(box) && !condU.has(box));
  chk('m24div_never_g10pg14_in_A93_never', A.has('+g10+g14') && !Alw.has('+g10+g14') && !Cd.has('+g10+g14'));
  // bracket refinement: my 1e-15 bracket ⊆ their 1e-12 bracket (their belowSubs[0][0] is the
  // upper end of a 1e-12-scale bracket whose lower end is belowSubs[0][0]-3..2; we check
  // ceil(mine_hi/1000) <= theirs_upper and floor(mine_lo/1000) >= theirs_upper - 4)
  const brackets = [];
  for (const c of s2.windows.epminus.conditionals) {
    const theirs = cls.conditionals.find(x => x.name === c.form);
    const mLo = BigInt(c.crossings15[0][0]), mHi = BigInt(c.crossings15[0][1]); // cross*10^15
    const tHi = BigInt(theirs.belowSubs[0][0]); // cross*10^12 upper end (K2703 1e-12 bracket)
    const lo12 = mLo / 1000n, hi12 = mHi / 1000n; // my bracket at 1e-12 scale (floor)
    const inside = hi12 <= tHi && lo12 >= tHi - 4n; // their bracket is (tHi-3..4, tHi] at 1e-12
    brackets.push({ form: c.form, mine15: c.crossings15[0], theirs12Upper: theirs.belowSubs[0][0], inside });
    chk('bracket_refines_' + c.form.replace(/[^a-z0-9]/gi, '_'), inside);
  }
  const allOK = Object.values(checks).every(Boolean);
  console.log(JSON.stringify({
    generated: new Date().toISOString(), script: 'xcheck2703.js',
    universe: { always: alwaysU.size, never: cls.neverBelowCount, cond: condU.size, box: 1, total: 480 },
    certify: { achieved: A.size, always: Alw.size, cond: Cd.size, never: rest.length, box },
    checks, brackets, allOK,
  }));
}
main();
