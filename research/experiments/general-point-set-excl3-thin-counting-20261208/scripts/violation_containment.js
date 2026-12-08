#!/usr/bin/env node
'use strict';
// violation_containment.js --- structural probe: does every violating DC matrix at m
// contain (via one row+one col deletion) a violating DC matrix at m-1?
// Finite observation over published witnesses; no universal claim.
const fs = require('fs');

function canon(rows) {
  // rows: array of 0/1 strings. canonical form under dihedral (4 rotations x 2 reflections)
  const r = rows.length, s = rows[0].length;
  const grid = rows.map(x => x.split('').map(Number));
  const variants = [];
  const push = g => variants.push(g.map(row => row.join('')));
  let g = grid;
  for (let t = 0; t < 4; t++) {
    push(g);
    // transpose = reflect
    const tg = g[0].map((_, j) => g.map(row => row[j]).reverse());
    push(tg);
    // rotate 90
    g = g[0].map((_, j) => g.map(row => row[j]).reverse());
  }
  variants.sort();
  return variants[0];
}

function loadWitnesses(p) {
  const d = JSON.parse(fs.readFileSync(p, 'utf8'));
  return d.witnesses.map(w => w.rows);
}

function deleteRC(rows, di, dj) {
  const r = rows.length, s = rows[0].length;
  if (r - 1 !== s - 1) throw new Error('non-square');
  const out = [];
  for (let i = 0; i < r; i++) {
    if (i === di) continue;
    let row = '';
    for (let j = 0; j < s; j++) { if (j !== dj) row += rows[i][j]; }
    out.push(row);
  }
  return out;
}

function isDC(rows, m) {
  const r = rows.length, s = rows[0].length;
  let tot = 0;
  for (const row of rows) {
    let c = 0;
    for (const ch of row) c += +ch;
    if (c < 1 || c > 3) return false;
    tot += c;
  }
  if (tot !== m) return false;
  for (let j = 0; j < s; j++) {
    let c = 0;
    for (const row of rows) c += +row[j];
    if (c < 1 || c > 3) return false;
  }
  return true;
}

function spectrumMissing(rows, m) {
  const r = rows.length, s = rows[0].length;
  const grid = rows.map(x => x.split('').map(Number));
  const P = Array.from({ length: r + 1 }, () => new Array(s + 1).fill(0));
  for (let i = 0; i < r; i++) for (let j = 0; j < s; j++)
    P[i + 1][j + 1] = P[i][j + 1] + P[i + 1][j] - P[i][j] + grid[i][j];
  const spec = new Array(m + 1).fill(0);
  spec[0] = 1;
  for (let i1 = 0; i1 < r; i1++) for (let i2 = i1 + 1; i2 <= r; i2++)
    for (let j1 = 0; j1 < s; j1++) for (let j2 = j1 + 1; j2 <= s; j2++) {
      const v = P[i2][j2] - P[i1][j2] - P[i2][j1] + P[i1][j1];
      if (v >= 0 && v <= m) spec[v] = 1;
    }
  const missing = [];
  for (let k = 1; k <= m; k++) if (!spec[k]) missing.push(k);
  return missing;
}

// ---- main ----
const dir = process.argv[2] || 'output';
const parent = process.argv[3]; // witnesses of size m (square r x r, total m)
const child = process.argv[4];  // witnesses of size m-1
const m = +process.argv[5];

const P = loadWitnesses(parent);
const C = loadWitnesses(child);
const childCanon = new Set(C.map(canon));
const childMissing = new Set(C.map(rows => JSON.stringify(spectrumMissing(rows, m - 1))));

let contained = 0, containedAny = 0, none = 0;
const missCount = {};
for (const rows of P) {
  const r = rows.length;
  let found = false, foundAny = false;
  for (let di = 0; di < r && !found; di++) {
    for (let dj = 0; dj < r && !found; dj++) {
      const sub = deleteRC(rows, di, dj);
      if (!isDC(sub, m - 1)) continue;
      const miss = JSON.stringify(spectrumMissing(sub, m - 1));
      missCount[miss] = (missCount[miss] || 0) + 1;
      if (childCanon.has(canon(sub))) { found = true; }
      if (childMissing.has(miss)) { foundAny = true; }
    }
  }
  if (found) contained++;
  if (foundAny) containedAny++;
  if (!foundAny) none++;
}
console.log(JSON.stringify({
  parent: parent, n: P.length, m,
  child: child, nChild: C.length,
  contains_child_violator: contained,
  contains_any_same_missing_child: containedAny,
  no_DC_minor_with_child_missing: none,
  dcMinorMissingHistogram: missCount
}, null, 1));
