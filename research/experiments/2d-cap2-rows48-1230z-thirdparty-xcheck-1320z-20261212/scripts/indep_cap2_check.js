'use strict';
// Independent check (1300z long-lane session): (1) composite law arithmetic
// vs the README table, (2) direct validation of the (8,7)@14 cap2 witness.
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./scripts/ablib.js');
// (1) composite law table: cap2(a,b) = min(a+b-1, 2a, 3b), a=1..8, b=1..a+1
// README table rows (b=1..a+1 columns; b>=a+1 gives 2a which min also gives)
const readme = {
  1: [1, 2], 2: [2, 3, 4], 3: [3, 4, 5, 6], 4: [3, 5, 6, 7, 8],
  5: [3, 6, 7, 8, 9, 10], 6: [3, 6, 8, 9, 10, 11, 12],
  7: [3, 6, 9, 10, 11, 12, 13, 14], 8: [3, 6, 9, 11, 12, 13, 14, 15, 16],
};
let lawOk = true, cells = 0;
for (let a = 1; a <= 8; a++) {
  for (let b = 1; b <= a + 1; b++) {
    const v = Math.min(a + b - 1, 2 * a, 3 * b);
    cells++;
    if (readme[a][b - 1] !== v) { lawOk = false; console.log(`LAW-DIFF a=${a} b=${b}: readme ${readme[a][b-1]} law ${v}`); }
  }
}
console.log(`[1] composite law: ${cells} cells, readme==min(a+b-1,2a,3b): ${lawOk ? 'OK' : 'BAD'}`);
// (2) (8,7)@14 witness direct validation
const j = JSON.parse(fs.readFileSync('output/published/k5_8x7_14.json', 'utf8'));
const a = j.a, b = j.b, T = j.witness.length;
const pts = j.witness.map(i => [Math.floor(i / b), i % b, 0]);
let inBoard = true, dup = false;
const seen = new Set();
for (const p of pts) { if (p[0] < 0 || p[0] >= a || p[1] < 0 || p[1] >= b) inBoard = false; const k = p[0] + ',' + p[1]; if (seen.has(k)) dup = true; seen.add(k); }
const colCount = {};
for (const p of pts) colCount[p[0]] = (colCount[p[0]] || 0) + 1;
const maxCol = Math.max(...Object.values(colCount));
let bad = 0, badRat = 0, quads = 0;
for (let i = 0; i < T; i++) for (let k2 = i+1; k2 < T; k2++) for (let m = k2+1; m < T; m++) for (let q = m+1; q < T; q++) {
  quads++;
  if (forbidden4(pts[i], pts[k2], pts[m], pts[q])) bad++;
  if (forbidden4_rat(pts[i], pts[k2], pts[m], pts[q])) badRat++;
}
const ok2 = inBoard && !dup && maxCol <= 2 && bad === 0 && badRat === 0 && T === j.T;
console.log(`[2] (8,7)@14 witness: T=${T} inBoard=${inBoard} dup=${dup} maxCol=${maxCol}(<=2) quads=${quads} forbidden=${bad} forbiddenRat=${badRat} -> ${ok2 ? 'OK' : 'BAD'}`);
console.log(`INDEP_CAP2 ${lawOk && ok2 ? 'OK' : 'BAD'}`);
