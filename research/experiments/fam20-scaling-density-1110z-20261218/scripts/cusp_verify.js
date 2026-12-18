'use strict';
// Verify: (1) family-1 crossing edge (window top w(al) crosses theta0/2),
// (2) family-2 cusp lies on the curve 4*ap = 45 + al, (3) A-band edge.
const { Fhat } = require('./boundary_map.js');
const fs = require('fs');
const B = Number(process.argv[2] || 4000);
const TH0h = Math.atan(1 / Math.sqrt(15)) * 180 / Math.PI / 2;
function bisMax(lo, hi, pred) { for (let i = 0; i < 24; i++) { const m = (lo + hi) / 2; if (pred(m)) lo = m; else hi = m; } return (lo + hi) / 2; }
function bisMin(lo, hi, pred) { for (let i = 0; i < 24; i++) { const m = (lo + hi) / 2; if (pred(m)) hi = m; else lo = m; } return (lo + hi) / 2; }
const out = { B };

// (1) family-1 crossing: bisect al where w(al) = theta0/2.
// w(al) = window top; for al < edge, w > th0h; for al > edge, w < th0h.
// predicate: w(al) > th0h  <=>  Fhat(al, th0h + tiny) is true for tiny small
// use eps = 1e-4 deg: Fhat(al, th0h+1e-4) true iff w(al) > th0h+1e-4
{
  const eps = 0.0001;
  const ok = al => Fhat(al, TH0h + eps, B).fail;
  console.log('F1 precheck: ok(35.28)=', ok(35.28), 'ok(35.33)=', ok(35.33));
  const edge = bisMax(35.28, 35.33, ok);
  out.f1Edge = edge;
  console.log('FAMILY-1 crossing edge* =', edge.toFixed(6));
  // refine with smaller eps to check the crossing is exactly at th0h
  for (const e2 of [0.001, 0.0005, 0.0002, 0.0001, 0.00005]) {
    const ok2 = al => Fhat(al, TH0h + e2, B).fail;
    if (ok2(35.28) === true && ok2(35.33) === false) {
      const ed = bisMax(35.28, 35.33, ok2);
      console.log('  eps=' + e2, 'edge=' + ed.toFixed(6));
      (out.f1Edges = out.f1Edges || []).push({ eps: e2, edge: ed });
    } else console.log('  eps=' + e2, 'precheck fail', ok2(35.28), ok2(35.33));
  }
}

// (2) family-2 cusp on curve 4*ap = 45 + al: bisect smallest al with Fhat(al, (45+al)/4)
{
  const onCurve = al => Fhat(al, (45 + al) / 4, B).fail;
  console.log('F2 curve precheck: onCurve(36.93)=', onCurve(36.93), 'onCurve(37.0)=', onCurve(37.0));
  if (onCurve(36.93) === false && onCurve(37.0) === true) {
    const cusp = bisMin(36.93, 37.0, onCurve);
    out.f2CuspOnCurve = cusp;
    console.log('FAMILY-2 cusp (curve entry) =', cusp.toFixed(6), '=> ap_c =', ((45 + cusp) / 4).toFixed(6));
    // verify just below: should be false on curve
    console.log('  check onCurve(cusp-0.002)=', onCurve(cusp - 0.002), 'onCurve(cusp+0.002)=', onCurve(cusp + 0.002));
  }
  // also test the mirror curve on the low side: mirror of (al, (45+al)/4) is (45-al, 45-(45+al)/4)
  const onCurveLow = al => Fhat(al, 45 - (45 + (45 - al)) / 4, B).fail; // ap = 45 - (90-al)/4 = (al+90)/4 - ... let me just: mirror point of (al*, ap*) is (45-al*, 45-ap*)
  // curve mirror: al' = 45-al, ap' = 45-(45+al)/4 = (180-45-al)/4 = (135-al)/4 = (90+al')/4
  const onCurveLow2 = alp => Fhat(alp, (90 + alp) / 4, B).fail;
  console.log('F2 mirror curve precheck: (8.02)=', onCurveLow2(8.02), '(8.12)=', onCurveLow2(8.12));
  if (onCurveLow2(8.02) === false && onCurveLow2(8.12) === true) {
    const cusp2 = bisMin(8.02, 8.12, onCurveLow2);
    out.f2CuspMirror = cusp2;
    console.log('FAMILY-2 MIRROR cusp =', cusp2.toFixed(6), '=> 45-cusp =', (45 - cusp2).toFixed(6), '(should equal high cusp)');
  }
}

// (3) A-band edge: for al in (9.7, 14.04), failures on failing ap exist below the edge.
// Probe: does Fhat(al, ap) hold for any ap in failing zone [37.7612, 45) or (0, 7.2388]?
function failZoneFail(al) {
  for (let ap = 38.0; ap < 45; ap += 0.1) if (Fhat(al, ap, B).fail) return ap;
  for (let ap = 7.0; ap < 7.23; ap += 0.02) if (Fhat(al, ap, B).fail) return ap;
  for (let ap = 0.5; ap < 7.0; ap += 0.1) if (Fhat(al, ap, B).fail) return ap;
  return null;
}
{
  for (const al of [10.0, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.5]) {
    const r = failZoneFail(al);
    console.log('A-probe al=' + al, 'failZoneFail:', r);
    (out.aProbe = out.aProbe || []).push({ al, r });
  }
}
fs.writeFileSync('out-cusp-verify-' + B + '.json', JSON.stringify(out, null, 1));
console.log('done');