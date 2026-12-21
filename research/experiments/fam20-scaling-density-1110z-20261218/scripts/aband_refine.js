'use strict';
// Refine the A-band edge cusp; verify mirror family-2 cusp; extra strip scans.
const { Fhat } = require('./boundary_map.js');
const fs = require('fs');
const B = Number(process.argv[2] || 4000);
const TH0h = Math.atan(1 / Math.sqrt(15)) * 180 / Math.PI / 2;
function bisMax(lo, hi, pred) { for (let i = 0; i < 26; i++) { const m = (lo + hi) / 2; if (pred(m)) lo = m; else hi = m; } return (lo + hi) / 2; }
function bisMin(lo, hi, pred) { for (let i = 0; i < 26; i++) { const m = (lo + hi) / 2; if (pred(m)) hi = m; else lo = m; } return (lo + hi) / 2; }
const out = { B };

// A-band cusp: window edges near 37.8-38.0 for al in (11.65, 11.70), fine scan
for (const al of [11.655, 11.66, 11.665, 11.67, 11.675, 11.68, 11.685, 11.69, 11.695]) {
  const probe = ap => Fhat(al, ap, B).fail;
  let lo = null;
  for (let ap = 37.77; ap <= 38.10; ap += 0.005) { if (probe(ap)) { lo = ap; break; } }
  if (lo === null) { console.log('A al=' + al, 'no window (scan 0.005)'); (out.aFine = out.aFine || []).push({ al, none: true }); continue; }
  const a = bisMax(37.7612, lo + 0.005, x => !probe(x));
  const w = bisMax(lo, 38.3, probe);
  console.log('A al=' + al, 'window=(' + a.toFixed(6) + ', ' + w.toFixed(6) + '] width=' + (w - a).toFixed(6));
  (out.aFine = out.aFine || []).push({ al, a, w, width: w - a });
}

// mirror family-2 cusp: largest al with Fhat(al, (90+al)/4) true should be 45 - 36.944227
{
  const onCurve = al => Fhat(al, (90 + al) / 4, B).fail;
  console.log('mirror pre: onCurve(8.05)=', onCurve(8.05), 'onCurve(8.07)=', onCurve(8.07));
  if (onCurve(8.05) && !onCurve(8.07)) {
    const c = bisMax(8.05, 8.07, onCurve);
    out.mirrorCusp = c;
    console.log('MIRROR cusp =', c.toFixed(6), '| 45 - c =', (45 - c).toFixed(6), '(high cusp was 36.944227)');
  }
}
// extra strip scans
for (const [al, step] of [[35.5, 0.05], [36.9, 0.05], [8.5, 0.05], [9.6, 0.05], [11.9, 0.05]]) {
  let n = 0;
  for (let ap = TH0h + step; ap < 45 - TH0h - step; ap += step) if (Fhat(al, ap, B).fail) n++;
  console.log('STRIP al=' + al, 'step=' + step, 'violations:', n);
  (out.strip2 = out.strip2 || []).push({ al, step, n });
}
fs.writeFileSync('out-aband-refine-' + B + '.json', JSON.stringify(out, null, 1));
console.log('done');