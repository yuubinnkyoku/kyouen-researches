#!/usr/bin/env node
// famacross.js — cross-check: every Family A (k = h+1) verified witness with h <= 120
// must appear in the published complete roster (K3432 mscan outputs; ROSTER-EXACT K3433).
// Usage: node famacross.js fama-2-200.json mscan-2-3.json mscan-4-60.json mscan-61-90.json mscan-91-120.json
'use strict';
const fs = require('fs');
const fama = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const roster = {};
for (const f of process.argv.slice(3)) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const band of d.perH) roster[band.h] = band.hits.map(w => w.t + '/' + w.b);
}
let checked = 0, missing = [];
const perBand = [];
for (const band of fama.bands) {
  if (band.h > 120 || !band.cands) continue;
  const want = band.candList;
  const got = roster[band.h] || [];
  for (const w of want) {
    checked++;
    if (!got.includes(w)) missing.push({ h: band.h, tb: w });
  }
  perBand.push({ h: band.h, famaCands: want.length, rosterN: got.length, allInRoster: want.every(w => got.includes(w)) });
}
console.log(JSON.stringify({ mode: 'famacross', famaFile: process.argv[2], checked, missing, allPass: missing.length === 0, perBand }));
