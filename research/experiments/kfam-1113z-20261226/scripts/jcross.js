#!/usr/bin/env node
// jcross.js — cross-check j-family scan witnesses against the published roster.
// For each witness found by jfam.js: h <= 120 requires an exact roster match
// (h,t,b,k); h > 120 counts as NEW (beyond the published complete roster).
// Usage: node jcross.js <mscan-*.json ...> <jfam-j*-2-200.json ...>
'use strict';
const fs = require('fs');
const args = process.argv.slice(2);
const mscanFiles = args.filter(f => f.includes('mscan-'));
const jfamFiles = args.filter(f => f.includes('jfam-j'));

// roster: Set of h|t|b and map with k
const roster = new Set();
let rosterCount = 0;
for (const f of mscanFiles) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const band of d.perH) for (const w of band.hits) {
    if (!w.kInt) continue;
    rosterCount++;
    roster.add(band.h + '|' + w.t + '|' + w.b + '|' + w.k);
  }
}

const perJ = [];
let totalIn = 0, totalNew = 0, mismatch = [];
for (const f of jfamFiles) {
  const j = JSON.parse(fs.readFileSync(f, 'utf8'));
  let inRoster = 0, newW = 0;
  for (const band of j.covered) {
    for (const w of band.witnesses) {
      const key = w.h + '|' + w.t + '|' + w.b + '|' + w.k;
      if (w.h <= 120) {
        if (roster.has(key)) inRoster++;
        else mismatch.push({ j: j.j, h: w.h, t: w.t, b: w.b, k: w.k, reason: 'h<=120 not in roster' });
      } else newW++;
    }
  }
  perJ.push({ j: j.j, bands: j.nCovered, witnesses: j.nWitnesses, inRoster, newBeyond120: newW });
  totalIn += inRoster; totalNew += newW;
}
console.log(JSON.stringify({
  mode: 'jcross', rosterCount, perJ, totalIn, totalNew,
  mismatches: mismatch.length, mismatchSamples: mismatch.slice(0, 5),
  allPass: mismatch.length === 0
}));
