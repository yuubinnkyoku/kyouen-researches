'use strict';
// Corrected family-1' (low-side) crossing + robustness strip scans near band edges.
const { Fhat } = require('./boundary_map.js');
const fs = require('fs');
const B = Number(process.argv[2] || 4000);
const TH0h = Math.atan(1 / Math.sqrt(15)) * 180 / Math.PI / 2;
function bisMin(lo, hi, pred) { for (let i = 0; i < 26; i++) { const m = (lo + hi) / 2; if (pred(m)) hi = m; else lo = m; } return (lo + hi) / 2; }
const out = { B };

// family-1' crossing: for al > 9.69835 the window bottom dips below 45-th0h,
// so Fhat(al, 45-th0h-eps) becomes TRUE as al increases past the crossing.
for (const eps of [0.001, 0.0005, 0.0002, 0.0001, 0.00005]) {
  const ap = 45 - TH0h - eps;
  const ok = al => Fhat(al, ap, B).fail;
  if (ok(9.65)) { console.log('F1p eps=' + eps, 'fail already at 9.65 (unexpected)'); continue; }
  if (!ok(9.80)) { console.log('F1p eps=' + eps, 'no fail at 9.80 (unexpected)'); continue; }
  const edge = bisMin(9.65, 9.80, ok);
  console.log('FAMILY-1p crossing eps=' + eps, 'edge=' + edge.toFixed(6), '| 45-edge =', (45 - edge).toFixed(6));
  (out.f1p = out.f1p || []).push({ eps, edge });
}
// robustness scans
for (const [al, step] of [[35.31, 0.02], [36.94, 0.02], [8.1, 0.05], [9.6, 0.05], [11.68, 0.02], [33.33, 0.02]]) {
  let n = 0, first = null;
  for (let ap = TH0h + step; ap < 45 - TH0h - step; ap += step) { if (Fhat(al, ap, B).fail) { n++; if (!first) first = ap; } }
  console.log('STRIP al=' + al, 'step=' + step, 'violations:', n, first !== null ? 'first=' + first.toFixed(4) : '');
  (out.strip = out.strip || []).push({ al, step, n, first });
}
fs.writeFileSync('out-f1p-' + B + '.json', JSON.stringify(out, null, 1));
console.log('done');