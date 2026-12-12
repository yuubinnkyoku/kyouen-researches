#!/usr/bin/env node
// census_verify.js — full two-predicate verification + unused-sum analysis for
// column-full witnesses (published parity-kit witnesses + FORCE-U census finds).
//
// usage: node census_verify.js <file1.json> [<file2.json> ...]
//
// For each witness file (formats: {a,b,m,witness:{cols}} or {a,b,m,cols}):
//   - all C(N,4) subsets through forbidden4 (Ptolemy, Number-exact) and
//     forbidden4_rat (BigInt rational circumcenter/collinearity); violations
//     and predicate disagreements must be 0
//   - k=3 per column, N=3ab
//   - pair sums distinct (P1 injectivity)
//   - unused sums in [1, W=2m-3]; slack s = W-3ab
//   - general slack parity: sum(unused) ≡ W(W+1)/2 (mod 2)   [paper corollary]
//   - slack-1: u ≡ uParity (K2151 theorem 2 re-check)
//   - FORCE-U census files: unused set must be exactly {forcedU}
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function verifyFile(path) {
  const raw = JSON.parse(fs.readFileSync(path, 'utf8'));
  const a = raw.a, b = raw.b, m = raw.m;
  const cols = (raw.witness ? raw.witness.cols : raw.cols).map(Number);
  const ab = a * b;
  const W = 2 * m - 3;
  const slack = W - 3 * ab;
  const uParity = ((W * (W + 1) / 2) % 2);
  const pts = [];
  let kbad = 0, ktotal = 0;
  for (let c = 0; c < ab; c++) {
    const x = (c / b) | 0, y = c % b;
    let pc = 0;
    for (let h = 0; h < m; h++) if ((cols[c] >>> h) & 1) { pts.push([x, y, h]); pc++; }
    if (pc !== 3) kbad++;
    ktotal += pc;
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
  const sumCount = new Map();
  for (let c = 0; c < ab; c++) {
    const hs = [];
    for (let h = 0; h < m; h++) if ((cols[c] >>> h) & 1) hs.push(h);
    for (let s = 0; s < 3; s++) {
      const v = hs[s] + hs[(s + 1) % 3];
      sumCount.set(v, (sumCount.get(v) || 0) + 1);
    }
  }
  let sumsDistinct = true;
  const dupSums = [];
  for (const [s, n] of sumCount) if (n > 1) { sumsDistinct = false; dupSums.push(s); }
  const unused = [];
  for (let s = 1; s <= W; s++) if (!sumCount.has(s)) unused.push(s);
  const unusedSum = unused.reduce((x, y) => x + y, 0);
  const slackParityOK = (unusedSum % 2) === (((W * (W + 1) / 2) % 2));
  const forcedU = raw.forcedU || 0;
  const forcedOK = forcedU > 0 ? (unused.length === 1 && unused[0] === forcedU) : true;
  const slack1OK = slack === 1 ? (unused.length === 1 && unused[0] % 2 === uParity) : true;
  const ok = badP === 0 && badR === 0 && disagree === 0 && sumsDistinct && kbad === 0 && ktotal === 3 * ab && N === 3 * ab && slackParityOK && forcedOK && slack1OK && unused.length === slack;
  return {
    file: path, a, b, m, N, checked, badPtolemy: badP, badRational: badR, disagree,
    kbad, sumsDistinct, dupSums, slack, uParity, unused, unusedSumMod2: unusedSum % 2,
    slackParityOK, slack1OK, forcedU, forcedOK, ok,
  };
}

const files = process.argv.slice(2);
if (!files.length) { console.error('usage: node census_verify.js <file.json> ...'); process.exit(2); }
let allOK = true;
for (const f of files) {
  const r = verifyFile(f);
  if (!r.ok) allOK = false;
  console.log(JSON.stringify(r));
}
console.error(allOK ? 'ALL-OK' : 'BAD-PRESENT');
process.exit(allOK ? 0 : 1);
