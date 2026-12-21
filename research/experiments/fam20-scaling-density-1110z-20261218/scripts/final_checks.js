'use strict';
// Final verification round:
// (1) fine scan of the FAILING zone at in-A-band al (12.5, 13.5) at 0.01 deg
// (2) direct low-side family-1' crossing: largest al with Fhat(al, 45-th0h-eps)
// (3) M-region confirmation at al=10.5 and 34.5: failures in BOTH zones
// (4) A-band cusp refinement by curve-free bisection at fixed ap = 37.9864
const { Fhat } = require('./boundary_map.js');
const fs = require('fs');
const B = Number(process.argv[2] || 2500);
const TH0h = Math.atan(1 / Math.sqrt(15)) * 180 / Math.PI / 2;
function bisMax(lo, hi, pred) { for (let i = 0; i < 26; i++) { const m = (lo + hi) / 2; if (pred(m)) lo = m; else hi = m; } return (lo + hi) / 2; }
const out = { B };

// (1) fine failing-zone scans
for (const al of [12.5, 13.5]) {
  let n = 0, first = null;
  for (let ap = 37.77; ap < 44.9; ap += 0.01) { if (Fhat(al, ap, B).fail) { n++; if (!first) first = ap; } }
  let nLow = 0, firstLow = null;
  for (let ap = 0.05; ap < 7.23; ap += 0.01) { if (Fhat(al, ap, B).fail) { nLow++; if (!firstLow) firstLow = ap; } }
  console.log('FINE-FAILZONE al=' + al, 'high:', n, first, '| low:', nLow, firstLow);
  (out.fineFail = out.fineFail || []).push({ al, n, first, nLow, firstLow });
}

// (2) low-side family-1' crossing: mirror of 35.30165 is 9.69835
{
  for (const eps of [0.001, 0.0005, 0.0002, 0.0001]) {
    const ap = 45 - TH0h - eps;
    const ok = al => Fhat(al, ap, B).fail;
    // for al < 9.69835 (M side), window covers ap; for al > 9.69835 (A side), not
    if (!ok(9.60)) { console.log('F1p eps=' + eps, 'no fail at 9.60 (unexpected)'); continue; }
    if (ok(9.75)) { console.log('F1p eps=' + eps, 'fail at 9.75 (unexpected)'); continue; }
    const edge = bisMax(9.60, 9.75, ok);
    console.log('FAMILY-1p crossing eps=' + eps, 'edge=' + edge.toFixed(6), '| 45-edge =', (45 - edge).toFixed(6), '(high was 35.30165)');
    (out.f1p = out.f1p || []).push({ eps, edge });
  }
}

// (3) M-region: failures in both zones at 10.5 and 34.5
for (const al of [10.5, 34.5]) {
  let failZone = 0, strip = 0, fz1 = null, st1 = null;
  for (let ap = 37.77; ap < 44.9; ap += 0.05) { if (Fhat(al, ap, B).fail) { failZone++; if (!fz1) fz1 = ap; } }
  for (let ap = 0.05; ap < 7.23; ap += 0.05) { if (Fhat(al, ap, B).fail) { failZone++; if (!fz1) fz1 = ap; } }
  for (let ap = TH0h + 0.05; ap < 45 - TH0h - 0.05; ap += 0.05) { if (Fhat(al, ap, B).fail) { strip++; if (!st1) st1 = ap; } }
  console.log('M-REGION al=' + al, 'failZone hits:', failZone, fz1, '| strip hits:', strip, st1);
  (out.mRegion = out.mRegion || []).push({ al, failZone, strip });
}

// (4) A-band cusp: bisect largest al with Fhat(al, 37.9864) true
{
  const ok = al => Fhat(al, 37.9864, B).fail;
  console.log('A-cusp pre: ok(11.67)=', ok(11.67), 'ok(11.69)=', ok(11.69));
  if (ok(11.67) && !ok(11.69)) {
    const x = bisMax(11.67, 11.69, ok);
    console.log('A-BAND EDGE at ap=37.9864: x =', x.toFixed(6));
    out.aEdgeAtFixedAp = x;
  }
}
fs.writeFileSync('out-final-checks-' + B + '.json', JSON.stringify(out, null, 1));
console.log('done');