'use strict';
// boundary_witness.js — dump the constructed witness (columns + sums + z-usage)
// for each b = 3 mod 6 in [3,63] as a standalone JSON artifact.
const fs = require('fs');
function construct(b) {
  const cols = [[0, 1, 2]];
  for (let B = 3; B + 6 <= b; B += 6) {
    cols.push([B - 2, B, B + 1]);
    cols.push([B - 1, B + 1, B + 3]);
    cols.push([B + 1, B + 2, B + 4]);
    cols.push([B + 3, B + 4, B + 5]);
  }
  return cols;
}
for (let b = 3; b <= 63; b += 6) {
  const cols = construct(b);
  const zUse = new Int8Array(b);
  const sums = [];
  for (const [y1, y2, y3] of cols) {
    zUse[y1]++; zUse[y2]++; zUse[y3]++;
    sums.push([y1 + y2, y1 + y3, y2 + y3]);
  }
  const sortedSums = sums.flat().slice().sort((x, y) => x - y);
  const expected = []; for (let v = 1; v <= 2 * b - 3; v++) expected.push(v);
  const exact = JSON.stringify(sortedSums) === JSON.stringify(expected);
  fs.writeFileSync(`kit2/2d-boundary-r2-universal-20261212/output/witness_b${b}.json`,
    JSON.stringify({ b, a: cols.length, columns: cols, pairSums: sums, sumsCoverRangeExactly: exact, zUsage: Array.from(zUse), maxZUsage: Math.max(...zUse) }, null, 1));
  console.log(`b=${b}: witness written, sumsCoverRangeExactly=${exact}, maxZUsage=${Math.max(...zUse)}`);
}
