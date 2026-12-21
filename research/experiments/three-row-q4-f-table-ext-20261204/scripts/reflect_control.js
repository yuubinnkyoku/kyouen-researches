// reflect_control.js â symmetry control for count_full_3xm_v2.js:
// reflect the board (row r -> 2-r, i.e. y -> 2-y). This is an exact symmetry
// of the 3 x m board, so F must be identical, but the vector-method code path
// (which treats row 2 as the N2 side) runs with permuted data.
// Usage: node reflect_control.js <catalogs.json> <q> <m1,m2,...>
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const q = parseInt(process.argv[3]);
const ms = process.argv[4].split(',').map(Number);
const key = q === 4 ? 'three_row_q4' : q === 5 ? 'three_row_q5' : 'three_row_q6';
const catObj = JSON.parse(JSON.stringify(CAT[key]));
for (const mk of Object.keys(catObj)) {
  for (const cir of catObj[mk].circles) cir.reverse(); // [r0,r1,r2] -> [r2,r1,r0]
}
fs.writeFileSync('/tmp/catalogs_reflected.json', JSON.stringify({ [key]: catObj }));
console.error('reflected catalog written');
