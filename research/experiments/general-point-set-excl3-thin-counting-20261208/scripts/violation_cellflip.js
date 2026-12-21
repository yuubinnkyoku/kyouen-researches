#!/usr/bin/env node
'use strict';
// violation_cellflip.js --- probe: is every m=16 (5,5) violating matrix obtained from an
// m=15 (5,5) violating matrix by flipping one 0->1? (Both are 7x7, totals 16 vs 15.)
// Finite observation over published witnesses; no universal claim.
const fs = require('fs');

function canon(rows) {
  const grid = rows.map(x => x.split('').map(Number));
  const variants = [];
  const push = g => variants.push(g.map(row => row.join('')));
  let g = grid;
  for (let t = 0; t < 4; t++) {
    push(g);
    const tg = g[0].map((_, j) => g.map(row => row[j]).reverse());
    push(tg);
    g = g[0].map((_, j) => g.map(row => row[j]).reverse());
  }
  variants.sort();
  return variants[0];
}

const P = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')).witnesses.map(w => w.rows);
const C = JSON.parse(fs.readFileSync(process.argv[3], 'utf8')).witnesses.map(w => w.rows);
const cset = new Set(C.map(canon));

let hit = 0, miss = 0;
const hitIdx = [];
P.forEach((rows, idx) => {
  let found = false;
  for (let i = 0; i < 7 && !found; i++) {
    for (let j = 0; j < 7 && !found; j++) {
      if (rows[i][j] !== '1') continue;
      const cp = rows.slice();
      cp[i] = rows[i].slice(0, j) + '0' + rows[i].slice(j + 1);
      if (cset.has(canon(cp))) { found = true; hitIdx.push(idx); }
    }
  }
  if (found) hit++; else miss++;
});
console.log(JSON.stringify({ parents: P.length, children: C.length, flip_hits: hit, flip_misses: miss }, null, 1));
