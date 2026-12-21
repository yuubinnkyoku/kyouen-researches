// genfast3_driver.js — audit driver: count circles produced by the VERBATIM published
// genfast3.js (chord-pair abstract census) for w=4, q=7 at the clip-onset and
// K1182-closure widths. Compares against the K1722 corrected catalog formula
// C_t(m-3) + clip 4*min(5,m-68) + full 2(m-73)_+  (fam3 out of range here).
// Usage: SEVEN_SCRIPTS=<dir with verbatim sat.js+sat2.js> node genfast3_driver.js <path-to-published-genfast3.js>
'use strict';
const genPath = process.argv[2] || '../../four-row-q7-stabilization-closure-20261121/scripts/genfast3.js';
const { fastCensus3 } = require(genPath);
const EXPECT = {69:70,73:90,80:111,85:126,86:129,87:132,88:135}; // K1722 corrected catalog (circles >= 7)
const out = [];
for (const m of [69,73,80,85,86,87,88]) {
  const { curves } = fastCensus3(4, m, 7);
  const circ = curves.filter(c => c.type === 'circle');
  const seven = circ.filter(c => c.pts.length === 7).length;
  const eight = circ.filter(c => c.pts.length === 8).length;
  out.push({ w:4, m, q:7, lines: curves.length - circ.length, circles_ge7: circ.length,
    sevenPt: seven, eightPt: eight, expectedCatalog: EXPECT[m], match: circ.length === EXPECT[m] });
}
console.log(JSON.stringify(out, null, 1));