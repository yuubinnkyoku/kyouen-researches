'use strict';
// (a) A-band edge: map the failing-zone window near alpha_p ~ 38-40 for al in (11.4, 12.0)
// (b) hidden-window strip scans at in-band al (36.0, 9.3)
// (c) verify Fhat at exact prime angles reproduces prime-class results
const { Fhat } = require('./boundary_map.js');
const L = require('./lib.js');
const fs = require('fs');
const B = Number(process.argv[2] || 4000);
const TH0h = Math.atan(1 / Math.sqrt(15)) * 180 / Math.PI / 2;
function bisMax(lo, hi, pred) { for (let i = 0; i < 24; i++) { const m = (lo + hi) / 2; if (pred(m)) lo = m; else hi = m; } return (lo + hi) / 2; }
const out = { B };

// (a) failing-zone window near 38-40
for (const al of [11.4, 11.5, 11.55, 11.6, 11.65, 11.7, 11.75, 11.8, 11.85, 11.9]) {
  const probe = ap => Fhat(al, ap, B).fail;
  // scan [37.7612, 45) at 0.05
  let hits = [];
  for (let ap = 37.8; ap < 44.96; ap += 0.05) if (probe(ap)) hits.push(ap);
  // also low failing zone (0, 7.2388] at 0.05
  let hitsLow = [];
  for (let ap = 0.05; ap < 7.23; ap += 0.05) if (probe(ap)) hitsLow.push(ap);
  console.log('A al=' + al.toFixed(2), 'high-zone hits:', hits.length ? '[' + hits[0].toFixed(2) + '..' + hits[hits.length - 1].toFixed(2) + ']' : 'none', '| low-zone hits:', hitsLow.length ? '[' + hitsLow[0].toFixed(2) + '..' + hitsLow[hitsLow.length - 1].toFixed(2) + ']' : 'none');
  (out.aBand = out.aBand || []).push({ al, nHigh: hits.length, hiFirst: hits[0] || null, hiLast: hits[hits.length - 1] || null, nLow: hitsLow.length, loFirst: hitsLow[0] || null, loLast: hitsLow[hitsLow.length - 1] || null });
  // refine window edges if exactly one high-zone interval
  if (hits.length) {
    const contiguous = hits[hits.length - 1] - hits[0] < 3;
    if (contiguous) {
      const a = bisMax(37.7612, hits[0], x => !probe(x));          // window bottom
      const w = bisMax(hits[hits.length - 1], 44.98, probe);          // window top
      console.log('   high window = (' + a.toFixed(6) + ', ' + w.toFixed(6) + '] width=' + (w - a).toFixed(6));
      out.aBand[out.aBand.length - 1].win = { a, w };
    }
  }
}

// (b) strip scans for hidden windows at in-band al
for (const [al, step, tag] of [[36.0, 0.02, 'hi'], [9.3, 0.05, 'lo']]) {
  let n = 0, first = null;
  for (let ap = TH0h + step; ap < 45 - TH0h - step; ap += step) {
    if (Fhat(al, ap, B).fail) { n++; if (!first) first = ap; }
  }
  console.log('STRIP al=' + al, 'step=' + step, 'violations in (th0h, 45-th0h):', n, first !== null ? 'first=' + first.toFixed(4) : '');
  (out.strip = out.strip || []).push({ al, step, n, first });
}

// (c) verify Fhat at exact prime angles vs lib prime-class machinery
{
  const isc = L.sieveOdd(30000);
  const primes = [];
  for (let p = 5; p <= 30000; p += 2) { if (isc[p] || p % 4 !== 1) continue; const [u, v] = L.cornacchia(p); primes.push({ p, u, v, alpha: Math.atan2(v, u) * 180 / Math.PI }); }
  function p2fail(rec) { const R = Math.abs(rec.u * rec.u - rec.v * rec.v), I = 2 * rec.u * rec.v; const a = Math.min(R, I), b = Math.max(R, I); return BigInt(b) * BigInt(b) >= 15n * BigInt(a) * BigInt(a); }
  // sample: 3 fringe-M l values, compare Fhat(exact angles) vs direct assembly WD on prime classes
  let mismatches = 0, checked = 0;
  for (const l of [35597, 21433, 12689, 557, 27689]) {
    const [lu, lv] = L.cornacchia(l);
    const lalpha = Math.atan2(lv, lu) * 180 / Math.PI;
    for (const rec of primes) {
      if (rec.p === l) continue;
      const pf = p2fail(rec);
      // direct
      const pts = L.assembleCircleClass([[lu, lv, 1], [rec.u, rec.v, 2]], 1);
      const r = L.WD(pts);
      // Fhat at exact angles with big B (should hit the same (u,v))
      const fh = Fhat(lalpha, rec.alpha, 50000);
      checked++;
      if (fh.fail !== r.fail) { mismatches++; if (mismatches < 5) console.log('MISMATCH', l, rec.p, r.fail, fh.fail); }
    }
  }
  console.log('VERIFY Fhat vs prime-class WD: checked=' + checked, 'mismatches=' + mismatches);
  out.verify = { checked, mismatches };
}
fs.writeFileSync('out-aband-' + B + '.json', JSON.stringify(out, null, 1));
console.log('done');