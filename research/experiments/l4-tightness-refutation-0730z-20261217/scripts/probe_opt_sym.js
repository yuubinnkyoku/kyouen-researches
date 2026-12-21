#!/usr/bin/env node
// probe_opt_sym.js — 2026-12-17 0730z session (high-speed lane s11), batch 2.
// Symmetry cross-tab of the OPTIMAL classes: all classes of the 49 witness
// M's (odd q0=3..99). Result: 264/392 asymmetric (min slack 14), 128
// symmetric (c: 54, d: 54, a: 10, b: 10; min slack 4 at q0=3, M=325).
// Supports the K2569 route to "optimal class => slack >= 4": both branches
// (asymmetric => slack >= 6 conjecture; symmetric optimal => slack >= 4)
// hold with margin on all witness data.
'use strict';
const fs = require('fs');
const V = require('./verify_doubling.js');

function symTypes(w0, q0) {
  const t = [];
  if (((w0[0] + w0[1]) % q0 + q0) % q0 === 0) t.push('a');
  if (((w0[0] - w0[1]) % q0 + q0) % q0 === 0) t.push('b');
  if (w0[0] % q0 === 0) t.push('c');
  if (w0[1] % q0 === 0) t.push('d');
  return t;
}

function main() {
  const wt = JSON.parse(fs.readFileSync(__dirname + '/../data/witness-table.json', 'utf8'));
  let classes = 0;
  const symCount = {};
  let asymMin = Infinity, asymMinInfo = null;
  let symMin = Infinity, symMinInfo = null;
  const perQ = [];
  for (const w of wt.witnesses) {
    if (w.q0 % 2 === 0) continue;
    let qAsymMin = Infinity;
    for (const c of V.classesOf(w.witnessM, w.q0)) {
      if (c.pts.length < 5) continue;
      classes++;
      const n = V.ncut5(c.pts), d = V.ndiagMin(c.pts), s = 2 * n - 4 - d;
      const t = symTypes(c.w0, w.q0);
      const key = t.join('') || 'none';
      symCount[key] = (symCount[key] || 0) + 1;
      if (!t.length) {
        if (s < asymMin) { asymMin = s; asymMinInfo = { q0: w.q0, M: w.witnessM, w0: c.w0, n, d, s }; }
        if (s < qAsymMin) qAsymMin = s;
      } else if (s < symMin) {
        symMin = s; symMinInfo = { q0: w.q0, M: w.witnessM, w0: c.w0, sym: key, n, d, s };
      }
    }
    perQ.push({ q0: w.q0, witnessM: w.witnessM, asymMinSlack: qAsymMin === Infinity ? null : qAsymMin });
  }
  const out = { witnesses: perQ.length, classes, symCount, asymMin, asymMinInfo, symMin, symMinInfo, perQ };
  fs.writeFileSync(__dirname + '/../outputs/opt-sym.json', JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ classes, symCount, asymMin, asymMinInfo, symMin, symMinInfo }));
}
main();
