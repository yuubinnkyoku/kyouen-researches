#!/usr/bin/env node
// verify_ab.js — full independent 3D verification of a column-full witness.
//
// usage: node verify_ab.js <a> <b> <m> <witness.json>
//
// Checks, over ALL C(3ab,4) point 4-subsets of the witness (not just quads
// the search engine considered):
//   - forbidden4      (exact-integer Ptolemy equality, Number-exact here)
//   - forbidden4_rat  (BigInt rational circumcenter / collinearity)
//   - predicate disagreement count (must be 0)
// plus structural facts: k=3 per column, pair-sum injectivity (P1), unused
// pair sums, per-column triple structure (z1, d1, d2).
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const a = +process.argv[2], b = +process.argv[3], m = +process.argv[4];
const wpath = process.argv[5];
if (!wpath) { console.error('usage: node verify_ab.js <a> <b> <m> <witness.json>'); process.exit(2); }
const ab = a * b;
const wit = JSON.parse(fs.readFileSync(wpath, 'utf8'));
const cols = (wit.witness ? wit.witness.cols : wit.cols).map(Number);

let kbad = 0, ktotal = 0;
for (let c = 0; c < ab; c++) {
  let pc = 0;
  for (let h = 0; h < m; h++) if ((cols[c] >>> h) & 1) pc++;
  if (pc !== 3) kbad++;
  ktotal += pc;
}

// masksToPoints
const pts = [];
for (let c = 0; c < ab; c++) {
  const x = (c / b) | 0, y = c % b;
  for (let h = 0; h < m; h++) if ((cols[c] >>> h) & 1) pts.push([x, y, h]);
}
const N = pts.length;

let badP = 0, badR = 0, disagree = 0, checked = 0;
for (let i = 0; i < N; i++)
  for (let j = i + 1; j < N; j++)
    for (let k = j + 1; k < N; k++)
      for (let l = k + 1; l < N; l++) {
        checked++;
        const p = forbidden4(pts[i], pts[j], pts[k], pts[l]);
        const r = forbidden4_rat(pts[i], pts[j], pts[k], pts[l]);
        if (p) badP++;
        if (r) badR++;
        if (p !== r) disagree++;
      }

// pair sums and triple structure
const sumCount = new Map();
const triples = [];
for (let c = 0; c < ab; c++) {
  const hs = [];
  for (let h = 0; h < m; h++) if ((cols[c] >>> h) & 1) hs.push(h);
  const [z1, z2, z3] = hs;
  triples.push({ col: c, z1, d1: z2 - z1, d2: z3 - z2 });
  for (const s of [z1 + z2, z1 + z3, z2 + z3]) sumCount.set(s, (sumCount.get(s) || 0) + 1);
}
let sumsDistinct = true;
const dupSums = [];
for (const [s, n] of sumCount) if (n > 1) { sumsDistinct = false; dupSums.push(s); }
const unusedSums = [];
for (let s = 1; s <= 2 * (m - 1); s++) if (!sumCount.has(s)) unusedSums.push(s);
const budgetWindow = 3 * a * b + 1;
const unusedInBudgetWindow = unusedSums.filter(s => s <= budgetWindow);

const ok = badP === 0 && badR === 0 && disagree === 0 && sumsDistinct && kbad === 0 && ktotal === 3 * a * b && N === 3 * a * b;
console.log(JSON.stringify({
  a, b, m, N, checked,
  badPtolemy: badP, badRational: badR, disagree,
  kbad, sumsDistinct, dupSums,
  unusedSums, unusedInBudgetWindow,
  triples,
  ok,
}, null, 1));
