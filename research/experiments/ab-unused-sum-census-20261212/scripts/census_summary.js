#!/usr/bin/env node
// census_summary.js — machine-readable summary of the FORCE-U census state.
// Scans w_<a>_<b>_<m>_u<val>.json files, emits one line per (box, u):
//   { a,b,m,u, found, seed, nodes, timeout, complete } where complete means
//   the search finished without timeout (found=false + complete=true = proven
//   UNSAT for that u by exhaustion of the fixed engine's search space).
// Also emits the box-level expected u list (parity-valid values) so misses
// can be distinguished from not-yet-attempted values.
'use strict';
const fs = require('fs');
const path = require('path');
const dir = process.argv[2] || '/home/user/kyouen_fastlane/census';
const boxes = [
  { a: 2, b: 2, m: 8 }, { a: 2, b: 3, m: 11 }, { a: 2, b: 4, m: 14 },
  { a: 2, b: 5, m: 17 }, { a: 2, b: 6, m: 20 }, { a: 3, b: 4, m: 20 }, { a: 4, b: 4, m: 26 },
];
const rows = [];
for (const bx of boxes) {
  const W = 2 * bx.m - 3;
  const ab = bx.a * bx.b;
  const uParity = ((W * (W + 1) / 2) % 2);
  const expected = [];
  for (let u = 1; u <= W; u++) if (u % 2 === uParity) expected.push(u);
  for (const u of expected) {
    const f = path.join(dir, 'w_' + bx.a + '_' + bx.b + '_' + bx.m + '_u' + u + '.json');
    if (!fs.existsSync(f)) { rows.push({ ...bx, u, status: 'not-attempted' }); continue; }
    const r = JSON.parse(fs.readFileSync(f, 'utf8'));
    rows.push({
      ...bx, u, found: r.found, seed: r.seed, nodes: r.nodes, ms: r.ms,
      timeout: r.timeout, forcedU: r.forcedU,
      status: r.found ? 'found' : (r.timeout ? 'timeout-nonproven' : 'complete-unsat'),
    });
  }
}
for (const r of rows) console.log(JSON.stringify(r));
