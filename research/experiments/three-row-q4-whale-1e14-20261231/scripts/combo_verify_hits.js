const { verifySpanNumber } = require('./combo_verify_big.js');
for (const s of [73279847655963, 85310712035064, 90965930234367]) {
  const r = verifySpanNumber(s, { verbose: true });
  console.log(`  -> mult=${r.mult} D=${r.D} S=${r.S} combos=${r.combos} hits=${r.hits.length} selfConj=${r.selfConj} : ${r.hits.length === r.mult ? 'PASS' : 'FAIL'}`);
}
