// nest_test.js - can a cap2 witness for (a, b) be extended to (a+1, b+1) by adding 2 points in the new column?
// usage: node nest_test.js <witness.json>   (JSON from colprof5k2 with witness field)
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function validSet(pts) {
  const W = pts.map(([x, y]) => [x, y, 0]);
  const n = W.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}

const res = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const a = res.a, b = res.b;
const pts = res.witness.map(i => [Math.floor(i / b), i % b]);
const A = a + 1, B = b + 1;  // target board
const newCol = a;            // new column index in target board
const exts = [];
for (let y1 = 0; y1 < B; y1++) for (let y2 = y1 + 1; y2 < B; y2++) {
  if (validSet([...pts, [newCol, y1], [newCol, y2]])) exts.push([y1, y2]);
}
console.log(`(${a},${b}) T=${pts.length} -> (${A},${B}) T=${pts.length + 2}: ${exts.length} extensions of new column pairs`);
console.log(`  pairs: ${JSON.stringify(exts.slice(0, 20))}${exts.length > 20 ? ' ...' : ''}`);
