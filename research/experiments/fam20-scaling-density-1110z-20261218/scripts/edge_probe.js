'use strict';
// Probe the mirror C-band edges in continuous (alpha_l, alpha_p) space.
const { Fhat } = require('./boundary_map.js');
const fs = require('fs');
const B = Number(process.argv[2] || 4000);
const TH0 = Math.atan(1 / Math.sqrt(15)) * 180 / Math.PI;
const TH0h = TH0 / 2; // 7.238756 deg, p^2 failure threshold (low side)

// bisect largest x in [lo,hi] with pred(x) true (pred monotone decreasing)
function bisectMax(lo, hi, pred) {
  for (let i = 0; i < 22; i++) {
    const mid = (lo + hi) / 2;
    if (pred(mid)) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
}
const out = { B, TH0h, lower: [], upper: [] };

// ---- LOWER EDGE: violating window anchored at alpha_p = TH0h ----
// For alpha_l below the band edge, find window top w(alpha_l):
//   violating set near low side = (TH0h, w(alpha_l)]
for (const al of [35.0, 35.1, 35.2, 35.25, 35.28, 35.29, 35.295]) {
  // check window exists: Fhat(al, TH0h + 0.01) ?
  const exists = Fhat(al, TH0h + 0.01, B).fail;
  if (!exists) { out.lower.push({ al, exists: false }); console.log('al=' + al, 'no window at +0.01'); continue; }
  // bisect window top in (TH0h+0.01, 45]
  const w = bisectMax(TH0h + 0.01, 8.5, x => Fhat(al, x, B).fail);
  const rec = { al, exists: true, wTop: w, wMinusTh: w - TH0h };
  out.lower.push(rec);
  console.log('LOWER al=' + al.toFixed(4), 'windowTop=' + w.toFixed(6), '(w - th0/2 = ' + (w - TH0h).toFixed(6) + ')');
}
// edge extrapolation: for eps small, largest al with Fhat(al, TH0h+eps)
for (const eps of [0.05, 0.02, 0.01, 0.005, 0.002, 0.001, 0.0005]) {
  const ap = TH0h + eps;
  const ok = x => Fhat(x, ap, B).fail;
  // verify monotone: fail at 35.0, not at 35.5
  if (!ok(35.0)) { console.log('eps=' + eps + ': no fail even at 35.0'); out.lower.push({ eps, edge: null }); continue; }
  if (ok(35.5)) { console.log('eps=' + eps + ': fail even at 35.5 (unexpected)'); out.lower.push({ eps, edge: null, weird: true }); continue; }
  const edge = bisectMax(35.0, 35.5, ok);
  out.lower.push({ eps, ap, edge });
  console.log('LOWER eps=' + eps, 'ap=' + ap.toFixed(6), 'edge=' + edge.toFixed(6));
}

// ---- UPPER EDGE: violating window near alpha_p ~ 20.49 / 24.51 ----
// first: at al = 36.99, find the violating interval(s) around 20.5
{
  const al = 36.99;
  // scan coarsely
  let lo = null, hi = null;
  for (let ap = 20.0; ap <= 21.5; ap += 0.05) {
    const f = Fhat(al, ap, B).fail;
    if (f && lo === null) lo = ap;
    if (!f && lo !== null) { hi = ap - 0.05; break; }
  }
  console.log('UPPER al=36.99 first violating interval approx:', lo, hi);
  out.upper.push({ al, approxLo: lo, approxHi: hi });
  if (lo !== null) {
    const w1 = bisectMax(20.0, lo + 0.05, x => !Fhat(al, x, B).fail); // largest non-fail below
    const w2 = bisectMax(lo, hi + 0.05, x => Fhat(al, x, B).fail);   // largest fail
    console.log('UPPER interval = (' + w1.toFixed(6) + ', ' + w2.toFixed(6) + ']');
    out.upper.push({ al, winLo: w1, winHi: w2 });
  }
}
// edge: for ap = 20.49 + eps, largest al with fail
for (const eps of [0.05, 0.02, 0.01, 0.005, 0.002, 0.001]) {
  const ap = 20.49 + eps;
  const ok = x => Fhat(x, ap, B).fail;
  if (!ok(37.2)) { console.log('eps=' + eps + ': no fail at 37.2'); out.upper.push({ eps, edge: null }); continue; }
  if (ok(36.9)) { console.log('eps=' + eps + ': fail at 36.9 already (inside band?)'); out.upper.push({ eps, weird: true }); continue; }
  const edge = bisectMax(36.9, 37.2, ok);
  out.upper.push({ eps, ap, edge });
  console.log('UPPER eps=' + eps, 'ap=' + ap.toFixed(6), 'edge=' + edge.toFixed(6));
}
fs.writeFileSync('out-edge-probe-' + B + '.json', JSON.stringify(out, null, 1));
console.log('done');