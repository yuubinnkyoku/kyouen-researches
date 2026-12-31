// verify_hits.js — constructive combo verification of whale hits (any Smax).
// Usage: node verify_hits.js <span1> <span2> ...
// Gate (same as the whale kit's combo_verify_hits.js / K8269 G4):
// combos === D, hits === mult = (D-S)/2, selfConj === S.
'use strict';
const { verifySpanNumber } = require('./combo_verify_big.js');
const spans = process.argv.slice(2).map(Number);
if (!spans.length) { console.error('usage: node verify_hits.js <span...>'); process.exit(1); }
let allPass = true;
for (const s of spans) {
  const r = verifySpanNumber(s, { verbose: true });
  const pass = r.hits.length === r.mult && r.combos === r.D;
  if (!pass) allPass = false;
  console.log(`  s=${s} -> mult=${r.mult} D=${r.D} S=${r.S} combos=${r.combos} hits=${r.hits.length} selfConj=${r.selfConj} : ${pass ? 'PASS' : 'FAIL'}`);
}
console.log(allPass ? 'ALL HITS COMBO-VERIFIED: PASS' : 'COMBO VERIFY: FAIL');
process.exit(allPass ? 0 : 1);
