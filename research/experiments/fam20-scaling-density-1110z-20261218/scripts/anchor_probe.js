'use strict';
// Precise anchor probing for the two window families bounding the mirror C band.
const { Fhat } = require('./boundary_map.js');
const fs = require('fs');
const B = Number(process.argv[2] || 4000);
const TH0h = Math.atan(1 / Math.sqrt(15)) * 180 / Math.PI / 2;

function bisMax(lo, hi, pred) { // largest x with pred true, pred decreasing
  for (let i = 0; i < 24; i++) { const m = (lo + hi) / 2; if (pred(m)) lo = m; else hi = m; }
  return (lo + hi) / 2;
}
function bisMin(lo, hi, pred) { // smallest x with pred true, pred increasing
  for (let i = 0; i < 24; i++) { const m = (lo + hi) / 2; if (pred(m)) hi = m; else lo = m; }
  return (lo + hi) / 2;
}
const out = { B, fam1: [], fam2: [], fam1low: [] };

// ===== FAMILY 1 (lower edge, window anchored near alpha_p = theta0/2) =====
// window = (a(al), w(al)]; find both edges for al in a sequence approaching the edge
for (const al of [35.00, 35.10, 35.20, 35.25, 35.27, 35.28, 35.285, 35.29, 35.292, 35.294, 35.296, 35.298]) {
  const probe = ap => Fhat(al, ap, B).fail;
  if (!probe(TH0h + 0.005)) { out.fam1.push({ al, closed: true }); console.log('F1 al=' + al + ' window closed at +0.005'); continue; }
  // window top: bisect in (TH0h+0.005, 7.6)
  const w = bisMax(TH0h + 0.005, 7.6, probe);
  // window bottom: bisect largest non-fail below (search down to 7.0)
  const a = bisMax(7.0, TH0h + 0.005, x => !probe(x));
  out.fam1.push({ al, a, w, width: w - a });
  console.log('F1 al=' + al.toFixed(4), 'window=(' + a.toFixed(6) + ', ' + w.toFixed(6) + '] width=' + (w - a).toFixed(6));
}
// does the F1 window extend below theta0/2 (into the p^2-failing zone)?
for (const al of [35.0, 35.2]) {
  const probe = ap => Fhat(al, ap, B).fail;
  // find all failing ap in [6.9, 7.35] coarsely then refine
  const fails = [];
  for (let ap = 6.90; ap <= 7.36; ap += 0.01) if (probe(ap)) fails.push(ap);
  out.fam1low.push({ al, coarseFails: fails });
  console.log('F1-low al=' + al, 'failing ap in [6.9,7.36] coarse:', fails.map(x => x.toFixed(2)).join(' '));
}

// ===== FAMILY 2 (upper edge, window near alpha_p ~ 20.49) =====
for (const al of [36.95, 36.96, 36.97, 36.98, 36.99, 37.00, 37.02, 37.05, 37.10, 37.20, 37.50, 38.00]) {
  const probe = ap => Fhat(al, ap, B).fail;
  // locate window around 20.5: scan
  let lo = null;
  for (let ap = 20.0; ap <= 21.5; ap += 0.02) { if (probe(ap)) { lo = ap; break; } }
  if (lo === null) { out.fam2.push({ al, closed: true }); console.log('F2 al=' + al + ' no window in 20-21.5'); continue; }
  const a = bisMax(20.0, lo + 0.02, x => !probe(x));
  const w = bisMax(lo, 21.5, probe);
  out.fam2.push({ al, a, w, width: w - a });
  console.log('F2 al=' + al.toFixed(3), 'window=(' + a.toFixed(6) + ', ' + w.toFixed(6) + '] width=' + (w - a).toFixed(6));
}
fs.writeFileSync('out-anchor-probe-' + B + '.json', JSON.stringify(out, null, 1));
console.log('done');