'use strict';
// boundary_construction.js — universal inductive construction proving
// R1 AND R2 feasibility of the boundary board (a,b), 3a=2b-3, for every
// b = 3 (mod 6), b >= 3.  Independent verification (no DFS reuse):
//   base b=3: column {0,1,2} (sums {1,2,3})
//   step B -> B+6: 4 block columns (vertices relative to B):
//     {B-2, B, B+1}  sums {2B-2, 2B-1, 2B+1}
//     {B-1, B+1, B+3} sums {2B,   2B+2, 2B+4}
//     {B+1, B+2, B+4} sums {2B+3, 2B+5, 2B+6}
//     {B+3, B+4, B+5} sums {2B+7, 2B+8, 2B+9}
// Checks per b: (i) a = (2b-3)/3 integer, (ii) each column realizable via
// the kit's own predicate (reimplemented verbatim from pairsum_relax.js),
// (iii) the multiset of all pair sums is EXACTLY [1..2b-3] (each once),
// (iv) R2: each z in [0,b-1] used at most 3 times.
const fs = require('fs');

function validTriple(v1, v2, v3, b) { // verbatim from kit pairsum_relax.js
  if (v1 + v3 - v2 <= 0) return null;
  if ((v1 + v3 - v2) % 2 !== 0) return null;
  const y2 = (v1 + v3 - v2) / 2;
  if (y2 < 1) return null;
  const y1 = v1 - y2;
  if (y1 < 0 || y1 >= y2) return null;
  const y3 = v3 - y2;
  if (y3 <= y2 || y3 > b - 1) return null;
  return { y1, y2, y3 };
}

function construct(b) { // b = 3 mod 6
  const cols = [[0, 1, 2]]; // base (B=3)
  for (let B = 3; B + 6 <= b; B += 6) {
    cols.push([B - 2, B, B + 1]);
    cols.push([B - 1, B + 1, B + 3]);
    cols.push([B + 1, B + 2, B + 4]);
    cols.push([B + 3, B + 4, B + 5]);
  }
  return cols;
}

function verify(b) {
  const a = (2 * b - 3) / 3;
  if (!Number.isInteger(a)) return { ok: false, reason: 'a not integer' };
  const cols = construct(b);
  if (cols.length !== a) return { ok: false, reason: `column count ${cols.length} != a=${a}` };
  const sumCount = new Map();
  const zUse = new Int8Array(b);
  for (const [y1, y2, y3] of cols) {
    if (!(0 <= y1 && y1 < y2 && y2 < y3 && y3 <= b - 1))
      return { ok: false, reason: `vertex bounds/order fail ${[y1,y2,y3]}` };
    for (const s of [y1 + y2, y1 + y3, y2 + y3]) sumCount.set(s, (sumCount.get(s) || 0) + 1);
    zUse[y1]++; zUse[y2]++; zUse[y3]++;
  }
  // (iii) sums = exactly [1..2b-3] each once
  for (let v = 1; v <= 2 * b - 3; v++) {
    if (sumCount.get(v) !== 1) return { ok: false, reason: `sum ${v} count ${sumCount.get(v) || 0}` };
  }
  for (const s of sumCount.keys()) if (s < 1 || s > 2 * b - 3) return { ok: false, reason: `sum ${s} out of range` };
  if (sumCount.size !== 2 * b - 3) return { ok: false, reason: 'extra sums' };
  // (ii) each triple realizable through the value-side predicate (inverse map)
  for (const [y1, y2, y3] of cols) {
    const g = validTriple(y1 + y2, y1 + y3, y2 + y3, b);
    if (!g || g.y1 !== y1 || g.y2 !== y2 || g.y3 !== y3) return { ok: false, reason: 'predicate roundtrip fail' };
  }
  // (iv) R2
  let maxZ = 0; for (let z = 0; z < b; z++) maxZ = Math.max(maxZ, zUse[z]);
  if (maxZ > 3) return { ok: false, reason: `R2 violation z-use ${maxZ}` };
  return { ok: true, a, cols, maxZ };
}

const report = [];
let allOk = true;
for (let b = 3; b <= 63; b += 6) {
  const r = verify(b);
  if (!r.ok) { allOk = false; console.log(`b=${b} FAIL: ${r.reason}`); }
  else console.log(`b=${b}: OK a=${r.a} columns=${r.cols.length} maxZuse=${r.maxZ}`);
  report.push({ b, ...r });
}
fs.writeFileSync('output/boundary_construction_report.json',
  JSON.stringify({ allOk, generated: new Date().toISOString(), report: report.map(({cols, ...rest}) => ({...rest, nCols: cols ? cols.length : 0})) }, null, 1));
console.log('ALL OK:', allOk);

// Cross-check against the kit's recorded (5,9) sample solution 1 (published):
const kit = JSON.parse(fs.readFileSync('kit/2d-pairsum-relaxation-20261212/output/relax_r1_a5_b9.json', 'utf8'));
const published = kit.sampleSolutions[0].columns.map(c => c.join(',')).sort().join('|');
const mine = construct(9).map(c => c.join(',')).sort().join('|');
console.log('b=9 matches published sample solution 1:', published === mine);
