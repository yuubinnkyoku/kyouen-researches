#!/usr/bin/env node
'use strict';
// subcase_counts.js — one-process-per-build subcase counter for the heavier
// projection contexts (0145z lane). proj_consts.js derives subcase counts for
// n=66/65 inside one process; N64 (all k) and N63 k4 need ~2.5GB heap each and
// are therefore run one build per process:
//
//   node --max-old-space-size=2560 subcase_counts.js 64 4
//   node --max-old-space-size=2560 subcase_counts.js 64 3
//   node --max-old-space-size=2560 subcase_counts.js 64 2
//   node --max-old-space-size=2560 subcase_counts.js 63 4
//
// Prints one JSON object {n, k, live, vacuous, nAssigns, ms} to stdout.
// N63 k3/k2 and N62 exceed this environment's memory (silent OOM-kill).
const fs = require('fs');
const path = require('path');
const n = Number(process.argv[2]);
const k = Number(process.argv[3]);
if (!n || !k) { console.error('usage: subcase_counts.js <n> <k>'); process.exit(2); }
const src = fs.readFileSync(path.join(__dirname, 'n67_precompute.js'), 'utf8')
  .replace(/main67\(\);\s*$/, '\nmodule.exports = { ctxN, subcaseContextsN };\n');
const modPath = '/tmp/n67sub_' + process.pid + '.js';
fs.writeFileSync(modPath, src);
const M = require(modPath);
fs.unlinkSync(modPath);
const ctx = M.ctxN('PROJ' + n);
const t = Date.now();
const { live, vacuous } = M.subcaseContextsN(ctx, k);
console.log(JSON.stringify({
  n, k, live: live.length, vacuous: vacuous.length,
  nAssigns: live.reduce((a, s) => a + s.nAssigns, 0), ms: Date.now() - t
}));
