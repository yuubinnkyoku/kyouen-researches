#!/usr/bin/env node
// probe_smallscan.js — 2026-12-17 0730z session (high-speed lane s11).
// Corpus-attribution check for the K2563 "minimum slack 4" claim.
//
// The published 0530z probe_l4.js analyzed ONLY (a) the 49 witness classes
// and (b) the small scan (odd q0=3..25, odd M<=20000, 1,124 classes).
// The wide scan (probe_hardcase.js, 125,888 classes) checked L4 violations
// only and never computed the slack minimum. This probe recomputes the
// small-scan slack minimum to confirm the claim holds on THAT corpus
// (it does: min slack 4 at q0=3, M=325) while the wide scan (probe_diaggap.js)
// reaches min slack 0 at M=883745 — outside the small scan range.
'use strict';
const V = require('./verify_doubling.js');

function main() {
  let classes = 0, minSlack = Infinity, minInfo = null;
  const slackHist = {};
  for (let q0 = 3; q0 <= 25; q0 += 2) for (let M = 5; M <= 20000; M += 2) {
    if (M % 4 === 3) continue;
    for (const c of V.classesOf(M, q0)) {
      if (c.pts.length < 5) continue;
      classes++;
      const n = V.ncut5(c.pts), d = V.ndiagMin(c.pts), s = 2 * n - 4 - d;
      slackHist[s] = (slackHist[s] || 0) + 1;
      if (s < minSlack) { minSlack = s; minInfo = { q0, M, w0: c.w0, size: c.pts.length, n, d, s }; }
    }
  }
  const out = { corpus: 'odd q0=3..25, odd M<=20000, M%4!=3', classes, minSlack, minInfo, slackHist };
  require('fs').writeFileSync(__dirname + '/../outputs/smallscan.json', JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ classes, minSlack, minInfo }));
}
main();
