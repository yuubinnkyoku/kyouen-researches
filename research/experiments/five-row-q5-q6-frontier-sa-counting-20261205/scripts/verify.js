// verify.js: check a witness candidate on W x M, q: safety (no census curve with >= q stones),
// maximality (every empty cell lies on a census curve with >= q-1 stones), row profile.
// Usage: node verify.js W M Q file.json
'use strict';
const { buildCensus } = require('./engine.js');
const [W, M, Q, file] = process.argv.slice(2);
const stones = JSON.parse(require('fs').readFileSync(file, 'utf8')).stones;
const cen = buildCensus(+W, +M, +Q);
const occ = new Uint8Array(cen.N);
for (const [x, y] of stones) {
  if (x < 0 || x >= +M || y < 0 || y >= +W) { console.log('OUT OF BOARD', x, y); process.exit(1); }
  if (occ[y * +M + x]) { console.log('DUPLICATE STONE', x, y); process.exit(1); }
  occ[y * +M + x] = 1;
}
let viol = 0;
const blockedBy = new Int32Array(cen.N);
for (let ci = 0; ci < cen.curves.length; ci++) {
  let c = 0;
  for (const p of cen.curvePts[ci]) if (occ[p]) c++;
  if (c >= +Q) viol++;
  if (c >= +Q - 1) for (const p of cen.curvePts[ci]) blockedBy[p]++;
}
let unblocked = [];
for (let cell = 0; cell < cen.N; cell++) if (!occ[cell] && blockedBy[cell] === 0) unblocked.push([cell % +M, Math.floor(cell / +M)]);
const rows = Array(+W).fill(0);
for (const [, y] of stones) rows[y]++;
console.log(JSON.stringify({
  stones: stones.length, curves: cen.curves.length, violations: viol,
  safe: viol === 0, unblockedEmpty: unblocked.length, maximal: unblocked.length === 0,
  unblockedSample: unblocked.slice(0, 10), rows,
  minRow: Math.min(...rows), rowDeficient: Math.min(...rows) <= +Q - 2
}, null, 0));