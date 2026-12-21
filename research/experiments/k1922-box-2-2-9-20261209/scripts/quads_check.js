// quads_check.js — 12箱の禁止組数をK1922公表値（Fraction厳密族）と照合する較正。
'use strict';
const { points, enumerateQuads } = require('./boxlib.js');

const published = {
  '2,2,2': 12, '2,2,3': 33, '2,2,4': 80, '2,3,3': 112, '2,2,5': 161,
  '2,2,6': 300, '2,2,7': 513, '2,2,8': 832, '2,3,4': 294, '3,3,3': 468,
  '2,3,5': 551, '2,4,4': 808,
};
let allOk = true;
const rows = [];
for (const [key, exp] of Object.entries(published)) {
  const [a, b, c] = key.split(',').map(Number);
  const pts = points(a, b, c);
  const quads = enumerateQuads(pts);
  const ok = quads.length === exp;
  if (!ok) allOk = false;
  rows.push(`${key}: n=${pts.length} quads=${quads.length} expected=${exp} ${ok ? 'OK' : '*** MISMATCH ***'}`);
}
console.log(rows.join('\n'));
console.log(allOk ? 'ALL 12 BOXES MATCH PUBLISHED EXACT-FAMILY COUNTS' : 'CALIBRATION FAILED');
process.exit(allOk ? 0 : 1);
