'use strict';
// Prototype: validate lib against published fam20 anchor (211 primes).
const L = require('./lib.js');
const fs = require('fs');

const anchor = JSON.parse(fs.readFileSync('anchor-fam20-pmax3000.json', 'utf8'));
console.log('anchor entries:', anchor.length);

let bad = 0, checked = 0;
const t0 = Date.now();
for (const rec of anchor) {
  const { p, u, v, m, W, D, fail } = rec;
  const pts = L.assembleCircleClass([[u, v, 2]], 1); // m = p^2: exponent of p in m is 2
  if (pts.length !== 20) { console.log('SIZE BAD', p, pts.length); bad++; continue; }
  // cross-check points by direct scan
  const scan = L.scanCircleClass(m);
  const key = s => s.map(p => p.join(',')).sort().join(';');
  if (key(pts) !== key(scan)) { console.log('SCAN MISMATCH', p); bad++; continue; }
  const r = L.WD(pts);
  checked++;
  if (r.W !== W || r.D !== D || r.fail !== fail) {
    console.log('WD MISMATCH', p, JSON.stringify(r), 'expected', W, D, fail); bad++;
  }
  // criterion check (K2617): fail <=> b^2 >= 15 a^2
  const a = Math.min(Math.abs(u * u - v * v), 2 * u * v);
  const b = Math.max(Math.abs(u * u - v * v), 2 * u * v);
  const crit = (b * b >= 15 * a * a);
  if (crit !== fail) { console.log('CRIT MISMATCH', p); bad++; }
  // witness criterion agreement
  const wc = L.witnessCheck(pts, r.W);
  if (wc.witness !== r.fail) { console.log('WITNESS MISMATCH', p); bad++; }
}
console.log('checked', checked, 'bad', bad, 'ms', Date.now() - t0);

// spot-check fast W vs brute on a few
for (const rec of [anchor[0], anchor[5], anchor[10], anchor[60]]) {
  const { u, v } = rec;
  const pts = L.assembleCircleClass([[u, v, 2]], 1);
  const rb = L.WDBrute(pts);
  const rf = L.WD(pts);
  console.log('p', rec.p, 'brute', JSON.stringify(rb), 'fast', JSON.stringify(rf), rb.W === rf.W && rb.D === rf.D ? 'OK' : 'BAD');
}