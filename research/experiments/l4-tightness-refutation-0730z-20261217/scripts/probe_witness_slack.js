#!/usr/bin/env node
// probe_witness_slack.js — 2026-12-17 0730z session (high-speed lane s11).
// Slack of the classes of the 49 published witnesses (odd q0=3..99):
// the ncut5-optimal classes. Tests the OPTIMAL-class form of the -8 lemma
// (ndiagMin <= 2n-8 for classes with ncut5 = first(q0)), which is the
// class-level statement that would give first(2q0) <= first(q0)-3.
// Note: 0530z counted 444 classes because it included non-final candidate
// witness M's; the final witness table has 392 classes.
'use strict';
const fs = require('fs');
const V = require('./verify_doubling.js');

function main() {
  const wt = JSON.parse(fs.readFileSync(__dirname + '/../data/witness-table.json', 'utf8'));
  let classes = 0, minSlack = Infinity, minInfo = null;
  const hist = {};
  const perQ = [];
  for (const w of wt.witnesses) {
    if (w.q0 % 2 === 0) continue;
    let qMin = Infinity, qMinInfo = null, qClasses = 0;
    for (const c of V.classesOf(w.witnessM, w.q0)) {
      if (c.pts.length < 5) continue;
      classes++; qClasses++;
      const n = V.ncut5(c.pts), d = V.ndiagMin(c.pts), s = 2 * n - 4 - d;
      hist[s] = (hist[s] || 0) + 1;
      if (s < minSlack) { minSlack = s; minInfo = { q0: w.q0, M: w.witnessM, w0: c.w0, size: c.pts.length, n, d, s }; }
      if (s < qMin) { qMin = s; qMinInfo = { M: w.witnessM, w0: c.w0, n, d, s }; }
    }
    perQ.push({ q0: w.q0, first: w.first, witnessM: w.witnessM, classes: qClasses, minSlack: qMin, minSlackClass: qMinInfo });
  }
  const out = { witnesses: perQ.length, classes, minSlack, minInfo, hist, perQ };
  fs.writeFileSync(__dirname + '/../outputs/witness-slack.json', JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ witnesses: perQ.length, classes, minSlack, minInfo, hist }));
}
main();
